"""Prueba de CARGA: 100 usuarios concurrentes, mezcla 70 % lecturas / 20 % login / 10 % escrituras.

Uso (el escenario completo del documento: 100 usuarios, rampa de 5 min, 30 min en total):
    locust -f locust/locustfile.py --headless -u 100 -r 0.33 -t 30m \
        --host http://localhost:8000 --csv results/carga --html results/carga.html

Umbrales (criterio de aprobación), se evalúan al terminar y cambian el código de salida:
    p95 < 500 ms  y  tasa de errores < 1 %   ->  código 0 (aprobada)
    si no                                      ->  código 1 (no aprobada)
Se pueden cambiar con las variables P95_MS y MAX_ERROR_RATE.
"""
import logging
import os
import random

from locust import HttpUser, between, events, task

P95_MS = float(os.getenv("P95_MS", "500"))
MAX_ERROR_RATE = float(os.getenv("MAX_ERROR_RATE", "0.01"))
USERNAME = os.getenv("TEST_USER", "tester")
PASSWORD = os.getenv("TEST_PASSWORD", "tester123")


class StoreUser(HttpUser):
    wait_time = between(1, 3)  # pausa de "persona real" entre acciones

    def on_start(self):
        self.token = self._login(name="/auth/login (inicio)")

    def _login(self, name="/auth/login"):
        with self.client.post(
            "/auth/login", json={"username": USERNAME, "password": PASSWORD},
            name=name, catch_response=True,
        ) as r:
            if r.status_code == 200 and "access_token" in r.json():
                return r.json()["access_token"]
            r.failure(f"login falló: {r.status_code}")
            return None

    # Pesos 7 / 2 / 1  ->  70 % lecturas, 20 % login, 10 % escrituras
    @task(7)
    def leer_productos(self):
        if random.random() < 0.5:
            self.client.get("/products?limit=20", name="/products")
        else:
            self.client.get(f"/products/{random.randint(1, 200)}", name="/products/{id}")

    @task(2)
    def login(self):
        self.token = self._login() or self.token

    @task(1)
    def crear_producto(self):
        if not self.token:
            return
        self.client.post(
            "/products", json={"name": "Producto de prueba", "price": 99.9},
            headers={"Authorization": f"Bearer {self.token}"}, name="/products (POST)",
        )


@events.quitting.add_listener
def evaluar_umbrales(environment, **kwargs):
    """Compara los resultados con los umbrales y decide si la prueba aprueba."""
    total = environment.stats.total
    if total.num_requests == 0:
        logging.error("Sin requests: la prueba no se puede evaluar")
        environment.process_exit_code = 1
        return
    p95 = total.get_response_time_percentile(0.95)
    error_rate = total.fail_ratio
    ok = p95 < P95_MS and error_rate < MAX_ERROR_RATE
    logging.info(
        "RESULTADO: p95=%.0f ms (umbral %.0f) | errores=%.2f %% (umbral %.2f %%) | RPS=%.1f -> %s",
        p95, P95_MS, error_rate * 100, MAX_ERROR_RATE * 100, total.total_rps,
        "APROBADA" if ok else "NO APROBADA",
    )
    environment.process_exit_code = 0 if ok else 1

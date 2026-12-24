"""Prueba de ESTRÉS: sube de a escalones de 100 a 1000 usuarios y luego baja de golpe.

Uso:
    locust -f locust/locustfile_estres.py --headless --host http://localhost:8000 \
        --csv results/estres --html results/estres.html
Dura 12 escalones (STEP_SECONDS cada uno; 120 s por defecto = 24 min, ajustable).
Sirve para encontrar el punto de quiebre y ver si el sistema se recupera al bajar la carga.
"""
import os

from locust import LoadTestShape

from locustfile import StoreUser  # noqa: F401  (reutiliza el mismo comportamiento)

STEP = int(os.getenv("STEP_SECONDS", "120"))
STEPS_UP = [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]


class EscalonesEstres(LoadTestShape):
    def tick(self):
        t = self.get_run_time()
        paso = int(t // STEP)
        if paso < len(STEPS_UP):
            return STEPS_UP[paso], 50
        if paso < len(STEPS_UP) + 2:  # bajada brusca a 50 usuarios: ¿se recupera?
            return 50, 500
        return None

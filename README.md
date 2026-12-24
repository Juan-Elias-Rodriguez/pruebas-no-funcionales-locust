# Pruebas no funcionales de una API REST con Locust

Ejercicio de práctica del curso **Pruebas No Funcionales y Testing Ágil** (Coderhouse). Toma el plan de pruebas de una API de productos y lo convierte en algo ejecutable: un script de carga, uno de estrés y la documentación para decidir con los resultados.

## Contenido

| Carpeta | Qué hay |
|---|---|
| `app/main.py` | API de ejemplo en FastAPI (login JWT, listar, detalle y crear productos), en memoria |
| `locust/locustfile.py` | **Prueba de carga**: 100 usuarios, mezcla 70 % lecturas / 20 % login / 10 % escrituras, con umbrales |
| `locust/locustfile_estres.py` | **Prueba de estrés**: escalones de 100 a 1000 usuarios y bajada brusca |
| `docs/` | Funcionales vs. no funcionales, matriz de pruebas con decisiones, casos de seguridad |
| `results/` | Corrida de demostración (reporte HTML y CSV) |

## Cómo correrlo

```bash
pip install -r requirements.txt
uvicorn app.main:app --port 8000          # terminal 1

cd locust                                  # terminal 2
# Escenario completo: 100 usuarios, rampa de 5 min, 30 min
locust -f locustfile.py --headless -u 100 -r 0.33 -t 30m \
  --host http://localhost:8000 --csv ../results/carga --html ../results/carga.html
```

Al terminar, el script compara con los umbrales (p95 < 500 ms y errores < 1 %, configurables con `P95_MS` y `MAX_ERROR_RATE`) y sale con código 0 si aprueba o 1 si no. Eso permite usarlo como una etapa de un pipeline de CI.

Para estrés: `locust -f locustfile_estres.py --headless --host http://localhost:8000` (`STEP_SECONDS` cambia la duración de cada escalón).

## Sobre los resultados de `results/`

Es una corrida corta (60 s, 100 usuarios) contra la API de ejemplo en la misma máquina, solo para mostrar el formato del informe. Dio p95 de 8 ms y 0 errores, pero **no representa a un sistema real**: la API no usa base de datos y cliente y servidor comparten máquina. Los umbrales del documento son valores de ejemplo.

## Uso de IA

Elaborado con ayuda de Claude (IA) y revisado por el estudiante.

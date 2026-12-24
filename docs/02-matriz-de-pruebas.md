# Matriz de pruebas no funcionales y decisiones

Valores de ejemplo para una API de productos de una tienda pequeña (supuestos: 100 usuarios concurrentes en el pico, 70 % lecturas, 20 % login, 10 % escrituras).

| Tipo | Objetivo | Configuración | Métricas | Umbral | Decisión esperada |
|---|---|---|---|---|---|
| Seguridad | Que ningún endpoint protegido se use sin permiso | Postman + OWASP ZAP baseline | Hallazgos por severidad, códigos de respuesta | 0 hallazgos altos o críticos; protegidos devuelven 401/403 | Bloquea el release si hay un hallazgo alto o crítico |
| Carga | Confirmar que el uso esperado cumple el acuerdo de servicio | `locustfile.py`: 100 usuarios, rampa de 5 min, 30 min | p95, tasa de errores, RPS, CPU y memoria | p95 < 500 ms y errores < 1 % | Aprueba o repite; si falla, investiga |
| Estrés | Hallar el punto de quiebre y la recuperación | `locustfile_estres.py`: 100 → 1000 usuarios en escalones | Usuarios al primer error, errores por escalón, tiempo de recuperación | Falla con errores 5xx controlados y vuelve a p95 normal en menos de 5 min | Documenta el límite; corrige si no se recupera |
| Resistencia | Detectar degradación lenta | 50 usuarios durante 8 a 24 h | Memoria, conexiones abiertas, p95 por hora | Memoria sin tendencia creciente; p95 sin subir más de 10 % | Corrige fugas; repite antes del próximo release |

## ¿Qué hago con cada resultado?

| Resultado | Acción | Quién decide |
|---|---|---|
| Todos los umbrales cumplidos | **Aprobar** el release | QA, informa al Product Owner |
| Umbral superado por poco (menos de 20 %) o corrida con ruido | **Repetir** la prueba (3 corridas) y tomar la mediana | QA |
| Umbral superado de forma consistente | **Investigar**: logs, consultas lentas, CPU y memoria; abrir un bug con evidencia | QA con desarrollo |
| Causa encontrada | **Corregir** y volver a correr la misma prueba | Desarrollo |
| Hallazgo de seguridad alto o crítico, o errores 5xx en carga normal | **Bloquear el release** | Product Owner con QA |

## Cómo informar los resultados

Un resumen de una página por corrida:

1. Qué se probó (versión, entorno, fecha, script y parámetros).
2. Tabla con p95, tasa de errores y RPS contra el umbral, y veredicto (aprobada / no aprobada).
3. Gráfico de usuarios, RPS y tiempos de respuesta (el HTML de Locust lo trae).
4. Hallazgos y acción acordada (de la tabla de arriba).
5. Comparación con la corrida anterior, para ver si hubo una regresión.

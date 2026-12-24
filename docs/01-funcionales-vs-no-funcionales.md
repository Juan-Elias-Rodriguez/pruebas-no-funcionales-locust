# Pruebas funcionales vs. no funcionales

Una prueba **funcional** verifica *qué* hace el sistema (la funcionalidad). Una prueba **no funcional** verifica *qué tan bien* lo hace: rapidez, estabilidad, seguridad, etc. (atributos de calidad, ISO/IEC 25010).

| | Funcionales | No funcionales |
|---|---|---|
| Pregunta | ¿Hace lo que debe? | ¿Lo hace con la calidad esperada? |
| Ejemplo en la API | `POST /products` crea el producto y devuelve 201 | `POST /products` responde en menos de 500 ms con 100 usuarios a la vez |
| Resultado | Pasa / falla | Se compara una métrica contra un umbral |
| Entorno | Alcanza con uno chico | Se parece a producción, o los números no sirven |
| Cuándo | En cada cambio | Antes de releases y ante cambios de arquitectura o infraestructura |

## Carga vs. estrés vs. resistencia

| | Carga | Estrés | Resistencia (soak) |
|---|---|---|---|
| Pregunta | ¿Aguanta el uso esperado? | ¿Dónde se rompe y cómo se recupera? | ¿Se degrada con el tiempo? |
| Usuarios | Los esperados en el pico (100) | Más de lo esperado, en escalones (100 → 1000) | Moderados y constantes (50) |
| Duración | 30 min | 20–30 min | 8–24 h |
| Busca | Cumplir umbrales | Punto de quiebre y recuperación | Fugas de memoria, conexiones sin cerrar, disco |
| Éxito | p95 < 500 ms, errores < 1 % | Falla de forma controlada y se recupera | Métricas planas durante todo el período |

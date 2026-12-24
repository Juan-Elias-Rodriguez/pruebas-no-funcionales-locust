# Casos de seguridad por endpoint

Se ejecutan en Postman (una colección) y se complementan con un escaneo base de OWASP ZAP. Probar solo contra entornos propios.

| Endpoint | Condición de acceso | Caso | Resultado esperado | Criterio de aprobación |
|---|---|---|---|---|
| `POST /products` | Requiere token | Sin cabecera `Authorization` | 401 | Devuelve 401 y no crea el producto |
| `POST /products` | Requiere token | Token vencido | 401 | Devuelve 401 |
| `POST /products` | Requiere token | Token con firma alterada | 401 | Devuelve 401 |
| `POST /auth/login` | Público | Contraseña incorrecta | 401 sin detalles | Mismo mensaje para usuario inexistente y contraseña incorrecta |
| `POST /auth/login` | Público | 20 intentos fallidos seguidos | Bloqueo o limitación | A partir de cierto número devuelve 429 o demora la respuesta |
| `GET /products/{id}` | Público | `id` con `1 OR 1=1` o comillas | 422 o 404 | Sin error 500 y sin datos de más |
| `POST /products` | Requiere token | Campos con `<script>` o texto enorme | 422 o dato guardado como texto | No se ejecuta nada; se rechaza el tamaño excesivo |
| Todos | Público | Cabeceras y errores | Sin versión del servidor ni traza de error | Los errores no muestran rutas ni consultas internas |

> La API de ejemplo de este repo es mínima y no implementa limitación de intentos de login: ese caso sería un hallazgo real a corregir.

# Runbook: la API de pagos devuelve 503

**Síntoma:** los clientes ven "Servicio no disponible" al pagar. Los logs muestran `HTTP 503` en `/api/pagos` o `/api/pedidos`.

**Causas más comunes:**
1. PostgreSQL llegó al máximo de conexiones (`max_connections`). Pasa en horario pico cuando la API no usa un pool de conexiones.
2. Redis no responde y la API espera la caché sin timeout.
3. El servidor se quedó sin memoria y el proceso de FastAPI se reinicia en bucle.

**Pasos para resolverlo:**
1. Revisar conexiones activas: `SELECT count(*) FROM pg_stat_activity;`. Si está cerca del máximo, reiniciar los workers de la API para liberar conexiones.
2. Configurar un pool (por ejemplo, `pool_size=20` en SQLAlchemy) y un timeout de 5 segundos para Redis.
3. Si el problema afecta pagos, es **criticidad alta**: abrir un incidente y avisar a la guardia.

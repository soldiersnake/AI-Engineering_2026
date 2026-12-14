# Runbook: Redis da timeouts

**Síntoma:** errores `TimeoutError` o `ConnectionError` al leer la caché. La API se vuelve lenta.

**Causas más comunes:**
1. Redis se quedó sin memoria (`used_memory` cerca de `maxmemory`) y empieza a rechazar escrituras.
2. Comandos lentos como `KEYS *` bloquean el servidor (Redis atiende de a un comando por vez).
3. Demasiadas conexiones abiertas porque cada pedido crea un cliente nuevo.

**Pasos para resolverlo:**
1. Correr `redis-cli INFO memory` y `redis-cli SLOWLOG GET 10`.
2. Reemplazar `KEYS` por `SCAN`. Definir una política de expiración (`maxmemory-policy allkeys-lru`).
3. Reutilizar un solo cliente de Redis en toda la aplicación (un pool).
4. La caché nunca debe tumbar la API: si Redis falla, responder desde la base de datos.

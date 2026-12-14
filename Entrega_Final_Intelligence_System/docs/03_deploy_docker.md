# Runbook: un deploy con Docker falla al arrancar

**Síntoma:** el contenedor se reinicia una y otra vez (`Restarting`) o `docker compose up` termina con error.

**Causas más comunes:**
1. Falta una variable de entorno (por ejemplo, la API key o `REDIS_URL`).
2. El contenedor intenta conectarse a la base de datos antes de que esté lista.
3. El puerto ya está en uso en la máquina.

**Pasos para resolverlo:**
1. Ver los logs: `docker compose logs -f api`.
2. Comparar el `.env` con el `.env.example`: tienen que estar todas las variables.
3. Usar `depends_on` con `condition: service_healthy` y un `healthcheck` en la base de datos.
4. Liberar el puerto o cambiarlo en `docker-compose.yml`.

Un deploy fallido en un entorno de prueba es **criticidad baja o media**: no hace falta abrir incidente.

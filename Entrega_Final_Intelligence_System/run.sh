#!/usr/bin/env bash
# Un solo comando para levantar todo (Redis + Phoenix + API)
set -e
[ -f .env ] || cp .env.example .env
docker compose up --build

#!/usr/bin/env bash
set -euo pipefail

curl -fsS http://localhost:9000/minio/health/ready >/dev/null
curl -fsS http://localhost:8080/v1/info >/dev/null
docker compose exec -T postgres pg_isready -U iceberg -d iceberg >/dev/null
echo "All services are healthy."

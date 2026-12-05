#!/usr/bin/env bash
# Pull the newest images and restart. Run on the server (the CI/CD pipeline calls this).
#   bash ~/learnverse/deploy/scripts/deploy.sh [tag]
set -euo pipefail
cd "$(dirname "$0")/.."

TAG="${1:-latest}"
[ -f .env ] || { echo "Missing deploy/.env (copy .env.example and fill it in)"; exit 1; }
sed -i "s/^TAG=.*/TAG=${TAG}/" .env

echo "==> Pulling images (tag ${TAG})"
docker compose pull backend web
echo "==> Starting"
docker compose up -d --remove-orphans

echo "==> Waiting for the API to become healthy"
for i in $(seq 1 30); do
  if docker compose exec -T web wget -qO- http://backend:8080/api/health >/dev/null 2>&1; then
    echo "✅ LearnVerse is up (tag ${TAG})"
    docker image prune -f >/dev/null
    exit 0
  fi
  sleep 5
done
echo "❌ Backend did not become healthy. Last logs:"
docker compose logs --tail=80 backend
exit 1

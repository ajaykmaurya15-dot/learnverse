#!/usr/bin/env bash
# Restore a backup:  bash restore-db.sh ~/learnverse/backups/learnverse-2026-12-04-0230.sql.gz
set -euo pipefail
cd "$(dirname "$0")/.."
set -a; . ./.env; set +a
gunzip -c "$1" | docker compose exec -T db mysql -u root -p"${DB_ROOT_PASSWORD}" learnverse
echo "Restored $1"

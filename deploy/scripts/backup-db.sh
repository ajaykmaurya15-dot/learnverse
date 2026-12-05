#!/usr/bin/env bash
# Dump the MySQL container to ~/learnverse/backups and keep the last 14 dumps.
# Add to crontab (daily at 02:30):  30 2 * * * bash ~/learnverse/deploy/scripts/backup-db.sh
set -euo pipefail
cd "$(dirname "$0")/.."
set -a; . ./.env; set +a
OUT=~/learnverse/backups/learnverse-$(date +%F-%H%M).sql.gz
docker compose exec -T db mysqldump -u root -p"${DB_ROOT_PASSWORD}" --single-transaction learnverse | gzip > "$OUT"
ls -1t ~/learnverse/backups/*.sql.gz | tail -n +15 | xargs -r rm --
echo "Backup written: $OUT"

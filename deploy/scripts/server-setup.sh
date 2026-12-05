#!/usr/bin/env bash
# One-time setup of LearnVerse on the Oracle server that already runs
# Plug-in Intelligence behind the server's Nginx. Safe to run again.
#   bash server-setup.sh
set -euo pipefail
DOMAIN="${DOMAIN:-learnverse.duckdns.org}"
APP=~/learnverse

echo "==> Docker without sudo for $USER (needed by the CI/CD deploy)"
if ! command -v docker >/dev/null; then
  curl -fsSL https://get.docker.com | sudo sh
fi
sudo usermod -aG docker "$USER"

echo "==> Folders"
mkdir -p "$APP/deploy/wallet" "$APP/deploy/scripts" "$APP/backups"

echo "==> Settings file $APP/deploy/.env (random DB passwords)"
if [ ! -f "$APP/deploy/.env" ]; then
  cat > "$APP/deploy/.env" <<ENV
COMPOSE_PROFILES=localdb
WEB_BIND=127.0.0.1
WEB_PORT=8088
CORS_ORIGINS=https://$DOMAIN
DOMAIN=
REGISTRY=ghcr.io/ajaykmaurya15-dot
TAG=latest
DB_USER=learnverse
DB_PASSWORD=$(openssl rand -hex 16)
DB_ROOT_PASSWORD=$(openssl rand -hex 16)
DB_URL=
JAVA_OPTS=-Xmx768m
ENV
  chmod 600 "$APP/deploy/.env"
else
  echo "    (already exists, left as is)"
fi

echo "==> Nginx site for $DOMAIN"
sudo tee /etc/nginx/sites-available/learnverse >/dev/null <<NGINX
server {
    listen 80;
    listen [::]:80;
    server_name $DOMAIN;
    client_max_body_size 5m;
    location / {
        proxy_pass http://127.0.0.1:8088;
        proxy_http_version 1.1;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
        proxy_read_timeout 60s;
    }
}
NGINX
sudo ln -sf /etc/nginx/sites-available/learnverse /etc/nginx/sites-enabled/learnverse
sudo nginx -t
sudo systemctl reload nginx

echo "==> HTTPS certificate for $DOMAIN"
if ! command -v certbot >/dev/null; then
  sudo apt-get update -y && sudo apt-get install -y certbot python3-certbot-nginx
fi
sudo certbot --nginx -d "$DOMAIN" --non-interactive --agree-tos --register-unsafely-without-email --redirect \
  || echo "!! Certificate failed: check that $DOMAIN points to this server's IP on duckdns.org, then run: sudo certbot --nginx -d $DOMAIN"

echo
echo "Done. Log out and back in once (so Docker works without sudo)."
echo "Then run the 'Deploy to Oracle Cloud' workflow on GitHub."

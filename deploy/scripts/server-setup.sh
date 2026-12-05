#!/usr/bin/env bash
# One-time setup of the Oracle Cloud VM (Ubuntu or Oracle Linux, ARM or x86).
# Run on the server:  bash server-setup.sh
set -euo pipefail

echo "==> Installing Docker"
if ! command -v docker >/dev/null; then
  if command -v apt-get >/dev/null; then
    sudo apt-get update -y
    sudo apt-get install -y ca-certificates curl git
    curl -fsSL https://get.docker.com | sudo sh
  else
    # Oracle Linux 8/9
    sudo dnf install -y dnf-utils git
    sudo dnf config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo
    sudo dnf install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin
  fi
  sudo systemctl enable --now docker
  sudo usermod -aG docker "$USER"
fi

echo "==> Opening ports 80 and 443 in the VM firewall"
# Oracle's Ubuntu images block everything except SSH with iptables rules.
if command -v firewall-cmd >/dev/null && sudo systemctl is-active --quiet firewalld; then
  sudo firewall-cmd --permanent --add-service=http
  sudo firewall-cmd --permanent --add-service=https
  sudo firewall-cmd --reload
else
  for port in 80 443; do
    sudo iptables -C INPUT -p tcp --dport $port -j ACCEPT 2>/dev/null || \
      sudo iptables -I INPUT 6 -m state --state NEW -p tcp --dport $port -j ACCEPT
  done
  if command -v netfilter-persistent >/dev/null; then sudo netfilter-persistent save; fi
fi

echo "==> Adding 2 GB swap (helps small VMs)"
if ! sudo swapon --show | grep -q /swapfile; then
  sudo fallocate -l 2G /swapfile && sudo chmod 600 /swapfile
  sudo mkswap /swapfile && sudo swapon /swapfile
  echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
fi

echo "==> Creating app folder ~/learnverse"
mkdir -p ~/learnverse/deploy/wallet ~/learnverse/backups

cat <<MSG

Done. Next steps:
 1. Log out and back in (so you can run docker without sudo).
 2. In the Oracle Cloud console: Networking > VCN > Security List > add Ingress rules
    for TCP 80 and 443 from 0.0.0.0/0.
 3. Copy deploy/docker-compose.yml, deploy/Caddyfile and deploy/.env.example to
    ~/learnverse/deploy/ (the CI/CD pipeline does this for you), then:
       cp ~/learnverse/deploy/.env.example ~/learnverse/deploy/.env && nano ~/learnverse/deploy/.env
MSG

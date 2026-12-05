# 🚀 Deploying LearnVerse to Oracle Cloud (with CI/CD)

```
 git push main ──► GitHub Actions ──► test backend + frontend
                                  ──► build Docker images (ARM + x86) ──► ghcr.io
                                  ──► SSH to Oracle VM ──► docker compose pull & up ──► health check
```

On the server, everything runs in Docker:

| Container | What it does | Port |
|---|---|---|
| `caddy` | Public entry point, free automatic HTTPS when you set a domain | 80, 443 |
| `web` | React app (nginx); sends `/api/*` to the backend | internal |
| `backend` | Java Spring Boot API | internal |
| `db` | MySQL 8 with data in a Docker volume (or use Oracle Autonomous DB instead) | internal |

Only ports 80 and 443 are open to the internet. The database is never exposed.

---

## Step 1: Prepare the Oracle VM (once)

1. Open your Oracle Cloud VM's **subnet Security List** (Networking → Virtual Cloud Networks → your VCN → Security Lists). Add **Ingress rules** for TCP **80** and **443** from `0.0.0.0/0`.
2. SSH into the VM and run the setup script. It installs Docker, opens the VM firewall, adds swap and creates `~/learnverse`:
   ```bash
   scp deploy/scripts/server-setup.sh ubuntu@<VM_IP>:~
   ssh ubuntu@<VM_IP> 'bash server-setup.sh'
   ```
   (The user is `opc` on Oracle Linux images.) Log out and back in afterwards.
3. Create the settings file on the server:
   ```bash
   mkdir -p ~/learnverse/deploy
   scp deploy/.env.example ubuntu@<VM_IP>:~/learnverse/deploy/.env
   ssh ubuntu@<VM_IP> 'nano ~/learnverse/deploy/.env'
   ```
   Set strong `DB_PASSWORD` / `DB_ROOT_PASSWORD`. Set `CORS_ORIGINS` to the address people will open (`http://<VM_IP>` or `https://your-domain`). Set `DOMAIN` if you have one.

## Step 2: Connect GitHub (once)

0. Move the workflow files into place: `ci-cd/workflows/*.yml` → `.github/workflows/`. The exact commands are in `ci-cd/README.md`.
1. Push this folder to a GitHub repository (branch `main`).
2. In the repo, go to **Settings → Secrets and variables → Actions** and add:

   | Secret | Value |
   |---|---|
   | `OCI_HOST` | the VM's public IP |
   | `OCI_USER` | `ubuntu` (or `opc`) |
   | `OCI_SSH_KEY` | the full private key you SSH with (`-----BEGIN … KEY-----` …) |

3. In **Settings → Environments**, create `production`. You can optionally require an approval before each deploy.

## Step 3: Deploy

Push to `main`, or run **Actions → Deploy to Oracle Cloud → Run workflow**. Each run:

1. runs `ci.yml`: Maven build + tests, book JSON check, React build
2. builds both images for `linux/arm64` (Ampere A1) and `linux/amd64`, then pushes them to `ghcr.io/<you>/learnverse-backend|frontend` tagged with the commit SHA and `latest`
3. copies `docker-compose.yml`, `Caddyfile` and `scripts/` to the VM, pulls the new images, restarts, and waits for `/api/health`. The job fails and shows the logs if the backend doesn't come up.

Pushes to other branches and pull requests run only the CI checks.

Open `http://<VM_IP>` (or `https://your-domain`).

---

## Using a domain + HTTPS

Point an **A record** to the VM IP. Then set the following in `.env`:
```
DOMAIN=learn.example.com
CORS_ORIGINS=https://learn.example.com
```
Restart with `docker compose up -d`. Caddy gets and renews the certificate itself.

## Using Oracle Autonomous Database instead of MySQL

The backend includes the Oracle JDBC driver, so the tables are created in Oracle automatically.

1. In the Oracle Cloud console, open the Autonomous Database → **Database connection** → **Download wallet**. Unzip it into `~/learnverse/deploy/wallet/` on the VM.
2. In `.env`:
   ```
   COMPOSE_PROFILES=          # empty = don't start the MySQL container
   DB_URL=jdbc:oracle:thin:@<dbname>_high?TNS_ADMIN=/wallet
   DB_USER=ADMIN              # or a user you created
   DB_PASSWORD=<your ADB password>
   ```
   (Look in `wallet/tnsnames.ora` for the exact `<dbname>_high` name.)
3. Run `cd ~/learnverse/deploy && docker compose up -d`.

## Everyday commands (on the VM, in `~/learnverse/deploy`)

| Task | Command |
|---|---|
| See status | `docker compose ps` |
| Backend logs | `docker compose logs -f backend` |
| Restart everything | `docker compose restart` |
| Roll back to an older version | `bash scripts/deploy.sh <old-commit-sha>` (7 chars) |
| Back up the DB now | `bash scripts/backup-db.sh` |
| Daily backup at 02:30 | `crontab -e` → `30 2 * * * bash ~/learnverse/deploy/scripts/backup-db.sh` |
| Restore a backup | `bash scripts/restore-db.sh ~/learnverse/backups/<file>.sql.gz` |
| Open MySQL shell | `docker compose exec db mysql -u root -p learnverse` |

## Running the whole stack on your own PC (Docker Desktop)

```bash
cd deploy
cp .env.example .env          # defaults are fine locally
docker compose up -d --build  # builds images from source
```
Open http://localhost.

## Troubleshooting

- **Site doesn't load from outside:** check the Security List ingress rules (step 1.1). Also check the VM firewall: `sudo iptables -L INPUT -n | grep -E '80|443'`.
- **Deploy job says "First deploy: create .env":** do step 1.3, then re-run the workflow.
- **Login/API errors in the browser console about CORS:** `CORS_ORIGINS` must exactly match the address in the browser bar.
- **Backend restarts on a 1 GB micro VM:** set `JAVA_OPTS=-Xmx384m` in `.env`.
- **`docker pull` says "denied" when you run it by hand:** GHCR packages from a private repo are private. Run `docker login ghcr.io` with a GitHub token that has `read:packages`, or make the packages public in GitHub → Packages.

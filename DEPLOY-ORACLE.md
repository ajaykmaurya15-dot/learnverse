# 🚀 Deploying LearnVerse to Oracle Cloud (with CI/CD)

```
 git push main ──► GitHub Actions ──► test backend + frontend
                                  ──► build Docker images (ARM + x86) ──► ghcr.io
                                  ──► SSH to Oracle VM ──► docker compose pull & up ──► health check
```

LearnVerse runs on the **same Oracle server as Plug-in Intelligence**, completely separate from it: its own Docker project (`learnverse`), images, containers, network, database and data volume. Both sites go through the server's existing **Nginx**: Plug-in Intelligence keeps its `rag` site, and LearnVerse gets its own site `learnverse` for **learnverse.duckdns.org** with its own HTTPS certificate.

| Container | What it does | Port |
|---|---|---|
| `learnverse-web` | React app (nginx); sends `/api/*` to the backend | 127.0.0.1:8088 (behind the server's Nginx) |
| `learnverse-backend` | Java Spring Boot API (jar in Docker) | internal |
| `learnverse-db` | MySQL 8 with data in the `learnverse_dbdata` volume (or Oracle Autonomous DB) | internal |

Site address: **https://learnverse.duckdns.org**. The database is never exposed.

---

## Step 1: Prepare the Oracle VM (once)

1. On **duckdns.org**, point `learnverse` to the same IP as `plugin-intelligence`. No new Oracle ports are needed, because 80/443 are already open.
2. Copy the setup script to the server and run it. It lets `ubuntu` use Docker without sudo, creates `~/learnverse` with a `.env` (random DB passwords), adds the Nginx site and gets the HTTPS certificate. It doesn't touch Plug-in Intelligence:
   ```bash
   scp -i ~/.ssh/oracle_rag.key deploy/scripts/server-setup.sh ubuntu@plugin-intelligence.duckdns.org:~
   ssh -i ~/.ssh/oracle_rag.key ubuntu@plugin-intelligence.duckdns.org "bash ~/server-setup.sh"
   ```

## Step 2: Connect GitHub (once)

1. Push this folder to a GitHub repository (branch `main`).
2. In the repo, go to **Settings → Secrets and variables → Actions** and add:

   | Secret | Value |
   |---|---|
   | `OCI_HOST` | `plugin-intelligence.duckdns.org` (same server as Plug-in Intelligence) |
   | `OCI_USER` | `ubuntu` |
   | `OCI_SSH_KEY` | the full private key you SSH with (`-----BEGIN … KEY-----` …) |

3. In **Settings → Environments**, create `production`. You can optionally require an approval before each deploy.

## Step 3: Deploy

Push to `main`, or run **Actions → Deploy to Oracle Cloud → Run workflow**. Each run:

1. runs `ci.yml`: Maven build + tests, book JSON check, React build
2. builds both images for `linux/arm64` (Ampere A1) and `linux/amd64`, then pushes them to `ghcr.io/<you>/learnverse-backend|frontend` tagged with the commit SHA and `latest`
3. copies `docker-compose.yml`, `Caddyfile` and `scripts/` to the VM, pulls the new images, restarts, and waits for `/api/health`. The job fails and shows the logs if the backend doesn't come up.

Pushes to other branches and pull requests run only the CI checks.

Open **https://learnverse.duckdns.org**.

---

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
Open http://localhost:8088.

## Troubleshooting

- **Site doesn't load:** check `sudo nginx -t`, `curl -I http://127.0.0.1:8088` on the server, and that `learnverse` on duckdns.org has the server's IP.
- **Is Plug-in Intelligence affected?** It shouldn't be: `docker ps` shows the LearnVerse containers as `learnverse-*`, next to its own.
- **Deploy job says "First deploy: create .env":** do step 1.3, then re-run the workflow.
- **Login/API errors in the browser console about CORS:** `CORS_ORIGINS` must exactly match the address in the browser bar.
- **Backend restarts on a 1 GB micro VM:** set `JAVA_OPTS=-Xmx384m` in `.env`.
- **`docker pull` says "denied" when you run it by hand:** GHCR packages from a private repo are private. Run `docker login ghcr.io` with a GitHub token that has `read:packages`, or make the packages public in GitHub → Packages.

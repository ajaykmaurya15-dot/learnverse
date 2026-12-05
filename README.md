# 📚 LearnVerse: a 3D coding notebook platform

Open a notebook from a 3D bookshelf and flip through it like a real book. Each page teaches one concept:

- **Left page:** the version badge, a one-line idea, and an animated "how it works" diagram
- **Right page:** real code in an editor, a **▶ Run** button, and a terminal (Java, SQL) or mini browser (React) that prints the output

When you open a book again, it continues from your **checkpoint**. The Java backend saves your current page and the pages you finished in your database.

| Notebook | Pages | Covers |
|---|---|---|
| ☕ Java | 30 | Java 1.0 → 2, 5, 7, 8, 9, 10, 11, 14, 15, 16, 17, 21, 25 (every major feature) |
| 🗄️ Database | 18 | Tables, CRUD, WHERE, GROUP BY, keys, JOINs, indexes, transactions, views, JDBC |
| ⚛️ React | 16 | JSX, props, state, events, lists, forms, useEffect, fetch, context, custom hooks, React 19 actions |
| 🐍 Python | 28 | Basics → f-strings (3.6), dataclasses (3.7), walrus (3.8), match/case (3.10), exception groups (3.11), generics (3.12), copy.replace (3.13), t-strings (3.14) |
| 🤖 AI & Machine Learning | 16 (in progress) | NumPy arrays, fit → predict, train/test split, linear regression (+ from scratch), scaling + pipelines, overfitting, cross-validation, L1/L2 logistic regression, training callbacks, decision thresholds, calibration, Lasso, classical MDS, NumPy 2.5 sorts (scikit-learn 1.9) |

```
learnverse/
├── backend/                 Java 17 + Spring Boot 3 (REST API + JPA)
│   └── src/main/resources/books/*.json   ← all book content (seeded into the DB)
├── frontend/                React 18 + Vite (no 3D libraries: pure CSS 3D)
├── database/schema.sql      what gets created in your DB (auto-created, for reference)
├── deploy/                  Docker Compose, Caddy (HTTPS), server + deploy + backup scripts
├── .github/workflows/       CI (test on every push/PR) and CD (deploy to Oracle Cloud on main)
└── tools-book-generator/    Python script that writes the book JSON files
```

**Deploying to the Oracle Cloud server with CI/CD:** see [DEPLOY-ORACLE.md](DEPLOY-ORACLE.md). LearnVerse runs in its own Docker containers next to Plug-in Intelligence, at **https://learnverse.duckdns.org**.

---

## 1. Connect your database and start the backend

Requirements: **JDK 17+** and **Maven**.

Works with **MySQL** or **PostgreSQL**. The tables are created automatically on the first run.

```bash
cd backend

# MySQL (the database is created if it doesn't exist)
export DB_URL="jdbc:mysql://localhost:3306/learnverse?createDatabaseIfNotExist=true"
export DB_USER=root
export DB_PASSWORD=yourpassword

# …or PostgreSQL (create the database "learnverse" first)
# export DB_URL="jdbc:postgresql://localhost:5432/learnverse"

mvn spring-boot:run
```

On Windows (PowerShell), use `$env:DB_URL="..."` instead of `export`.

On startup you should see:
```
📚 Loaded book 'ai-ml' with 16 pages
📚 Loaded book 'database' with 18 pages
📚 Loaded book 'java' with 30 pages
📚 Loaded book 'python' with 28 pages
📚 Loaded book 'react' with 16 pages
```

**No database yet?** Run with a built-in file database:
`mvn spring-boot:run -Dspring-boot.run.profiles=dev`

## 2. Start the frontend

Requirements: **Node 18+**.

```bash
cd frontend
npm install
npm run dev
```

Open **http://localhost:5173**. Create an account, or browse as a guest (guest progress stays in that browser only).

---

## API (backend, port 8080)

| Method | URL | What it does |
|---|---|---|
| POST | `/api/auth/register` | `{username, password}` → `{token, username}` |
| POST | `/api/auth/login` | same as register, for an existing user |
| GET | `/api/auth/me` | checks the token (header `X-Auth-Token`) |
| GET | `/api/books` | the shelf: every book with its page count |
| GET | `/api/books/{slug}` | one book with all its pages |
| GET | `/api/progress` | all checkpoints for the logged-in user |
| PUT | `/api/progress/{slug}` | `{currentPage, completedPages:[0,1,2]}`: creates the checkpoint the first time, then updates it |

Your database gets four tables: `books`, `pages`, `app_users`, `progress`. See `database/schema.sql`.

## Adding or editing books

The book content lives in `backend/src/main/resources/books/*.json`. Each page looks like this:

```json
{
  "title": "Records",
  "version": "Java 16 (2021)",
  "concept": "A record is a one-line data class…",
  "flow": ["record Point(x, y)", "auto getters", "auto toString"],
  "language": "java",
  "code": "public class Sixteen { … }",
  "output": "Point[x=3, y=4]",
  "outputType": "terminal"
}
```

- **New book** (Python, C++, …): drop a new JSON file in that folder and restart the backend. It appears on the shelf automatically.
- **Edit a book:** easiest is to change the Python files in `tools-book-generator/` and run `python3 tools-book-generator/build.py`. Restart the backend and it updates the pages in place. User progress is kept.
- `outputType` is `"terminal"` or `"browser"`. In browser output, `# ` is a big heading, `## ` a smaller one, `[ Text ]` becomes a button, and `▶ ` marks a user action.

## Levels & Expert access

Every notebook has three levels, and each page shows its level badge:

| Level | Who can open it |
|---|---|
| 🟢 Basic | everyone, including guests |
| 🔵 Advanced | anyone with a free account |
| 💎 Expert | users an admin has approved |

Locked pages show only their title. Their content never leaves the server, so the lock can't be bypassed in the browser.

- **Requesting Expert access:** a logged-in user opens any Expert page and taps **Request Expert access**.
- **Approving:** admins see a **🛡 Admin** button in the top bar. It lists waiting requests, which they can approve or reject (with an optional note), and current Expert users, whose access they can remove.
- **Who is an admin:** usernames listed in `ADMIN_USERNAMES` (comma-separated), set in `deploy/.env` on the server or as an environment variable locally. Example: `ADMIN_USERNAMES=ajay`.
- **Learn more:** every page lists links to official documentation for further reading. All page text and code examples are original LearnVerse content; the links only point to the official docs.
- **Writing books:** in `tools-book-generator/*_book.py`, each page gets `level="basic" | "advanced" | "expert"` and `refs=[{"title": ..., "url": "https://..."}]`. Pages must be ordered basic → advanced → expert, and `build.py` checks this.

## Controls

- **← →** arrow keys, the side arrows, or **swipe** (mobile) to flip pages
- **☰ Contents** jumps to any concept; the dots below the book do the same
- **▶ Run** "executes" the page's code and types out its real output
- A page counts as done when you run it or flip past it. Each done page is worth 10 XP on the shelf.

## Production build

```bash
cd frontend && npm run build              # static files in frontend/dist
cd backend  && mvn package                # target/learnverse-backend-1.0.0.jar
java -jar target/learnverse-backend-1.0.0.jar
```

If the frontend is served from a different domain than the API, build it with `VITE_API_URL=https://your-api` and start the backend with `CORS_ORIGINS=https://your-site`.

> Note: the code outputs are pre-recorded, real outputs (every Java example was compiled and run to check them). The platform does not run user code on the server. That would need a sandboxed runner, which is a possible next step.

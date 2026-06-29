# Operations Runbook

## Purpose

This runbook helps a maintainer operate the current local MVP from `D:\new-project`. Use it to start the app, verify the merge state, run checks, and understand current limitations.

Primary audience: maintainer.

Content type: how-to with operational reference.

## Current Repository Status

Last checked: 2026-06-29.

| Item | Current value |
| --- | --- |
| Repository path | `D:\new-project` |
| Active branch | `master` |
| Current commit | `3a7f0fb` |
| Last commit message | `docs: align Q&A test case expectations` |
| Feature branch | `mvp-implementation` was merged and deleted locally |
| Worktree | `.worktrees\mvp-implementation` was removed |
| Main app folders | `backend/`, `frontend/`, `sample-data/`, `docs/` |

The latest known untracked local files are:

- `AGENTS.md`
- `DESIGN.md`
- `INITIAL_IDEA.md`

The latest known pre-existing tracked modifications are:

- `backend/requirements.txt`: local file currently shows unpinned dependencies instead of the pinned versions in Git.
- `frontend/next-env.d.ts`: local Next.js generated file points to `.next/dev/types/routes.d.ts`.

Treat those two tracked modifications as local environment drift unless you intentionally decide to commit or revert them.

## Services

| Service | Runtime | Default URL or port | Source |
| --- | --- | --- | --- |
| Frontend | Next.js | `http://localhost:3000` | `frontend/` |
| Backend API | FastAPI with Uvicorn | `http://localhost:8000` | `backend/` |
| Backend health | FastAPI route | `http://localhost:8000/health` | `backend/app/api/health.py` |
| Database | Postgres 16 | `localhost:5432` | `docker-compose.yml` |

## Configuration

The root `.env.example` defines the local configuration contract.

| Variable | Used by | Required for local startup | Notes |
| --- | --- | --- | --- |
| `APP_ENV` | Backend | Yes | Defaults to `local`. |
| `DATABASE_URL` | Backend | Yes | Docker Compose uses `postgresql+psycopg://postgres:postgres@postgres:5432/filing_research`. |
| `NEXT_PUBLIC_API_BASE_URL` | Frontend | Yes | Defaults to `http://localhost:8000` in frontend code. |
| `AZURE_OPENAI_ENDPOINT` | Backend | Placeholder for future AI provider integration | Current routes do not call Azure OpenAI yet. |
| `AZURE_OPENAI_API_KEY` | Backend | Placeholder for future AI provider integration | Do not commit real keys. |
| `AZURE_OPENAI_API_VERSION` | Backend | Placeholder for future AI provider integration | Example value is in `.env.example`. |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | Backend | Placeholder for future AI provider integration | Example value is in `.env.example`. |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Backend | Placeholder for future AI provider integration | Example value is in `.env.example`. |

## Start the Full Stack with Docker Compose

Use this path when Docker Desktop is available and the Docker daemon is running.

1. Open PowerShell in the repository root.

```powershell
cd D:\new-project
```

2. Create a local environment file if one does not already exist.

```powershell
Copy-Item .env.example .env
```

3. Start the services.

```powershell
docker compose up --build
```

4. Open the frontend.

```text
http://localhost:3000
```

5. Check backend health.

```powershell
Invoke-RestMethod http://localhost:8000/health
```

Expected health response:

```json
{
  "status": "ok",
  "service": "filing-research-api"
}
```

## Run the Frontend Locally Without Docker

Use this path when you want the Next.js dev server only. The backend must already be running if you want API calls to work.

```powershell
cd D:\new-project\frontend
npm install
npm run dev
```

Expected:

- Next.js serves the UI at `http://localhost:3000`.
- The frontend calls `http://localhost:8000` unless `NEXT_PUBLIC_API_BASE_URL` is set.

## Run the Backend Locally Without Docker

Use this path when you want the FastAPI app without Docker Compose.

```powershell
cd D:\new-project\backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Expected:

- FastAPI serves the API at `http://127.0.0.1:8000`.
- `GET /health` returns `{"status":"ok","service":"filing-research-api"}`.

## Run Verification Checks

Run these checks before presenting the project or before making the next implementation commit.

### Backend Tests

```powershell
cd D:\new-project\backend
.\.venv\Scripts\python.exe -m pytest -v
```

Latest known result from the merged main folder:

```text
13 passed
```

### Frontend Build

```powershell
cd D:\new-project\frontend
npm run build
```

Latest known result from the merged main folder:

```text
Compiled successfully
```

### Git State

```powershell
cd D:\new-project
git status --short
git branch --list
git worktree list
```

Expected after the local merge and worktree cleanup:

- Active branch is `master`.
- Only `master` is listed as a local branch.
- `git worktree list` shows only `D:/new-project`.
- Local untracked files may still include `AGENTS.md`, `DESIGN.md`, and `INITIAL_IDEA.md`.

## Current API Behavior

The backend exposes these MVP routes:

| Method | Path | Current behavior |
| --- | --- | --- |
| `GET` | `/health` | Returns service status. |
| `POST` | `/questions` | Returns the current Q&A response shape with limitations. It does not retrieve database chunks yet. |
| `POST` | `/comparisons/risk-factors` | Returns the current comparison response shape with limitations. It does not retrieve database filings yet. |

The service layer contains chunking, ingestion, retrieval scoring, Q&A, and comparison logic. The route layer is not fully connected to database-backed retrieval yet.

## Sample Data

Controlled sample filings live in:

```text
sample-data/filings/
```

Current files:

- `AAPL-2022-10K-risk-factors.txt`
- `AAPL-2023-10K-risk-factors.txt`

There is no committed command-line ingestion script yet. Ingestion is currently exercised by tests through `backend/app/services/ingestion.py`.

## Troubleshooting

### `next` is not recognized

Cause: frontend dependencies are not installed in `frontend/node_modules`.

Fix:

```powershell
cd D:\new-project\frontend
npm install
npm run dev
```

### Frontend cannot reach the API

Check that the backend is running:

```powershell
Invoke-RestMethod http://localhost:8000/health
```

If the backend is on a different port, set `NEXT_PUBLIC_API_BASE_URL` before starting Next.js.

### Docker Compose cannot start

Check Docker Desktop first. The latest known limitation is that Docker Compose startup was not verified because the Docker daemon pipe was unavailable in the local environment during implementation.

Useful checks:

```powershell
docker version
docker compose version
docker compose ps
```

### Port already in use

Expected ports are `3000`, `8000`, and `5432`.

Check listeners:

```powershell
netstat -ano | findstr ":3000 :8000 :5432"
```

Stop the conflicting process or change the port mapping before starting services again.

### Git shows generated local changes

Known local drift can appear in:

- `frontend/next-env.d.ts`
- `backend/requirements.txt`

Before committing, inspect diffs:

```powershell
git diff -- frontend/next-env.d.ts backend/requirements.txt
```

Commit those files only if the change is intentional.

## Known Limitations

- Docker Compose startup still needs verification on a machine with a working Docker daemon.
- The API routes for Q&A and risk comparison are not fully connected to database-backed retrieval.
- Azure OpenAI configuration exists, but the current route behavior does not call Azure OpenAI.
- There is no migration tool yet.
- There is no committed ingestion CLI yet.
- There is no production deployment target yet.
- `npm install` reported two moderate vulnerabilities during the latest local setup. Review with `npm audit` before publishing or deploying.

## Maintenance Notes

Update this runbook whenever any of these change:

- Startup command.
- Service port.
- Required environment variable.
- API route behavior.
- Docker Compose service definition.
- Test command.
- Known repo status after a merge or release.



## Chat Agent Verification

Use `POST /chat` to verify the Milestone 2 agent response shape. Live Azure OpenAI planner verification requires local provider credentials. Automated tests use fake planners for deterministic behavior.

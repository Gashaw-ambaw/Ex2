# Ex2 – Web-based Teaching Tool

Status: F1-F5 built and live-checked (26-30/11), with limits ([results](docs/results.md)).

## What it is

Ex2 is a web app for one class: QR attendance with a photo head count, anonymous comments, quick polls, a lecture summary and a homework repo check. Students use their phones, with no installation.

## Demo video

[Download the demo (4:15, 2.2 MB, Hebrew captions, no sound)](https://github.com/Gashaw-ambaw/Ex2/raw/main/demo/Ex2_demo.mp4). Recorded with demo data; external services are simulated.



https://github.com/user-attachments/assets/f860e391-cd2c-4c0a-802f-8b4cca497afe



## Problem

Taking attendance by hand costs lecture time, and a simple self-service tool is easy to cheat. It must be simple but reliable enough to trust, and answer two questions: **identity** (is this person enrolled?) and **presence** (is this person in the class now?).

## Users and scope

- **Users:** the lecturer, and students in class with an Android phone.
- **In scope:** F1 attendance (full, the main feature), F2 anonymous comments and F3 anonymous polls (full, simple), F4 lecture summary from a Zoom transcript and F5 critical report on homework repos with a class comparison (thin slices). The lecturer downloads a CSV (Google Sheets optional, not built).
- **Out of scope:** counting Zoom students, face recognition (the photo only counts people), Moodle or Zoom integration, a native app, personal data beyond the roster.

## Documents

- Planning: [SOW](docs/sow.md) · [Project plan](docs/project_plan.md) · [Decisions](docs/decisions.md) · [Tools report](docs/tools_report.md)
- Design: [SRS](docs/srs.md) · [Use cases](docs/use_cases.md) · [SDD](docs/sdd.md) · [EDD](docs/edd.md)
- Testing and results: [Test plan](docs/stp.md) · [Test log](docs/test_log.md) · [Results](docs/results.md) · [AI usage](AI_USAGE.md)

## Quick start (Windows, PowerShell)

Needs Git and Python 3.13. Run on a clean checkout on one Windows laptop, Python 3.13.17 (30/11, MEASURED); not tried on a fresh machine.

```powershell
git clone https://github.com/Gashaw-ambaw/Ex2
cd Ex2
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
$env:LECTURER_PASSWORD = "fake-password"
$env:SECRET_KEY = "fake-long-random-text"
$env:GOOGLE_CLIENT_ID = "fake-id"
$env:GOOGLE_CLIENT_SECRET = "fake-secret"
$env:BASE_URL = "http://127.0.0.1:8000"
$env:DB_PATH = "local.db"
uvicorn app.main:create_app --factory
```

Open http://127.0.0.1:8000/login with the lecturer password; stop with Ctrl+C. NOT VERIFIED: if `Activate.ps1` is blocked, run `Set-ExecutionPolicy -Scope Process RemoteSigned`; on Linux or macOS use `source .venv/bin/activate` and `export NAME=value`.

## Configuration

Environment variables only (no `.env` file is read). Without any required one the app does not start. Never commit real values.

| Variable | Fake example | For |
|---|---|---|
| `LECTURER_PASSWORD` | `fake-password` | Lecturer sign-in |
| `SECRET_KEY` | `fake-long-random-text` | Signs the session cookie |
| `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` | `fake-id`, `fake-secret` | Student Google sign-in |
| `BASE_URL` | `http://127.0.0.1:8000` | QR and sign-in links |
| `DB_PATH` | `local.db` | SQLite file, created at start |
| `LLM_API_KEY` (optional) | `fake-key` | Anthropic; without it no summary and no repo remarks |
| `GITHUB_TOKEN` (optional) | `fake-token` | Without it about 60 GitHub requests per hour (NOT VERIFIED) |

For real Google sign-in, create a "web application" OAuth client in the Google Cloud console with the redirect URI `<BASE_URL>/auth/callback` (console steps NOT VERIFIED; with fake values students cannot sign in, NOT VERIFIED).

## Usage

The pages are in Hebrew; the names here are in English.

- **Lecturer:** Roster (upload `sample_data/roster.csv`, confirm) → Class: Start class, Open attendance (shows the QR) → Close, optional class photo → Attendance: review and export CSV. Also Comments, Polls, Summary (`sample_data/lecture_he.vtt`) and Repo check (`sample_data/submissions.csv`).
- **Student:** scan the QR, sign in with Google once, tap to mark. Comments and polls at `/c`, repo check at `/check`.

A phone cannot reach `127.0.0.1`, so try the student flow on the deployed app. The local run covered the lecturer pages, roster preview, opening attendance and a comment; the other flows were checked on the deployed app ([test log](docs/test_log.md)).

## Tests

    python -m pytest -q

545 tests pass (30/11/2026, about 70 s). No keys needed: Google, GitHub and the model are fakes; data is synthetic. Strategy: [test plan](docs/stp.md).

## Project structure

`app/` code (routes in `main.py`, one module per component; `templates/` pages; `models/` head count model; `fonts/`) · `tests/` · `docs/` · `demo/` demo video · `sample_data/` synthetic files · `spikes/` early experiments.

## Deployment

Live: https://ex2-production.up.railway.app (the lecturer password comes from the owner). Railway: one uvicorn worker, SQLite on a Volume (`DB_PATH`), the same variables with an HTTPS `BASE_URL`. Release with "Deploy latest commit" ("Redeploy" runs the old commit).

## Contributing, license, contact

- Course project; contributions are not expected.
- License: Course project. Not licensed for reuse. The head count model keeps its own license (`app/models/LICENSE-yolox.txt`).
- Contact: GitHub [Gashaw-ambaw](https://github.com/Gashaw-ambaw).

# Ex2 – Web-based Teaching Tool

Status: F1-F5 built and live-checked (26-30/11), with limits (docs/results.md). Deadline: Monday 30/11/2026, 23:59.

## What it is

Ex2 is a web app for one class: QR attendance with a photo head count, anonymous comments, quick polls, a lecture summary and a homework repo check.

A web app for a class, used from the students' phones with no installation. At the end of the lecture the lecturer shows a QR code on the projector. Each student scans it, confirms their name and taps once. The lecturer gets an attendance spreadsheet, and an alert if the marks exceed the number of people counted in a class photo by more than a set tolerance. The same app lets students send anonymous comments, lets the lecturer run quick polls, summarizes a lecture from its Zoom transcript, and gives a student a critical report on their homework repository before submission.

## Problem

Taking attendance by hand costs lecture time, and a simple self-service tool is easy to cheat: marking from home, marking for a friend, or registering without being enrolled. The tool must be simple for students and the lecturer, but reliable enough to trust. Two questions must be answered:
- **Identity:** is this person enrolled in the course?
- **Presence:** is this person in the class right now?

## Users

- **Lecturer:** opens and closes attendance, takes a class photo, gets a spreadsheet and alerts, reads comments, runs polls, uploads transcripts.
- **Student in class:** scans a QR code with an Android phone.

## Scope

**In scope**
- In-class attendance (F1) with identity and presence checks and a photo-based head count.
- A spreadsheet for the lecturer (a downloadable CSV file; Google Sheets optional, not built).
- The other features at the levels below.

**Out of scope**
- Students joining by Zoom are not counted, and the system does not distinguish them.
- Face recognition. The photo only counts people.
- Integration with Moodle or Zoom. Files such as transcripts are uploaded manually.
- A native mobile app.
- Personal data beyond what the course roster requires.

## Features

| # | Feature | Level |
|---|---|---|
| F1 | Attendance: QR scan, identity and presence checks, photo head count | Full (main feature) |
| F2 | Anonymous comments, live or after class | Full (simple) |
| F3 | Anonymous quick polls | Full (simple) |
| F4 | Lecture summary from a Zoom transcript | Thin slice |
| F5 | Critical report on homework repos, with a class comparison | Thin slice |

All five features are implemented, in order F1 to F5. F1 is built in depth; F4 and F5 are thin slices.

## Documents

Written in English, in Markdown.

| Document | Status |
|---|---|
| [Decisions](docs/decisions.md) | Final (30/11) |
| [Project plan](docs/project_plan.md) | Final (30/11) |
| [Tools report](docs/tools_report.md) | Final (30/11) |
| [SOW](docs/sow.md) | Final (30/11) |
| [SRS](docs/srs.md) | Final (30/11) |
| [Use cases](docs/use_cases.md) | Final (30/11) |
| [SDD](docs/sdd.md) | Final (30/11) |
| [EDD](docs/edd.md) | Final (30/11) |
| [Test plan](docs/stp.md) | Final (30/11) |
| [Results](docs/results.md) | Final (30/11) |
| [Test log](docs/test_log.md) | Final (30/11) |
| [AI usage](AI_USAGE.md) | Final (30/11) |

## Quick start (Windows, PowerShell)

Needs Git and Python 3.13. These steps were run on a clean checkout on one Windows laptop with Python 3.13.17 (30/11, MEASURED); not tried on a fresh machine.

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

Open http://127.0.0.1:8000/login and sign in with the value of `LECTURER_PASSWORD`. Stop the server with Ctrl+C.

NOT VERIFIED: if PowerShell blocks `Activate.ps1`, run `Set-ExecutionPolicy -Scope Process RemoteSigned` first. On Linux or macOS use `source .venv/bin/activate` and `export NAME=value`.

## Usage

The pages are in Hebrew; the names below are in English.

**Lecturer** (signed in):
1. Roster: upload `sample_data/roster.csv` and confirm the preview.
2. Class: Start class, then Open attendance. The QR page opens.
3. After the window: Close, upload a class photo (optional), then review the marks and export a CSV on Attendance.
4. Comments, Polls, Summary (a Zoom transcript, for example `sample_data/lecture_he.vtt`) and Repo check (checklist, then a CSV of repo links, for example `sample_data/submissions.csv`).

**Student** (on a phone):
1. Scan the attendance QR, sign in with Google once, then tap to mark.
2. Comments and polls: the class link (`/c`). Repo check: `/check`.

A phone cannot reach `127.0.0.1`, and browsers give the location only over HTTPS, so try the student flow on the deployed app.

Run locally with the fake values (30/11): the lecturer pages, the roster preview, Start class, Open attendance with its QR, and a student comment. NOT VERIFIED in that run: confirming the roster, Google sign-in, marking, the photo count, the summary and the repo check (live checks of the deployed app are in [test_log.md](docs/test_log.md)).

## Configuration

Environment variables only; the app reads no `.env` file. Set them in the same window before the start command. Never commit real values.

| Variable | Required | What it is for | Fake example | Without it |
|---|---|---|---|---|
| `LECTURER_PASSWORD` | yes | Lecturer sign-in | `fake-password` | The app does not start |
| `SECRET_KEY` | yes | Signs the session cookie; use a long random text | `fake-long-random-text` | The app does not start |
| `GOOGLE_CLIENT_ID` | yes | Student Google sign-in | `fake-id` | The app does not start |
| `GOOGLE_CLIENT_SECRET` | yes | Student Google sign-in | `fake-secret` | The app does not start |
| `BASE_URL` | yes | Address in the QR codes and the sign-in link; with `http` the cookies are not `Secure` | `http://127.0.0.1:8000` | The app does not start |
| `DB_PATH` | yes | SQLite file, created at start | `local.db` | The app does not start |
| `LLM_API_KEY` | no | Anthropic key for the summary and the repo remarks | `fake-key` | Summary says it is not set up; the repo check has no model remarks |
| `GITHUB_TOKEN` | no | Higher GitHub request limit for the repo check | `fake-token` | The repo check uses the lower limit without a token (about 60 requests per hour, NOT VERIFIED) |

**Google sign-in:** create an OAuth client of type "web application" in the Google Cloud console, add the redirect URI `<BASE_URL>/auth/callback`, and put its ID and secret in the two variables (console steps NOT VERIFIED here). With the fake values the pages load, but a student cannot sign in (NOT VERIFIED).

## Tests

    python -m pytest -q

545 tests pass (30/11/2026; about 70 s on the laptop above). No keys are needed: Google, GitHub and the model are fakes, and the data is synthetic (`sample_data/`). The strategy is in [stp.md](docs/stp.md).

## Project structure

| Path | Content |
|---|---|
| `app/` | The web app: routes in `main.py`, one module per component ([sdd.md](docs/sdd.md), [edd.md](docs/edd.md)) |
| `app/templates/` | Pages |
| `app/models/`, `app/fonts/` | Head count model, PDF fonts |
| `tests/` | Automated tests |
| `docs/` | The documents listed above |
| `sample_data/` | Synthetic roster, transcripts and repo list |
| `spikes/` | Early experiments |

## Deployment

Live: https://ex2-production.up.railway.app (the lecturer password comes from the owner).

Railway runs one uvicorn worker, with the SQLite file on a Volume (`DB_PATH` points to it). Set the same variables, with `BASE_URL` set to the HTTPS address, and add its `/auth/callback` to the Google client. To release new code use "Deploy latest commit"; "Redeploy" runs the old commit. Details: [test_log.md](docs/test_log.md), S1.

## Contributing

Course project; contributions are not expected.

## License

Course project. Not licensed for reuse. The head count model keeps its own license (`app/models/LICENSE-yolox.txt`).

## Contact

GitHub: [Gashaw-ambaw](https://github.com/Gashaw-ambaw)

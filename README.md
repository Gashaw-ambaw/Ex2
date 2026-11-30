# Ex2 – Web-based Teaching Tool

Status: F1-F5 built and live-checked (26-30/11), with limits (docs/results.md). Deadline: Monday 30/11/2026, 23:59.

## What it is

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

## Quick start, usage, tests

Live: https://ex2-production.up.railway.app (the lecturer password comes from the owner).

Local run (Python 3.13; Windows; on Linux or macOS use `.venv/bin`). A clean checkout was tried on one Windows laptop (30/11): install, start with fake keys, main pages load (MEASURED); not tried on a fresh machine.

    python -m venv .venv
    .venv/Scripts/pip install -r requirements-dev.txt
    .venv/Scripts/uvicorn app.main:create_app --factory

Environment variables (names only): `LECTURER_PASSWORD`, `SECRET_KEY`, `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `BASE_URL`, `DB_PATH`; optional `LLM_API_KEY` (F4, F5) and `GITHUB_TOKEN` (F5). Set them before the run (PowerShell: `$env:NAME="value"`; local values: `BASE_URL=http://127.0.0.1:8000`, `DB_PATH=local.db`). The app reads no `.env` file.

Usage: the lecturer signs in at `/login`, uploads a roster on Roster (`sample_data/roster.csv`), then Class → Start class → Open attendance and shows the QR. Students scan it with a phone; comments, polls and "Check my repo" are at `/c`.

Tests: `.venv/Scripts/python -m pytest -q` (545 pass, 30/11/2026). Synthetic data only (`sample_data/`).
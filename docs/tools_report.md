# Tools Report

Status: final (30/11/2026). A tool is a row only after a real test. Details are in `test_log.md`.

| Tool | Used for | Why chosen / alternative | Real test | Result / limit |
|---|---|---|---|---|
| Python 3.13, FastAPI, uvicorn, Jinja2 | Web app and pages (D23) | S1 worked end to end; rejected: a frontend framework (D23) | test_log.md "S1 results"; "F1 live checks" | Worked on POCO X7 Pro, Chrome 157 (S1); load on Railway not verified (S2 was local) |
| Pico.css 2.0.6 (classless, CDN) | Page style | no alternative compared | test_log.md "Final check" | Pages work on a phone and a laptop (30/11, reported by me); CDN down not verified |
| SQLite on a Railway Volume | Data store (D23) | Rejected: a hosted database, an ORM (D23) | test_log.md "S1 results"; "S2 load check" | Data kept after Redeploy; 100 marks at once on a local server (S2); Railway not verified |
| Railway | Hosting, HTTPS URL | Always-on, SQLite on a Volume; rejected: serverless with a hosted database, paying for Hobby now (D23) | test_log.md "S1 results" | Trial: up to 30 days, one-time $5 credit (Railway docs, 25/11, not tested); used 28/11: $0.20 |
| Google sign-in (Authlib) | Student identity (D8) | Rejected: typed ID or name (D8) | test_log.md "S1 results"; "F1 live checks" | WhatsApp browser and 100-user cap not verified |
| Signed Starlette cookies | Lecturer session, scan ticket, device (D26, D27) | One semester with one sign-in (D27) | test_log.md "S1 results": kept after reload and after closing and reopening the tab | 24-hour and 120-day lifetime NOT VERIFIED |
| segno 1.6.6 | QR on the projector page | no alternative compared | test_log.md "F1 live checks": a phone camera scanned the QR (25/11) | Scan from about 3 m not verified |
| fpdf2 2.9.0, uharfbuzz 0.57.0, Noto fonts | Summary PDF (D39) | Rejected: browser print, WeasyPrint (D39) | test_log.md "F4 PDF check" | Downloaded on the deployed app, computer and phone (29/11) |
| Browser Geolocation API | Class location button (D28) | Rejected: environment variables for the location (D28) | test_log.md "F1 live checks" (laptop); "S3 live check" (hall) | Inside the hall no flag, outside a flag (29-30/11, one phone); accuracy not verified |
| OpenCV 4.14.0.94 (headless), YOLOX-s from OpenCV Zoo (Apache-2.0) | Head count on the class photo (D37) | supervision, sahi (more dependencies); YOLOX-m (101 MB, not tried) | test_log.md "S4 spike"; "S4 live check" | Laptop: 11 of 11 within 10%, mean error 3.5%; Railway about 430 MB (approximate, Trial limit 1 GB); other halls not verified |
| Anthropic API, `claude-sonnet-5-5` (SDK 2.8.0) | F4 summary (D39), F5 remarks (D41) | Google AI Studio; Zoom AI summary (the lecturer's example, read only, not run): about 700 words, inconsistent spelling of the lecturer's name, mixed task numbers, judged by me | test_log.md "F4 live check" | a real Hebrew lecture transcript (length not verified), structured summary: 4527 input and 1495 output tokens, about $0.02; length judged good by me; a full lecture (29/11): under 45 s, tokens and cost not verified. F5: 12 calls, 36,832 input and 2,488 output tokens, about $0.10 |
| Google AI Studio | Tested for the F4 summary, not chosen | Anthropic API | Manual, one real Hebrew transcript, 28/11 | Close result, one sample, judged by me; fits a future audio input |
| GitHub REST API (git trees), raw.githubusercontent.com | F5 file list, sizes, README (D42) | The readme API (two API requests per repo) | test_log.md "F5 live check" | 4 public repos in about 30-40 s (estimate); the limit without a token (about 60 per hour) not verified |
| Mermaid | Diagrams in SDD, EDD, use cases | no alternative compared | Rendered on GitHub, seen 29/11/2026. | Rendered correctly |
| pytest, FastAPI TestClient | Automated tests (stp.md) | no alternative compared | Local run 30/11 | 545 tests pass; phone flows are manual |

## Existing QR attendance systems (background, not tested)

Rotating QR kept after a web survey (24/11): the Moodle Attendance plugin rotates its QR every 15 s. Not adopted: ultrasonic sound, Bluetooth (D15), several QR codes in a row, and a network check (D9).

## AI tools

Claude and Claude Code: see `AI_USAGE.md`.

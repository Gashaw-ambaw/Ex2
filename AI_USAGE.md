# AI Usage

Tools: Claude (chat – planning, analysis, drafting), Claude Code (reads the repo; edits files only after I approve its plan).
Working rule: AI proposes and drafts; I decide. Claude Code runs git only when I ask for it in that message (CLAUDE.md rule 3).
Real roster and class photos were shown only in the planning chat to understand their structure; they are not in this repo.

| Date | Tool | What AI did | What I did |
|---|---|---|---|
| until 14/11 | Claude | Assignment analysis, repo skeleton plan, README and CLAUDE.md drafts, attendance anti-cheat discussion | Defined scope, created repo, edited and committed |
| 14/11 | Claude | project_plan.md draft | Reviewed, committed |
| 14/11 | Claude Code | Read-only check of repo vs assignment (inconsistencies, gaps) | Chose which findings to apply |
| 15–16/11 | Claude | Update after Zoom left scope; README, decisions, AI usage rewrite; next-steps analysis | Decided, edited, committed |
| 17/11 | Claude | Lecture transcript analysis | Chose which findings to apply |
| 17–18/11 | Claude | Decisions D16-D20; use cases (use_cases.md) | Decided options, reviewed and edited |
| 18/11 | Claude | SRS and SoW planning; SoW drafting and review | Decided scope, acceptance criteria and cut order; copied the text |
| 18/11 | Claude Code, Claude | Comparison of a Claude Code plan with a Claude outline for the SoW | Chose which findings to apply |
| 18/11 | Claude Code | Read-only repo inventory and analysis; D9 change (location only, no network check) | Decided D9; approved the edits |
| 18/11 | Claude Code | SRS draft (FR-01..FR-20, NFR-01..NFR-12), written in plan mode | DRAFT, to edit: approved the plan; review of the SRS text later |
| 19/11 | Claude Code | Consistency fixes after the SRS: UC-05 5d, UC-08 step 3, sow.md F5 acceptance, D22, SRS notes | Decided which fixes, approved the edits |
| 20/11 | Claude Code | SDD outline review, revised plan and draft; SRS wording (lecturer device, Android only) | Decided the open points, approved the edits |
| 21/11 | Claude Code | S1 spike in `spikes/s1/`: Hello page, cookie test, Google sign-in test, SQLite write test (FastAPI); local runs with dummy settings; code comments; Railway docs check | Chose the stack and host (Railway Trial); ran the Railway, phone and Google tests; edited and committed |
| 21/11 | Claude Code | EDD plan in three rounds (conflict check of SRS, SDD and use cases against my answers); EDD draft (`docs/edd.md`): class and sequence diagrams, schema, cookies, doc-fix list | Decided the stack details, sessions, cookies, class location and scope; approved the plan; review of the EDD text later |
| 21/11 | Claude Code | Doc fixes after the EDD in SRS, SDD, use cases, decisions and project plan (Start class, class location, 60 s submit, 5-minute window, login lockout, cookie and session constants, alternative-flow recount); new decisions D23-D28 drafted from my answers | Approved the list with changes; chose the D19 wording and the UC-06 rule; review of the decision texts later |
| 22/11 | Claude Code | F1 start: deadline fix, parameter values, D23 (Railway Hobby), code layout, rehearsal, UC-02 1a | Answered the 21 items and the open questions; approved the edits |
| 22/11 | Claude Code | Synthetic roster files in `sample_data/` (102 fake students, bad and duplicate files) | Specified headers and counts; no real data |
| 22/11 | Claude Code | D30-D31 propagation (FR-01, FR-02, UC-00, D19, EDD 4.1 note) and TC-45 | Approved the edits and the closed-window message |
| 24/11 | Claude Code | F1 step 1: `app/` skeleton (Settings, Db with 15 tables, Clock, /health, Google client), 26 tests, requirements; code comments | Approved the plan; ran the Railway steps; review of the code later |
| 24/11 | Claude Code | F1 step 2: `QrTokens` (`app/qr_tokens.py`), 9 tests written first (TC-10..13 + 5 extra); deadline 30/11 and schedule edits in the documents | Approved the plan and the edits; review of the code later |
| 24/11 | Claude Code | F1 step 3: `RosterService`, `LecturerAccess`, login and roster pages (`app/templates/`), 39 tests written first; D32, D30 header names, EDD 2.1 edits | Approved the plan and the answers Q1-Q3; chose the D32 text; review of the code later |
| 24/11 | Claude Code | F1 step 4: `AttendanceService` (Start class, class location, 300 s window), class page and QR page (`segno`), 60 tests written first; EDD and STP lines | Approved the plan and the 7 answers; review of the code later |
| 25/11 | Claude Code | F1 step 4b: `new_session` (UC-01 1b) and the "Start a new session" button, 16 tests written first; D31 changed to built; doc edits | Found the expired-window problem and approved the fix; approved the plan and the answers |
| 25/11 | Claude Code | F1 step 5: `StudentIdentity` (Google sign-in, device link, flags), minimal `/scan`, `check_scan`, `add_flags`, roster `add_entry` and `edit_email` with forms, 79 tests written first (fake Google) | Approved the plan and the answers Q1-Q6; review of the code later |
| 25/11 | Claude Code | Updated README and results with the step 5 live check results | Ran the live checks on the laptop and two phones; gave the results |
| 25/11 | Claude Code | F1 step 6: `mark()` and the marking page, 23 tests written first; closed text per UC-03 5b | Approved the plan and the answers; live check next; review of the code later |
| 25/11 | Claude Code | Searched the docs for the demo date; set 8/12/2026 in sow.md and project_plan.md | Gave the date; approved the 4 edits |
| 25/11 | Claude Code | Tools report skeleton (`docs/tools_report.md`): tested tools with pointers to results.md, "[fill]" cells for the rest | Chose the rows and the format; checked the Mermaid render; writes the missing cells |
| 26/11 | Claude Code | F1 step 7: review page, manual mark, reset, CSV export; 9 unit tests written first, 16 page tests | Answered the questions, approved the plan, D33 and D34; live check next |
| 26/11 | Claude Code | Recorded the step 7 live check and updated the F1 known limits; checked the picker name order | Ran the live check on a laptop and two phones; decided the known limits |
| 26/11 | Claude Code | F1 step 8: TC-44 load test (`tests/test_load.py`), rehearsal script, doc edits | Answered the questions, approved the plan; ran the rehearsal (TC-43) and gave the results |
| 26/11 | Claude Code | F2 step 9: CommentService, class page `/c`, fixed class QR, Comments page; 27 tests written first; file header comments and CLAUDE.md rule 15 | Answered the plan questions; ran the live check on a laptop, an Android phone and an Android tablet |
| 26/11 | Claude Code | F3 step 10: PollService, Polls page, poll on the class page, results only after Close (D36); 45 tests written first; doc edits for steps 9-10 | Proposed the closed-only results; approved the plan, D35 and D36; ran the live check |
| 27/11 | Claude Code | Results split: the log moved to docs/test_log.md; a short summary against the SOW in docs/results.md; references updated | Chose the split and the rename in two commits, answered the plan questions, checks the result before commit |
| 27-28/11 | Claude Code | S4: spike scripts and measurement, NMS bug found, tiling counter, photo upload and gap alert, tests written first (TC-27 to TC-32, TC-66 to TC-68), S4 doc edits | Supplied and counted the photos, set the success rule and time limits, approved tiling, 5%, D37 and D38, ran the live check |
| 28/11 | Claude Code | D23 changed to Railway Trial; SRS, SDD, EDD, plan and test log updated | Decided to stay on Trial while it is enough |
| 28/11 | Claude Code | F4: plan, tests first (TC-69 to TC-82), transcript upload, background job, model gateway, longer structured summary, download as .txt, titles on the page, doc edits | Chose the model, limits and structure, ran the live checks |
| 28/11 | Claude Code, Claude (built-in browser) | F5: plan, tests first (TC-83 to TC-96), GitHub reader, checklist, class review, student report, live-check fixes, doc edits; Claude in the built-in browser ran the live check of the lecturer side and the /check page | Chose the checklist format, the comparison, the limits, D41 and D42; did the CSV upload and the phone check |
| 29/11 | Claude Code, Claude (built-in browser) | Claude (built-in browser) ran the second F5 check on the lecturer page; doc edits for the F5 and S3 checks | I ran the S3 check in the hall |
| 29/11 | Claude Code | Quick start, tools report, results, test results (stp.md section 5), D43, stale texts | Gave the sources (survey, Mermaid, tests), chose the STD form |
| 29/11 | Claude Code, Claude (built-in browser) | Claude (built-in browser) ran the full-lecture summary check; doc edits | I supplied the transcript and its figures |
| 29/11 | Claude Code | Summary download as PDF (tests first, code), Hebrew UI decision (D22), location wording (D9), doc edits | I ran the live checks and chose a server-side PDF |
| 22/11 | Claude Code | STP draft (F1): strategy, 44 test cases, B11 table for the 32 F1 flows | Approved the plan; review of the STP text later |
| 29/11 | Claude Code | Pico design, checklist row editor, UI size passes; tests first; measured page heights | Asked for the design, approved the plans, checked the pages |
| 30/11 | Claude Code | Hebrew UI, /check report tables, short Hebrew model remarks with one retry, class review symbol matrix, head count number; tests first; final doc pass | Found the live problems, approved the plans, ran the final live check |
| 30/11 | Claude Code | Final read-only check (tests, clean-checkout run, git history, docs against code with a subagent, live URL), the doc fixes from it and decisions D44-D47 | Approved the fixes and the decisions |
| 30/11 | Claude (chat) | Recorded the demo video (`demo/Ex2_demo.mp4`) with a script on a local copy with fake services | Reviewed the video |

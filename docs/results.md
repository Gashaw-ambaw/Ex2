# Results

Status: F1-F3 built and live-checked; the class photo count (S4), the lecture summary (F4) and the repo check (F5) built and live-checked with limits; S3 checked with limits. Normal flows of all features and a wrong password were checked again on a phone and a laptop (30/11, reported by me). Date: 30/11/2026.
MEASURED = seen in a real run; NOT VERIFIED = not checked. Every check with its date and setup: [test_log.md](test_log.md).

## Conclusion

Attendance (F1), comments (F2) and polls (F3) work end to end on real Android devices (phones and a tablet) with the deployed app. The class photo count (S4) is built: on my laptop 11 of 11 test photos were within 10% of my count; on the deployed app one of these photos gave the same count as on the laptop. The lecture summary (F4) turned a real Hebrew lecture transcript (length not verified) from Zoom into a structured, downloadable summary. The repo check (F5) reviewed 4 public Ex1 repos: code checked file names, sizes and README links and counted the class statuses; a model wrote remarks (3 in that run; since 30/11 at most 2 short ones in Hebrew).

## Against the SOW

| Deliverable (`sow.md` section 2) | Status | Evidence |
|---|---|---|
| F1 Attendance | Met, with limits: location gives a flag, not a block; in the hall a mark from inside got no flag (MEASURED, 29/11, one hall, one phone), a mark from outside got the location flag (MEASURED, 29/11, one phone; again 30/11, reported by me); the head count was not tried in the hall. | `test_log.md`: F1 live checks, F1 rehearsal (TC-43), S2 load check (TC-44), S4 spike, S4 live check, S3 live check |
| F2 Comments, F3 Polls | Met | `test_log.md`: F2 live check, F3 live check |
| F4 Lecture summary (thin) | Met, with limits: a real Hebrew lecture transcript (length not verified), judged by me; needs a Zoom transcript. | `test_log.md`: F4 live check |
| F5 Repo report (thin) | Met, with limits: 4 repos; short Hebrew remarks instead of ratings (D41, changed 30/11); a remark can be wrong. | `test_log.md`: F5 live check |
| Documents | Met, with a limit: all listed in the README, final 30/11; the NFRs trace to decisions, the SoW or the plan, not to use cases (SRS B1). | `README.md` |
| Code, tests, quick start | 545 automated tests pass (MEASURED, pytest, 30/11). Quick start: README.md; a clean checkout installed and showed the main pages with fake keys on one Windows laptop (MEASURED, 30/11), not on a fresh machine. | `tests/`, `README.md` |
| Results document | Met: what passed and what was not tested are in this file; failures and their fixes are in `test_log.md` (for example the S4 duplicate-filter bug and the missing Hebrew remarks before the retry). | this file, `test_log.md` |
| Live demo | 8/12/2026, not yet | |

## Key results

- MEASURED [TC-44] 100 marks sent at once to a local server: each student recorded once; the last reply after 2.8 s (limit 60 s). Railway was not tested.
- MEASURED [TC-43, NFR-02] Rehearsal, second scan: about 10 s from scan to "Marked at" (rough, by hand).
- MEASURED [TC-43, NFR-04] Lecturer actions per class, counting Review: 4 without the photo, as rehearsed. With the photo it is 5 (counted, not rehearsed), above the 3-4 target; kept for now.
- MEASURED (S4 spike, laptop, 11 photos) Head count with tiling: all within 10%, mean absolute error 3.5% (without tiling: 7 of 11, 8.9%). The settings were chosen on 5 of these photos.
- MEASURED [TC-27] Deployed app: a real photo (24 people, 30 hand marks) gave "counted 25, gap 5".
- Approximate (read from the Railway pages, 28/11): memory about 430 MB after several counts, under the 500 MB limit of the spike and the 1 GB RAM limit of the Trial plan.
- MEASURED [TC-25, TC-17] A phone that had already marked another student was blocked; a tester not on the roster got "Contact the lecturer".
- MEASURED [TC-65, TC-59] While a poll was open the lecturer page showed only the number of answers; after Close the phones showed Correct or Wrong.
- MEASURED [TC-72] Deployed app: a real Hebrew lecture transcript (length not verified) used 4527 input and 1495 output tokens; about $0.02 (approximate).
- MEASURED [TC-72] Deployed app, 29/11: the summary of a full lecture transcript (92.5 KB, about 2.5 hours, my figures) was ready in under 45 s; accurate and downloadable, judged by me.
- MEASURED Deployed app, F5: 12 model calls used 36,832 input and 2,488 output tokens; about $0.10 (approximate).

## Not tested

NOT VERIFIED: other halls and larger classes; tokens and cost for a long lecture; the live refusal of a PDF (TC-70 only); a photo upload from a phone camera; "Counting failed" on the live site (TC-30 only); iPhone; the WhatsApp in-app browser; location accuracy and the real range distance (S3); the deployed app under load and on campus Wi-Fi; NFR-03 (95% of students marked within the window); the 100 test-user cap and the Google publishing status; the 120-day cookie; Hebrew names in the exported CSV; F5 with a Hebrew README or a large class; the disabled Run review button; a too large file on the live site; other error cases and limits on 30/11.

## Lessons learned

- A GET route that wrote data made duplicate rows (probably browser preload, not verified). Every action that changes data is a POST (S1).
- Railway "Redeploy" runs the old commit; use "Deploy latest commit" (S1).
- The load check ran on a local server, because the deployed app has no test route and no test accounts (S2). A number for Railway needs its own setup.
- Give each test phone its own Google account: a location flag showed on the wrong phone, probably because both phones used one account (not proven).
- A downloaded model script had a bug in its duplicate filter (0 of 5 photos). A sanity check before more tuning found it; counting the photo in tiles then reduced most of the remaining error (S4).
- A live count per option on a projected page can influence the answers, so poll results appear only after Close (D36).

## Main known limits

Full lists in `test_log.md`: "F1 known limits", "F2-F3 known limits", "F4 known limits" and "F5 known limits".

- Review and export show only the latest session; a session started by mistake hides the first one's marks.
- The CSV export does not escape values that start with `=`, `+`, `-` or `@`.
- Clearing cookies or a second browser gets past the comment time limit and the one-answer rule.
- The head count is approximate, and the gap line does not update if marks change after the count.
- A summary or a repo remark can be wrong or leave something out; check it.
- End-of-semester deletion (D21) is not automated.

## Future

the head count in the real hall; fewer lecturer actions; F4-F5 beyond the thin slice; the optional flows (D35); iPhone and WhatsApp tests; a load check on the deployed app.

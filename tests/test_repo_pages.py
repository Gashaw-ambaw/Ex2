"""Tests of the Check page (students, no sign-in) and the Repos page (lecturer) with fake GitHub and model."""
import re
from contextlib import closing

import pytest
from fastapi.testclient import TestClient

from app.main import create_app
from app.repos import DEFAULT_CHECKLIST, parse_checklist
from tests.test_repos import HEADER, LINK, NOON, FakeGitHub, FakeLlm, csv_row, make_csv

REFRESH = '<meta http-equiv="refresh" content="20">'
CHECK_LINK = "<form method=\"get\" action=\"/check\"><button type=\"submit\">בדיקת המאגר שלי</button></form>"


class Spawn:
    hold = False

    def __call__(self, work):
        if not self.hold:
            work()


@pytest.fixture
def github():
    return FakeGitHub()


@pytest.fixture
def llm():
    return FakeLlm()


@pytest.fixture
def spawn():
    return Spawn()


@pytest.fixture
def app(settings, llm, github, spawn):
    app = create_app(settings, llm=llm, github=github, spawn=spawn)
    app.state.clock.set(NOON)
    return app


def browser(app):
    return TestClient(app, base_url="https://testserver", follow_redirects=False)


@pytest.fixture
def student(app):
    return browser(app)


@pytest.fixture
def lecturer(app):
    client = browser(app)
    assert client.post("/login", data={"password": "test-password"}).status_code == 303
    return client


def check(client, url=LINK):
    return client.post("/check", data={"url": url})


def upload(client, data, name="list.csv"):
    return client.post("/repos/upload", files={"file": (name, data, "text/csv")})


def count(app, table):
    with closing(app.state.db.connect()) as conn:
        return conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]


# TC-90: no sign-in; the cookie is the anonymous one (FR-18).
def test_check_page_tc90(student):
    reply = student.get("/check")
    assert reply.status_code == 200
    assert "בדיקת המאגר שלי" in reply.text and 'action="/check"' in reply.text
    assert "anon" in reply.cookies and "/logout" not in reply.text


def cells(page):
    """The page without the white space between tags, so a table row reads as one text."""
    return re.sub(r">\s+<", "><", page)


def row(css, icon, status, topic, filename, size, required):
    return (f'<tr><td class="{css}"><span aria-hidden="true">{icon}</span> {status}</td><td><bdi>{topic}</bdi></td>'
            f'<td><bdi dir="ltr">{filename}</bdi></td><td>{size}<span class="range"> (<bdi dir="ltr">{required}</bdi>)'
            f'</span></td><td class="wide"><bdi dir="ltr">{required}</bdi></td></tr>')


def link_row(css, icon, status, link):
    return (f'<tr><td class="{css}"><span aria-hidden="true">{icon}</span> {status}</td>'
            f'<td><bdi dir="ltr">{link}</bdi></td></tr>')


# TC-90: broken links come first, then the unverified ones; the fine links stay in the list, open here.
def test_report_links_tc90(student, github):
    github.repos["some-user/repo-a"]["README.md"] = (
        "[a](docs/SRS.md) https://drive.google.com/x [b](docs/none.md) https://example.com/y\n" + "x" * 4000)
    page = cells(check(student).text)
    assert "<p>קישורים תקינים: 1 מתוך 4. שבורים: 1. לא אומתו: 2.</p>" in page
    rows = [link_row("bad", "✗", "קישור שבור", "docs/none.md"),
            link_row("warn", "!", "לא ניתן לאמת", "https://drive.google.com/x"),
            link_row("warn", "!", "לא נבדק", "https://example.com/y"),
            "<details open><summary>קישורים תקינים (1)</summary>",
            link_row("ok", "✓", "תקין", "docs/SRS.md")]
    places = [page.find(text) for text in rows]
    assert -1 not in places and places == sorted(places), places


# TC-90: the report marks what code checked and what a model wrote (UC-11 s6).
def test_report_tc90(app, student, llm):
    student.get("/check")
    llm.reply = "הערה <one>.\nשתיים.\nשלוש."
    reply = check(student)
    assert reply.status_code == 200
    page = reply.text
    for text in (
        "דוח: <span dir=\"ltr\">some-user/repo-a</span>", "נבדק בקוד: קבצים", "נבדק בקוד: קישורים ב-README",
        "נכתב על ידי מודל, ייתכנו טעויות", "הערה &lt;one&gt;.",
    ):
        assert text in page, text
    # The remarks are folded, closed.
    assert "<details><summary>הערת מודל</summary><ul><li><bdi>הערה &lt;one&gt;.</bdi></li>" in cells(page)
    # The one link is fine: a summary line, and the link row inside the closed list.
    assert "<p>קישורים תקינים: 1 מתוך 1.</p>" in page and "שבורים" not in page and "לא אומתו" not in page
    assert "<details><summary>קישורים תקינים (1)</summary>" in cells(page)
    assert link_row("ok", "✓", "תקין", "docs/SRS.md") in cells(page)
    # One table row per file: status with icon and word, topic, file name, size, required range.
    for text in (
        row("ok", "✓", "תקין", "Problem and scope", "README.md", "3.9", "3-5"),
        row("warn", "▼", "קצר מדי", "SRS", "SRS.md", "2.0", "3-5"),
        row("bad", "✗", "חסר", "Algorithm description", "algorithm.md", "-", "3-5"),
    ):
        assert text in cells(page), text
    # No class review yet: no class column and no line about it.
    assert "השוואה לכיתה" not in page and "בכיתה" not in page
    assert count(app, "f5_reports") == 1 and count(app, "repo_results") == 0


def test_report_with_class_counts_tc89(app, student, lecturer):
    app.state.repos.start_class_review([LINK])
    page = check(student).text
    assert '<th class="wide">בכיתה</th>' in page
    assert '<td class="wide">תקין: 1 (מאגרים: 1)</td></tr>' in cells(page)


@pytest.mark.parametrize("url, text", [
    ("https://gitlab.com/a/b", "הקישור אינו תקין. המבנה: \u2066https://github.com/owner/repo\u2069"),
    ("", "הקישור אינו תקין."),
], ids=["gitlab", "empty"])
def test_bad_link_page_tc83(student, url, text):
    reply = check(student, url)
    assert reply.status_code == 400 and text in reply.text


def test_wait_page_tc84(student):
    student.get("/check")
    check(student)
    reply = check(student)
    assert reply.status_code == 400 and "יש להמתין רגע" in reply.text and LINK in reply.text


def test_private_and_limit_pages_tc85(app, student, github):
    page = check(student, "https://github.com/u/secret").text
    assert "המאגר פרטי או לא נמצא." in page and "נבדק בקוד" not in page
    app.state.clock.set(NOON.replace(minute=5))
    github.limited.add("some-user/repo-a")
    reply = check(student)
    assert reply.status_code == 400 and "יש לנסות שוב בעוד כשעה." in reply.text


def test_model_off_page_tc88(student, llm):
    llm.error = RuntimeError("down")
    page = check(student).text
    assert "בדיקת המודל אינה זמינה." in page and "נבדק בקוד: קבצים" in page
    assert "הערת מודל" not in page


# TC-94: the lecturer pages need the password.
def test_needs_login_tc94(app, student):
    replies = [
        student.get("/repos"),
        student.post("/repos/checklist", data={"checklist": "A: a.md | 1-2"}),
        upload(student, make_csv([csv_row(LINK)])),
        student.post("/repos/run", data={"link": LINK}),
    ]
    for reply in replies:
        assert reply.status_code == 303 and reply.headers["location"] == "/login"
    assert count(app, "jobs") == 0 and count(app, "checklist") == 0


def test_page_and_menu_tc94(lecturer):
    page = lecturer.get("/repos").text
    assert "<a href=\"/repos\">בדיקת מאגרים</a>" in page and "SRS: SRS.md | 3-5" in page
    assert "עדיין אין בדיקה כיתתית." in page and REFRESH not in page


def test_checklist_page_tc91(lecturer):
    reply = lecturer.post("/repos/checklist", data={"checklist": "Design: design.md | 1-2"})
    assert reply.status_code == 303 and reply.headers["location"] == "/repos?saved=1"
    page = lecturer.get(reply.headers["location"]).text
    assert "נשמר." in page and "Design: design.md | 1-2" in page
    reply = lecturer.post("/repos/checklist", data={"checklist": "wrong line"})
    assert reply.status_code == 400 and "שורה 1 אינה תקינה." in reply.text and "wrong line" in reply.text
    assert "Design: design.md | 1-2" in lecturer.get("/repos").text


# The row editor is drawn by the page script; without it the text box still works.
def test_checklist_editor_tc91(lecturer):
    page = lecturer.get("/repos").text
    assert '<textarea name="checklist"' in page and "required></textarea>" not in page
    assert 'id="editor" hidden' in page and 'id="add-item"' in page
    assert page.count('class="quick"') == 6
    assert 'data-topic="SRS" data-file="SRS.md" data-min="3" data-max="5"' in page
    assert r'pattern="[^\|]+"' in page


def test_quick_add_is_the_default_list_tc91(lecturer):
    page = lecturer.get("/repos").text
    for item in parse_checklist(DEFAULT_CHECKLIST):
        assert f'data-topic="{item["topic"]}" data-file="{item["filename"]}"' in page


# TC-92 through the page: count first, nothing stored; names and emails never shown.
def test_upload_preview_tc92(app, lecturer):
    data = make_csv([csv_row(LINK), csv_row("https://gitlab.com/u/c"), csv_row(LINK)])
    page = upload(lecturer, data).text
    assert "קישורים: 1, לא תקינים: 1." in page and "https://gitlab.com/u/c" in page
    assert f'<input type="hidden" name="link" value="{LINK}">' in page and "הרצת בדיקה" in page
    assert "example.com" not in page and count(app, "jobs") == 0 and count(app, "repo_results") == 0


def test_upload_errors_tc92(app, lecturer):
    for data, text in [
        (b"\xff\xfe\x00", "יש להעלות קובץ CSV בגודל של עד 1 MB."),
        (make_csv([], HEADER), "לא נמצאה עמודת קישורים ל-GitHub."),
    ]:
        reply = upload(lecturer, data)
        assert reply.status_code == 400 and text in reply.text
    reply = lecturer.post("/repos/upload")
    assert reply.status_code == 400 and "יש לבחור קובץ CSV." in reply.text
    assert count(app, "jobs") == 0


def matrix_cell(css, icon, status, kb, required):
    """A file cell of the class table."""
    size = f"\u2066{kb} KB\u2069, " if kb else ""
    below = f'<small><bdi dir="ltr">{kb}</bdi></small>' if kb else ""
    return (f'<td class="{css}" title="{status}, {size}טווח \u2066{required}\u2069">'
            f'<span aria-hidden="true">{icon}</span><span class="sr">{status}</span>{below}</td>')


# TC-94: the rows are sorted by the number of problems; each has its flag, badge and note.
def test_matrix_rows_tc94(lecturer, github):
    github.repos["u/all"] = {"a.md": 1500, "b.md": 3000, "README.md": 10}
    github.repos["u/none"] = {"main.py": 10}
    lecturer.post("/repos/checklist", data={"checklist": "A: a.md | 1-2\nB: b.md | 1-2"})
    links = [f"https://github.com/u/{name}" for name in ("all", "secret", "none")]
    lecturer.post("/repos/run", data={"link": links})
    page = cells(lecturer.get("/repos").text)
    places = [page.find(f">u/{name}</a>") for name in ("none", "all", "secret")]
    assert -1 not in places and places == sorted(places), places
    assert '<span class="badge bad"><bdi dir="ltr">0/2</bdi></span>' in page
    assert '<span class="badge warn"><bdi dir="ltr">1/2</bdi></span>' in page
    assert matrix_cell("warn", "▲", "ארוך מדי", "2.9", "1-2") in page
    # The flag is under the repo name; a repo with no result has no badge and no note.
    assert 'u/secret</a><small class="flag">⚑ פרטי או לא נמצא</small></th><td>-</td><td>-</td><td>-</td></tr>' in page
    assert page.count('<tr class="note"><td colspan="4"><div>') == 2
    assert "<details open" not in page


def test_all_ok_badge_tc94(lecturer):
    lecturer.post("/repos/checklist", data={"checklist": "Readme: README.md | 3-5"})
    lecturer.post("/repos/run", data={"link": LINK})
    assert '<span class="badge ok"><bdi dir="ltr">1/1</bdi></span>' in lecturer.get("/repos").text


# TC-94: run, table with statuses, counts row and remarks.
def test_run_and_table_tc94(lecturer, llm):
    llm.reply = "הערה <one>.\nשתיים.\nשלוש."
    reply = lecturer.post("/repos/run", data={"link": [LINK, "https://github.com/u/secret"]})
    assert reply.status_code == 303 and reply.headers["location"] == "/repos"
    page = lecturer.get("/repos").text
    for text in ("some-user/repo-a", "u/secret", "פרטי או לא נמצא",
                 "הערה &lt;one&gt;.", "תקין: 1 (מאגרים: 1)", "נכתב על ידי מודל, ייתכנו טעויות"):
        assert text in page, text
    # One symbol per file cell, the size left to right, the full text in the title.
    for text in (matrix_cell("ok", "✓", "תקין", "3.9", "3-5"),
                 matrix_cell("warn", "▼", "קצר מדי", "2.0", "3-5"),
                 matrix_cell("bad", "✗", "חסר", None, "3-5"),
                 '<td><span class="badge warn"><bdi dir="ltr">1/6</bdi></span></td>'):
        assert text in cells(page), text
    assert "(2.0 KB)</td>" not in page and "<th>דגלים</th>" not in page
    # The legend and the button that opens all the notes; it shows only with JavaScript.
    assert '<span class="warn">▲ ארוך מדי</span>' in page and "המספר הוא הגודל ב-KB." in page
    assert '<button type="button" id="all-notes" class="secondary" hidden>פתיחת כל ההערות</button>' in page
    # One warning above the table, no remarks column; the remarks are a closed row under the repo.
    assert "<p>הערות המודל: נכתב על ידי מודל, ייתכנו טעויות</p>" in page
    assert "<th>נכתב על ידי מודל" not in page and "min-width: 18rem" not in page
    assert page.count('<tr class="note">') == 1  # not for the private repo
    assert '<tr class="note"><td colspan="8"><div><details><summary>הערת מודל</summary>' in cells(page)
    assert REFRESH not in page


def test_running_page_tc94(app, lecturer, spawn):
    spawn.hold = True
    lecturer.post("/repos/run", data={"link": LINK})
    page = lecturer.get("/repos").text
    assert "בבדיקה: 0 מתוך 0." in page and REFRESH in page and 'action="/repos/upload"' not in page
    reply = lecturer.post("/repos/run", data={"link": LINK})
    assert reply.status_code == 400 and "בדיקה כיתתית כבר רצה." in reply.text


def test_failed_run_tc94(app, lecturer, github):
    def broken(repo):
        raise RuntimeError("secret detail")

    github.tree = broken
    lecturer.post("/repos/run", data={"link": LINK})
    page = lecturer.get("/repos").text
    assert "הפעולה נכשלה. יש להריץ שוב." in page and "secret detail" not in page


def test_run_without_links_tc94(lecturer):
    reply = lecturer.post("/repos/run")
    assert reply.status_code == 400 and "אין קישורים. יש להעלות את הקובץ שוב." in reply.text


# TC-94: /c shows the button, with and without a class.
def test_class_page_button_tc94(app, student):
    assert CHECK_LINK in student.get("/c").text
    app.state.attendance.start_class()
    assert CHECK_LINK in student.get("/c").text


# TC-96: after a submit the button is disabled and a waiting text shows (the script runs in the browser).
ONCE = 'document.querySelectorAll("form[data-once]")'


def test_check_form_sent_once_tc96(student):
    for page in (student.get("/check").text, check(student).text):
        assert '<form method="post" action="/check" data-once>' in page
        assert "<p class=\"wait\" hidden>הבדיקה רצה. זה יכול להימשך עד דקה.</p>" in page
        assert ONCE in page and "button.disabled = true" in page and '"pageshow"' in page


def test_run_form_sent_once_tc96(lecturer):
    page = upload(lecturer, make_csv([csv_row(LINK)])).text
    assert '<form method="post" action="/repos/run" data-once>' in page
    assert "<p class=\"wait\" hidden>הבדיקה מתחילה...</p>" in page and ONCE in page

"""Tests of the shared page frame (TC-97): every page has the phone viewport and the pinned stylesheet."""
import pytest
from fastapi.testclient import TestClient

from app.labels import label
from app.main import create_app

PICO = "https://cdn.jsdelivr.net/npm/@picocss/pico@2.0.6/css/pico.classless.min.css"
VIEWPORT = '<meta name="viewport" content="width=device-width, initial-scale=1">'


@pytest.fixture
def client(settings):
    return TestClient(create_app(settings), base_url="https://testserver", follow_redirects=False)


def has_frame(page):
    return f'<link rel="stylesheet" href="{PICO}">' in page and VIEWPORT in page and 'data-theme="light"' in page


# TC-97: the login page, a lecturer page and the student pages.
def test_open_pages_tc97(client):
    for path in ("/login", "/c", "/check"):
        assert has_frame(client.get(path).text), path


def test_lecturer_page_tc97(client):
    assert client.post("/login", data={"password": "test-password"}).status_code == 303
    assert has_frame(client.get("/class").text)


# TC-97: the pages are Hebrew, right to left (NFR-11); the projected QR page too.
def test_pages_are_hebrew_tc97(client):
    assert '<html lang="he" dir="rtl"' in client.get("/login").text
    assert client.post("/login", data={"password": "test-password"}).status_code == 303
    client.post("/class/start")
    client.post("/class/open")
    assert '<html lang="he" dir="rtl"' in client.get("/class/qr").text


# TC-97: stored words stay English; the page shows the Hebrew label.
def test_stored_words_have_a_hebrew_label_tc97():
    assert label("normal") == "תקין" and label("location") == "מיקום"
    assert label("too short") == "קצר מדי" and label("anything else") == "anything else"

"""Tests of the shared page frame (TC-97): every page has the phone viewport and the pinned stylesheet."""
import pytest
from fastapi.testclient import TestClient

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

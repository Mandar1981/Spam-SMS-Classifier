import re

import pytest

from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


def test_homepage_loads(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Message Screener" in response.data


def test_spam_message_is_shown_as_spam(client):
    response = client.post(
        "/",
        data={"message": "Congratulations! You have won a free prize. Call now to claim your reward!"},
    )

    assert response.status_code == 200
    assert b'<p class="label">Spam</p>' in response.data


def test_normal_message_is_shown_as_not_spam(client):
    response = client.post(
        "/",
        data={"message": "Hey, are we still meeting for lunch today?"},
    )

    assert response.status_code == 200
    assert b'<p class="label">Not Spam</p>' in response.data


def test_response_shows_valid_confidence(client):
    response = client.post(
        "/",
        data={"message": "Congratulations! You have won a free prize!"},
    )
    page = response.get_data(as_text=True)
    match = re.search(r"(\d+(?:\.\d+)?)% confidence", page)

    assert match is not None
    assert 0 <= float(match.group(1)) <= 100


def test_blank_message_shows_no_verdict(client):
    response = client.post("/", data={"message": "   "})

    assert response.status_code == 200
    assert b'<p class="label">' not in response.data
from fastapi.testclient import TestClient

from main import app

API_KEY = "test-api-key"  # set in conftest.py
HEADERS = {"x-api-key": API_KEY}


def get_client():
    return TestClient(app)


def test_health():
    with get_client() as client:
        response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}


def test_create_short_url():
    with get_client() as client:
        response = client.post(
            "/shorten",
            json={"original_url": "https://example.com/articles/2026/10/python-fastapi-tutorial?ref=newsletter"},
            headers=HEADERS,
        )
    assert response.status_code == 201
    data = response.json()
    assert len(data["short_code"]) == 6
    assert data["click_count"] == 0


def test_create_short_url_without_api_key():
    with get_client() as client:
        response = client.post("/shorten", json={"original_url": "https://example.com/no-key"})
    assert response.status_code == 422


def test_create_short_url_with_wrong_api_key():
    with get_client() as client:
        response = client.post(
            "/shorten",
            json={"original_url": "https://example.com/wrong-key"},
            headers={"x-api-key": "wrong-key"},
        )
    assert response.status_code == 401


def test_invalid_url_is_rejected():
    with get_client() as client:
        response = client.post("/shorten", json={"original_url": "not-a-url"}, headers=HEADERS)
    assert response.status_code == 422


def test_redirect_and_click_count():
    with get_client() as client:
        code = client.post(
            "/shorten",
            json={"original_url": "https://example.com/articles/redirect-me"},
            headers=HEADERS,
        ).json()["short_code"]

        for _ in range(3):
            redirect = client.get(f"/{code}", follow_redirects=False)
            assert redirect.status_code == 307
            assert redirect.headers["location"] == "https://example.com/articles/redirect-me"

        stats = client.get(f"/stats/{code}", headers=HEADERS).json()
    assert stats["click_count"] == 3


def test_redirect_code_not_found():
    with get_client() as client:
        response = client.get("/code-that-does-not-exist")
    assert response.status_code == 404


def test_stats_code_not_found():
    with get_client() as client:
        response = client.get("/stats/nope", headers=HEADERS)
    assert response.status_code == 404


def test_root_redirects_to_docs():
    with get_client() as client:
        response = client.get("/", follow_redirects=False)
    assert response.status_code == 307
    assert response.headers["location"] == "/docs"

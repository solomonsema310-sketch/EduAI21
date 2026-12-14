from fastapi.testclient import TestClient

from main import app


def test_root_returns_app_metadata(client: TestClient) -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["name"] == app.title
    assert response.json()["version"] == app.version


def test_health_reports_database_ready(client: TestClient) -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "database": "ok"}


def test_api_root_entrypoints_return_metadata(client: TestClient) -> None:
    for path in ("/api", "/api/", "/api/v1", "/api/v1/"):
        response = client.get(path)
        assert response.status_code == 200
        payload = response.json()
        assert payload["success"] is True
        assert payload["database"] == "Connect DB!"
        assert payload["endpoints"]["mobile_api_v1"] == "/api/v1"

    v1_health = client.get("/api/v1/health")
    assert v1_health.status_code == 200
    assert v1_health.json() == {"status": "healthy", "database": "ok"}


def test_constants_endpoint_has_expected_groups(client: TestClient) -> None:
    response = client.get("/api/v1/constants")

    assert response.status_code == 200
    data = response.json()["data"]
    assert {"roles", "currencies", "languages", "question_types"} <= data.keys()


def test_register_rejects_invalid_email(client: TestClient) -> None:
    response = client.post(
        "/api/v1/auth/register",
        json={"email": "not-an-email", "password": "StrongPass123!"},
    )

    assert response.status_code == 422


def test_login_rejects_invalid_credentials(client: TestClient) -> None:
    response = client.post(
        "/api/v1/auth/login",
        json={"username": "missing-user@example.com", "password": "wrong"},
    )

    assert response.status_code == 401


def test_register_then_login_by_username(client: TestClient) -> None:
    registration = client.post(
        "/api/v1/auth/register",
        json={
            "email": "student@example.com",
            "username": "student01",
            "password": "StrongPass123!",
            "role": "student",
        },
    )
    assert registration.status_code == 201

    login = client.post(
        "/api/v1/auth/login",
        json={"username": "student01", "password": "StrongPass123!"},
    )

    assert login.status_code == 200
    assert login.json()["data"]["access_token"]


def test_root_serves_web_ui_for_browser_requests(client: TestClient) -> None:
    response = client.get("/", headers={"Accept": "text/html"})

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/html")
    assert '<div id="root"></div>' in response.text

    spa_route = client.get("/courses", headers={"Accept": "text/html"})
    assert spa_route.status_code == 200
    assert spa_route.headers["content-type"].startswith("text/html")

    missing_api = client.get("/api/does-not-exist", headers={"Accept": "text/html"})
    assert missing_api.status_code == 404
    assert missing_api.json()["success"] is False

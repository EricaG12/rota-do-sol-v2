
"""Verifica a autenticação operacional e o bloqueio dos recursos legados."""

from fastapi.testclient import TestClient
from backend.app.main import app


def test_old_auth_is_disabled():
    with TestClient(app) as client:
        legacy_paths = [
            "/api/auth/config",
            "/api/auth/local/login",
            "/register",
            "/register.html",
            "/tourist",
            "/merchant",
            "/moderator",
            "/admin",
        ]

        for path in legacy_paths:
            assert client.get(path).status_code == 410, path

        assert client.patch(
            "/api/me",
            json={"name": "Not saved"},
        ).status_code == 405

        assert client.get("/api/health").status_code == 200


def test_auth_is_disabled_by_default(monkeypatch):
    monkeypatch.setenv("AUTH_ENABLED", "0")
    monkeypatch.setenv("REGISTRATION_ENABLED", "0")
    monkeypatch.setenv("PRIVACY_READY", "0")
    monkeypatch.setenv("SITES_DEV_PREVIEW", "0")

    with TestClient(app) as client:
        assert client.get("/api/auth/register").json()["enabled"] is False

        assert client.get("/api/auth/session").json() == {
            "enabled": False,
            "user": None,
        }

        assert client.post(
            "/api/auth/register",
            json={
                "email": "never@example.org",
                "password": "not-saved",
            },
        ).status_code == 503


def test_auth_javascript_is_available():
    with TestClient(app) as client:
        for path in ["/auth-client.js", "/account.js"]:
            response = client.get(path)

            assert response.status_code == 200
            assert response.headers.get("cache-control") == "no-store"


def test_account_page_is_functional():
    with TestClient(app) as client:
        for path in ["/account", "/account.html"]:
            response = client.get(path)

            assert response.status_code == 200
            assert 'id="loginForm"' in response.text
            assert 'id="registerForm"' in response.text
            assert 'id="profileSection"' in response.text
            assert 'id="logoutAccount"' in response.text
            assert 'id="googleLogin"' in response.text
            assert "/account.js" in response.text
            assert response.headers.get("cache-control") == "no-store"

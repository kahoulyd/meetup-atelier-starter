"""Tests unitaires exécutés par le pipeline CI à chaque push."""

import pytest

from app.main import APP_VERSION, create_app


@pytest.fixture
def client(monkeypatch):
    # Les tests ne dépendent pas de Redis : on s'assure qu'il est désactivé.
    monkeypatch.delenv("REDIS_HOST", raising=False)
    return create_app().test_client()


def test_health_repond_ok(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_api_info_expose_la_version(client):
    data = client.get("/api/info").get_json()
    assert data["version"] == APP_VERSION
    assert data["pod"]
    assert data["visits"] is None  # pas de Redis pendant les tests


def test_page_accueil(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Meetup DevOps" in response.get_data(as_text=True)
    assert f"v{APP_VERSION}" in response.get_data(as_text=True)


def test_metrics_prometheus(client):
    client.get("/")
    response = client.get("/metrics")
    assert response.status_code == 200
    assert b"meetup_http_requests_total" in response.data

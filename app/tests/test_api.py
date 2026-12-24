import pytest

from main import app


@pytest.fixture()
def client():
    return app.test_client()


def test_health_is_up(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "UP"}


def test_version_default(client, monkeypatch):
    monkeypatch.delenv("APP_VERSION", raising=False)
    assert client.get("/version").get_json() == {"version": "1.0.0"}


def test_version_from_environment(client, monkeypatch):
    monkeypatch.setenv("APP_VERSION", "2.5.0")
    assert client.get("/version").get_json() == {"version": "2.5.0"}


def test_unknown_path_is_404(client):
    assert client.get("/nope").status_code == 404


def test_fail_endpoint_returns_500(client):
    assert client.get("/fail").status_code == 500


def test_metrics_count_requests(client):
    client.get("/health")
    body = client.get("/metrics").get_data(as_text=True)
    assert "app_requests_total" in body
    assert 'path="/health"' in body

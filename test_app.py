from app import app


def test_home_default_env(monkeypatch):
    monkeypatch.delenv("APP_ENV", raising=False)
    client = app.test_client()
    response = client.get("/")
    body = response.get_data(as_text=True)

    assert response.status_code == 200
    assert "Hello from Topic 7 Docker Container!" in body
    assert "(env: development)" in body


def test_home_production_env(monkeypatch):
    monkeypatch.setenv("APP_ENV", "production")
    client = app.test_client()
    response = client.get("/")
    body = response.get_data(as_text=True)

    assert response.status_code == 200
    assert "(env: production)" in body

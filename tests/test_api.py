from fastapi.testclient import TestClient
from api.main import app
client = TestClient(app)

def test_health():
    assert client.get("/health").status_code == 200

def test_search():
    r = client.post("/search", json={"question": "jornada laboral"})
    assert r.status_code == 200
    assert "jornada laboral" in r.json()["matches"][0]["text"]

def test_invalid():
    assert client.post("/search", json={"question": ""}).status_code == 422

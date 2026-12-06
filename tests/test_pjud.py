from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)


def test_case_lookup_returns_manual_portal_and_not_live_claim():
    response = client.get("/cases/lookup", params={"rit": "t-123-2026"})
    assert response.status_code == 200
    data = response.json()
    assert data["rit"] == "T-123-2026"
    assert data["live_pjud_lookup"] is False
    assert data["status"] == "manual_lookup_required"
    assert "pjud.cl" in data["official_portal"]


def test_case_lookup_rejects_invalid_rit():
    response = client.get("/cases/lookup", params={"rit": "../../admin"})
    assert response.status_code == 422


def test_jurisprudence_portal():
    response = client.get("/cases/jurisprudence")
    assert response.status_code == 200
    assert response.json()["live_pjud_lookup"] is False

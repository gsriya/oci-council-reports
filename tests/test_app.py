import os
import pytest
from fastapi.testclient import TestClient
from app.classify import classify


@pytest.fixture
def client(tmp_path):
    os.environ["REPORTS_DB"] = str(tmp_path / "t.db")
    import importlib, app.store, app.main
    importlib.reload(app.store)
    importlib.reload(app.main)
    return TestClient(app.main.app)


def test_classify_routes_to_department():
    assert classify("Pothole on the high street")["department"] == "Highways"
    assert classify("Mattress dumped by the bins")["category"] == "waste"
    assert classify("Graffiti on the bridge")["department"] == "Environmental Services"


def test_danger_words_make_it_urgent():
    assert classify("Deep pothole, a child fell")["priority"] == "urgent"
    assert classify("Small crack in the pavement")["priority"] == "normal"


def test_unknown_goes_to_review():
    r = classify("The bench in the park is broken")
    assert r["category"] == "other" and r["needs_review"]


def test_api_flow_and_hotspots(client):
    for t in ["Pothole outside school, child fell", "Another pothole here", "Rubbish dumped"]:
        assert client.post("/reports", json={"text": t, "ward": "Deptford"}).status_code == 200
    rows = client.get("/reports").json()
    assert rows[0]["priority"] == "urgent"
    hot = client.get("/hotspots").json()
    assert hot[0] == {"ward": "Deptford", "category": "roads", "n": 2, "urgent": 1}


def test_rejects_empty(client):
    assert client.post("/reports", json={"text": "", "ward": "x"}).status_code == 400


def test_home_and_health(client):
    assert "Report a problem" in client.get("/").text
    assert client.get("/health").json() == {"ok": True}

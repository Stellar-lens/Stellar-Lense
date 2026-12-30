"""API behaviour in DEMO_MODE=1 (hard-coded synthetic trades)."""

import pytest
from fastapi.testclient import TestClient

from api import demo as storage
from api.alerts import ALERT_THRESHOLD
from api.main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def _demo_mode(monkeypatch):
    monkeypatch.setenv("DEMO_MODE", "1")


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_get_score_for_known_wallet():
    pair = storage.known_pairs()[0]
    wallet = next(iter(storage.wallets_for_pair(pair)))

    response = client.get(f"/score/{wallet}/{pair}")
    assert response.status_code == 200

    body = response.json()
    assert body["wallet"] == wallet
    assert body["asset_pair"] == pair
    assert 0 <= body["score"] <= 100
    assert "benford_flag" in body
    assert "ml_flag" in body
    assert "confidence" in body


def test_get_score_unknown_pair_returns_404():
    # Valid Stellar account ID format, but the pair doesn't exist.
    response = client.get(
        "/score/GAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA/NOT/A/REAL/PAIR"
    )
    assert response.status_code == 404


def test_get_score_unknown_wallet_returns_404():
    pair = storage.known_pairs()[0]
    # Use a valid Base32 string (A-Z, 2-7) of length 56 starting with G
    response = client.get(f"/score/GAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA/{pair}")
    assert response.status_code == 404


def test_get_score_invalid_wallet_returns_400():
    pair = storage.known_pairs()[0]
    # Invalid length
    response = client.get(f"/score/GSHORT/{pair}")
    assert response.status_code == 400

    # Invalid starting character
    response = client.get(f"/score/HAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA/{pair}")
    assert response.status_code == 400

    # Invalid characters (0 is not base32)
    response = client.get(f"/score/G0000000000000000000000000000000000000000000000000000000/{pair}")
    assert response.status_code == 400


def test_recent_alerts():
    response = client.get("/alerts/recent")
    assert response.status_code == 200
    body = response.json()
    assert isinstance(body, list)
    for alert in body:
        assert alert["score"] >= ALERT_THRESHOLD
        assert "reason" in alert


def test_recent_alerts_respects_limit():
    response = client.get("/alerts/recent", params={"limit": 1})
    assert response.status_code == 200
    assert len(response.json()) <= 1


def test_asset_risk_ranking():
    response = client.get("/assets/risk-ranking")
    assert response.status_code == 200
    body = response.json()
    assert isinstance(body, list)
    assert len(body) == len(storage.known_pairs())
    # Ranking should be sorted descending by average score.
    scores = [r["average_score"] for r in body]
    assert scores == sorted(scores, reverse=True)


def test_pair_scores():
    pair = storage.known_pairs()[0]
    response = client.get(f"/assets/{pair}/scores")
    assert response.status_code == 200
    body = response.json()
    assert len(body) == len(storage.wallets_for_pair(pair))
    scores = [r["score"] for r in body]
    assert scores == sorted(scores, reverse=True)
    for r in body:
        assert r["asset_pair"] == pair
        assert "features" in r
        assert "benford" in r


def test_pair_scores_unknown_pair_returns_404():
    response = client.get("/assets/NOT/A/REAL/PAIR/scores")
    assert response.status_code == 404


def test_pair_score_history():
    pair = storage.known_pairs()[0]
    response = client.get(f"/assets/{pair}/score-history")
    assert response.status_code == 200
    body = response.json()
    assert len(body) > 0
    # Chronological, oldest first.
    timestamps = [p["timestamp"] for p in body]
    assert timestamps == sorted(timestamps)
    for p in body:
        assert 0 <= p["average_score"] <= 100
        assert 0 <= p["max_score"] <= 100


def test_pair_score_history_unknown_pair_returns_404():
    response = client.get("/assets/NOT/A/REAL/PAIR/score-history")
    assert response.status_code == 404


def test_meta_says_demo():
    body = client.get("/meta").json()
    assert body["mode"] == "demo"
    assert "synthetic" in body["notice"]
    assert body["scoring"]["method"] == "heuristic"


def test_demo_has_no_market_data():
    assert client.get("/market").json() == []


def test_scores_are_labelled_heuristic():
    pair = storage.known_pairs()[0]
    for r in client.get(f"/assets/{pair}/scores").json():
        assert r["method"] == "heuristic"
        assert r["model"] is None


def test_v1_points_and_wallet_search():
    wallet = next(iter(storage.wallets_for_pair(storage.known_pairs()[0])))
    response = client.get(f"/v1/score/{wallet}")
    assert response.status_code == 200
    scores = response.json()
    assert scores
    for row in scores:
        assert row["wallet"] == wallet
        assert row["confidence"] is None
        assert round(sum(row["points"].values())) == row["score"]
    assert client.get("/v1/health").json()["mode"] == "demo"


def test_alert_ties_respect_pair_and_wallet_before_limiting(monkeypatch):
    rows = storage.all_scores()[:3]
    for row in rows:
        row["score"] = 60
    for batch in (rows, list(reversed(rows))):
        monkeypatch.setattr(storage, "all_scores", lambda: batch)
        best = min(rows, key=lambda row: (row["asset_pair"], row["wallet"]))
        assert storage.recent_alerts(1)[0]["wallet"] == best["wallet"]

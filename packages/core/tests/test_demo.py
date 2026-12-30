import pytest

from detection.demo import summarize


def trade(i, **changes):
    record = dict(
        id=str(i),
        ledger_close_time=f"2026-06-01T12:00:{i:02d}Z",
        trade_type="orderbook",
        base_account="A",
        counter_account="B",
        counter_asset_code="USD",
        counter_asset_issuer="ONE",
        base_is_seller=bool(i % 2),
        base_amount="50",
        counter_amount="5",
        price={"n": 1, "d": 10},
    )
    return {**record, **changes}


def test_separate_issuers_and_ignore_duplicates_pools_and_zero_amounts():
    result = summarize(
        [
            trade(5, base_amount="0"),
            trade(4, trade_type="liquidity_pool"),
            trade(3, counter_asset_issuer="TWO"),
            trade(2),
            trade(2),
            trade(1),
        ]
    )
    assert result["orderbook_records"] == 3
    assert result["invalid_records_skipped"] == 1
    assert result["pair"] == "XLM/USD:ONE"
    assert result["wallet_trades"] == 2
    assert not result["benford_used"]
    assert result["through"] == "2026-06-01T12:00:02+00:00"


def test_self_trade_counted_once():
    result = summarize([trade(i, counter_account="A") for i in reversed(range(30))])
    assert result["wallet_trades"] == 30
    assert result["benford_used"]
    assert result["features"]["self_matching_rate"] == 1


def test_empty_page():
    with pytest.raises(ValueError, match="No order-book"):
        summarize([])


def test_offline_example_matches_published_score(monkeypatch, capsys):
    import json
    from detection.demo import main

    monkeypatch.setattr("sys.argv", ["demo"])
    main()
    result, _ = json.JSONDecoder().raw_decode(capsys.readouterr().out)
    assert result["score"] == 56
    assert result["wallet_trades"] == 6
    assert result["method"] == "heuristic"

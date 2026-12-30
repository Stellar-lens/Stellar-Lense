"""Deterministic behavioral probes for the heuristic, with no training labels."""
from datetime import datetime, timedelta, timezone

from detection.scoring import score_wallet, trades_to_frame
from ingestion.data_models import Asset, Trade


def scenario(partners, seconds, alternating, count=40, fixed=False):
    start = datetime(2026, 1, 1, 12, tzinfo=timezone.utc)
    for i in range(count):
        amount = 100 if fixed else 1 + (137 * i) % 499
        yield Trade(
            id=str(i), ledger_close_time=start + timedelta(seconds=i * seconds),
            base_account="sample", counter_account=f"peer{i % partners}",
            base_asset=Asset(code="XLM"), counter_asset=Asset(code="USD", issuer="fixture"),
            base_amount=amount, counter_amount=amount / 10, price=0.1,
            base_is_seller=bool(i % 2) if alternating else True,
        )


if __name__ == "__main__":
    print("| Illustrative scenario | Trades | Score | Review at 50 |")
    print("|---|---:|---:|---|")
    for label, trades in [
        ("Spaced sales to many peers", scenario(40, 240, False)),
        ("Rapid two-sided market making", scenario(20, 5, True)),
        ("Repeated reversals with one peer", scenario(1, 5, True, fixed=True)),
        ("Thin market with only one peer", scenario(1, 400, True, count=6)),
        ("One-sided batch", scenario(10, 1, False, fixed=True)),
    ]:
        result = score_wallet(trades_to_frame(trades), "sample")
        print(f'| {label} | {result["trade_count"]} | {result["score"]} | {result["score"] >= 50} |')

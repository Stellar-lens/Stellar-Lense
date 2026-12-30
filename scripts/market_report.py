"""Generate a shareable summary without disclosing individual wallets."""
import os
from pipeline.store import Store

store = Store(os.environ["DB_PATH"], readonly=True)
run = store.latest_score_run()
if not run:
    raise SystemExit("No complete run")
print("# Stellar DEX observation report")
print(f'\nWindow from {run["window_start"]} to {run["window_end"]}.')
print(f'\nMethod — {run["method"]}. Minimum trades per wallet — {run["min_trades"]}.')
print("\n| Pair | Scored wallets | Mean score | Score ≥ 50 | Last scored trade |")
print("|---|---:|---:|---:|---|")
for pair in store.pairs_scored(run["id"]):
    rows = store.scores(run["id"], pair)
    scores = [row["score"] for row in rows]
    latest = max(row["timestamp"] for row in rows)
    print(f"| {pair} | {len(rows)} | {sum(scores)/len(rows):.1f} | {sum(s >= 50 for s in scores)} | {latest} |")
print("\nA score highlights patterns for review. A threshold crossing does not establish misconduct.")

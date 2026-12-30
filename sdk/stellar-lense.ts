/** Read-only client for runtimes with fetch and AbortSignal.timeout. */
export type Observation = {
  wallet: string;
  asset_pair: string;
  score: number;
  timestamp: string;
  trade_count: number;
  method: "ml" | "heuristic";
  points: Record<string, number> | null;
};

export class StellarLense {
  private base: string;

  constructor(base = "http://127.0.0.1:8000") {
    this.base = base.replace(/\/+$/, "") + "/v1";
  }

  private async get<T>(path: string): Promise<T> {
    const response = await fetch(this.base + path, { signal: AbortSignal.timeout(15000) });
    if (!response.ok) throw new Error(`Stellar Lense HTTP ${response.status}`);
    return response.json() as Promise<T>;
  }

  meta() {
    return this.get<{ mode: "live" | "demo"; data_as_of: string | null; notice: string | null }>("/meta");
  }

  rankings() {
    return this.get<Array<{ asset_pair: string; average_score: number; total_wallets: number }>>("/assets/risk-ranking");
  }

  scores(pair: string) {
    return this.get<Observation[]>(`/assets/${encodeURIComponent(pair)}/scores`);
  }

  wallet(account: string) {
    return this.get<Observation[]>(`/score/${encodeURIComponent(account)}`);
  }
}

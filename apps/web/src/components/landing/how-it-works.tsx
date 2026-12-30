const SIGNALS = [
  {step: "01", title: "Market coverage", body: "Horizon supplies trades for selected issuer-qualified pairs. The default window is 24 hours with at least five trades per wallet."},
  {step: "02", title: "Trade patterns", body: "Look for repeated counterparties, quick reversals and clustered activity. Ordinary market makers can exhibit similar patterns."},
  {step: "03", title: "Leading digits", body: "With at least 30 observations, compare leading digits with Benford’s distribution. Asset pricing and lot sizes can also explain deviations."},
];

export function HowItWorks() {
  return (
    <section
      id="how-it-works"
      className="border-t border-border bg-surface/40"
    >
      <div className="mx-auto max-w-6xl px-6 py-14 md:py-20">
        <h2 className="max-w-lg text-h2 text-text">How detection works</h2>

        <div className="mt-10 grid gap-8 md:grid-cols-3 md:gap-6">
          {SIGNALS.map((s) => (
            <div key={s.step}>
              <span className="text-data-base text-muted">{s.step}</span>
              <h3 className="mt-2 text-h3 text-text">{s.title}</h3>
              <p className="mt-2 text-body-sm text-muted">{s.body}</p>
            </div>
          ))}
        </div>

        <p className="mt-10 max-w-2xl border-t border-border pt-6 text-body-sm text-muted">
          A score from 0 to 100 helps prioritize review. It cannot establish
          misconduct. The testnet registry records publisher reports and
          their timestamps. <a className="text-accent underline" href="https://github.com/Stellar-lens/Stellar-Lense">Inspect the scoring code</a>
        </p>
      </div>
    </section>
  );
}

# Attack angles, ranking, feasibility, and day-by-day plan

## Honest feasibility verdict: **NO-GO for a novel publishable *break* by 31 Dec 2026**
Reasons (be ruthless):
1. **24 days** is extremely short for original algebraic cryptanalysis that must beat 8+ strong 2025–2026 papers with released code.
2. The lucrative, objective tracks (CICO, zero-test, q=3 collision, density) are **FINISHED or PAUSED**. Only the **discretionary** paper track and grants remain.
3. The remaining open bar is now defined by resultant (2026/150, 2026/1905), Dixon (2026/3174/1969), subspace-restriction (2026/1692) and degree-annihilation (2026/1254) results — produced by full academic teams with Magma/msolve/HPC. Our box has **no Sage/Magma/msolve**, only python-flint; heavy GB/resultant computation at competitive scale is not available here.
4. Jack's genuine edge is hash *engineering* + DeFi smart-contract bounties, not months-deep AO algebraic number theory. A real improvement is a **moonshot**, not a 24-day deliverable.

We will NOT claim a break we don't have. We will not fabricate timings or complexities.

## Attack angles considered (ranked by likelihood of a *publishable* improvement)
### A1 — Reproduce-and-sharpen the resultant complexity model (BEST realistic, still a long shot)
- The survey itself flags that **degree of regularity grows slower than theory** and complexity estimates are "quite loose" / "imprecise" (the Groebner Exploratory grant exists for exactly this). A paper that **nails down tight, reproducible complexity curves** for one instance family (e.g. Poseidon-31 KoalaBear CICO-2 / preimage across RP) and shows the survey's estimate is off by a constant/exponent could qualify as an "improvement to the attacks in the survey."
- Build on 2026/150's D_I = d^(2RF+RP) observation; implement the bivariate resultant in flint for small KoalaBear RP, fit the empirical degree curve, and extrapolate.
- Risk: likely **subsumed by 2026/1905 + 2026/3174** which already did the tighter analysis. Needs a genuinely new observation to not be redundant.
- Effort: high. Payoff probability: low (~10–15%), but the only angle with a real path to the $5k minimum.

### A2 — Implementation / verification contribution (safe, low prize odds)
- Independently reimplement and cross-check one published attack (e.g. 2026/150 KoalaBear CICO-2) in the EF's own poseidon-tools, release clean reproducible code + a note. EF values reproducibility. But the rules require *improving* over the survey and *breaking a property* — a pure reproduction likely does **not** qualify for the reward, only goodwill. Low odds.

### A3 — Graeffe + subspace-restriction combination on KoalaBear (moonshot)
- 2025/1916 (Graeffe root-finding) + 2026/1692 (GSR) target different stages (root-finding vs degree control). A paper combining them for a specific KoalaBear preimage instance *might* shave complexity. But both are recent, by strong teams, and composing them correctly is research-hard. ~5% in 24 days.

### A4 — Correlation-intractability / Fiat-Shamir angle (open-ended, ill-specified)
- Rules allow "correlation intractability for relations arising from post-quantum proofs of knowledge (details later)" — EF hasn't published details, so this sub-track is **not actionable** now. 2026/409 already explored Poseidon-based FS. Skip.

## Recommendation
- If Jack insists on Poseidon: pursue **A1** as a research sprint, with the explicit understanding it is a long shot for even the $5k minimum and may be pre-empted by 2026/1905/3174. Reproduction (A2) is the fallback deliverable regardless.
- **Better payout-to-effort:** pivot to the runner-up **Intmax V3 Immunefi audit, $21k USDC, ends ~21 Dec 2026** — a ZK/crypto smart-contract audit that matches Jack's DeFi bug-bounty strength and has an objective (non-discretionary) payout. See parent's competitions shortlist.

## Day-by-day plan (IF pursuing A1, Poseidon)
- **Dec 7–9:** Read in full 2026/150, 2026/1905, 2026/3174, 2026/1692, 2026/1254 (PDFs: several blocked by Cloudflare via fetch — pull from eprint mirror or arXiv). Pin exactly what each proves for KoalaBear. Decide the single unclaimed observation.
- **Dec 10–13:** Implement bivariate/univariate resultant pipeline in python-flint for Poseidon-31 KoalaBear, small RP (1,3,4). Reproduce a published timing to validate.
- **Dec 14–18:** Collect empirical degree-of-regularity / resultant-degree data across RP; fit the curve; compare to survey & 2026/150 estimates. Identify the delta that is genuinely new.
- **Dec 19–22:** GO/NO-GO checkpoint. If a defensible improvement exists, freeze the result. If not, STOP and pivot (A2 note or Intmax).
- **Dec 23–28:** Write the paper (skeleton in PAPER_SKELETON.md). All claims backed by committed, runnable code.
- **Dec 29–30:** Internal review, reproducibility check, polish.
- **Dec 31:** ePrint submission + public code (GitHub nftboy07). Email poseidon@ethereum.org.

## HARD gate
No result goes in the paper unless `reproduce_*.py` regenerates it from scratch on this box. No estimated speedup is stated without measured data or a proof.

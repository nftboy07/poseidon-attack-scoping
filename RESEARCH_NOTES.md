# Poseidon Cryptanalysis Initiative — Attack Reward Program 2026
Researched 7 Dec 2026 (Asia/Calcutta). Deadline for public ePrint: **31 Dec 2026** (~24 days).

## 1. Exact Attack Reward rules (from https://www.poseidon-initiative.info/, section "Attack Reward Program 2026")
A research paper describing an attack on a **reduced-round** Poseidon may qualify for a prize if it meets ALL of:
1. Attack is on a reduced-round version of one of three instances: **Poseidon-256, Poseidon-64, or Poseidon-31** (Poseidon-31 = KoalaBear p = 2^31−2^24+1, d=3, t=16).
2. Attack must be an **improvement over the attacks in the survey** ("Survey of attacks on Poseidon and Poseidon2", Grassi/Rechberger/Schofnegger/Khovratovich, 22 Nov 2024 — local copy survey.pdf).
3. Attack must break one of these properties:
   - collision resistance for 256-bit output,
   - (first or second) preimage resistance for 256-bit or 128-bit output,
   - correlation intractability for relations arising from post-quantum proofs of knowledge ("details later").
4. Paper must be made public on **ePrint by end of 2026**.
- **Payout:** amount is proportional to paper merit, **at the sole discretion of the Ethereum Foundation**. Minimum prize **$5,000**; total fund **$90,000**.
- **Eligibility:** standard EF small-grant rules; Poseidon authors cannot apply. Decisions by EF Poseidon Group (Kadianakis, Khovratovich, Sanso) + Advisory Board.
- **Submission:** email poseidon@ethereum.org (no formal portal for the paper track; the bounty/CICO tracks used dmitry.khovratovich@ethereum.org).

### What counts as "beating the survey"
The survey's Table 2 lists the concrete attacks that define the bar. A qualifying paper must demonstrably lower complexity, extend the number of broken rounds, or break a property the survey leaves open — for one of the three named instances — with reproducible code.

## 2. Status of the money tracks (so we don't chase dead ends)
- **Poseidon1 Collision Prize (q≥4):** PAUSED since 1 Aug 2026. q=3 already claimed (6 Apr 2026). $992k fund frozen.
- **Bounty Program 2026 — CICO:** FINISHED. All three KoalaBear RP∈{6,8,10} claimed (Apr–Jul 2026).
- **Bounty Program 2026 — Density:** PAUSED.
- **Bounty Program 2026 — Zero-test:** FINISHED (records up to RF=6,RP=12, Jul 2026).
- Only the **Attack Reward (paper) track** and **Short-Term Grants** remain open at year end. That is the only lane left for this effort.

## 3. Tooling (verified working on this box)
- Repo cloned: `poseidon-attack/poseidon-tools/` (github.com/khovratovich/poseidon-tools).
- Pure-Python Poseidon1 (KoalaBear): `poseidon/poseidon.py`. API: `Poseidon(prime,alpha,t,r_f,r_p)` with `.permutation()`, `.permutation_plus_linear()` (extra initial MDS, used by CICO), `.compression_mode_hash()`, `.sponge_hash()`.
- Verifiers for all four 2026 challenges in `bounties/`.
- `reproduce_baseline.py` (this folder) reproduces: known t=3 partial collision (RF=8,RP=20) verifies in ~0.3s; relaxed CICO m=5 and relaxed zero-test k=4 solve + verify. **Tooling is trustworthy.**
- Test suite: `python -m pytest tests/` → 44 passed / 15 failed. The 15 failures are **test-file bugs** (they call a non-existent `Poseidon.hash` method and use a stale density key), NOT verifier/permutation bugs. Core permutation + all four verifiers pass.
- No SageMath / Magma / msolve on the box. python-flint 0.9.0 is installed (fast Fp[x], resultants, factoring). Heavy GB work would need msolve/Magma — not available.

## 4. Environment
- venv: `poseidon-attack/.venv` (python-flint, numpy, pytest).
- Run anything with: `cd poseidon-attack && . .venv/bin/activate`.

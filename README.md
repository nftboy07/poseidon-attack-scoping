# Poseidon Attack Reward 2026: scoping notes

Scoping and feasibility notes for the Ethereum Foundation's
[Poseidon Cryptanalysis Initiative](https://www.poseidon-initiative.info/), **Attack Reward Program 2026**.
Researched 7 Dec 2026 (IST).

## Verdict: NO-GO for a real break by 31 Dec 2026 on this setup

- About 24 days is very short for original algebraic cryptanalysis that has to beat 8+ strong
  2025–2026 papers that come with released code.
- The objective money tracks are gone: **Poseidon1 Collision Prize paused since 1 Aug 2026**;
  Bounty Program 2026 CICO and Zero-test **finished**; Density **paused**. Only the discretionary
  paper track (Attack Reward) and short-term grants remain open.
- The box has no SageMath / Magma / msolve (only python-flint), so heavy Gröbner-basis / resultant
  work at competitive scale isn't available.
- **No break is claimed anywhere in this repo.**

## Reward facts (as recorded in `RESEARCH_NOTES.md`)

- Paper on a reduced-round version of Poseidon-256, Poseidon-64 or Poseidon-31 (KoalaBear) that
  improves on the 22 Nov 2024 survey and breaks collision, preimage or correlation-intractability.
- Public on ePrint by the end of 2026.
- Minimum prize $5,000; total fund $90,000; amount at the EF's discretion.

## Contents

| File | What it is |
|---|---|
| `ATTACK_PLAN.md` | Attack angles ranked by likelihood of a publishable improvement, feasibility, day-by-day plan |
| `BASELINE.md` | Survey Table 2 baseline plus the state of the art after the survey (ePrint 2025–2026) |
| `PAPER_SKELETON.md` | Draft ePrint paper outline (to be filled only with reproduced results) |
| `RESEARCH_NOTES.md` | Reward rules, status of the money tracks, tooling notes |
| `reproduce_baseline.py` | Baseline script that exercises the poseidon-tools verifiers (needs poseidon-tools, see below) |
| `reference-extracts/` | Text extracts kept for reference: the initiative website, the 2024 survey, the 2025 bounty page |

### Third-party code not included

`reproduce_baseline.py` imports from [khovratovich/poseidon-tools](https://github.com/khovratovich/poseidon-tools),
which is not republished here. To run it:

```bash
git clone https://github.com/khovratovich/poseidon-tools
python3 -m venv .venv && . .venv/bin/activate && pip install python-flint numpy pytest
python3 reproduce_baseline.py
```

`reference-extracts/` holds text copies of third-party pages/papers (EF initiative site, the
Grassi/Rechberger/Schofnegger/Khovratovich survey, EF bounty hackmd), included only as reference
for our notes. Rights in that material belong to their authors.

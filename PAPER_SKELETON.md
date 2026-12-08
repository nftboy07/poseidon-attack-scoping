# Paper skeleton (ePrint, LaTeX) — fill only with reproduced results

**Title (draft):** Tighter Complexity Estimates for Resultant-Based Preimage Attacks on Poseidon-31 (KoalaBear)

1. **Abstract** — one concrete, reproduced improvement over the Nov-2024 survey for a named reduced-round KoalaBear instance. No break claimed beyond what code shows.
2. **Introduction** — Poseidon/KoalaBear, EF Attack Reward context, what we improve and by how much, artifact link.
3. **Preliminaries** — Poseidon1 permutation (t=16,d=3,RF,RP), KoalaBear, CICO-k / preimage definitions, resultant/GB complexity model.
4. **Prior work & the survey bar** — survey Table 2; 2026/150, 2026/1905, 2026/3174, 2026/1692, 2026/1254. State precisely the gap we close.
5. **Our observation** — the single new idea (e.g. tighter resultant-degree bound / empirical D_reg law for KoalaBear). Proof or well-supported heuristic.
6. **Algorithm** — pseudocode; flint implementation notes.
7. **Experiments** — measured timings/degrees across RP; comparison table vs survey & 2026/150. Only measured numbers.
8. **Complexity analysis & extrapolation** — explicit model, honest caveats.
9. **Limitations** — what we did NOT break; full-round security margin intact.
10. **Artifacts** — GitHub (nftboy07), commit hash, reproduce scripts.

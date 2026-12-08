# Baseline to beat — current best reduced-round results on Poseidon / KoalaBear

The Attack Reward requires improving over the **22 Nov 2024 survey**. But the field has moved
enormously in 2025–2026 (the de-facto bar is now these newer papers, several claiming EF bounties).
A "novel improvement" must stand against this whole body of work, not just the 2024 survey.

## The 2024 survey baseline (survey.pdf, Table 2 — the literal rules bar)
| Target | Type | (n,t,d,M) | RF,RP | Complexity | Source |
|---|---|---|---|---|---|
| Poseidon-π | Zero-sum distinguisher | (62,12,3,128) | 6(8),45(40) | 2^61 | BCD+20 |
| Poseidon-π | Zero-sum distinguisher | (126,14,3,256) | 6(8),87(83) | 2^125 | BCD+20 |
| Poseidon | Algebraic (weak linear layer) | (126,14,3,256) | 8(8),∞ | 2^236 | BCD+20;KR21 |
| Poseidon/2 | Algebraic | (128,24,3,1024) | 8,85 | 2^712.98 | ABM24 |
| Poseidon/2 | Algebraic | (128,12,5,512) | 8,57 | 2^430.71 | ABM24 |
| Poseidon/2 | Algebraic | (128,9,7,384) | 8,57 | 2^351.56 | ABM24 |
- Survey complexity model: interpolation = d^(R-2)·poly; GB CGB-drl = ((V+Dreg) choose Dreg)^ω, Dreg≈(V-χ)(d-1). Degree of regularity observed to grow SLOWER than expected (factor 2–3 smaller) — an acknowledged soft spot.
- KoalaBear algebraic estimates (hackmd, bounty2025): e.g. Poseidon-31(KB) 32-bit level RF=6,RP=4 → interpolation 2^45 / Gröbner 2^63; 24-bit RF=4,RP=1 → 2^37 / 2^32.

## State of the art AFTER the survey (the real competition, all ePrint)
- **2026/150** Bak/Bariant/Boeuf/Hostettler/Jazeron — *resultant-based* CICO. Solved first 3 KoalaBear & M31 CICO-2 instances + 2 Poseidon-256 instances; **confirmed & paid by EF**. Key fact: Poseidon's CICO-2 resultant has degree D_I = d^(2RF+RP) ≪ generic d^(2(RF+RP)); solved in quasi-linear d^(3RF+2RP). KoalaBear RF=4,RP=1/RP=3 solved in ~0.11s / ~1.55s.
- **2026/1905** *A Better Bivariate Resultant Attack* — improves 2026/150 to quasi-linear in D_I·δ^(1-1/ω); practical speedup, implemented.
- **2026/3174 / 2026/1969** Dixon resultants (DRSolve, C impl) — multivariate elimination, further speedups on AO primitives.
- **2026/1692** *Smart Subspace Restriction* — GSR gadget absorbs 2t-2k S-boxes; extracts GB for an "intractable" (3,8,0) KoalaBear t=24 instance in <5 min on 96 threads; reduces (3,10,3) CICO-1 from ~2^560 F4 to feasible.
- **2026/1254** *Top Gun: Degree Annihilation* — forces dominant degree terms to vanish; factor-3 degree cut for cubic 6-full-round Poseidon.
- **2026/1792 / 2026/967 / 2026/1579** nonlinear + finite/linear subspace trails (degree control in partial rounds).
- **2026/306** *Skipping Class* — first cases where preimage is easier than CICO on Poseidon2(b); collision attack beating preimage; 2^106 improvement on one 128-bit collision set.
- **2026/1760** *Midpoint Reset* — explicit FULL-round (RF=8,RP=20) KoalaBear compression collision, but only in the adaptively-chosen-MDS threat model (not the fixed-MDS bounty model).
- **2025/1916 / 2025/950 / 2025/937** *Graeffe-transform* root-finding — 2^13 wall-time / 2^4.5 memory speedups in interpolation attacks on round-reduced Poseidon + CICO.
- **2025/2040** *CheapLunch* — extends FreeLunch GB to CICO-k; tighter ideal-degree bounds for Poseidon.
- **2025/954** GB cryptanalysis exploiting subspace trails; finds inaccuracies in Poseidon's original round-count model.

## Takeaway
The easy wins (CICO bounties, zero-test records, q=3 collision) are gone. The paper track is now contested by specialist academic teams (INRIA Paris, TU Graz, et al.) using resultants, Dixon, subspace-restriction, degree-annihilation and Graeffe methods, with released code. To "improve over the survey" in a way the EF would reward, a new paper realistically has to also not be subsumed by 2026/150/1905/1692/1254.

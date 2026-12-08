#!/usr/bin/env python3
"""
Baseline reproduction: proves the poseidon-tools verifiers + reference
Poseidon1/KoalaBear implementation work end-to-end.

Run:  . .venv/bin/activate && python reproduce_baseline.py
"""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "poseidon-tools"))

from bounties.submissions import partial_collisions as pc
from bounties.cico_sample_challenger import solve as cico_solve
from bounties.cico_verifier import verify_cico_solution_relaxed
from bounties.zerotest_sample_challenger import solve as zt_solve
from bounties.zerotest_verifier import verify_zerotest_solution_relaxed

def main():
    # 1) Known good t=3 partial collision (Beltran/Merz/Rodriguez/Scarlata), full RF=8,RP=20
    t0 = time.time()
    assert pc.verify_t3_collision() is True
    print(f"[OK] t=3 partial collision (RF=8,RP=20) verifies in {time.time()-t0:.2f}s")

    # 2) Relaxed CICO (m=5-bit) on RP=8 -- tractable, exercises permutation_plus_linear
    fi, att = cico_solve(m=5, seed=42, verbose=False)
    assert verify_cico_solution_relaxed(fi, m=5, r_p=8) is True
    print(f"[OK] relaxed CICO m=5 (RP=8) solved in {att} tries, verifies")

    # 3) Relaxed zero-test (k=4-bit) -- exercises Fp^2 arithmetic + hash
    ph, att = zt_solve(k=4, seed=42, verbose=False)
    assert verify_zerotest_solution_relaxed(ph, k=4) is True
    print(f"[OK] relaxed zero-test k=4 solved in {att} tries, verifies")

    print("\nAll baselines reproduce. Tooling is trustworthy.")

if __name__ == "__main__":
    main()

# Two open entries in the table of strongly regular configurations are 0

Cyrus White (whiteshade15), December 2026.

**AI disclosure.** This work was produced with an AI system (Claude). The proof in `PROOF.md` was checked by separate AI review passes, each with its own independent program. No human mathematician has verified it. Please treat it as a claim to be checked, and tell me if you find an error.

## Result

A strongly regular (v_k; λ, μ) configuration is a (v_k) configuration whose point graph is strongly regular with parameters (v, k(k−1), λ, μ) (Abreu, Funk, Krčadinac, Labbate, *Strongly regular configurations*, Des. Codes Cryptogr. 90 (2022), arXiv:2104.04880). Table 2 of that paper lists the feasible parameters with v ≤ 200 and marks 24 of them "?".

**Claim.** There is no strongly regular (41_5; 9, 10) configuration and no strongly regular (61_6; 14, 15) configuration. These are the two smallest "?" entries of the table.

## Idea of the proof

The incidence matrix N satisfies N Nᵀ = kI + A, where A is the adjacency matrix of the point graph. So the quadratic form kI + A must be congruent to the identity over the rationals. The paper uses only the determinant of this relation.

For these two entries the point graph is a conference graph. On the complement of the all-ones vector, the integer lattice is a module over the ring of integers of Q(√v), and the standard form is the trace of a form h over that field. Ideal theory and positivity pin down det h up to squares. So the Hasse invariants of kI + A are the same for every conference graph on v vertices. A short local computation shows that the Hasse–Minkowski condition fails at p = 5 for v = 41 and at p = 3 for v = 61.

The same criterion excludes conference-type configurations for k = 13, 15, 20, 23 (v = 313, 421, 761, 1013, all prime). It does not exclude (113_8; 27, 28) or (181_10; 44, 45), which stay open.

## Files

- `PROOF.md`: statement, full proof, dependencies, weakest point.
- `criterion.py`: the closed criterion for prime v. Run `python3 criterion.py 23`; expected output in `expected-criterion.txt`.
- `paley.py`, `hm.py`: direct exact computation of the Hasse invariants of kI + A for Paley graphs. Run `python3 paley.py` (about two minutes); expected output in `expected-paley.txt`.

Python 3 only, no dependencies, no randomness.

## Reservations

- **Novelty is not established.** Hasse–Minkowski conditions for symmetric partially balanced designs are classical (Bose and Connor 1952, Ogawa 1959, Shrikhande, Raghavarao and Tharthare 1963). I have not read these papers and do not know whether the pseudo-cyclic (conference) scheme is treated there. I did not find this result on arXiv, Zenodo, OpenAlex or GitHub (searched 28 December 2026). I could not read V. Krčadinac's online table of strongly regular configurations, nor the journal version of the paper; I worked from arXiv:2104.04880v3.
- A public list of open problems (V3R1T4S, October 2026) reports that (99_7; 21, 15) and (136_6; 15, 4) are already excluded by other arguments. Those two are not my results.
- The proof uses standard theorems on quadratic forms and quadratic fields without reproving them; they are listed in `PROOF.md`, section 4.
- The independence from the choice of conference graph (Lemma 3) was tested numerically on Paley graphs, on 47 non-Paley conference graphs with 41 vertices (from 10 non-Paley two-graphs on 42 points, so about 9 independent tests) and on 4 with 37 vertices: no disagreement. No non-Paley conference graph with 61 vertices was available for a direct test; for v = 61 the independence rests on the proof.
- Not covered: v = 85 and v = 145 (even class number), and all entries of the table whose point graph has integer eigenvalues, where the condition depends on the graph.

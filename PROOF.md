# No strongly regular (41_5; 9, 10) or (61_6; 14, 15) configuration: a Hasse–Minkowski obstruction

Cyrus White (whiteshade15), December 2026.
This note was written with the help of an AI system (Claude). The proof was checked by separate AI review passes with independent programs. No human mathematician has verified it. Please treat it as a claim to be checked.

## 1. Statement

A (v_k) configuration has v points and v lines, k points on every line, k lines through every point, and at most one line through two points. Following Abreu, Funk, Krčadinac and Labbate (*Strongly regular configurations*, Des. Codes Cryptogr. 90 (2022), arXiv:2104.04880), it is *strongly regular* with parameters (v_k; λ, μ) if its point graph (two points adjacent when collinear) is strongly regular with parameters (v, k(k−1), λ, μ). They also ask the line graph to be strongly regular; we do not need this.

*Conference type* means v = 2k(k−1) + 1 = 4t + 1 with t = k(k−1)/2, λ = t − 1, μ = t, so the point graph is a conference graph.

**Theorem 1.** There is no (41_5) configuration whose point graph is strongly regular with parameters (41, 20, 9, 10), and no (61_6) configuration whose point graph is strongly regular with parameters (61, 30, 14, 15). In particular the entries (41_5; 9, 10) and (61_6; 14, 15), marked "?" in Table 2 of the paper above, are 0.

**Theorem 2 (criterion).** Let k ≥ 2 and v = 2k(k−1) + 1. Assume v is squarefree, not a square, and that K = Q(√v) has odd class number. Let u = (a + b√v)/2 be a unit of K of norm −1 with a, b > 0. If a (v_k) configuration exists whose point graph is a conference graph, then for every odd prime p such that v_p(t) is odd:

- if p | k, the Legendre symbol ((a − b)/2 | p) equals (−1 | p)^(t+1);
- if p | k − 1, the Legendre symbol ((a + b)/2 | p) equals (−1 | p)^t.

(If K has no unit of norm −1, there is no conference graph on v vertices at all.)

Equivalently: for a conference graph with adjacency matrix A on v vertices, the rational congruence class of the quadratic form kI + A is the same for all conference graphs on v vertices, and kI + A is congruent to the identity over Q only if the equalities above hold.

Not covered: v a square (v = 25, 841, …), v not squarefree, even class number (v = 85, 145). Remark: by genus theory the hypotheses (v squarefree, v ≡ 1 mod 4, odd class number) force v to be prime, so Theorem 2 is a statement about prime v.

## 2. Proof

Notation. Γ is a conference graph on v = 4t + 1 vertices with adjacency matrix A, and S = J − I − 2A. Then S is symmetric, S·1 = 0 and S² = vI − J. Let W be the orthogonal complement of the all-ones vector 1 in Q^v, Λ = W ∩ Z^v, and b(x, y) = x·y.

**Lemma 1 (necessary condition).** If N is the point-line incidence matrix of a (v_k) configuration with point graph Γ, then N Nᵀ = kI + A. Since det(kI + A) ≠ 0 (see below), N is invertible over Q, so the quadratic form kI + A is congruent over Q to the identity form.

On W we have J = 0, hence S² = v and A = −(I + S)/2. Put θ = (I + S)/2 = −A on W; then θ² = θ + t. When v is squarefree, Z[θ] = O_K is the ring of integers of K = Q(√v), with √v = 2θ − 1 = S, and Λ is an O_K-module (A is integral and preserves W). On W the matrix M := kI + A acts as m := k − θ, of norm N(m) = k² − k − t = t. On the line Q·1, M acts as k². Hence det M = k²·t^(2t) ≠ 0, and

- M ≅ ⟨k²v⟩ ⊕ M_W ≅ ⟨v⟩ ⊕ M_W, where M_W(x, y) = b(mx, y) on W;
- I ≅ ⟨v⟩ ⊕ b_W.

By Witt cancellation, M ≅ I over Q if and only if M_W ≅ b_W over Q, hence only if M_W ≅ b_W over every Q_p.

**Lemma 2 (a K-bilinear form).** Make W a K-vector space of dimension 2t by letting √v act as S. Then h(x, y) = ½[b(x, y) + b(Sx, y)/√v] is a symmetric K-bilinear form on W and Tr_{K/Q} h = b.

Proof. S is symmetric, so h is symmetric; h(Sx, y) = ½[b(Sx, y) + v·b(x, y)/√v] = √v·h(x, y); the trace of b(Sx, y)/√v is zero. ∎

Let D ∈ K* be the determinant of h in a K-basis of W; it is defined modulo K*².

**Lemma 3 (D is determined).** Assume v is squarefree and K has odd class number (and that a conference graph on v vertices exists, which is the standing assumption). Then K has a unit of norm −1 and D ≡ u√v modulo K*², where u is a unit of norm −1 that is positive under the embedding √v > 0.

Proof.
(a) Positivity. For the two real embeddings τ± (√v ↦ ±√v), τ±(h(x, y)) = b(e±x, y) = b(e±x, e±y), where e± = (I ± S/√v)/2 is the orthogonal projection onto the real eigenspace W± of S. This is positive definite on W±, so τ+(D) > 0 and τ−(D) > 0.

(b) Primes P of K not dividing v. Let p be the rational prime below P; p ∤ v (v is odd, so p = 2 is included). Then Z_p^v = Z_p·1 ⊕ Λ_p, because x = (Σx_i/v)·1 + (rest), so b is unimodular on Λ_p = Λ ⊗ Z_p. Moreover h takes values in O_K ⊗ Z_p on Λ_p, since h(x, y) = ((θ − 1)/√v)·b(x, y) + b(θx, y)/√v and √v is a unit at p.
 - p split (v a square in Q_p): θ has two roots θ_1 ≠ θ_2 in Z_p whose difference ±√v is a unit; the idempotents e_i = (θ − θ_j)/(θ_i − θ_j) are integral, and Λ_p = Λ_1 ⊕ Λ_2 is an orthogonal sum (θ is self-adjoint). So b restricted to Λ_i is unimodular, with determinant d_i ∈ Z_p^*. If σ_i : K → Q_p sends θ to θ_i, then σ_i(h(x, y)) = b(e_i x, e_i y), hence σ_i(D) ≡ d_i modulo squares: even valuation at both primes above p. Ranks: the trace of θ on W is 2t (trace of −A on W = the degree), which forces rank Λ_1 = rank Λ_2 = 2t.
 - p inert: O_P = Z_p[θ] is a discrete valuation ring with uniformizer p, and Λ_p is free of rank 2t over O_P. If the determinant of h in an O_P-basis were in pO_P, there would be x ∈ Λ_p ∖ pΛ_p with h(x, Λ_p) ⊂ pO_P, hence b(x, Λ_p) ⊂ pZ_p, contradicting unimodularity of b. So the valuation is even (zero in that basis).

(c) Primes P dividing v. In the Q-basis {w_a, θw_a} obtained from a K-basis (w_a) of W contained in Λ, the Gram matrix of b is Pᵀ·Diag(H, H̄)·P with P = [[I, θI], [I, θ̄I]], so its determinant is N(D)·v^(2t). On the other hand det(b|Λ) = v, because Z^v contains Z·1 ⊕ Λ with index v. Hence N(D) ≡ v modulo Q*². For p | v (ramified, a single prime P above p, and v_p(v) = 1), v_P(D) = v_p(N(D)) is odd.

(d) Conclusion. The ideal (D) equals (√v)·𝔞² for a fractional ideal 𝔞, because (√v) is the product of the ramified primes. So 𝔞² is principal; the class number being odd, 𝔞 = (α) is principal and D = ε√v·α² with ε a unit. By (a), ε√v is positive under both embeddings, so τ+(ε) > 0 and τ−(ε) < 0, that is N(ε) = −1. Two units of norm −1 that are positive under τ+ differ by a totally positive unit; the units are ±u₀^j with N(u₀) = −1, so a totally positive unit is u₀^(2j), a square. ∎

**Lemma 4 (local computation).** Let p be an odd prime dividing t. Then v ≡ 1 mod p, p splits, θ_1 ≡ 0 and θ_2 ≡ 1 mod p, and p divides exactly one of k, k − 1 (because t = k(k−1)/2). Let i be the index with m_i = k − θ_i ≡ 0 mod p (i = 1 if p | k, i = 2 if p | k − 1); the other m_j is a unit and v_p(m_i) = v_p(t) =: e. Let U_1, U_2 be the unimodular lattices (Λ_i, b), of rank n = 2t and determinants d_1, d_2. Over Z_p,

 b_W ≅ U_1 ⊕ U_2, M_W ≅ m_1U_1 ⊕ m_2U_2.

m_jU_j is unimodular of the same rank and, the rank being even, the same determinant modulo squares as U_j, so m_jU_j ≅ U_j (unimodular lattices over Z_p, p odd, are classified by rank and determinant). By Witt cancellation, M_W ≅ b_W over Q_p ⇔ m_iU_i ≅ U_i over Q_p.

If e is even this holds. If e is odd, m_i = p·ω·(square) with ω a unit, and U_i ≅ ⟨1, …, 1, d_i⟩. The determinants agree (n even). The Hasse invariant (product of Hilbert symbols (a_r, a_s)_p over r < s) of U_i is 1; that of ⟨pω, …, pω, pωd_i⟩ is

 (pω, pω)^C(n−1,2) · (pω, pωd_i)^(n−1) = (−1 | p)^C(n,2) · (d_i | p) = (−1 | p)^t · (d_i | p),

because (pω, pω)_p = (pω, −1)_p = (−1 | p), (pω, d_i)_p = (d_i | p), n − 1 is odd, and C(2t, 2) = t(2t − 1) ≡ t mod 2.

Hence M_W ≅ b_W over Q_p ⇔ (d_i | p) = (−1 | p)^t.

By Lemma 3 and its part (b), d_i ≡ σ_i(u√v) modulo squares, and σ_i(√v) = 2θ_i − 1 ≡ −1 (i = 1) or +1 (i = 2) mod p. With u = (a + b√v)/2:

- p | k: d_1 ≡ −(a − b)/2, and the condition is ((a − b)/2 | p) = (−1 | p)^(t+1);
- p | k − 1: d_2 ≡ (a + b)/2, and the condition is ((a + b)/2 | p) = (−1 | p)^t. ∎

Lemmas 1 to 4 give Theorem 2.

Complement (independence of the graph at every prime). For odd p not dividing kt, M is integral with unit determinant at p, hence unimodular over Z_p with Hasse invariant 1. For odd p dividing kt, p divides t, and Lemma 4 gives the invariant in terms of (v, k) only. At infinity the form is positive definite. At p = 2 the invariant is then fixed by the product formula for Hilbert symbols. The determinant k²t^(2t) does not depend on the graph. So the rational class of kI + A depends only on (v, k). Theorem 1 does not use this complement.

**Proof of Theorem 1.**

- v = 41, k = 5, t = 10. 41 is prime. Class number of Q(√41): the Minkowski bound is √41/2 < 4; 2 = N((7 + √41)/2), since (49 − 41)/4 = 2, so the primes above 2 are principal; 3 is inert (41 ≡ 2 mod 3); hence h = 1. Unit: u = 32 + 5√41, that is a = 64, b = 10, N(u) = 1024 − 1025 = −1. The prime p = 5 divides k and v_5(10) = 1. (a − b)/2 = 27 ≡ 2 mod 5 and (2 | 5) = −1. Right-hand side: (−1 | 5)^11 = 1. The condition fails. ∎
- v = 61, k = 6, t = 15. 61 is prime. Minkowski bound √61/2 < 4; 2 is inert (61 ≡ 5 mod 8); N((7 + √61)/2) = (49 − 61)/4 = −3, so the primes above 3 are principal; hence h = 1. Unit: u = (39 + 5√61)/2, N(u) = (1521 − 1525)/4 = −1. The prime p = 3 divides k and v_3(15) = 1: (a − b)/2 = 17 ≡ 2 mod 3 and (2 | 3) = −1; right-hand side (−1 | 3)^16 = 1. The condition fails. (It also fails at p = 5 | k − 1: (a + b)/2 = 22 ≡ 2, (2 | 5) = −1, right-hand side (−1 | 5)^15 = 1.) ∎

## 3. Computer checks

- `python3 criterion.py 23` (expected output: `expected-criterion.txt`): the criterion for prime v and k ≤ 23. Passing: k = 2, 3, 8, 10, 18 (v = 5, 13, 113, 181, 613). Excluded: k = 5, 6, 13, 15, 20, 23 (v = 41, 61, 313, 421, 761, 1013).
- `python3 paley.py` (expected output: `expected-paley.txt`, about two minutes): direct computation, in exact arithmetic, of the Hasse invariants of kI + A for the Paley graph on v = 5, 13, 41, 61, 113, 181, 313 vertices. Same verdicts as the criterion and the same failing primes (5 for v = 41; 3 and 5 for v = 61; 13 for v = 313). The two computations are independent: one goes through the theory, the other diagonalizes the matrix.
- Consistency with known cases: k = 2 (the pentagon) and k = 3 (the cyclic (13_3) configuration) exist and pass.

## 4. What this depends on

- Classical theorems used without proof: the easy direction of Hasse–Minkowski (congruence over Q implies congruence over every Q_p), Witt cancellation, the classification of unimodular lattices over Z_p (p odd) by rank and determinant, the formulas for the Hilbert symbol, the Minkowski bound, Dirichlet's unit theorem.
- For a general prime v (the rows k ≥ 13 of the script): "the class number of Q(√p) is odd for a prime p ≡ 1 mod 4" (genus theory). The two cases of Theorem 1 do not depend on it (h = 1 is checked by hand above).

## 5. Weakest point

Lemma 3, parts (c) and (d): the passage from local valuations to D ≡ u√v. If D could differ from u√v by a non-square rational factor, the condition would depend on the graph. The Paley check tests one graph per v. As a separate numerical test, a reviewer computed D exactly for 47 non-Paley conference graphs on 41 vertices and 4 on 37 vertices: D/(u√v) was a square of K in every case, and kI + A had the Paley invariants. No non-Paley conference graph on 61 vertices was available.

## 6. Not covered

v = 85 (k = 7) and v = 145 (k = 9): even class number, no conclusion. v = 113 and v = 181 pass the condition, so (113_8; 27, 28) and (181_10; 44, 45) stay open. v = 25 is a square and outside the theorem (that entry was already settled by the authors).

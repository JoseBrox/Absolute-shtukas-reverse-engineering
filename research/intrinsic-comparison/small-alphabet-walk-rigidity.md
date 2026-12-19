# BOL-GAP-002 — Sharp finite rigidity for four and five actual increments

**One scoped family for review.** On CP121-A's unit-increment walk, with at most K distinct actual vectors, the longest walk with β<1 has lengths **3, 6, 9** for K=3,4,5 respectively. Thus the finite rigidity thresholds are m(3)=4, m(4)=7 and m(5)=10, in the notation of [CP121-A §2](ulam-second-audit.md). These are alphabet-size bounds, with no hypothesis on a permutation orbit or ambient dimension. They are not a new exclusion theorem for all finite-dimensional Gaussian fibres, and do not resolve general m(K). Main base `d87240418783e88b9149fd205e5082bf3eb949d0`. [BigInt verifier](../../computations/check_small_alphabet_walk_rigidity.js).

## Model and certification rules

Write x_j for the sum of the first j increments and require x_j·v_j=jβ for each next unit increment v_j (zero-based). Unit length gives ||x_j||²=βj²+(1−β)j. Cauchy–Schwarz at the first two steps gives β≤1 for walks of length at least two. To rule out β<1, put A=(G−β11ᵀ)/(1−β), where G is the actual Gram matrix. Then A is symmetric, has diagonal 1, and all off-diagonal entries are strictly less than 1: a pair with inner product 1 is the same unit vector and has the same alphabet letter. For each prefix count n and next letter i the exact linear equation is (A n)_i=0. For every integer c with sum zero, cᵀAc≥0; if equality holds, Gc=0 by positive semidefiniteness, hence Ac=0. These are sound necessary tests, not a way to infer realizability of a surviving affine linear system.

Two additional general forbidden patterns follow directly. Adjacent equal steps force β=1. For a substring aba starting at time t, the three prefix equations give a·b=2β−1. For u=(a+b)/2, this yields ||u||²=β and x_t·u=tβ+(1−β)/2. The norm identity then forces ||x_t−tu||²=0, contradicting the latter dot product. Likewise two consecutive equal-length nonempty blocks with the same vector sum are impossible: if their length is r and each average is u, the second difference of squared prefix norms at t,t+r,t+2r first gives ||u||²=β, and the first difference gives the same incompatible dot product. In particular an abelian square of letters is forbidden. The published exhaustive verifier does not need these latter two prunes.

## Hand upper bounds for K=3 and K=4

Relabel in order of first occurrence. The first three letters must be 012: an immediate repeat is impossible, and 010 is an aba. For the fourth letter after 012, repeating 2 immediately or 1 at distance two is impossible. Repeating 0 forces A02=−1; the step equations A01=0 and A02+A12=0 then give A12=1. Hence any length-four walk uses prefix 0123; with K=3 this already rules it out.

After 0123, parametrize the six off-diagonal entries by
```
A01=0, A02=u, A12=−u, A03=v, A13=w, A23=−v−w.
```
The fifth letter cannot be 3. If it is 2 then v+w=1; for c=(1,1,−1,−1) the quadratic vanishes but the sum of coordinates 0 and 1 of Ac is 1. Thus the fifth letter is 0 or 1. Exchanging 0 and 1 preserves the above prefix constraints, so take 0, forcing v=−1−u. A sixth letter 1 forces w=u−1 and then A23=2. A sixth letter 3 forces v=−1 and u=0, so c=(1,−2,−2,3) has cᵀAc=0 but (Ac)₀=−2. Repeating 0 is impossible. Thus the only sixth letter is 2, forcing w=2+2u and A23=−1−u. For the seventh letter, 0 requires u=−1 giving A12=1; 1 has a prefix equation whose left side is 3; 3 requires u=−1/2 giving A13=1; 2 is an immediate repeat. Therefore no length-seven walk survives.

## Exact upper bound for K=5

The verifier enumerates restricted-growth words, in which a fresh letter is always the least unused label; every walk has this form up to exact relabelling. It discards immediate repeats and inconsistent linear systems of prefix equations using integer row elimination. It rejects forced off-diagonal entries ≥1, forced negative cᵀAc, and forced zero cᵀAc with a forced nonzero coordinate of Ac. The finite test pool here uses sum-zero integer c with entries in [−3,3]. After these necessary tests, exactly 26 length-ten words survive, each with a single free parameter. For each survivor the program checks two displayed sum-zero test vectors with exact integer arithmetic: 20 yield incompatible affine bounds on that parameter. For the other six, those bounds give a closed interval. In the actual four-dimensional sum-zero basis `e_i−e_4`, the determinant of its restriction matrix is negative throughout that interval. The verifier substitutes the affine interval parameter z∈[0,1], scales by a positive integer to clear denominators, and displays the sign by checking all five degree-four Bernstein coefficients are negative. This is sound because the Bernstein basis is nonnegative with sum 1. Thus none of the 26 words is realizable; the preceding pruning does not assume the converse of any PSD test.

An independent worker used a different elimination and set of sum-zero tests, leaving 24 words at length ten, then excluded all 24 by contradictory affine PSD bounds. The construction pass used another centered-Gram determinant check. The differing survivor counts reflect different necessary prunes, not different conclusions.

## Realized lower bounds

For K=3 take three orthogonal increments, β=0. For K=4 the word 012302 uses β=3/4 and the Gram matrix 1/16 times
```
16 12  9 11
12 16 15 14
 9 15 16 11
11 14 11 16
```
Its leading principal minors before scaling are 16,112,136,73.

For K=5 the word 012302402 uses β=53/64 and the Gram matrix 1/256 times
```
256 212 179 201 201
212 256 245 234 234
179 245 256 201 201
201 234 201 256 234
201 234 201 234 256
```
Its leading principal minors before scaling are 256,20592,297176,3411353,6266348. The verifier checks these by exact determinants, as well as the prefix equations, so these are positive definite Gram matrices of actual distinct unit vectors. A worker independently supplied a different rational positive definite Gram matrix for the same nine-letter word. No fresh Lean proof is claimed.

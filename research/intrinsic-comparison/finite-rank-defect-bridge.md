# CP097-L — A finite ordinary lattice model of the released rank/defect comparison

15 December 2026. Main/D, D-016, F0.7b post-release bridge. Baseline 792481ed0bebeaab460d3ca6691317dc4722ce8b, [CP-096](../../checkpoints/CP-096-released-lean-proof-foundations-audit.md). These are independent elementary finite comparison proofs. They realize a specified collection of rank/defect/degree laws, not the full released entropy-filtration structure or an identification of absolute shtukas.

## 1. Source target and definitions

The target includes the actual local image/preimage interface M12628:w530795, the arithmetic system M32461:v746865 and the degree M33392:v622112, especially the global successive-column inequality w626813. In the actual released formula M64137:w492976/w082968 a real nonnegative matrix w is supported where the integer matrix B is nonzero, its row sums are one and its column sums are prescribed ranks/increments. Its cost is

    C(B,w) = sum_(j,i) (w_ji log |B_ji| - w_ji log w_ji).

Zero weights contribute zero, including at a zero matrix entry. This is a joint entropy-and-matrix-entry bound with one w for all primes, not a local optimization of each prime separately. M52081:w909562 proves the global bound via the limiting comparisons M58771 and compactness M09626; those exact source proof chains are not independently replayed here.

Our proposed finite realization is E=Q^d with d>=1, a full integral lattice L, and actual rational subspaces S of E^r for each finite row set of size r. For explicit real metrics take a fixed positive definite Euclidean norm on E, and the orthogonal sum on E^r. To match the nonpositive degree assertion without an extra metric term, in §3 assume L has an orthonormal Z-basis. For all finite-place assertions no metric choice is required. Put

    r(S)=dim_Q(S)/d,
    L_p(S)=(S tensor Q_p) intersection (L tensor Z_p)^r,
    L(S)=S intersection L^r.

These are saturated lattices in their ambient free modules, hence direct summands (not canonical splittings). For integral matrix B, acting on row indices with identity on E, let

    delta_p(B,S)=length_Zp(L_p(BS)/B L_p(S))/d.

The numerator is a finite-length cokernel even if B has a kernel, since B L_p(S) spans BS over Q_p. This is the ordinary-lattice analogue of the directed local relative defect in M32461. We do not equate it with every relative distance in the released completed system. Normalized length is used throughout; v_p(p)=1.

## 2. Simultaneous local laws, independence, residue Frobenius

The following statements hold on every rational subspace, without selecting a new local basis for each operation.

- L_p preserves order, direct sums and intersections exactly. For S,T in the respective source/target spaces, L_p(S intersect B^{-1}T)=L_p(S) intersect B^{-1} L_p(T). Indeed B is integral and both sides are the same set of integral vectors satisfying the rational subspace conditions.
- L_p(S+T) is the saturation of L_p(S)+L_p(T) in the ambient module. L_p(BS) is the saturation of B L_p(S). Thus the image inclusion and saturated join laws agree with the ordinary finite model of M12628. In particular multiplication of the actual local image lattice by a nonzero integer q has the valuation shift v_p(q), while the rational subspace itself is unchanged. For B=q id, delta_p(B,S)=v_p(q) r(S).
- Define red_p S as the image of L_p(S) in (L/pL)^r, extended to the algebraic closure of F_p. Saturation gives rank preservation: dim(red_p S)=dim_Q S. Order and direct sums are preserved. For integral B, Bbar(red_p S) is contained in red_p(BS). If the finite cokernel of B L_p(S) has nonzero Smith exponents a_1,...,a_t (each >=1), the rank loss divided by d is t/d <= (sum a_i)/d=delta_p(B,S). More generally use all elementary exponents, including zeros. Rank preservation does NOT imply residue preservation of intersections or joins.
- For any matrix t over the algebraic closure of F_p, dim(t red_p S)=dim(t^(p) red_p S), where t^(p) raises entries to the p-th power. Indeed red_p S is defined over F_p, and the field Frobenius gives a semilinear bijection of these image spaces. This realizes exactly the shape of the rank-Frobenius law M22030:w347031 in this finite model.

For independent sites E_1,E_2 with lattices L_1,L_2, take the actual tensor E_1 tensor E_2 and L_1 tensor L_2. If S_i is a subspace of E_i^{r_i}, the analogue of M17294:w668941 is the intersection of S_1 tensor E_2^{r_2} and E_1^{r_1} tensor S_2 in their common tensor space (regroup row labels). It is S_1 tensor S_2. The integral identity holds for the saturated lattices as well because L_i(S_i) is a direct summand of L_i^{r_i}. Hence the normalized ranks multiply exactly, and reductions and independent products commute. This constructs a genuine independent tensor operation, not a tensor encoding of unrelated scalar ranks.

## 3. Explicit degree with stronger ordinary finite-lattice row and cut bounds

Assume L has an orthonormal Z-basis. Write vol L(S) for the Euclidean covolume in S_R, with zero-dimensional volume one. Define

    D(S) = -(1/d) log vol L(S).

Then D<=0 since a primitive wedge of an integral lattice basis has a nonzero integer Pluecker coordinate and hence norm >=1. Degree is invariant under row permutations, additive on direct sums and invariant under orthogonal integral automorphisms of L. Elementary coordinate subspaces have degree zero, which is at least minus their binary rank entropy. No claim is made for all of the entropy-generated elementary objects of the release.

If g is an injective integral matrix on row spaces, its restriction g tensor id to S is injective. Let J_g(S) be its real volume expansion. The exact product formula is

    D(gS) - D(S) = sum_p log(p) delta_p(g,S) - (1/d) log J_g(S).       (L1)

Indeed the image of the primitive integral lattice has covolume J_g(S) vol L(S); its index in the saturated target lattice is the product of p^(d delta_p). Only finitely many primes contribute, for every fixed map and subspace.

If S is nonzero and g is injective, let M=max |g_ji|>=1 and n_j=#nonzero entries in row j. The singular values of g/M, repeated d times for its action on E, give

    (1/d) log J_g(S)
      <= r(S) log M + (1/2) log det(I + (g/M)(g/M)^t)
      <= r(S) log M + (1/2) sum_j log(1+n_j).                        (L2)

For the first inequality the expansion of any subspace is bounded by the product of the largest applicable singular values; after the uniform M factor, replace each singular value by max(1,sigma) and include all such factors. The last inequality is Hadamard, since each squared normalized row length is <=n_j. The zero source case is trivial (identity on the zero wedge); empty matrices can be treated separately. Combining L1 and L2 gives the released type of degree injection inequality, with half the ordinary row-sparsity loss.

For a coordinate projection pi from E^{r_1+r_2} to E^{r_1}, write A=pi S and B=ker(pi|S), viewed in the second block. The lattice sequence

    0 -> L(B) -> L(S) -> pi L(S) -> 0

is exact. Projection on the orthogonal complement of B inside S_R has volume expansion <=1. Extending an integral basis of the kernel by lifts of a basis of pi L(S) therefore gives

    vol L(S) >= vol L(B) vol(pi L(S)).

Consequently

    D(A)+D(B) >= D(S)+sum_p log(p) delta_p(pi,S).                    (L3)

This is the released type of cut estimate without the additional dimension-times-log(2) loss. The case A or B zero is included by the empty volume convention. On independent tensor products the tensor-basis Gram determinant identity gives

    D(S_1 tensor S_2) = r(S_2) D(S_1) + r(S_1) D(S_2).

Thus the elementary ordinary-lattice sector has an explicit independent degree, including a full simultaneous finite/real identity. It is not yet a comparison with the abstract degree on all entropy-generated subobjects, and it has no claim to uniqueness of the latter.

## 4. All-prime successive-column theorem with the exact released entropy cost

Let U_1,...,U_r be elementary subspaces of E that are spanned by subsets of one common integral basis of L. Take arbitrary integral column vectors v_i in Z^r, i=1,...,n, without a nonalignment restriction on v. Set

    S_0=direct sum_j U_j,       S_i=S_(i-1)+v_i E,       S_n=E^r.

Let B=[I_r | v_1 ... v_n] and prescribe the column masses

    m_j=r(U_j) (j<=r),        m_(r+i)=r(S_i)-r(S_(i-1)).

Define the actual normalized local join defect

    D_(p,i)=(1/d) length_Zp( L_p(S_i) /
                      (L_p(S_(i-1))+v_i L_p) ).

Then there exists ONE nonnegative r by (r+n) real matrix w supported on nonzero entries of B, with row sums 1 and column sums m, such that

    sum_p log(p) sum_i D_(p,i) <= C(B,w).                            (L4)

In fact the weights can be chosen rationally. The same choice bounds the sum over every subset of primes. This is a finite ordinary model of the exact mass and cost structure of w626813, including arbitrary nonaligned integral row maps. We have not used a global theorem of the released theory to prove L4.

Proof. Decompose E^r along the common basis vectors e_a, a=1,...,d. On layer a, start with the coordinate vectors in Z^r corresponding to those j for which e_a belongs to U_j. Scan v_i in the given order; add a column to the selected list precisely when it raises the rational rank of that layer. The selected r columns form a square nonsingular submatrix B_a of B, because S_n is full. A column skipped because it is already in the rational span lies in that span's saturated integral lattice at every prime, so has zero contribution to the join defect. For a selected column, the index of the group generated by the selected columns so far in its saturation increases multiplicatively by the stage index. Indeed the new column adds one independent rational line, and the index between the old primitive span plus the new column and the unsaturated old span plus the new column equals the previous index. Starting from a coordinate primitive lattice, the stage indices telescope to |det B_a|. In particular

    sum_p log(p) sum_i D_(p,i) = (1/d) sum_a log |det B_a|.

For each layer take the probability distribution on nonzero permutation terms of det B_a giving each matching probability proportional to the absolute product of its entries. Its normalizing constant P_a is the permanent of the absolute-value matrix. Let w^(a) be its row/column matching marginals, extended by zeros for the omitted columns of B. Each row has sum one and each column has sum one if selected and zero otherwise. The entropy identity for this probability distribution is

    log P_a = E log(weight of matching) + H(matching)
            <= sum_(j,i) (w^(a)_ji log |B_ji| - w^(a)_ji log w^(a)_ji).

The inequality is entropy subadditivity for the tuple of chosen column labels in the rows; it follows, for example, by nonnegativity of relative entropy against the product of the row marginals. Since |det B_a|<=P_a, averaging and concavity of -x log x prove L4 for w=(1/d) sum_a w^(a). Its column sums are exactly m: the initial memberships and the greedy rank increments on the layers give precisely those masses. Each weight is rational because the permutation products are integers. No distinct weights chosen at different primes have been glued. QED.

The result also holds if the elementary U_j split simultaneously over each local L_p, even when the local bases differ with p. Indeed their membership pattern counts are determined by the dimensions of all intersections of the U_j, via inclusion-exclusion (including the empty intersection E). Hence they are independent of p. For each pattern apply the same rational greedy procedure to the same B and take its fixed multiplicity. The local direct-sum defect formula and the same all-prime determinant argument follow. It suffices that the local coordinate splitting holds at every prime. No assertion that arbitrary simultaneously pure subobjects have this splitting.

## 5. Quantified repair for a rationally split family

Suppose now that the U_j are simultaneously coordinate in a rational basis of E, without a common integral splitting. Choose a full sublattice L0 of L generated by a scaled adapted rational basis. Denote by Lambda_i^0 and Lambda_i the saturated lattices of S_i relative to L0^r and L^r. Set

    l_(p,i)=length_Zp(Lambda_i,p / Lambda_i,p^0).

The same w as in §4 satisfies

    sum_p log(p) sum_i D_(p,i)(L)
      <= C(B,w)+(1/d) sum_p log(p)(l_(p,n)-l_(p,0))
      <= C(B,w)+(r/d) log [L:L0].                               (L5)

Proof: let Gamma_i=Lambda_(i-1)+v_i L and Gamma_i^0=Lambda_(i-1)^0+v_i L0. Work locally at any prime. The exact difference of finite indices is

    d(D_(p,i)(L)-D_(p,i)(L0))
       = l_(p,i)-length(Gamma_i/Gamma_i^0).

Since Gamma_i^0 is contained in L0^r, its intersection with Lambda_(i-1) is Lambda_(i-1)^0. Hence Lambda_(i-1)/Lambda_(i-1)^0 injects into Gamma_i/Gamma_i^0. The differences are <=l_(p,i)-l_(p,i-1). Sum and telescope; Lambda_n=L^r. Summing the finitely supported lattice index correction over primes gives the stated bound. This is an actual paid change of arithmetic lattice, not a free basis substitution. Archimedean changes of basis, if used for a metric comparison, have their own norm costs; L5 itself is a finite-only statement.

## 6. Failure of the naive unrestricted bridge

Even primitive rank-preserving individual reduction does not imply L4 for arbitrary elementary inputs in the ordinary lattice system. Take E=Q^2, L=Z^2, r=2, U_1=Q e_1 and U_2=Q(e_1+N e_2), N a positive integer. Both lattices are primitive. Add the single column v=(1,1)^t, so S_1=E^2. The index of L(S_0)+vL in Z^4 is N: the four actual integral columns have determinant of absolute value N. Thus the left side of L4 is (log N)/2.

For B=[I_2|v], masses=(1/2,1/2,1), the only admissible w has 1/2 at each of its four supported positions. Its cost is 2 log 2, regardless of N. For N>16 the claimed unrestricted inequality would fail. At any p|N the two distinct primitive lines have the same residue line, and their sum lattice has a nonzero saturation defect. In particular the elementary exact-join compatibility of the released system does not hold on these two inputs. The example is not a counterexample to the released proof. It excludes a particular naive identification of the elementary objects with all primitive lines of our finite arithmetic lattices.

The sharp qualitative lesson is that the global joint defect inequality is additional content, not a consequence of individual rank preservation or the classical degree/product formula alone. Restricting elementary objects to integrally compatible families makes the finite theorem hold; L5 quantifies the charge when a rational splitting is all one has. The open problem is a simultaneous realization of the released entropy-filtration axioms (M64137/M35644/M17294), including noncommuting generated diagrams, with the exact elementary join and joint cost properties in an asymptotic native model. A model consisting only of a finite diagonal system does not solve this.

## 7. Verification

The saved independent script computations/CP-097/check.js was executed in the JS isolate. It uses exact BigInt determinants, gcds of maximal minors, greedy layer choices, absolute permanent terms and rational marginal arithmetic. It checks 1,758 complete deterministic small cases, 4,401 coordinate layers, 5,776 stage index identities, 16,708 weighted marginal checks, 4,401 permanent bounds, 4,398 exact integer entropy-subadditivity certificates and 240 nonaligned primitive counterexamples (overlapping counters, not a proof by sampling). The finite index identities are independent arithmetic checks; the general inequalities have the proofs above. The concrete independent two-site label example E=Q^2 tensor Q^2, r=3, U_1 on labels {00,01}, U_2 on {00,10}, U_3 on {11}, and columns (2,1,1),(1,3,2),(1,1,5), has combined unnormalized saturation index 15, rank increments (2,2,1,4,3,0)/4 including the initial masses, and a single weight matrix

    (350,  0,   0, 290,  60, 0)
    (  0,350,   0,  95, 255, 0)  / 700.
    (  0,  0, 175, 315, 210, 0)

Row sums and column masses are exactly as required. See output.json. The proof does not depend on these samples or an external comparison axiom. No Lean kernel verification or new proof of any released target. No priority claim for the classical tools; the new comparison is the specific finite-model result and explicit repair for this source interface.

## Source references

- [M64137](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64137.lean)
- [M12628](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M12628.lean)
- [M32461](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M32461.lean)
- [M33392](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M33392.lean)
- [M17294](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M17294.lean)
- [M22030](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M22030.lean)
- [M52081](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M52081.lean)
- [M58771](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M58771.lean)
- [M09626](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M09626.lean)

Read via the pinned unofficial mirror; see CP096 for provenance and verification limitations. These links identify the source interfaces to which the finite mathematical model is compared, not dependencies on those released global theorems.

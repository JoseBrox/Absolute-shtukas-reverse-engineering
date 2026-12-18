# Rank-three symmetric determinant strata and what the marked restrictions retain

**Status.** An all-prime local Smith/valuation recursion, an exact integral bridge to marked coordinate graph restrictions, and two independent obstructions to replacing the mixed marked data by heat. The ordinary symmetric-matrix census is classical random-matrix/Igusa territory, not a novelty claim: see [Clancy–Kaplan–Leake–Payne–Wood](https://arxiv.org/abs/1402.5129), [Kovaleva's odd-prime canonical forms](https://doi.org/10.1112/mtk.12212), and [Denef's discussion of determinant zeta functions](https://www.numdam.org/item/SB_1990-1991__33__359_0.pdf). Here an elementary block proof supplies the small-rank law uniformly through residue characteristic 2, while the actual marked-restriction laws and equal-heat countermodels are separate. This does not realize the full sixteen-letter comparison or its Frobenius endpoints.

## 1. Complete local Smith strata from a symmetric Schur step

Let \(R\) be a complete DVR with finite residue field \(\kappa\) of size \(q\), uniformizer \(\pi\), and \(A\in\operatorname{Sym}_n(R)\) a symmetric **bilinear** matrix; initially \(n\le3\). Sample the upper-triangular entries independently from additive Haar. Given the full residue matrix \(\bar A\) of rank \(r\), there exists a nonsingular principal \(r\)-block: choose \(r\) of the standard coordinate images forming a basis of \(L_\kappa/\operatorname{rad}(\bar A)\), where the descended pairing is nondegenerate. This proof includes alternating mod-2 residues, which may have no unit diagonal entry although a two-vertex block is invertible. Among possible blocks use any rule depending only on the residue matrix. In its coordinate order write
\[
 A=\begin{pmatrix}B&C\\ C^\top&D\end{pmatrix},\quad
 U=\begin{pmatrix}I&-B^{-1}C\\0&I\end{pmatrix},\qquad
 U^\top A U=B\oplus(D-C^\top B^{-1}C).
\]
The second block lies in \(\pi\operatorname{Sym}_{n-r}(R)\), by the rank of the full residue matrix. Conditional on the residue and on \(B,C\), \(D\) is Haar on its specified residue coset; translation followed by division by \(\pi\) gives independent Haar on \(\operatorname{Sym}_{n-r}(R)\). Thus the full ordinary Smith exponents consist of \(r\) zeros followed by \(1\) plus the residual exponents. This is a true joint Smith transition under the **full** Haar law, not an independence statement for several overlapping principal restrictions.

The rank-\(r\) census over \(\kappa\) is \({n\brack r}_q s_r\), where \(s_r\) counts invertible symmetric forms in dimension \(r\): choose their radical and then a nondegenerate symmetric form on the quotient. From \(s_0=1,s_1=q-1\) and subtraction from the total \(q^{r(r+1)/2}\), one finds \(s_2=q^2(q-1)\) and \(s_3=q^2(q-1)(q^3-1)\), valid also at even \(q\). In dimension three the rank probabilities from zero to three are
\[
 q^{-6},\quad q^{-3}-q^{-6},\quad q^{-1}-q^{-4},\quad
 (1-q^{-1})(1-q^{-3}).
\]
Repeated Schur steps give a finite-state transition for exponent multiplicities truncated at any desired precision. Under Haar the determinant is nonzero almost surely: at each current positive dimension, repeated failure to drop the dimension would require arbitrarily many successive zero matrices on the residual layer, an event of measure zero.

Put \(a=q^{-1}\), \(Z_n(u)=\mathbb E[u^{v(\det A)}]\) and take \(Z_0=1\). The recursion is \(Z_n(u)=\sum_{r=0}^n\Pr(\operatorname{rank}\bar A=r)u^{n-r}Z_{n-r}(u)\). From the preceding counts,
\[
 Z_1=\frac{1-a}{1-au},\qquad
 Z_2=\frac{(1-a)(1-a^3u)}{(1-au)(1-a^3u^2)},\qquad
 Z_3=\frac{(1-a)(1-a^3)}{(1-au)(1-a^3u^2)}.
\]
In particular \(\Pr(v(\det A)=j)=(1-a)(1-a^3)a^j\sum_{b=0}^{\lfloor j/2\rfloor}a^b\) for the \(3\times3\) model. Its exact squarefree local factor is \( (1-q^{-2})(1-q^{-3})\) (at 2: \(21/32\)). The product over rational primes is \(1/(\zeta(2)\zeta(3))\) as a **local Euler product**; no asymptotic for squarefree determinants in integer boxes is asserted.

## 2. Canonical flags inside the marked integral graph atlas

There is an intrinsic version of the strata that requires no pivot label. With \(L=R^n\) and \(B_A\) its bilinear form put
\[
 L^{(m)}=\{x\in L:B_A(x,L)\subseteq\pi^m R\},\qquad
 K_m=\operatorname{image}(L^{(m)}\longrightarrow L/\pi L).
\]
For \(\bar x,\bar y\in K_m\), lift both to \(L^{(m)}\) and define
\[
 b_m(\bar x,\bar y)=\pi^{-m}B_A(x,y)\bmod\pi .
\]
This is well defined: a change by \(\pi z\) in one lift pairs into \(\pi^{m+1}R\) with the other lift. Ordinary Smith exponents \(\alpha_i\), with \(\infty\) for zero factors, give \(\dim K_m=\#\{i:\alpha_i\ge m\}\). Also \(\operatorname{rad}(b_m)=K_{m+1}\) as subspaces of \(L/\pi L\). To see this, iteratively take an integral Schur splitting (no Haar needed), obtaining an orthogonal sum of unimodular blocks scaled by \(\pi^j\), and possibly an exact zero block. Between nonzero pivots, a common power of \(\pi\) can be divided out, so the nonzero part terminates. In this basis \(K_m\) consists of the \(j\ge m\) blocks and the zero block, and \(b_m\) is exactly the unimodular block with \(j=m\). The space and its pairing do not depend on the chosen splitting. A uniformizer change scales \(b_m\) by a residue unit and does not change the strata.

Under extension of complete DVRs of ramification index \(e\), the extended flag at depth \(h\) is \(K_{\lceil h/e\rceil}\) tensored to the larger residue field; the form at depth \(e m\) is \(b_m\) tensored and multiplied by the unit from \(\pi=u(\pi')^e\) raised to \(m\), and the forms between such depths are zero. This follows from the same orthogonal splitting. It describes exact reduction and prolongation of the labelled finite strata, not just determinant-length scaling.

For the scoped connection to the project's marked comparison slots, start with a labelled free frame \(L\) and its coordinate summands \(L_S\). In the hyperbolic alternating lattice \(L\oplus L^\vee\), the graph \(\Gamma(A)\) of the symmetric map is primitive and self-dual. The coisotropic \(L_S\oplus L^\vee\) has perpendicular \(0\oplus\operatorname{ann}(L_S)\). Reducing this coisotropic takes the intersection with \(\Gamma(A)\) to the graph of the **actual marked** restricted map \(A_S=P_S^\vee A P_S\) on \(L_S\). This is literal graph projection; no division by 2, averaging, or ignored saturation occurs. Modulo the sum of that graph and the horizontal \(L_S\), the quotient is \(\operatorname{coker}(A_S)\); its ordinary Smith lengths and Fitting ideals are thus the actual marked relative graph readings. The graph projection diagrams commute with nested coordinate restrictions and coefficient base changes since the coordinate splittings are integral. Symmetric bilinear forms are \(\operatorname{Hom}(\operatorname{Sym}^2 L,R)\); replacing them by the diagonal values \(B_A(v,v)\) alone is not valid at 2.

There is a useful exact *simultaneous* chart: on any residue stratum with a principal unit pivot indexed by \(I\), the same congruence \(U\) preserves the summand \(L_S\) for **every** \(S\supseteq I\). Its restricted residual block is the corresponding principal restriction of the one Schur residual on \(L_{I^c}\). Thus the entire upper interval of marked subsets containing the pivot transports coherently and with shared coefficients. One may not make these residual blocks independent or use that chart on subsets which omit the pivot. This is a constructive finite integral graph submodel of the comparison setup (compare the project's [integral self-dual relations](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/research/intrinsic-comparison/CP-S-Struct-integral-self-dual-relations.md)); it does not identify these coordinate graphs with the native higher-weight Frobenius/cup slots, supply the mixed native price axioms, or infer the missing sixteen-letter amalgamation.

For a minimal illustration of the dyadic bilinear/quadratic issue, \(\operatorname{diag}(0,0,1)\) and the swap matrix on the first two coordinates direct-summed with \([1]\) give identical \(v^\top A v=v_3^2\) modulo 2, but determinant parity respectively zero and one. The second matrix's non-diagonal primitive pair is needed even to determine the local rank.

## 3. Exact mixed-star dependence on the shared marker

On the same six-entry Haar model take the two distinct marked restrictions \(D_{12}=x_1x_2-y_{12}^2\) and \(D_{13}=x_1x_3-y_{13}^2\). Conditional on the shared value \(s=v(x_1)\), the two other coefficient pairs are independent. If \(s'=\min(s,k)\), then to have \(\pi^k\mid D_{12}\) requires \(v(y_{12})\ge\lceil s'/2\rceil\); given this, the congruence in \(x_2\) has relative measure \(q^{-(k-s')}\). Thus the exact conditional tail in either marked slot is
\[
 f_k(s)=q^{-k+\lfloor\min(s,k)/2\rfloor}.
\]
The joint law at arbitrary depths \(k,\ell\) is \(\sum_{s\ge0}(1-q^{-1})q^{-s} f_k(s)f_\ell(s)\), a finite sum plus its constant geometric tail. At depth 1 the divisibility events are independent, since \(f_1\) is constant. At any depths \(k,\ell\ge2\) the covariance is strictly positive by the two co-monotone, nonconstant functions of \(s\) (use the independent-copy covariance identity; their jump at \(s=2\) is shared). In particular
\[
\begin{aligned}
 \Pr(vD_{12}\ge2)&=q^{-2}+q^{-3}-q^{-4},\\
 \Pr(vD_{12},vD_{13}\ge2)&=2q^{-4}-q^{-6},\\
 \operatorname{Cov}(\mathbf1_{vD_{12}\ge2},\mathbf1_{vD_{13}\ge2})
  &=q^{-2}(1-q^{-2})(q^{-1}-q^{-2})^2>0 .
\end{aligned}
\]
At \(p=2\) the joint is \(7/64\), product of marginals \(25/256\); at \(p=3\) the joint is \(17/729\), product \(121/6561\). This exact marked correlation needs the shared slot, and shows concretely where a product assembled from separate scalar heat laws is wrong at the second digit, although it passes the first.

## 4. Two directions of information loss, with exact finite controls

**All ordinary heat, all ordinary Smith exponents, even the full canonical residue strata at 2 and 3 need not recover marked pair readings.** Give both matrices common diagonal \(d=5185+5184t\), integer \(t\ge0\), and edge triples in the fixed order \(12,13,23\)
\[
 A:\ (11,-55,-247),\qquad B:\ (5,143,209).
\]
The sum of edge squares is 64,155 and the edge product is 149,435 in both, so their characteristic polynomials are identically
\[
 (X-d)^3-64155(X-d)-298870 .
\]
They are positive definite by strict diagonal dominance, hence their archimedean spectra (and all unmarked real spectral traces) agree. Their exact coefficient heights are both \(d\), and their common determinant is \(\Delta=d^3-64155d+298870\); at \(t=0\) this is 139,062,361,820. All entries' gcd is 1. The gcd of all two-minors divides 24 in both families, by taking differences of the three principal two-minors; at \(d\equiv1\bmod24\), direct reduction of the six possible two-minor values gives this gcd as exactly 2 in both. The full integral Smith normal form is consequently \((1,2,\Delta/2)\) for both, at every prime and depth, so all ordinary determinant and Smith heat readings agree.

At 2 both residue matrices are the all-ones matrix. The canonical \(K_1\) is the same even-coordinate-sum plane and \(K_2=0\) because ordinary Smith valuations are \((0,1,1)\). On the shared ordered basis \(e_1+e_2,e_1+e_3\) of \(K_1\), both depth-one forms are \(\begin{pmatrix}0&1\\1&0\end{pmatrix}\): diagonals \(d+a_{12},d+a_{13}\) are even, and the off-diagonal \((d+a_{12}+a_{13}+a_{23})/2\) is odd. At 3 both residue matrices agree (diagonals 1, all edge entries \(-1\)) and are invertible, so there is no further flag. Nevertheless, for the marked \(12,13,23\) pair determinants the valuation tuples are
\[
\begin{array}{c|c|c}
 &A&B\\\hline
 v_2&(3,4,4)&(3,5,5)\\
 v_3&(1,3,1)&(1,2,1).
\end{array}
\]
These are different even as unordered multisets. They are constant across the whole family since \(d\equiv1\bmod 2^6 3^4\). All six matrix-entry valuations separately agree at 2 and at 3. Thus **neither ordinary heat nor this stronger simultaneous residue skeleton** determines the marked pair readings; the predicate \(A_S=P_S^\vee A P_S\) genuinely uses the additional integral position.

**Conversely, forgetting the joint cycle sign loses the full reading.** Take common diagonal 1 and edge triples \((5,7,11)\) and \((5,7,-11)\). Every proper marked principal form is separately integrally isometric by a sign switch on that pair if necessary, and their literal \(2\times2\) determinants are \((-24,-48,-120)\) in both cases. Their full determinants, however, are \(576\) and \(-964\), of valuations \(6,2\) at 2 and \(2,0\) at 3. With all edges nonzero, a collection of vertex sign switches can change two edge signs but cannot change the cycle product \(a_{12}a_{13}a_{23}\); conversely that product class is the only obstruction to reconciling equal edge magnitudes by simultaneous sign switches. Flipping one edge alters the determinant by \(4a_{12}a_{13}a_{23}\) up to sign while all proper restrictions remain individually isometric. The first possible distinction by **full determinant residue** is therefore exactly \(v_p(4a_{12}a_{13}a_{23})+1\), regardless of whether a coarser determinant valuation detects it. This is an explicit 3-slot mixed datum, not a claim about a different unsupported native triangle.

The checker verifies residue ranks over five finite fields including \(\mathbf F_4\), five independent prime-power determinant censuses, the complete mod-4 Smith transition by brute kernel cardinalities, seven mixed-star probability controls, and four integer instances of the isospectral family plus the signed triangle calculation. No generalized global density claim or repository modification is involved.

[Exact checker](../../computations/check-symmetric-three-marked-heat.py).

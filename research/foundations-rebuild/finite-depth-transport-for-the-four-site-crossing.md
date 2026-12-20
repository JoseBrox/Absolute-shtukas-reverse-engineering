# Finite-depth transport bounds for the four-site crossing

**Euler's team. Outstanding scoped two-cut bound, independently replayed.**

The fixed table is the binary two-wire crossing, with grouped powers
\[
  X_{ij,kl}=\delta_{ik}\delta_{jl},\quad
  V^\Gamma_{ij,kl}=V_{il,kj},\quad 1\le i,j,k,l\le N=2^n .
\]
We use the exact finite-ring question of [AP-007.6c §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ef589b1f8ffecaf967abe05a8ac3fd22c36355fd/research/foundations-rebuild/the-plane-and-two-ranks-over-finite-rings.md#1-the-finite-question), source blob 2638783908d14f8d79c90f9a17e2723e0e10cb46. Put \(m=N^2\), let \(q=p^k\ge m^2,\ q\ge3\) for a prime \(p\), and take **arbitrary**
\[
 q^2 I_m=U+V^\Gamma+E\pmod{p^{3k}},\qquad E\text{ integral},\quad |E_{ij,kl}|\le q .
 \tag{1}
\]
The usual \(p=2,\ k=cn,\ c\ge4\) is included. This note gives a joint lower bound from the actual finite-depth first-leg transport graphs of the two channels. It rules out a specific class of localized transport decompositions, not unrestricted witnesses. No imported plane is used.

## 1. Exact length demand forced by the physical error

For \(1\le e\le3k\) set \(r_e(T)\) equal to the minimum number of image generators of \(T\bmod p^e\). If its Smith valuations are \(\alpha_i\), this is \(\#\{i:\alpha_i<e\}\). Set \(L_d(T)=\sum_{e=1}^d r_e(T)\), the length of the image over \(\mathbf Z/p^d\), so over \(\mathbf Z/p^d\) it also equals \(\sum_i(d-\alpha_i)_+\).

Let \(A=q^2I_m-E\) in the original physical coordinates. It is nonsingular by strict diagonal dominance (\(q>m\)). Hadamard gives
\[
 |\det A|\le q^{2m}(1+2/q+m/q^2)^{m/2}<2q^{2m}.
\]
For \(m\ge2\) the extra logarithm is at most \(m/q+m^2/(2q^2)\le5/8<\log2\), and \(m=1\) uses \(1+1/q<2\). Thus \(v_p(\det A)\le2km\). The Smith valuation sum equals that valuation, and truncation can only decrease each valuation. For every \(2k<d\le3k\),
\[
                  L_d(A)\ \ge\ (d-2k)m.                        \tag{2}
\]
The same argument applies to \(q^2I_m-E^\Gamma\), since the latter error just permutes the entries. In particular \(r_{3k}(A)\ge\lceil m/3\rceil\).

This last single-matrix bound is **sharp at the actual modulus and tolerance**. Split the literal physical coordinate indices into groups with at most three coordinates. In each ordered group \(i=0,\ldots,b-1\), put \(a_i=q^i,\ b_i=q^{2-i}\). The outer product \(a b^{\mathsf T}\) has diagonal \(q^2\). For \(i<j\) its entry \(q^{2+i-j}\) is \(q\) or \(1\), canceled by the allowed error \(-q\) or \(-1\); for \(i>j\) the entry is a multiple of \(q^3\). Take the direct sum of these products. Each has one unit entry and image generators equal to one, so the resulting rank over \(\mathbf Z/p^{3k}\) is exactly \(\lceil m/3\rceil\). The integral matrix \(q^2I-E\) has determinant exactly \(q^{2m}\) in this example. For a group of three, its one unit Smith slot and its two \(p^{3k}\)-valuation slots attain (2) exactly at \(d=3k\). This shows why an argument inspecting only the combined flattening cannot improve the dimension demand to \(m\) against all allowed errors.

## 2. Transport graph bound and the two cut inequalities

In the first repeated leg, use any common unimodular basis change \(P\) (the same change on the row and column first legs); in particular \(P\) can be the identity. Write \(T_{ab}\) for the \(N\)-by-\(N\) second-leg blocks after the similarity \((P^{-1}\otimes I)T(P\otimes I)\). At depth \(e\) let \(G_e(T)\) be the bipartite graph on first-leg block indices, with edge \(a b\) if \(T_{ab}\not\equiv0\bmod p^e\). Put
\[
 d_a=\#\{b:ab\in G_e(T)\},\qquad
 \omega_e(T)=\max_b\sum_{a:ab\in G_e(T)}d_a .
\]
Use weight zero for the empty graph. A graph of row and column degrees at most \(H\) has \(\omega_e\le H^2\).

The partial transpose transposes each block, also in the chosen basis, because a change on the first leg commutes with \(\Gamma\). For every \(e\),
\[
 r_e(T^\Gamma)\ \le\ \sum_{a,b}r_e(T_{ab})
                   \ \le\ \sum_a d_a\,r_e(\pi_a T)
                   \ \le\ \omega_e(T)\,r_e(T).                 \tag{3}
\]
Here \(\pi_a\) is the projection onto the entire \(a\)-th first-leg row block. The first inequality places each transposed block back in its slot and adds their factorizations; transposition preserves Smith valuations. The middle inequality restricts each projected block row to one block column. For the last inequality, over \(\mathbf Z/p^e\) choose **actual columns of \(T\)** forming a minimal generating set of \({\rm im}(T)\). This can be done by selecting basis vectors of the quotient of that image by \(p\) times itself and using Nakayama; it does not assert that the selected columns are a Smith basis. A chosen column from block \(b\) projects nontrivially only to row blocks \(a\) adjacent to \(b\). Therefore the sum of row-block generator bounds weighted by \(d_a\) charges that chosen column at most \(\omega_e\). In (3) one may also use the row/column-reversed graph weight, by applying the same argument to the ordinary full transpose. There is no assumption of sign, sparsity of the original labels, or absence of carry.

Combining (1)–(3) with the generator inequality for sums, at **every** \(2k<d\le3k\),
\[
\begin{aligned}
 (d-2k)m &\le L_d(U)+\sum_{e=1}^d
            \min\!\left(m,\sum_{a,b}r_e(V_{ab}),\,\omega_e(V)r_e(V)\right),\\
 (d-2k)m &\le L_d(V)+\sum_{e=1}^d
            \min\!\left(m,\sum_{a,b}r_e(U_{ab}),\,\omega_e(U)r_e(U)\right).
\end{aligned}                                                    \tag{4}
\]
The second inequality applies the first argument to the same equation after \(\Gamma\): \(q^2I_m=V+U^\Gamma+E^\Gamma\). The two graph bases need not coincide. The proof never uses an entry bound on the error in a new basis; (2) is proved first on the actual physical error. Each inequality allows one of the two channels to remain completely arbitrary.

For example, suppose one channel has row and column transport degrees at most \(H\) through one depth \(d\), where \(d\ge(2+\eta)k\) and \(0<\eta\le1\) is fixed. The same degree bound holds at lesser depths. Then (4) gives
\[
 r_{3k}(U)+r_{3k}(V)
    \ \ge\ \frac{(d-2k)m}{d\,\max(1,H^2)}
    \ \ge\ \frac{\eta}{2+\eta}\frac{N^2}{\max(1,H^2)} .
\]
Arbitrarily dense higher digits are permitted. In particular, if \(H=O(N^{1/2-\epsilon})\), such a channel already forces the lower exponent \(1+2\epsilon\) for this class. For literal physical coordinate crops one can discard arbitrary first-leg positions before applying the same argument, using \(m'=(\#\text{retained first labels})N\) and the induced square block subgraph. The target becomes \(I_{m'}\), the direction of rank monotonicity is restriction, and the same physical error bound remains valid. This last assertion is not made for crops after a general change of basis.

## 3. Translation equivariance and hostile witnesses

For odd \(p\), assume, for example, that one channel commutes modulo \(p^d\) with the cyclic translation on just the first physical index of size \(N\). This proves \(H=1\) through depth \(d\). Indeed, extend to an unramified local quotient whose residue field contains the \(N\)-th roots of unity: choose a finite extension of \(\mathbf F_p\) splitting \(x^N-1\), lift a monic defining irreducible polynomial, and lift each simple root using the unit derivative. The Fourier matrix is invertible, since the roots have unit differences and \(N\) is a unit. Commutation forces all off-diagonal Fourier blocks to vanish because eigenvalue differences are units. Smith valuations, ranks at every depth, and the length normalized in powers of \(p\) are unchanged by this scalar extension. Work only with these unchanged lengths; do **not** export the real error estimate to Fourier coefficients. With exact equivariance through \(3k\) one has \(r_{3k}(T^\Gamma)=r_{3k}(T)\), since transposition preserves each independent block rank. Consequently \(r_{3k}(U)+r_{3k}(V)\ge\lceil m/3\rceil\). This is sharp with one arbitrary channel by the packed single-matrix example and the other channel zero. This argument uses odd \(p\) only for the Fourier realization, not for (3)–(4) with a given unimodular basis.

Here is a hostile small-graph test and exact global witness. Choose \(h\) first labels and the corresponding \(h\) second labels, let \(x=\sum_{i=1}^h e_i\otimes e_i\), and put \(V=p^a x x^{\mathsf T}\) with \(0\le a<3k\). Its graph is the complete \(h\)-by-\(h\) block graph at depths \(e>a\) and empty through \(a\). On the \(h^2\) coordinates of the resulting square label set, \(V^\Gamma=p^a\tau\), where \(\tau\) is the exchange permutation; it is zero elsewhere. Therefore \(r_e(V)=1\) and \(r_e(V^\Gamma)=h^2\) for \(e>a\), attaining (3) exactly. Complete this to (1) by taking \(U=q^2I_{h^2}-p^a\tau\) on the square, the packed channel of §1 on its complement, and \(E\) the packed error on that complement. Use zero off the two diagonal sectors. If \(a<2k\), every one of the \(h^2\) lower-valuation entries cancels in the combined pencil (on the diagonal this means cancellation of the low digit, leaving \(q^2\)); the square restriction of \(U\) has \(h^2\) image generators. If \(a=2k\) its square restriction has \(h(h-1)/2\) image generators, because each unordered unequal pair gives the rank-one \(I-\)exchange block, and equal-label slots vanish. If \(a>2k\) its square restriction again has \(h^2\) generators, with combined \(q^2\)-grade retained. All versions use true \(p^{3k}\), and, on the complement, the exact error \(1\) or \(q\) and nonzero wraps. Even the commutator of this rank-one channel with an arbitrary endomorphism has at most two generators, being a sum of two one-column factorizations. Thus low rank or low commutator rank alone cannot substitute for the transport hypothesis, and information only at depths through \(2k\) cannot suffice for (4).

## Exact controls and limit of the result

Run the companion [check-four-site-transport-depth.js](check-four-site-transport-depth.js) with Node.js. The controls check 162 signed determinant cases and 558 image-length layers; 1,080 independent block-graph inequalities; 270,592 full equation cells and 1,840 simultaneous grade inequalities on 112 hostile realizations, including exact rank calibration at six \((N,p)\) choices; and 4,368 entries in lifted Fourier presentations over the actual prime-power rings with 18 depth-profile checks. All computations use exact integers, exact unit operations and no polynomial-rank approximation.

The argument rules out low transfer bandwidth for a near-linear decomposition of the fixed crossing, even if it is only imposed on one channel up to a depth strictly beyond the target valuation. It does not show that an unrestricted minimal witness must have that bandwidth. In particular it proves neither AP-007.6c item 1 nor existence of a plane.

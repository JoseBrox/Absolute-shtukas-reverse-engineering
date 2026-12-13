# AHE41–42 — Native conductor root chain of the actual Hodge extension

CP-H09 / H-007 / F0.7b / BN-07. Main CP-086 at a8c4c53b60641be7427f438bde2c82a71be6ca76; use its [CP086-G](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a8c4c53b60641be7427f438bde2c82a71be6ca76/research/intrinsic-comparison/graded-lattice-chains.md) and CP086-B at their proved scopes. Inputs AHE1–2 (accepted rational semistable case), the DVR extension and actual stable Hodge metrics of AHE6/30/34–35, and AHE38 (short basis/trace argument accepted on CP-086's elementary audit). New results below are independent of any conditional Vojta or arithmetic-tensor theorem. They are a realization of the **pure** rank-two Hodge data and its generated tensor category, not of the original weight-four supported marked complex.

## AHE41. The two-step conductor chain

Let E/K be semistable, on the stated Hodge lattice hypotheses. Put V=H^1_dR(E/K), W the integral Hodge line, B its Hodge quotient, L the canonical dualizing de Rham lattice and U the image of the truncated ordinary lattice. Denote by I the reduced ideal of multiplicative places, and put nbar=log Norm(I)/[K:Q]. At a good place U=L; at a multiplicative place with DVR A and uniformizer pi, AHE1's actual residue calculation gives
\[
 L=A w+A f,\qquad U=A\pi w+A f,\qquad B=A b,\quad q(f)=b .
\]
Here w is minimal and f is any admissible primitive lift (not the archimedean orthogonal lift). The primitive cup trivializes W tensor B. Globally
\[
0\longrightarrow I W\longrightarrow U\longrightarrow B\longrightarrow0.
\]
At infinity give V its true positive Hodge metric, W the restricted metric, B the quotient metric, with \(\|w\|\|b\|=\pi_{\mathbb R}\) in cup-dual frames; here \(\pi_{\mathbb R}\) denotes the real constant pi, not a local uniformizer. Use h=h_F in this normalization, so \(\widehat{\deg}W=h,\ \widehat{\deg}B=-h-\log\pi_{\mathbb R},\ \widehat{\deg}L=-\log\pi_{\mathbb R}\). All degrees are normalized by the degree of the field. The minimum size S of an integral section of q is the normalized RMS norm of its difference from the orthogonal section.

At each multiplicative place use the order-two root chart of the actual reduced conductor divisor, \(A[z]/(z^2-\pi)\), with native degree of z equal to 1 mod 2. The two lattices force the periodic chain
\[
F_0=U,\qquad F_1=L,\qquad F_{j+2}=\pi^{-1}F_j.
\]
The only extra choice of category is to use root order **two** (the actual pair U,L itself does not specify a unique rational parabolic weight among all possible root orders). This chain is valid since \(\pi L\subset U\). Applying CP086-G in its genuine group-scheme form, including at a multiplicative dyadic place, gives the rank-two native module M with homogeneous basis \(z w,f\) of degrees 1,0. This is obtained from the chain, independently of the chosen local primitive lift: any two differ by \(\pi A w\). It is not a split-point evaluation. At good places use the ordinary lattice. With fixed root order the actual pure subobject W and quotient B are realized degreewise: W has coarse line \(I W\) with degree 1 locally at bad places and B is grade zero. All rational arrows preserving both lattices correspond to the integral native arrows by CP086-G. The ordinary Hodge arrows are such arrows. In particular **native integral sections of B are exactly the actual integral sections in U**, with the original Hodge metric unchanged. Local choice of generator for the divisor is just a presentation of its root chart, or use the periodic chain to avoid the choice. Glue the finite data with common generic V and actual metrics as in G4. This uses the finite root-lattice category, not a construction of the full Weil-type base. Tensor convolution, duality and unramified base change and root refinement in this category are CP086-G's natural operations on the constructed object. Exactness here is on the degreewise Hodge sequence; no general exactness of symmetric powers is presumed.

**The actual reduced base change is not an uncharged pullback.** At a multiplicative place of ramification e in a stable extension, the same old minimal Weierstrass frame remains minimal and an old admissible f remains admissible. But the new regular-model residue ideal is the *reduced* new prime, not the e-th power. Thus the old coarse lattice U pulled back sits in the newly computed U' with index length e-1. Similar indices for all symmetric powers below are explicit. This is a comparison of the actual ordinary lattices, not an identification of the root ring obtained by ramified pullback with the new Eisenstein root chart. At good places the good model lattice base changes. The AHE34 stable-model scaling at 2 must be performed first on the low-dyadic Frey family.

### Symmetric powers, determinant degree and the weight-four cup

Write \(M_k\) for the patched **degree-zero** lattice of the native symmetric power of M (at good primes just Sym^k L). Take the torsion-free symmetric algebra on the free module, not invariants of tensor permutations with a factorial inverted. In the actual local generic monomial frame \(w^i f^{k-i},\ 0\le i\le k\), the native monomial \(z^i w^i f^{k-i}\) has grade i mod 2. The invariant lattice is therefore exactly
\[
(M_k)_v=\bigoplus_{i=0}^k A\,\pi^{\lceil i/2\rceil}w^i f^{k-i}\quad(v\text{ multiplicative}).
\tag{41.1}
\]
For comparison the exponents in Sym^k U are i, and those in Sym^k L are 0. Both actual maps Sym^k U -> M_k -> Sym^k L are inclusions; their respective index lengths are \(\sum_i\lfloor i/2\rfloor,\sum_i\lceil i/2\rceil\). In weight four these lengths are 4,6; the coarse exponents are (0,1,1,2,2). For pullback of M_k as an ordinary lattice across ramification e the additional index in the new M_k is \((e-1)\sum_i\lceil i/2\rceil\). The age correction is half the number of odd i, unchanged by refinement. No large wild splitting field or split-point evaluation is used.

Use the actual quotient Hilbert metric on symmetric powers of the positive Hodge metric (over C this identifies with the symmetric subspace by orthogonal averaging). In orthogonal unit vectors W_0,V_0 the monomial \(W_0^i V_0^{k-i}\) has squared norm \(1/\binom{k}{i}\). Consequently the determinant of Sym^k L has degree
\[
 -\frac{k(k+1)}2\log\pi_{\mathbb R}+
 \frac12\sum_{i=0}^k\log\binom{k}{i}.
\]
This follows from det Sym^k(g)=(det g)^{k(k+1)/2} on any change of rank-two frame, and the displayed orthogonal metric. Thus the ordinary and corrected degrees are
\[
\begin{split}
 \widehat{\deg}M_k&=-\frac{k(k+1)}2\log\pi_{\mathbb R}
      +\frac12\sum_i\log\binom{k}{i}-\sum_i\lceil i/2\rceil\,\bar n,\\
 \deg_{\rm root}(\operatorname{Sym}^k M)&=-\frac{k(k+1)}2\log\pi_{\mathbb R}
      +\frac12\sum_i\log\binom{k}{i}-\frac{k(k+1)}4\bar n .
\end{split}
\tag{41.2}
\]
For weight four this gives respectively \(-10\log\pi_{\mathbb R}+\frac12\log96-6\bar n\) and the same expression with \(5\bar n\) instead. These degrees remember the symmetric quotient metric; using the unnormalized monomial metric would be an unjustified change. Native End and trace-free End of weight four have the CP086-G Hom index 6 at each multiplicative place, because the two grade multiplicities are 3,2. That bounded comparison is distinct from a split-point End evaluation.

The native cup on M is perfect into its **actual determinant line**, locally generated by \(z(w\wedge f)\). It is not perfect into the ordinary unit line if that twist is omitted. For the generic symmetric-power cup, the pair of complementary monomials has coefficient \((-1)^{k-i}/\binom{k}{i}\) times \((w\wedge f)^k\); this follows by averaging the tensor cup on complementary permutations. In weight four multiply by 12, the lcm of \(1,4,6,4,1\), to obtain an integral native pairing into (det M)^4. Its anti-diagonal in the native homogeneous basis has signed entries of absolute values 12,3,2,3,12; product 2592. At infinity this map is 12 times an isometry to the dual with its determinant twist, by the symmetric monomial metric. At a bad place the degree-zero pairing into the degree-zero (det M)^4, whose generator is \(\pi^2(w\wedge f)^4\), has absolute entries 12,3 pi,2,3 pi,12, since \(\lceil i/2\rceil+\lceil(4-i)/2\rceil-2=i\bmod2\). At a good place omit the two extra pi's. The exact degree-zero determinant index length is \(v(2592)+2\) at a bad place and \(v(2592)\) at a good place. The native pairing without coarse evaluation has the integral factor 2592 (and its valuation on the root chart), not a perfect symmetric self-duality at residue 2 or 3. Use the actual dual in CP086-G for a perfect duality without inverting 12. This is the one pure Hodge cup; it does not construct either original higher marked cup homotopy.

## AHE42. Actual symmetric contractions and simultaneous recovery of the Hodge splitting

Let \(S_k\) be the actual minimum normalized RMS norm of the difference from the orthogonal section of \(q^{[k]}:M_k\to B^k\), for integral primitive sections. The line quotient is grade zero, and this section is equivalent to a native integral section. The image of f^k is b^k at every finite place; the orthogonal section at infinity is the k-th power of the orthogonal section of q, since all other orthogonal Hodge monomials belong to the kernel. Integral sections exist by projectivity. The affine lattice of their differences is discrete in the normalized Minkowski metric; the minimum exists, also when the size is zero.

There is a canonical integral native map
\[
 D_k:\operatorname{Sym}^k M\longrightarrow M\otimes B^{k-1},
\quad v_1\cdots v_k\longmapsto
 \sum_{j=1}^k v_j\otimes\prod_{\ell\ne j}q(v_\ell).
\tag{42.1}
\]
It is the symmetric algebra coproduct followed by the actual quotient, well defined on symmetric coinvariants, without division by k or k!. It respects the local grading and convolution and commutes with the stipulated base changes; globally its degree-zero map lands in \(U\otimes B^{k-1}\), since B is grade zero. The quotient of D_k is k times q^{[k]}. At infinity on the kernel of q^{[k]} its operator norm is exactly sqrt(k): in the orthogonal monomial basis only the first Hodge component \(W_0 V_0^{k-1}\) survives, with coefficient one, and squared norm of that source monomial is 1/k. Its value on the orthogonal section is k times the orthogonal section of q.

For any actual integral sections \(T_3,T_4\), untwist D_3(T_3),D_4(T_4) by their line factors. Then D_4(T_4)-D_3(T_3) is an actual section of U, since its quotient is 4-3=1. The error from the true Hodge section is bounded by the sum of the two error norms, at each embedding and in normalized RMS. In particular
\[
 \boxed{ S\le 2 S_4+\sqrt3 S_3. }\tag{42.2}
\]
This uses a genuine integral simultaneous comparison rather than pretending that a first derivative divided by 4 is always integral, especially at 2. Conversely for any integral splitting of U with embedding defects y_sigma its pure k-th power has actual error squared \((1+|y_\sigma|^2)^k-1\). With d=[K:Q], the minimizing original section satisfies \(|y_\sigma|\le\sqrt d S\), so
\[
 S_k\le\sqrt{k}(1+d S^2)^{(k-1)/2}S .\tag{42.3}
\]
Together these give \(\max(S_3,S_4)\asymp S\) when the degree and S are bounded, with explicit constants. In particular this holds on the critical deficit family in the ten fixed stable fields of AHE34 (AHE35's upper bound on S there), and the rational semistable deficit family. The constructions are actual maps on the native Hodge coefficients, not only split-summand monotonicity of scalar invariants.

There is also an exact zero criterion for each k separately. If \(S_k=0\), D_k(T_k)/k over K gives the algebraic orthogonal section s at all embeddings, and \(T_k=s^{[k]}\) by injectivity of any embedding on the algebraic coefficients. In a local primitive frame write s=f+c w (on the generator b). The highest monomial coefficient of its k-th power is c^k. In (41.1) it must have valuation at least ceil(k/2) at a bad prime, hence c has integer valuation >=1. At a good prime it is integral, hence c integral. Therefore s belongs to U, so S=0. The converse follows by taking pure powers. This uses the actual highest coefficient and excludes loss of exact integral splitting in this native symmetric-power operation, even at small primes.

The simultaneous size equivalence does not give a new uniform lower bound for S by itself. Any proposed lower-size theorem via these native symmetric sections must prove a genuinely new arithmetic comparison on them. In particular exact tensor/dual laws, signed determinant degree or freely choosing the symmetric quotient metric do not supply a new independent exponent on the low-dyadic critical family. This is a realized pure native Hodge subtheory at root order two, with actual operations and explicit costs, not a realization of ACH's placed tensors, full VHS, higher supported mapping spectra, or original Frobenius/cup diagrams. No December comparison theorem is invoked.

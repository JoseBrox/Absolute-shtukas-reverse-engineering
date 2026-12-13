# IR77 — Independent review, repairs and strengthened estimates

**Review of the pinned IR77:** [270534f](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/270534f7fbd422b7e55f006fb1e8a28285e9fc56/research/independent/79-growing-degree.md), blob d78e9d551c859bf4b50ffc9f033f729ce50d2488. Review date 13 December 2026. **Status:** favorable scoped mathematical review of a major *conditional* advance. The independent all-lines experiment is not modified in place; this is a companion review branch. The external proofs of the December manuscripts, their full Lean formalizations, and the final unconditional Vojta/abc assertions have not been independently certified here.

## 1. What the revision repairs

The original transport argument was distributed across IR77 §§2–4 and the fixed-parameter arguments of IR52–54, IR60. This was the principal proof-completeness and presentation concern of the independent review: a fixed-number-of-variables theorem cannot simply be applied with a generator count tending to infinity. [IR77-U](79a-uniform-transport.md) supplies a standalone conditional lemma with the precise growing-variable hypotheses and proofs of the required uniform estimates.

The important changes are:

1. One common indexed refinement of all finite lists, with exact equal-fiber symbol maps, a literal common initial matrix \(P_0\), and the same coordinates for the target/helper congruences. Distinct formal symbols that evaluate equally are kept distinct. Parallel repairs are padded with identities at the target, and inverse permutations remove offsets even on unmatched copies.
2. All simulation-prime integrality and congruence conditions are proved, including the ring-changing cleared Hermite blocks. There is no requirement that the interpolation multiplier \(\tau\) be a unit at the simulation primes. The reverse cleared path is a scalar multiple of the inverse, and does not divide by that scalar there. At certificate primes we omit the finitely many bad reductions. The final central shift is the original unscaled \(y_{ij}\), not \(\tau y_{ij}\).
3. Explicit simultaneous rank and joint height estimates with constants independent of the growing generator count, field degree and root discriminant. The helper maximum is taken inside every layer height. The long coefficient expansion uses scaled monomial offsets, avoiding an extra factor of \(\log\delta_F\) in the field error.
4. The number of interpolation nodes is fixed before \(T\), with a ceiling sufficiently large for the Hermite rank proof. All needed stage lengths are products of fixed box sizes and node multiplicities \(O(T)\). Thus \(\log D\ll_{\rm instance}1+\log(2T)\) rather than an unjustified \(\log D\le H\). The choice of \(T\) can satisfy any prescribed lower bound, including the probe and size conditions; the certificate-prime limit is then taken separately for each arithmetic instance.
5. The constants controlling the final polynomial scale are chosen **after** the aperture constants. This removes the potential ambiguity in the original order of \(C_6,C_7,C_8\). The node/packet dimensions and the geometrical witness tolerance/root discriminant have separate names in the companion lemma.
6. The uniform geometric witness argument retains the fixed exceptional locus, full-column-rank probes, actual common-residue helpers and decoder, with the energy and degree bounds independent of \(k\). The proof uses the specified December witness and packet results, not the final Diophantine inequalities.

The following improvements were obtained in the earlier scoped review and are incorporated in this revision.

## 2. R77-A — quadratic generator overhead in the interpolation

Let \(u\) be the number of short generators, \(v=\lceil d^{1/u}\rceil\), \(E=1+\log(2d)+\delta_F\). The relation rectangle of separate degree \(2v+1\) has \(N=(2v+2)^u\) monomials and log evaluation bound \(O(uvE)\). The central-section argument supplies \(u\) small relations with independent gradients, each of logarithmic coefficient size \(O(uvE+\log N)\). The determinant of divided differences has \(u\) factors, with a \(\log(u!)\) cost; evaluating one tuple of variables and taking the trace add only the stated polynomial and logarithmic costs. Thus the log house of the common multiplier and the log coefficient norm of the additive lift, minus the log house of its input, are \(O((1+u)^2vE)\). Evaluating a polynomial of separate degree at most \(s\,m\), with \(m=\max(32s,u(2v+1))\), costs at most
$$
 su m\max_i h_\square(\xi_i)+u\log(1+sm)=O_s((1+u)^2vE).
$$
Hence in Q5/Q8 the original fourth-power overhead can be replaced by
$$
 K=C_K((1+u)^2vE+B).
$$
The complete construction, including the existence of the short relations and the uniform field-covering estimates, is in [IR77-U §2](79a-uniform-transport.md#2-field-presentation-and-the-improved-common-multiplier-r77-a).

This improves the polynomial prefactor, but does not change the leading asymptotic subpower exponent of the sufficient cost.

## 3. R77-B — midpoint curvature and the decoded-error comparison

Use IR77 §5's notation \(a_h=1/100\), \(G_0=2C_{\rm mask}\), \(t^2=c_3/V_0\), \(X=nB\). For each **actual decoded error array** (the activated helper stack or the difference of the activated target and the ideal tensor), place its legs at
$$
 A=(-1,0),\quad L=(0,zt),\quad M=(a_h,zt),\quad T_0=(a_h+zG_0,0),
 \qquad z=0,1,2.
$$
The three placements are of the very same array; no replacement by its rank-decomposition summands is made at the midpoint. The pinned [W] Proposition 10.1 and Corollary 10.3 allow simultaneous movement of all legs and coincident points, using one integral lift and the common residue functional for all placements. This is a conditional use of those results, not a proof of the underlying adelic functional. The reference cost is
$$
 \mathscr P(z)=
 \sqrt{1+z^2t^2}\,n\log m_-
 +a_h n\log D
 +z\sqrt{G_0^2+t^2}(n\log m_++\log D_{\rm col})
 +(1+a_h+zG_0)n\log b_{\rm pkt}.
$$

At \(z=0\) the high-discrepancy tensor is a matrix from \(L\) to \(M=T_0\), of rank at most \((Db_{\rm pkt})^n e^{-\beta\lambda X/4}\) by IR77-U (U23). Sending the input packet and symbol from \(L\) to \(A\) costs \(n\log b_{\rm pkt}+n\log m_-\), while all output operations are local at \(M\). This proves the upper bound \(\mathscr P(0)-a_h\beta\lambda X/4+o(1)\). Low-discrepancy terms were canceled with the full discrepancy before this rank split; one must not assume the separate common/individual summands have zero projection.

At \(z=2\) ordinary wire construction, followed by activation, costs at most \(\mathscr P(2)+O_s(V_0 n)+o(1)\). Indeed the excess is bounded by
$$
 2\sqrt{G_0^2+t^2}\log(r/D_{\rm col})+
 (1+a_h+2G_0)n\log(d_{\mathcal V}/b_{\rm pkt}),
$$
plus \(O_s(V_0)\) for subtraction of the ideal tensor. The uniform bound follows from the actual row-dimension and packet-ratio estimates. In particular its constant is independent of \(D_0\).

All the large terms in \(\mathscr P(z)\) except the input-symbol length are affine in \(z\). This is the decisive new idea of IR77: jointly moving \(T_0\) removes the previously large vertical-rank cost. The curvature term can also be halved, by an exact estimate. Put \(g(z)=\sqrt{1+z^2 t^2}\). Then \(g''(z)=t^2(1+z^2t^2)^{-3/2}\le t^2\), so
$$
 \frac{g(0)+g(2)}2-g(1)
 =\frac12\int_0^2(1-|z-1|)g''(z)\,dz\le t^2/2 .
$$
Since \(n\log m_-\le X\), joint convexity gives the strengthened inequality
$$
 H_p(\mathcal E;1)
 \le P_{\rm id}(t)-a_h\beta\lambda X/8+\tfrac12 t^2X+O_s(V_0n)+o(1).
$$
The original bound \(t^2X\) is valid but unnecessarily large.

For the geometry, write \(d_1=\sqrt{1+t^2}-1\), \(d_2=\sqrt{G_0^2+t^2}-G_0\); \(e_{\rm gap}=(d_1+d_2)/2\). For \(G_0\ge2,\ 0<t^2\le1\), rationalization yields \(t^2/6\le e_{\rm gap}\le t^2/2\) and \(d_1+C_{\rm mask}d_2\le5e_{\rm gap}\). Also \(|AL|+a_h-|AM|\le a_h t^2/2\le e_{\rm gap}/10\), by differentiating \(\sqrt{x^2+t^2}-x\) on \([1,1+a_h]\). Take \(c_4=a_h\beta c_1/(32C_1)\) and \(0<c_3<c_4/100\). The rank saving at the midpoint is \(4c_4 X/V_0\); the curvature error is at most \(c_3X/(2V_0)\). As \(X/V_0=C_1D_0 V_0 n\), increasing \(D_0\) after \(c_3\) absorbs all \(O_s(V_0n)\) terms, leaving the asserted \(c_4X/V_0\) saving. We have \(100e_{\rm gap}<c_4/V_0\).

The ideal word has the excess \(85e_{\rm gap}X\) in the source distinguished-position argument. The actual activated output excess is \(O_s(V_0n)\). Grouping by the tested position and equality/non-equality of the distinguished position gives \(2m_*\), not \(m_*^2\), error terms. Their cost relative to the reference is controlled by \(-c_4 X/V_0+e_{\rm gap}\log m_*+O_s(V_0)\le O_s(V_0)\) with \(m_*=\lceil e^{100X}\rceil\). Since \(e_{\rm gap}X\ge(c_3/6)C_1D_0V_0 n\), increasing the fixed \(D_0\) again yields the contradiction. The possibly \(p\)-dependent packet dimensions cancel in the common reference expression. For each fixed arithmetic instance, \(T\), all finite formats, powers and placement widths are fixed before the limit in \(p\); the external residue approximation theorem therefore requires no uniform rate across fields. The new midpoint argument is sound on these external functional inputs.

## 4. R77-C — optimal order within the current sufficient-cost template

Write \(a=2s-2\), \(L_d=1+\log(2+R)\). For the proof architecture in IR77, with the fixed positive constants in (Q2)–(Q4), \(B=C_1D_0(1+u)^a\), \(k=\lceil e^{C_3B}\rceil\), \(Q\asymp k\), \(n=Q^2\), \(X=nB\). Consequently there is \(c>0\) with
$$
 X(u)\ge c(1+u)^a\exp(c(1+u)^a),\qquad \log v\ge(\log d)/u.
$$
Choose \(C_0\) large enough that \(u>C_0 L_d^{1/a}\) implies \(X(u)\ge R^2\) for large \(R\). In the complementary range \(\log v\ge c' R/L_d^{1/a}\). Thus
$$
 \inf_{u\ge u_0}\log(v e^{C_5 X(u)})\gg R/L_d^{1/a}.
$$
Conversely choose \(u\) of order \(\eta L_d^{1/a}\), with \(\eta>0\) fixed sufficiently small and with the lower bound \(u_0\), as in IR77 §6. Then \(X\ll(1+R)^{1/3}\), \(\log v\le\log2+R/u\), and the extra polynomial factors contribute only \(O(\log(2+R))\) to the log cost. This proves matching upper order for the full sufficient-cost template divided by \(E\). All constants are fixed before \(F\); bounded degrees are absorbed into fixed constants while retaining the factor \(E\), not by bounding \(\delta_F\).

In particular a polylogarithmic field cost within this template would require \(\log v=O(\log R)\), forcing \(u\gg R/\log R\) and contradicting its exponential \(X(u)\) scale. This is an obstruction to **parameter optimization in the stated sufficient estimate**, not a lower bound for the true Vojta error or for every possible proof. A successful improvement to BN-11 needs a different transport/packet construction, for example one providing many independent arithmetic directions before building the two large alphabets, or a new estimate that avoids the present exponential packet budget.

## 5. Review of inherited transfer and external hypotheses

The all-field exceptional locus follows from the fixed-degree witness polynomial argument (IR53 §4), as expanded in IR77-U §8. The proof uses each arithmetic instance's own choice of a conjugate and arbitrarily large split certificate primes; it does not interchange a uniform residue error with the limit over fields.

The geometric transfer in IR48/49 has the correct sign on its stated inputs: principalization gives \(K_Y-\pi^*K_T\ge B\), so the contact paid by \(B\) reduces the cost. The degree-eight auxiliary field extension of IR48 has normalized root discriminant at most the old one plus a fixed constant. The same field-cost scale \(\Lambda_F\) changes by at most a fixed factor when \(d\) is multiplied by eight and \(\delta_F\) increases by a bounded amount. The coefficient of the reduced count remains one after the toroidal transfer of IR49, including at a crossing. No effective recognition of the exceptional locus follows. Changing fixed height/metric representatives in the marked-line formulation costs a bounded additive term, absorbed by \(\Lambda_F\).

The relevant external sources were checked at [0a7d702](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1): the tensor functional and residue approximation and joint convexity in [W] §§9–10; the packet/polarization inputs in §§5–7; the one-target transport, Taylor correction, distinguished-position argument and geometric witnesses in [V] §§3–5 and Appendices B–C; and the foundational [ACH] Theorem A.1(1)–(3). See [IR51](../../checkpoints/CP-IR51-december-audit.md) and [IR77-U §10](79a-uniform-transport.md#10-exact-sources-and-verification) for pinned source links. These are **explicit unverified external inputs**, not promoted proofs. This review does not certify their full proofs. The original positive-dimensional rational-variety geometric assumptions and the inherited IR48/49 transfer are retained.

**Recommendation.** The revised IR77 is a strong conditional theorem candidate. The standalone transport proof and R77-A–C give concrete verified arguments on their stated hypotheses, rather than a new asymptotic numerical experiment. Preserve the final review requirement on the external tensor and Witt machinery and on the complete inherited geometric application. The unrestricted polylogarithmic degree error, effective bounds, sharp discriminant term and actual global absolute-shtuka identification remain open. No operative assignment or proof gate is changed.

The exact finite interface tests and their limits are recorded in [CP-S04](../../checkpoints/CP-S04-IR77-uniform-transport.md).

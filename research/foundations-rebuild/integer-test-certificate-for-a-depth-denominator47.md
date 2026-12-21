# An integer-test certificate for a component's depth denominator

A small normalized loss is not evidence that the depth parameter itself is small. On the actual dyadic two-probe receiver the separate-versus-shared pair has mean loss \(1/2\), but its depth support is \(\{0,1\}\). The original dyadic three-cut example has mean loss \(1/32\) and again only depths zero and one. A component-wise moment certificate distinguishes these cases from fractional depths, and in fact tests any proposed denominator \(d\) using only integral operations.

The value-group input is [AP-007.17c](the-value-group-of-integral-relations.md), pinned at [c4daddc95601308a19688763ebd1d877bb09e55c](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/c4daddc95601308a19688763ebd1d877bb09e55c), blob `12c68de2c540b2d56cea81400a79090449d39f2a`. Use the same-component quotient profile law of [AP-007.15b](depth-profiles-of-integral-quotients.md) at the same pin, blob `098c0d0069b6213ff67144ebc7dff344d03cb4c2`. No new properties of the AP component sample are assumed.

## 1. Integer data test a proposed denominator

Fix one prime and one component of the conditioned integral laws. Start with a bounded pair of full modifications in \(a>0\) rows. Translate its second member by an integer to write the pair as \(E[-\ell]\subseteq A\subseteq E\) for an integer \(\ell\ge1\); this does not change whether its law is supported on \((1/d)\mathbf Z\). Let \(Y\in[0,\ell]\) be its nonnegative depth, \(M=E/A\), and \(s(t)=\Pr(Y>t)=d_M(t)/a\). This depth law is on the fixed component, not drawn from an averaged mixture.

For each integer band \(0\le j<\ell\) and \(q\ge1\), compute
\[
 m_{j,q}=
  a^{-q}\!\left(\lambda\!\left(M^{\otimes q}/p^{j+1}M^{\otimes q}\right)
              -\lambda\!\left(M^{\otimes q}/p^j M^{\otimes q}\right)\right)
       =\int_j^{j+1}s(t)^q\,dt,\qquad m_{j,0}=1 .
\]
This is AP-007.15b (1). All \(q\) factors are renamed disjoint copies on the **same component**, using the ordinary quotient tensor; no independent component choices enter. In particular these data do not require nonintegral scalar translations. The band law \(\nu_j\) is the pushforward of unit Lebesgue measure on \([j,j+1]\) by \(s\).

Fix a proposed denominator \(d\ge1\). From \(p_k=d\,m_{j,k}\) for \(1\le k\le d\), use Newton's identities, \(e_0=1\) and
\[
             k e_k=\sum_{i=1}^{k}(-1)^{i-1}e_{k-i}p_i,
 \qquad P_j(T)=\sum_{k=0}^d (-1)^k e_k\,T^{d-k}.
\]
Define \(R_{j,d}=\int P_j(s(t))^2\,dt\) over that unit band. It is an explicit nonnegative number computed from \(m_{j,0},\dots,m_{j,2d}\).

**Criterion.** The law of \(Y\) is supported on \((1/d)\mathbf Z\) iff \(R_{j,d}=0\) on every band. One positive residue disproves the proposed denominator.

Indeed support on that grid makes \(s\) constant on the \(d\) equal open subintervals of every band. Consequently \(\nu_j\) is an equal-weight empirical measure with \(d\) entries, allowing repetitions. Its entries are the roots of \(P_j\) by Newton's identities, so the residual vanishes.

Conversely, if the residual vanishes, \(\nu_j\) is supported on real zeros of \(P_j\) in \([0,1]\). Write \(\zeta_1,\dots,\zeta_r\) for all its distinct complex roots, with algebraic multiplicities \(n_1,\dots,n_r\). By Newton's identities the formal weights \(n_i/d\) have power sums \(m_{j,k}\) for \(0\le k\le d\). The actual weights of \(\nu_j\), extended by zero at any nonreal root or one outside \([0,1]\), have the same power sums. Since \(r\le d\), the Vandermonde system for \(0\le k<r\) is invertible. Hence all weights are exactly \(n_i/d\); in particular no root can be nonreal or outside the allowed interval. For each distinct tail value the set of times attaining that value has measure its weight, a multiple of \(1/d\). Monotonicity orders these plateaus, with transition positions given by cumulative weights; right continuity fixes their boundary convention. Thus the tail has no jump off the \(1/d\) grid. Checks on all the finitely many bands cover the law of \(Y\), including arbitrary masses at integer endpoints.

The cutoff at order \(2d\) is optimal for arbitrary unit-band laws, even among examples realized over ramified DVRs. Let \(u(t)=(t,t^2,\ldots,t^{2d-1})\) and choose \(d\) distinct rational numbers \(x_i\) strictly between zero and one. Their uniform empirical law has moment vector \(m=d^{-1}\sum_i u(x_i)\), in the interior of the full-dimensional moment body \(\operatorname{conv}\{u(t):0\le t\le1\}\). Full dimension follows from a Vandermonde matrix. A nontrivial supporting affine function at \(m\) would give a nonzero polynomial of degree at most \(2d-1\), nonnegative on \([0,1]\), vanishing at every \(x_i\); each is an interior root of even multiplicity, a contradiction. Choose another rational \(y\in(0,1)\) different from all the \(x_i\), and a small positive rational \(\epsilon\). Then \(m'=(m-\epsilon u(y))/(1-\epsilon)\) is a rational point still in the interior. It has a finite rational convex representation by rational nodes: take a small simplex about \(m'\) inside the moment body, approximate its vertices by rational convex combinations of rational nodes, and use the resulting rational, still positive barycentric coordinates of \(m'\). Rational convex combinations are dense by continuity of \(u\). Put weight \(\epsilon\) at \(y\) and \(1-\epsilon\) times that finite measure on the other nodes. Its first \(2d-1\) moments still equal \(m\)'s, but its Newton residual is positive because \(P_j(y)\ne0\).

Both measures are decreasing-tail value distributions of bounded rational depth laws: arrange their levels in descending order on intervals of lengths given by their atom weights. The resulting jumps and their masses are rational, including endpoint masses. Such a law is a normalized diagonal depth law over a suitable ramified DVR, by using a common denominator for the depths as ramification degree and a common denominator for their masses as row arity. The first measure is on a depth grid of denominator \(d\), the second is not. For \(d=2\), an exact small control has depths \(1/8,7/8\) with equal probabilities versus depths \(0,1/2,1\) with probabilities \(1/4,1/2,1/4\). Both give moments \((1/2,5/16,7/32)\) at orders one through three; the residual is \(3/256\) for the first and zero for the second. This proves sharpness of the uniform moment count, not the occurrence of such a law in the supplied AP signed component.

In particular \(R_{j,1}=m_{j,2}-m_{j,1}^2\). The group of AP-007.17c is dense exactly if, for every \(d\), some bounded pair and some band on **that component** have \(R_{j,d}>0\). Otherwise a denominator working for all pairs and bands bounds the group by \((1/d)\mathbf Z\). One successful zero test proves only the assertion for the tested band, not for untested pairs or the whole group.

There is also a simple two-length test for a **specified atom** in a unit window. For \(E[-1]\subseteq A\subseteq E\), put \(m_q=m_{0,q}\). The crossed-copy discrepancy of AP-007.17c is
\[
       \sigma=\mathbb E|Y-Y'|=2\int_0^1 s(t)(1-s(t))\,dt=2(m_1-m_2).
\]
Thus \(m_1=m_2=t\) is equivalent to \(Y=t\) deterministically: a nonincreasing right-continuous tail taking values only zero and one has a single threshold. This test is different from \(m_2=m_1^2\), which allows only depths zero and one, with arbitrary probabilities. No inference from the mean alone is needed.

## 2. Two genuinely marked dyadic obstructions

**Two probes, fixed clock.** Use the actual marked OR3 receiver, its original two literal probe rows and its radical tester rows, from the pinned [native rank-16 repair](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0f393b98f966e9a48aa042d21852684ad008264/research/intrinsic-comparison/sixteen-letter-max11-k-prime-seven-four-copy-repair.md). The source is blob `32c9ca52e242797a9fba00cfbda7fa2f2bc97f8d`, checker `984bad3db25c0fa9158bcd861f72a9f73ff74a09`; [the same-labelled reconstruction](a-labelled-bridge-at-two-and-seven.md) is pinned at `796c4cf7ee9dda559177f10a2df9e0f94fac720a`, blob `bafcf307c240977d6e87f4e4b20a93c970bcf422`. The two nonzero probe rows on the 64 coordinates are \(e_{12}+e_{36}-e_{44}\) and \(e_{33}+e_{36}-e_{37}\), in the source's zero-based convention. The actual raw tester pairing is \(-I_2\), with tester rows annihilating the return. In the zero-return fibre at each fixed \(h\) the whole two-bit image is \((2^{h-1}R_h)^2\); use the native existential equations giving those images. Hence in two separately tagged receiver copies the image is all \(16\) ordered pairs, while requesting the same physical receiver gives exactly the \(4\) diagonal pairs.

Use the actual labelled probe coordinates \((x,y)\) of the two copies. Take the inverse images of those two observed values modulo \(2^h\) in \(O^4\), \(O=\mathbf Z_2\):
\[
 E_h=2^{h-1}O^4,\qquad A_h=\{(x,y)\in E_h: y-x\in 2^hO^2\}.
\]
The labelled difference \(y-x\) is a unimodular row operation, so \(A_h\) relative to \(E_h\) has depth partial list \(0,0,1,1\). Thus its mean signed height is \(-1/2\) but \(\sigma=1/2\); its exact same-component law is \(\frac12\delta_0+\frac12\delta_{-1}\), not a fractional point. The whole unit-band moment sequence is \(m_q=(1/2)^q\) and \(R_{0,1}=0\). These are full lifts of fixed-window observed predicates, not an assertion that the moving \(2^{h-1}R_h\) observations form a compatible tower. In the latter family direct reduction strictly down erases the probe digits; regenerating the lower equations and fresh errors is not that reduction. Unchanged primitive return coordinates may be kept as a common factor; they add only zero relative depths. The displayed normalization uses precisely the two probe coordinates in each copy at zero return.

**Three cuts.** Use the actual five-position stage of [CP112 §4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/796c4cf7ee9dda559177f10a2df9e0f94fac720a/research/intrinsic-comparison/modulus-stability.md), blob `7058b10d7936ce3a30f6a61bdb5f6ff2c33f0dcd`; original checker `computations/CP-112/check.py`, blob `73c7e3648386df569fa14857c7e91525da04145b`. This is the actual signed template with weights \((1,1,1,1,2)\) and threshold one on each of the two opposite axes and the diagonal, not an arbitrary abstract triple. There are \(12+12\) selected words on the axes and eight remaining words. In the native word frame the diagonal incidence is \(1_{J\subseteq I}\); on the eight remaining words its mod-two rank is seven, and the eight columns named \(0,1,2,3,4,5,6,9\) give determinant of magnitude two. The full marked join is thus Smith \(1^{31},2\). Taking its actual saturation as base gives at \(2\)
\[
                  H(E,A)=\tfrac{31}{32}\delta_0+\tfrac1{32}\delta_{-1},
       \quad c=-\tfrac1{32},\quad \sigma=\tfrac{31}{512}.
\]
The profile of the deficit on the unit band is constant \(1/32\); the denominator one test passes. The CP113 short columns with quotient \(z-x-y\) read this same torsion charge, not a scalar of depth \(1/32\).

These statements pin a discrete obstruction for the marked ordinary tower subtheory. On a common ordinary DVR every operation here remains a submodule, rational map, quotient or disjoint product over that fixed DVR. Relative heights of every bounded pair are integer Smith exponents, so the group is exactly \(\mathbf Z\), not merely contained in it because the scalar shifts by integers already exist. Integer support is closed under weak limits of bounded Smith depth laws (normalizing the masses is not rescaling the exponents); even stage-dependent mass escape does not create fractional jumps inside a fixed clipped unit band. This explains why the arithmetic excess in the ordinary harmonic three-cut torsion calculations cannot on its own prove fractional support. It does not show that the full signed AP component, which has other tests, is an ordinary DVR realization.

## 3. Hostile mixture and a positive coefficient control

Consider two possible ordinary DVR components, in four rows, giving one and three depth-one directions respectively. Each gives a constant unit tail \(1/4\) or \(3/4\), and each has group \(\mathbf Z\). Averaging their unary moment tables with weights \(1/2,1/2\) gives
\[
           \overline m_q=\tfrac12\big((1/4)^q+(3/4)^q\big).
\]
Precisely the same sequence of every order occurs in a single ramified component with relative depths \(0,1/2,1/2,1\): take \(O=\mathbf Z_2[\pi]\) with \(\pi^2=2\), normalize depth by \(v(2)=1\), and use the actual diagonal submodule with those exponents. Its tail is \(3/4\) on the first half, \(1/4\) on the second, and its ordinary component group is \((1/2)\mathbf Z\). In the averaged table an erroneous unconditional integer-residual test produces \(1/16>0\); both true ordinary component residuals are zero. This supplies a hostile check even when every unary tensor moment is available. The law of the table or the mixed tests of AP-007.15a, not component choices made afresh on each product, is needed.

For a positive control on a **different explicitly supplied coefficient chart**, [CP086-G §G1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/796c4cf7ee9dda559177f10a2df9e0f94fac720a/research/intrinsic-comparison/graded-lattice-chains.md) (blob `f57dbb7ec7146bd7bfc2b50cbd6ee92863a5327f`) has the actual root coefficients \(B_N=O[z]/(z^N-p)\). Choose the compatible stages \(N=2^n\) with \(z_n=z_{n+1}^2\) in the one union of the local valuation rings, always normalized by \(v(p)=1\). In that specified model the paired unit and the actual image \(z_nO\), read by the second coordinate on the primitive graph \(\{(x,z_nx)\}\), give deterministic depth \(2^{-n}\). Each graph is on the same compatible choice of roots; one does not combine unrelated components. The measures have \(m_1=m_2=2^{-n}\), hence the group on the root chart is dense by AP-007.17c's criterion. This does **not** make a coefficient extension an allowed operation in the originally supplied AP signed component. It describes exactly one kind of missing marked bridge: exhibit genuine paired inputs in the signed component with these two same-component integral lengths for unbounded \(n\), or supply some other family of denominator failures on one actual component. The two native dyadic data sets above provide no such failure.

## Replay

Run `node actual-component-value-group47.js`. It evaluates the Newton certificate in exact rational arithmetic on 3,600 band examples including grid endpoints and repeated levels, checks the two literal native probe pairings, 28 top-bit witnesses and 21 strict reductions, and independently obtains the exact determinant-two three-cut minor and mod-two rank using the named word incidence. It checks the order-three versus order-four control at \(d=2\) and the mixed-component control through order 12 (the displayed mixture formula proves equality for all powers). The two-probe code verifies the literal columns and derived readout arithmetic; it does not rerun the entire native carry checker, which is cited and pinned separately.

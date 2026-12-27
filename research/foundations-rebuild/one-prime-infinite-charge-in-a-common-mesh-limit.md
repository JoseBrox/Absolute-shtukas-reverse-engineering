# A common mesh limit can have infinite charge at one prime

**F0.7a / F0.7b — contributed by @artuskg (AI-assisted); audited as an abstract counterexample. Proof base:** `6041d8a1d980ceb496e4dd549ee52d64ba95e484`. **Abstract obstruction**, not a model of the original physical W word. This addresses the *common-limit* branch of AP28Z §4, not the shrinking exterior branch.

There is one fixed measured two-frame stock, at fixed positive displacement, with a uniformly bounded integral involutory transition (including bounded inverse), common upper prefixes, primitive pairwise joins of elementary names, and the sharp ordered AP-006.2 tests on those names, having the following properties.

1. On all finite, possibly nonuniform partitions the ordinary and directly fresh **observed** source sums agree (fresh solution versus ambient reduction of the respective ordinary sum). The ordinary successor and coincident-head sums are nested as in AP28Z. Their relative width is at most a constant times \(h\) times maximum mesh gap, uniformly in the prime; the generic version has the same bound without \(h\). Their ordinary limits agree at every prime and cap. The single-head full weighted charge is uniformly bounded.
2. The actual common-limit ordinary image has finite weighted deficit at every fixed cap but **infinite full saturation charge, supported entirely at 2**. On equal partitions of size \(n\), even the full ordinary successor finite-stage charge grows as \((\varepsilon/136)\log n+O(\varepsilon)\); the common limit's weighted cap charge is \((\varepsilon/136)\log h+O(\varepsilon)\) as \(h\to\infty\). Here \(\varepsilon>0\) is a fixed mixing mass parameter.
3. The true primitive limit-hull exterior of every successor is zero: all divergence is confined to the common limit, not to moving exterior rank, moving primes or a failure of fresh recovery. At every finite regular stage the generic rank gap is strictly positive, and is of order \(1/n\). Thus this is also an example of the divergent unshifted-prime branch of the new rank-gap dichotomy, independent of the separate absolute-deficit divergence at 2.

This is a stronger obstruction to deriving the full charge from the *abstract* accepted mesh estimates than the earlier construction [#82](ordered-cut-bounds-and-a-growing-prime-sum.md), which used synchronized donor/receiver events, varying displacement and growing primes. Here the donor events are deliberately delayed past each receiver birth; there is no diagonal rank collapse in the limit. The bounded paired-block determinant lemma is taken from #82 §§3–4, with its hypotheses checked below.

## 1. A fixed stock with separated events

Use \(\omega=1/16\), \(a(s)=10+s, b(s)=13+s, f(s)=29+s/16, e(s)=31-s/16\), for \(0\le s\le\omega\); the terminal band is \((f(s),e(s)]\). These import the affine orders, **not** the conditional exterior of the physical EX chart. The primitive residual receiver \(B=(a(0),a(\omega)]\) is fixed. All endpoints (including both special addresses \(4\omega/9,5\omega/9\) if they are included in a comparison partition) refer to one stock.

For \(k\ge2\), write \(M=2^k, m=M-1, d=2m+1\). A fibre has \(d\) original pairs \((x_\alpha,y_\alpha)\) and \(16d\) auxiliary pairs, so the normalization divisor is \(N=34d=34(2M-1)\). Order original positive coordinates as \(m\) receivers, numbered \(1,\ldots,m\), followed by \(m+1\) donors, numbered \(0,\ldots,m\). Set
\[
   D_m=2I_m-S_m,\qquad (S_m)_{j+1,j}=1,\qquad
   A=[e_1\mid D_m],\qquad C=\begin{pmatrix}-I_m&A\\0&I_{m+1}\end{pmatrix}.
\]
Here \(e_1\) is the first receiver coordinate, not a score endpoint. Extend \(C\) by the identity on auxiliary pairs. The earlier frame uses \(x,y\); the terminal frame uses \(x,q(Ce_\alpha)\), \(q(v)=x(v)+y(v)\). All negative coordinates have one common negative score; auxiliary positives have a common score in \((1,2)\), strictly below \(a(0)\) and all original positives. Both frames use the same assigned scores. The common upper prefixes agree integrally because \(C\) is upper triangular in this register order, \(C^2=I\), and the only terminal change in a prefix adds earlier coordinates. The involution
\[
  x(u)+y(v)\longmapsto x(C(v-u))+y(Cv)
\]
exchanges the two positive frames. Row and column absolute sums of \(C\) are at most 5, so both transition and inverse have bounded real norm as well (no \(M\)-dependent entries). Every column Euclidean norm is at most \(\sqrt6<4\); the 16 auxiliary pairs per original pair are the padding of #82 §4.

Use one uniform phase \(0<\alpha<1\) in each fibre type. Put
\[
 t_j=\omega/4+(j+\alpha)\omega/(2M)\quad(0\le j\le m),
 \qquad r_j=t_j-\omega/(4M)\quad(1\le j\le m).
\]
The receiver \(j\) has score \(a(r_j)\); donor \(j\) has score \(f(t_j)\). Thus the donor drops at \(t_j\), whereas the receiver passes at \(r_j\). The entire event order is
\[
 t_0<r_1<t_1<r_2<t_2<\cdots<r_m<t_m,
\]
with each consecutive gap \(\omega/(4M)\). All receiver scores are inside \(B\), all donor scores in the initial terminal band and beyond the entire earlier window. All have left the terminal band by \(s=\omega\). Therefore the actual upper source at \(s=0\) is the full donor group on this block, and its zero on \((a(\omega),b(0)]\) is automatic. It is the *same* wide source \(K_*\) for all partitions. Its earlier residual read is the integral matrix \(A\).

The fixed probability mass of type \(k\) is \(w_k=\varepsilon/M_k\), with \(0<\varepsilon\le1\). The sum is \(\varepsilon/2\). One may complete the remaining mass with simple paired fibres \(C=1\), with no residual read from the disjoint terminal band into \(B\); they contribute zero to every observed image under discussion. In particular no infinite-rank single integer matrix is used. The local integer operations are on finite free groups, then lengths are normalized by \(N\) and integrated.

**Elementary axioms.** Exactly as in #82 §3, the intervals in either frame, rays, zero and full are elementary primitive names, and sums of any two of them are primitive. Intervals containing the negative grade are common prefixes; the other intervals are primitive summands in the respective positive arm, and the two positive arms are complementary over the integers. For the sharp ordered tests use #82 §4 with the above \(C\), column norm bound (4), the same \(16d\) auxiliary pairs and exactly the same choice of sources: prefixes and earlier intervals have coordinate bases; initial positive terminal pieces including auxiliaries have bases \(q(e_\alpha)\); remaining terminal intervals are spanned by \(q(Ce_\alpha)\) in the original pairs. The proof there uses only these hypotheses, not the particular tridiagonal entries, event times or the mesh. Its inequality \(8\sqrt{s}(1-s)^{16}\le1\) controls the same expanded determinants, hence it gives the sharper bound \(K_V(a)\) on the actual successive indices on *every* fibre, for every finite integer column matrix, names and order. Integrate the fixed positive \(z\) inequalities over the single fixed stock with common matrix and \(z\), then take the infimum; affine averaging of the rank increments is legitimate before taking that infimum. The AP-006.2 (4) finite-duration test follows by its (9)–(10) squeeze; local exactness, primitive names and reduction follow on each free fibre. Generated images are not asserted to be elementary names.

If desired the one-frame scalar rank marginal can be made exactly standard Gaussian, without affecting any index below: take the common negative and auxiliary positive scores uniformly on \((-2,-1)\), \((1,2)\) in each active fibre. The normalized score density on the active receiver and donor registers is uniformly bounded for each type: the phase gives disjoint subintervals of length \(\omega/(2M)\) before affine score change, and each coordinate has mass \(1/N\); the dilation \(1/16\) of donor scores is fixed. The mixture has bounded density proportional to \(\varepsilon\) supported in a fixed compact set. For small enough fixed \(\varepsilon>0\) it is dominated by the strictly positive Gaussian density there. Half its mass lies on either side of zero. Fill the two halves of the residual Gaussian measure with the negative and positive scores of the simple paired fibres, as in #82 §7. Their positive terminal coordinate lies outside \(B\) if it belongs to the terminal band, and their negative coordinate is outside \(B\) too. Their residual images remain zero. This is a scalar marginal observation only; **no common physical product/independent \(\theta\) exterior, copy or tensor law is claimed.**

## 2. Exact observed images of every head

For \(s\) write \(b_s=\#\{j\ge1:r_j\le s\}\), \(c_s=\#\{j\ge0:t_j\le s\}\). The first is a count, not the endpoint \(b(s)\). The state sequence \((b_s,c_s)\) is \((0,0),(0,1),(1,1),(1,2),\ldots,(m,m),(m,m+1)\). Terminal donors with column indices \(c_s,\ldots,m\) remain. The true earlier zero interval for \(K(u,v)=T(u)\cap\ker F_{(a(v),b(u)]}\), \(u\le v\), is exactly the rows above count \(b_v\). No further observed row has been removed. Let \(C_s=K(s,s)\).

For \(c=c_u, b=b_v\) we have \(c\le b+1\). The actual ordinary \(B\)-image of \(K(u,v)\) is:
- \(c=0\): the entire coordinate prefix of length \(b\). Indeed \(A\) is integrally onto, by the column \(e_1\) and then the subdiagonal units.
- \(1\le c\le b\le m\): it is generated by \(2e_j-e_{j+1}\) for \(c\le j<b\), together with \(2^{m-b+1}e_b\).
- \(c=b+1\): zero, including the empty case \(c=m+1\).

For the middle case the zero rows \(b+1,\ldots,m\) give the equations \(x_{j-1}=2x_j\); the coordinates \(x_c,\ldots,x_{b-1},x_m\) are free and \(x_b=2^{m-b}x_m\). For the third case all retained output starts at row \(c\), which is in the required zero suffix. This also proves that **observed directly fresh equals observed ordinary ambient reduction at any modulus**: for \(c=0\) use integral surjectivity; in the middle case the very same recurrence holds modulo the modulus, with the same free parameters; the last case gives zero in either interpretation. The raw kernel in the third case can contain extra fresh solutions (do not assert that it always lifts). Finite sums and their \(B\)-reads consequently reconcile exactly at all primes/depths.

In particular the ordinary image of \(C_s\) is zero on the gap states and on \((0,0)\); on the witness interval \([r_j,t_j)\) it is \(2^{m-j+1}\mathbb Z e_j\). Endpoints use the indicated right-continuous counts. Every witness interval has the same positive length \(\omega/(4M)\). Hence the sum of all coincident-head images in this fibre is the lattice
\[
 L_M=\bigoplus_{j=1}^{m}2^{m-j+1}\mathbb Z e_j.                 \tag{1}
\]
It has pure hull the entire earlier receiver on the fibre. For any partition, every \(C_s\) lies in an enclosing successor \(K(u,v)\) with \(u\le s\le v\), by the two monotone cuts. Consequently every ordinary successor image contains \(L_M\), including in fibres where no interior witness was sampled. The coincident-head sum is the direct sum of the axes in (1) whose witness intervals contain a partition node.

The one-head charge is uniformly bounded, not merely the charge of its observed one-axis image. Use the actual two terminal name memberships, the two earlier half-split names expressing the entire zero, and the shared split giving the earlier read, as in AP28AB §2 with no extra guard equations. The graph/constraint-and-read integer scalar matrices have fixed row and column counts and coefficients, independent of \(s,M\); AP-006.2 (5),(11) on the just-verified elementary tests gives a finite uniform full weighted stack charge. This supplies the numerical one-head input of #85. The finite-stage ordinary cap of each head is continuous in \(s\) in the integrated length metric: for each fixed \(s\) its finitely many event times on a fibre type have atomless distributions, hence the head is locally constant at almost every phase. The bounded cap distance and the probability measure give dominated convergence. The same argument works for directly fresh head caps.

## 3. The uniform width, with exact generic-gap order

Write \(E_{\mathcal D}, E^0_{\mathcal D}\) for the observed sums with successors over adjacent pairs and coincident heads at all nodes of a partition \(\mathcal D\), and let \(\Delta\) be its maximum real gap. The source containment on refinement for successors and inclusion for coincident heads are literal (the terminal band decreases and the earlier zero changes in the two required directions). There is also \(E^0_{\mathcal D}\subset E_{\mathcal D}\).

If \(\Delta<\omega/(4M)\), each edge crosses at most one event of the fibre. When the event is a receiver birth the predecessor terminal is unchanged, so \(K(u,v)=C_v\); when it is a donor departure the earlier left count is unchanged, so \(K(u,v)=C_u\). When none changes the same equality holds. This statement is about these actual sources, not a rank approximation, and holds directly fresh too. Each witness interval then contains a partition node, so both observed sums are exactly \(L_M\).

On all other fibres the discrepancy at depth \(h\) is nonnegative and at most \(hm/N\le h/68\), regardless of prime; the generic bound has \(1\) in place of \(h\). The dyadic sizes satisfy
\[
 \sum_{k\ge2:\, M_k\ge\omega/(4\Delta)} \varepsilon/M_k
       \le 8\varepsilon\Delta/\omega.
\]
Indeed the tail starts at a power of two at least the given lower bound; its geometric sum is twice its first term (if the threshold is below 4 the same inequality still holds). Thus the actual discrepancy between the ordinary ambient caps, also between the genuinely fresh caps, satisfies
\[
  0\le d_{p,h}(\mathcal D)\le 2\varepsilon h\Delta/(17\omega).
                                                                  \tag{2}
\]
All lengths are normalized on the fixed stock, not by the surviving rank. This proves the nonuniform-partition width and the stronger uniform depth-normalized ordinary recovery, with no high-precision transfer needed. The same upper bound is valid for the generic rank gap \(g\) with \(h=1\). It is also the ordinary fixed-cap reconciliation in (2), not an assertion about the intrinsic reduction of an ordinary relative quotient.

On an equal partition with \(n\) edges there are at most \(n+1\) sampled witness intervals in any fibre. For \(M\ge 2(n+2)\), at least \(m-(n+1)\ge M/2\) axes are absent from \(E^0_n\), while \(E_n\) has rank \(m\). Choose the least power of two \(M\ge2(n+2)\); it is less than \(4(n+2)\). Its single-fibre-type contribution gives
\[
   g_n\ge(\varepsilon/M)(M/2)/[34(2M-1)]
          >\varepsilon/[544(n+2)] .
\]
In particular no finite-stage rank equality occurs; this is \(\Theta(1/n)\) by (2). All odd-prime ambient relative discrepancies are exactly \(h g_n\), since (1) is full at every odd prime and the lower sum is a sum of odd-prime primitive axes. The unshifted sum over primes therefore diverges already at every finite stage, as in the separate rank-gap dichotomy. The signed rank-subtracted observable vanishes at odd primes and is bounded at 2 by (2) plus \(hg_n\); its fixed-cap square and higher weighted moments vanish. These are not the separate absolute charges below.

## 4. Exact finite-stage index and logarithmic total cost

For a partition \(s_0=0<\cdots<s_n=\omega\), the successor sum equals
\[
 \mathcal Q_{\mathcal D}=\{x\in\mathbb Z^m:
       x_{b_s+1},\ldots,x_m\text{ is in the suffix image of }T(s)
        \text{ for each node }s\}.                               \tag{3}
\]
For completeness, choose for a passing \(x\) a genuine donor witness \(z_i\in T(s_i)\) for its suffix, \(z_n=0\). The actual difference \(z_i-z_{i+1}\) lies in \(T(s_i)\) and has zero on rows beyond \(b_{s_{i+1}}\); summing gives \(x\), because the initial suffix is the full \(B\)-read. Conversely for any successor donor, all later suffix tests read zero, and all earlier suffix tests admit it by terminal nesting. This is the ordinary difference splice on the one fixed ambient, not a new choice of frames.

At \(c_s=0\) the suffix map is onto. At \(c_s=b_s\ge1\) it is onto by the unit lower-bidiagonal minor on the rows above \(b_s\) and columns \(b_s,\ldots,m-1\). When \(c_s=b_s+1\le m\), it is the square suffix matrix \(D_{m-b_s}\). Its cokernel is cyclic of order \(2^{m-b_s}\) with the first coordinate as generator: the relations \(2e_j-e_{j+1}=0\) and the last \(2e_m=0\) eliminate every later coordinate. The suffix condition is equivalently
\[
  \sum_{l=b_s+1}^m 2^{l-b_s-1}x_l=0\pmod{2^{m-b_s}}.             \tag{4}
\]
Let \(J(\mathcal D)\) be the distinct \(b_s\in\{0,\ldots,m-1\}\) of those gap nodes. The simultaneous map to the corresponding cyclic groups is onto, by setting the first coordinate of each suffix in decreasing order of \(b_s\). An adjustment at a smaller \(b_s\) leaves all already treated later suffixes untouched and changes its own residue by any chosen integer. Consequently (3) gives the exact ordinary quotient
\[
  \mathbb Z^m/E_{\mathcal D}\simeq\bigoplus_{b\in J(\mathcal D)}
                                 \mathbb Z/2^{m-b}.               \tag{5}
\]
In particular each finite partition has finite weighted full saturation charge in the measured stock: on a fibre the full exponent is at most \(n+1\) times \(m\), and \(m/N<1/68\). No odd prime contributes to its absolute charge. Its capped deficit at 2 is the sum of \(\min(h,m-b)\) divided by \(N\), since the cokernel of the ambient reduction is the quotient in (5) modulo \(2^h\).

The fibre's full charge in the limiting lattice (1), before mixture and without \(\log 2\), is \(m(m+1)/(2N)\). After multiplying by its probability its contribution is
\[
 w_k\,\frac{m(m+1)}{2N}
   =\varepsilon\frac{M-1}{68(2M-1)}
   =\frac{\varepsilon}{136}
       -\frac{\varepsilon}{136(2M-1)} .                           \tag{6}
\]
The error series here converges absolutely. On regular equal partitions all dyadic sizes with \(M<n/4\) are resolved by §3. They contribute (6) to the charge of the finite ordinary successor. Conversely all fibres with \(M\le n\) cost at most (6), by inclusion of (1); fibres with \(M>n\) have combined exponent at most
\[
 \frac{\varepsilon(n+1)}{68}\sum_{M_k>n}M_k^{-1}=O(\varepsilon).
\]
Multiplying by \(\log 2\), the full charge thus equals \(\varepsilon\log n/136+O(\varepsilon)\) as \(n\to\infty\), not merely a divergent subsequence. The same argument proves finite-stage charge whenever the number of nodes is finite, regardless of spacing.

## 5. Limit, exact rate at finite caps, and obstruction

Consider any cofinal nested regular refinement (in particular the AP28Z triadic refinements of a fixed interval). Each fixed fibre type is resolved after finitely many steps, for all phases at once. At any fixed depth the lengths are bounded by \(h\), so bounded convergence proves that the ambient cap limits of both nested observed sums agree and are the caps of the fibrewise \(L_M\) in (1). Equivalently the limit is an ordinary closed tower with these compatible caps. Its pure hull is the full active \(B\)-receiver (zero on the simple-pair filler). Indeed each fixed fibre type has bounded exponents in (1), so its restriction has the full active receiver as its pure hull. Finite unions of types exhaust the stock in normalized rank, and the closed pure hull therefore contains the whole active receiver. The filler is a separate summand with zero image, so it contributes no direction to the hull. No other direction enters any successor. The true projection of every successor to the exterior of this common primitive hull is **zero**. This also follows by computing the normalized ranks: the active images all have full rank and the limit has that same integrated rank.

The limit's prime-2 deficit at cap \(h\ge1\) is exactly
\[
 \delta_{\infty;2,h}
    =\sum_{k\ge2}\frac{\varepsilon}{34 M_k(2M_k-1)}
                       \sum_{j=1}^{M_k-1}\min(h,j).               \tag{7}
\]
For dyadic \(h=2^r\) with \(r\ge2\), terms \(2\le k\le r\) equal (6). The remaining total is at most
\(\varepsilon h\sum_{k>r}2^{-k}/68=\varepsilon/68\).
By monotonicity this gives
\[
  \boxed{ (\log2)\delta_{\infty;2,h}
               =\frac{\varepsilon}{136}\log h+O(\varepsilon) },
       \qquad h\longrightarrow\infty.                            \tag{8}
\]
For each odd prime the deficit is exactly zero. Finite caps are all summable over primes, yet the single-prime full length tends to infinity. The unweighted pure hull is already as large as possible on every active fibre, so all of this divergence is in its ordinary rank-zero quotient. Even uniform same-cap recovery of the observed sums, exact relative convergence, the sharp ordered tests, a bounded transition and the entire family of nonuniform width estimates cannot imply finite weighted full deficit of the common limit.

**Boundary of the result.** Our two-frame table is fixed before refinement, uses the affine cut orders, and can satisfy the scalar Gaussian rank marginal. It is *not* the original marked W geometry. In particular the random common phase is not AP28Z's independent held exterior with the actual coefficient signs in both physical frames. There is no asserted realization of the original three-row paid target, full physical word/tensor-copy law, held score compatibility, or separated conditional-source kernel lower bound. Thus (8) is a counterexample to a proposed inference from the named *abstract* properties, not a prediction that the actual W charge diverges. It isolates the common-limit branch of the outstanding problem: a successful finite-charge proof on the native chart must use additional physical restrictions that exclude this depth accumulation, rather than only the moment or width estimates on relative discrepancy or the exterior. This does not settle the native rank gap or the unrestricted arithmetic determinant/sign.

## 6. Source pins and replay

Pinned current main `6041d8a1d980ceb496e4dd549ee52d64ba95e484` (12 commits / 123 changed paths since the former #85 proof base). These sources were read for scope and dependencies. At publication refresh the next two main commits through `cc47a3af1cf21686d92ddd61a66246d052067568` had changed eight paths, including the new [fixed-retained-left raw projection correction](fixed-retained-left-raw-projection-correction.md) (blob `fa587b7e707238f4d0e7cfeddf72625a7d464b5f`). Its genuine fixed-left uniform-depth disappearance is distinct from this abstract common-limit obstruction. No proof dependency changed and no overlapping construction was identified:
- [#82, exact paired-block sharp ordered lemma §§3–4 and earlier comparison §§5–8](ordered-cut-bounds-and-a-growing-prime-sum.md), blob `dc0074cda1f81da56d65ee645f9572ad44fed875`. Dependency for the abstract sharp determinant bound, not the construction or estimates (1)–(8) above.
- [AP-006.2 (4),(5),(9)–(11)](../intrinsic-comparison/geometry-from-prime-power-tests.md), blob `e866031754f1ee54a05b34506185534e38e58f00`: sharp tests and fixed-graph charge.
- [AP28Z](no-generic-collapse-in-the-native-four-strip-mesh.md), blob `f12afe40570711ce4543ed4509912ceb28a08ebb`: actual relative width and two possible sources of weighted escape.
- [PR #85, credited accepted version](native-ordinary-mesh-limits.md), blob `af07434404131d770f0345536493c3997fad0b1f`: actual equality and nonuniform bracketing, not full charge.
- [AP28AB](all-prime-moments-for-the-actual-primitive-hull-exterior.md), blob `eb137c57f629f3246e3834b49a0482a5903fd77a`: fixed-format compiler and actual exterior estimates.
- [Finite-stage rank gap](original-mesh-rank-gap-and-weighted-relative-index.md), blob `3e5ff0ab37da4a7be49106810e4a064014094db5`; [new signed moments](weighted-moments-of-the-rank-subtracted-ordinary-mesh.md), blob `55cbfc4620fc3a290758eee9b06fe8c87d261189`; [offset-sublist depth rate](depth-rate-for-the-native-ordinary-mesh.md), blob `ae66b440e525668d86cf0ed45f6794b8d869fa25`. These describe distinctly scoped current native results; neither supplies the disputed inference.

Run the standalone Python standard-library checker (assertions enabled) from the repository root:
```
python3 -B research/foundations-rebuild/one-prime-infinite-charge-in-a-common-mesh-limit-check.py
```
It enumerates exact small modular source kernels and observed images, independent suffix admissibility, all event-state sublists in the indicated finite cases, and exact rational phase cells for specified regular meshes; it tests the elementary lattice formulas, event separation, and charge arithmetic, not the sharp determinant lemma in unbounded arity, the infinite theorem or native valuations. Exact replay: CPython 3.15.3, 9 norm/involution controls, 297 modular kernel controls, 114 independent flat suffix controls, 2,128 event sublists, 14,560 rational phase cells and 57 charge/depth controls. Assertions enabled, exit 0.

**Limited Lean kernel check.** The companion `one-prime-infinite-charge-in-a-common-mesh-limit-lemmas.lean` proves the two integer recurrences underlying §2 and §4: `DelayedMesh.backwardRecurrence`, `DelayedMesh.weightedBidiagonal_eq`, and the divisibility corollary `DelayedMesh.suffixCongruence`. Run from this directory:

```
lean +leanprover/lean4:v4.33.0 one-prime-infinite-charge-in-a-common-mesh-limit-lemmas.lean
```

Actually run with Lean 4.33.0, arm64-apple-darwin24.6.0, commit `d8b18978322de05a8f3dba51ef03cf5461676c17`, standard toolchain `Std` (no Mathlib dependency), exit 0. Each `#print axioms` output is exactly `[propext, Quot.sound]`; no sorry axiom. This checks the stated integer identities only, **not** the quotient surjectivity, measured mixture, ordered determinant lemma, asymptotic theorem or native geometry. The arithmetic kernel check and the independent review have different scopes, as recorded below.


## Integration audit

Original contribution by **@artuskg**, [PR #86](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/86), reviewed head `1e4beae0df363268c7507251366eb53df18cea45`. The three source files and their pins were checked; the independent Python replay matched all 17,165 arithmetic controls, and Lean 4.34.0-rc2 reproduced the three elementary lemmas and their stated axiom sets. This does not claim an independent run of the author's Lean 4.33.0 toolchain. The positive example is an **abstract** common-limit counterexample: its logarithmic absolute charge is at the single prime 2. That charge is different from the finite-stage divergence of the unshifted prime sum caused by its positive generic rank gap. Neither invalidates the previously proved *relative* fixed-cap agreement on the native chart, and neither evaluates the original physical W torsion.

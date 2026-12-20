# From the adelic tensor inequality to the Liouville flat in the rational abc proof

**AP-001 · F0.7a / F0.7b.** The transfer is due to the independent Persistent Astra 6.3 researcher. The simultaneous-congruence estimate, the certificate fields, and the source substitution were checked independently against the pinned theorem and declarations. No new Lean kernel replay is claimed. [Original submission](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a25d5443978ec71d8755ce35d3059e658d5c576c/mailbox/replies/AP-001-liouville.md).

The useful point of contact is **before** the Gaussian rank geometry is built. Restrict the geometric functional in [OpenAI's December 14 Theorem 1.3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L187-L238) to rational tensors. It supplies the entire certificate `w039973` of [M82827](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M82827.lean#L15-L51), with a singleton set of flats and any constant $C>1/2$. Consequently [M27339, `v452872`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M27339.lean#L15-L33) applies to it. This gives another input to the released construction of the arithmetic system, including the unrestricted ordered column estimate. The transfer needs neither a common partition of entropy flags nor a reconstruction of ordered costs from the last tensor.

## 1. The input at one scale

Use rational tensors at finitely many points in the Euclidean plane. Write $H$ for the geometric value, $P_p$ for the local value at scale one, and $W$ for half the perimeter of the convex hull of the points, with the segment counted twice. The [tensor rules](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L121-L185) and the comparison give, for every nonzero integral tensor $B$,
$$
 P_p(B)\le H(B),\qquad
 \sum_p\mathbb E[H(B)-P_p(B)]\le \log\|B\|_{\mathrm F}.
 \tag{1}
$$
The first bound holds on the support of the local law. The local value of a rational scalar $a\ne0$ is $-v_p(a)\log p$, with $v_p(p)=1$. Nonzero rational scalars have geometric value zero. Products add values. In particular $H$ is nonnegative on nonzero rational tensors by restriction to a nonzero entry.

For any of these functionals $\Pi$, an ordinary sum on the given points satisfies, when $W>0$,
$$
 e^{\Pi(\sum_j B_j)/W}\ \le\ \sum_j e^{\Pi(B_j)/W}.
 \tag{2}
$$
Indeed the codiagonal at every point takes the direct sum to the ordinary sum. Zero terms contribute zero. For $W=0$ use the maximum in place of the logarithmic sum. An empty set of points only involves scalars.

## 2. Simultaneous congruences to tensors of lower geometric value

**Theorem AP-001.1.** Let $T\ne0$ be integral, with fixed placements. Put $h=\log\|T\|_{\mathrm F}$. Fix $\epsilon>0$ and $U\in\mathbb R$. At exponent $m$, let $S$ be any finite set of primes. For $p\in S$ suppose that an integral tensor $Y_p$ of the format of $A=T^{\otimes m}$ satisfies
$$
 A\equiv Y_p\pmod{p^{b_p}},\qquad b_p\in\mathbb Z_{\ge0},
 \qquad \max_z |Y_p(z)|\le e^{Um},
 \qquad Y_p=0\ \text{or}\ H(Y_p)\le m(H(T)-\epsilon).
$$
Then, uniformly even when $S$ varies with $m$,
$$
                 \sum_{p\in S} b_p\log p\ \le\ mh+O(e^{-c m})
                 \tag{3}
$$
for some $c>0$ depending only on the fixed data. The estimate holds for all sufficiently large $m$. Neither the exponents nor the number of proposed congruences need an a priori bound.

The proof adapts the [simultaneous approximation](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1423-L1474) and [low-value correction argument](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1569-L1636) of OpenAI. Here the low-value terms are the given approximants themselves. We clear the common denominator from the start and recover its full cost at auxiliary primes.

**Proof.** Discard zero exponents. If $W=0$, all the $Y_p$ must vanish. The product of the moduli then divides any nonzero entry of $A$, which proves (3). Assume $W>0$.

First it suffices to treat lists with $B=\sum b_p\log p\le K m$ for a fixed sufficiently large $K$. In fact $Y_p\ne A$ by the strict gap. Applying the congruence to a nonzero entry of $A-Y_p$ gives $b_p\log p\le m\max(h,U)+\log 2$. If the total exceeds $m(h+1)$, stop at the first partial sum exceeding it. This produces a list with $B\le Km$ for $K=h+1+\max(h,U)+\log 2$. The estimate for that list rules out the excess for all large $m$. In particular we may work throughout with $|S|\le Km/\log 2$.

Let $d$ be the number of entries of $T$, and $V=U+\frac12\log d$, so $\|Y_p\|_{\mathrm F}\le e^{Vm}$. Choose a fixed integer $J>0$ with
$$
                   J\epsilon/2>K+\max(V,0)+2.
$$
For large $m$ choose $J$ primes $q\le m^2$ outside $S$, forming a set $Q$. For completeness, $\binom{2n}{n}$ divides $\operatorname{lcm}(1,\ldots,2n)$ since each power of a prime contributes at most one to the factorial valuation difference. Thus $\pi(2n)\log(2n)\ge 2n\log2-\log(2n+1)$. Taking $n=\lfloor m^2/2\rfloor$ suffices.

Put
$$
 M=\prod_{p\in S}p^{b_p},\qquad
 D=\prod_{q\in Q}q^{\lfloor m\epsilon/(2\log q)\rfloor},
 \qquad d_q=v_q(D)\log q.
$$
Then $d_q\le m\epsilon/2$ and $\log D\ge Jm\epsilon/2-2J\log m$. Choose $0\le z_p<M$ congruent to $D$ modulo $p^{b_p}$ and to zero modulo every other modulus in $S$. The integral tensor
$$
                   B_* = D A-\sum_{p\in S} z_pY_p
$$
is divisible entrywise by $M$. Also
$$
 \log\|B_*\|_{\mathrm F}\le \log D+mh+O(e^{-m})
 \tag{4}
$$
for nonzero $B_*$, since the total correction has norm at most $|S|e^{(K+V)m}$.

Write $a=mH(T)$. With the convention $e^{H(0)/W}=0$ in (2), applying it to $DA=B_*+\sum z_pY_p$ gives
$$
 e^{H(B_*)/W}\ge e^{a/W}\big(1-|S|e^{-m\epsilon/W}\big).
$$
In particular $B_*$ is nonzero for large $m$, and $H(B_*)\ge a-O(e^{-cm})$. At $q\in Q$, (1) on $A$ and on each nonzero $Y_p$, together with integrality of $z_p$, gives
$$
 e^{P_q(B_*)/W}\le e^{(a-d_q)/W}
                        \big(1+|S|e^{-m\epsilon/(2W)}\big).
$$
Thus $H(B_*)-P_q(B_*)\ge d_q-O(e^{-cm})$ on the whole support. One can take $c=\min(1/2,\epsilon/(4W))$. At each $p\in S$, apply (1) to $B_*/p^{b_p}$ and use the scalar rule to obtain a loss at least $b_p\log p$ exactly. All other losses are nonnegative. Taking expectations and summing in (1) yields
$$
 B+\log D-O(e^{-cm})\le\log\|B_*\|_{\mathrm F}
                      \le mh+\log D+O(e^{-m}).
$$
The two occurrences of $\log D$ cancel. This proves (3). $\square$

The factor of one on $h$ matters. Even a fixed multiplicative loss on the logarithm of the largest coefficient would leave an uncontrolled term in the next application.

## 3. Checking every field of the certificate

**Theorem AP-001.2.** There is an object of type `w039973` with distinguished flat the rational restriction of $H$, with $\mathcal K$ the singleton consisting of this flat. The Liouville constant may be any $C>1/2$, independently of the test list, tolerances and tensor.

**The flat.** Use [M64375, labelled arrays](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M64375.lean#L13-L42) and its [valuation interface](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M64375.lean#L92-L149). Identify the plane with `EuclideanSpace ℝ (Fin 2)`. For a nonzero labelled rational array use $H$ after extension to $\overline{\mathbb Q}$. Assign **zero** to the zero array, as required in the source. The tensor rules above with zero terms omitted are used only on the indicated nonzero arguments.

* The rational maps of `v949032` are restrictions for the trivial valuation. Pointwise products of the coordinate formats in `w595371` give the placed tensor product.
* Under `push`, each target leg receives a whole tuple of indices. Only the indices from its fiber are read. Group the legs on that fiber, and insert all-ones vectors for the unused indices. These vectors can be inserted and removed by restrictions in both directions. All original dimensions are positive when the array is nonzero. This also handles unused target points.
* The array `w472680` with two choices and all labels marked is the two-term diagonal. After grouping coincident points, repeated diagonal indices can be inserted and projected away by restrictions. Its value for nonempty labels is $W\log 2$. For the empty label set the array is the scalar one. Thus (2) gives the source addition bound. For two points the resulting `d` is Euclidean distance. Every nonzero array concentrated at one point has value zero by restriction to and from a scalar.

These are precisely the requirements for `Flat`. Positive dilation is part of the geometric input. At dilation zero all points coincide, so `w735106` also holds there. The singleton $\mathcal K=\{F\}$ is closed in the topology induced by evaluation since the evaluation function determines a flat and the function space is Hausdorff. Membership, homogeneity on $\mathcal K$ and minimality within $\mathcal K$ now follow.

**The Liouville clause.** Use the exact quantifiers in [M82827, lines 34–51](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M82827.lean#L34-L51). For any test list $L$ and positive $\delta,\kappa$, choose $C>1/2$. Evaluating the lower-bound hypothesis at $G=F$ gives $v\le H(T)$. Let $N\ge1$ satisfy [the active-support condition `w185712`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M64375.lean#L105-L107), and put $a_\infty=\log\max_z|T(z)|$. There are at most $e^N$ nonzero entries, so
$$
                       h\le a_\infty+N/2 .
$$
Suppose $s<H(T)$. The frequently occurring powers in `w684939` give exactly the approximants of Theorem AP-001.1 with gap $\epsilon=H(T)-s$ and fixed coefficient exponent $U$ (called $H$ in that declaration). Evaluating its final inequality at a maximizing entry gives
$$
        m(a_\infty+CN)\le\sum_{p\in S} b_p\log p
          \le m(a_\infty+N/2)+O(e^{-cm}).
$$
This is impossible for arbitrarily large $m$. Therefore $v\le H(T)\le s$, stronger than the required $v-\kappa N\le\max(s,0)$. There is no need to choose a flat depending on $L$, or to assume the source's stronger asymptotic restriction property `w078039`. $\square$

The [subsequent refinements](openai-liouville-flat-transfer-refinements.md) give a shorter common-scale proof without auxiliary primes or coefficient caps, a quantitative smaller admissible certificate constant, and a separate lower bound for this singleton. The original transfer and authorship are unchanged.

## 4. Where the certificate enters the proof

The following implications use the named results of the released source. They distinguish what is supplied by the transfer from what remains the work of those results. The four steps use **project-11**.

1. In [M14770, `G.w148654`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M14770.lean#L5-L12), replace the extraction of a certificate via `v810778.w423685.w549186` by AP-001.2. Keep the second line, [M27339, `v174784.v452872`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M27339.lean#L15-L33). It takes **any** `w039973` and produces `w016441`, [nonemptiness of the binary Gaussian seed](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M17294.lean#L49-L67). In particular the passage from a flat to subobjects and the construction of the prime functionals are still the source theorems.
2. [M27266, `w811547`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M27266.lean#L32-L69) then gives `v746865`. Its `w626813` field is [the ordered inequality with the original initial ranks and successive increments](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M32461.lean#L44-L55). The quantifier runs over all allowed elementary starts, with no simultaneous splitting hypothesis. The local systems here come from that construction. We have not identified their relative lengths with derivatives of the particular $P_p$ used in (1).
3. [M55384, `w378748`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M55384.lean#L14-L39) gives the equivariant degree on this system. [M61322, `w196616`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M61322.lean#L23-L27) supplies the entire [`w339979` package](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M69642.lean#L147-L157) at 2000 for any such degree. These include the moving-frame, real and reduction estimates. There is no substitution of a split covolume degree for the degree in that theorem.
4. [M35315, `w292493`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M35315.lean#L10-L35) takes exactly these existence witnesses at lines 13–15 and passes the degree and package to `hL` at line 34. Its [M12451 hypothesis `w086438`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M12451.lean#L13-L17) is universal in the arithmetic system and degree. It asks for the [actual auxiliary data `w361980`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M32193.lean#L14-L56) under additional numerical hypotheses. AP-001 changes the input to this chain. It does not construct those data without the auxiliary theorem.

The same replacement works at [M44547, `w569298` in project-zeros](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M44547.lean#L15-L34) using [its version of M27339](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M27339.lean#L15-L31) and [the same certificate](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M82827.lean#L34-L51). There the proof of `w211205` proceeds to [M67195](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M67195.lean#L11-L40), giving exact specialization of joins of elementary pairs as well. This statement concerns the input to the field construction. No assertion about Artin holomorphy follows from this substitution alone.

The [downstream dependency audit](openai-liouville-released-proof-dependencies.md) checks which released conclusions retain this substitution. In particular, the named auxiliary-existence hypothesis is discharged in the final rational and relative $abc$ sources; the separate ERH and Artin branches retain their own arithmetic and analytic inputs.

**Scope and provenance.** This is a deduction from an external tensor theorem through a proved certificate to an external Gaussian realization and degree construction. The certificate is proved above, without an appeal to the released existence of a certificate, degree, or abc. It replaces the dyadic-cycle route to this particular input. It does not build the original sixteen-letter integral comparison, assert equality of two preselected witnesses, or give an independent proof of the downstream theorems. The mirror and provenance qualifications of [CP-096](../../checkpoints/CP-096-released-lean-proof-foundations-audit.md) apply. The linked declarations were inspected as source, without a new Lean build.

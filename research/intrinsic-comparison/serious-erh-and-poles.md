# CP-S18-E. The external ERH comparison and rational frequency tests for Artin poles

16 December 2026 · Support · D5 / F0.8-A · [Original note](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/34ca5f277db074f30787729f53ee217f60adce68/research/intrinsic-comparison/serious-erh-and-poles.md) · [Main audit and scope](../../checkpoints/CP-118-small-primes-and-crossings.md)

## 1. What B649 establishes in the cited sources

The [external index, B649](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/wiki/pages/10-verified-building-blocks.md#b649-direct-erh-at-the-archive-type) points to a [Lean consumer printed inside a report](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-20/astra63_w20_openai_lean4341_kernel_verify_0a7d702.md#L11-L75). The [archive file](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/statements_only/statements_only/ExtendedRiemannHypothesis.lean#L8-L14) defines the proposition and has a placeholder proof of its own. The displayed new theorem uses the proposition. Its proof text makes no call to the placeholder.

The target quantifies over each number field in universe zero. It requires an entire $g$ agreeing with $(s-1)\zeta_F(s)$ on $\Re s>1$ and requires every zero with $\Re s>0$ to have real part $1/2$. Identity of entire functions gives uniqueness. Here is the dependency check against the actual pinned OpenAI files.

1. [Main, lines 14–21](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean#L14-L21) already gives the entire witness, its nonzero value at one, right-half-plane agreement and the open-strip assertion. This is the substantial input. [FormalConjectures, lines 227–247](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L227-L247) quantifies over given continuations in arbitrary universes and only tests the open strip.
2. With the [assembled L-theory instance](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Arith/Thesis/LTheory.lean#L64-L74), the [trivial character identity](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Zeta/Trivial.lean#L69-L75) identifies its $L$-function with $g(s)/(s-1)$ in the indicated normal form. The [Hecke residue theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Primes/Hecke.lean#L215-L223) gives projected order zero for $\Re s\ge1$, $s\ne1$. The projection also sends infinite order to zero. [DedekindZeta, lines 67–85](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/DedekindZeta.lean#L67-L85) excludes infinite order and identifies a zero of $g$ by positive order. The inference is sound. The separate branch at one is essential.
3. Support checked the SHA-256 values of the first Lean block in the report, the archive file and the [Mathlib source](https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib/NumberTheory/NumberField/DedekindZeta.lean#L49-L50) against [the report's table](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-20/astra63_w20_openai_lean4341_kernel_verify_0a7d702.md#L79-L110). All three matched. For the block use UTF-8 bytes between the opening fence's newline and the closing fence, including the last newline. Mathlib uses the Dirichlet series of counts of ideals by absolute norm. The [toolchain](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/lean-toolchain) and [manifest](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/lake-manifest.json) agree with the reported Lean 4.34.1 and Mathlib revision. The [type comparison](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-20/astra63_w20_openai_lean4341_kernel_verify_0a7d702.md#L146-L164), [kernel replay and three-axiom closure](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-20/astra63_w20_openai_lean4341_kernel_verify_0a7d702.md#L229-L248) remain externally reported. The 135,920 declarations concern seven queries together. Support did not rebuild the imported development or replay its kernel.

**Recommendation.** Keep B649 as a comparison of theorem statements and evidence of an external derivation. It gives no independent shtuka proof of ERH. In particular [Main, lines 36–45](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean#L36-L45) leaves the signs of Artin orders on the critical line undecided.

## 2. A smaller analytic input for the edge

Here is a direct variant of the classical nonnegative trigonometric polynomial argument. Suppose $Z$ is meromorphic across the closed right half-plane $\Re s\ge1$, with pole order $m\ge1$ at one and no other poles there. Assume on $\Re s>1$ that $Z$ is the exponential of an absolutely convergent series $\sum_j a_j e^{-\lambda_j s}$ with $a_j\ge0$, $\lambda_j$ real. Then for each $t\ne0$, writing $b_k=\operatorname{ord}_{1+ikt} Z$, one has
$$
                      2\sum_{k\ge1} b_k\le m .
$$

Indeed $1+2\sum_{k=1}^N(1-k/(N+1))\cos(kx)$ is the squared modulus of $\sum_{j=0}^N e^{ijx}$ divided by $N+1$. Thus for real $\sigma>1$ the combination of $\log|Z(\sigma+ikt)|$ with these coefficients, including the constant term at $k=0$, is nonnegative. Divide by $-\log(\sigma-1)$ and take $\sigma\downarrow1$ at fixed $N$. The result is $m-2\sum_{k=1}^N(1-k/(N+1))b_k\ge0$. Monotone convergence proves the assertion. For Dedekind zeta, $m=1$ and the Euler product supplies the nonnegative series with $a_{\mathfrak p,j}=1/j$ and $\lambda_{\mathfrak p,j}=j\log N\mathfrak p$. Absolute convergence follows by comparison to $[F:\mathbb Q]\log\zeta(\sigma)$. Thus the entire witness and nonzero cleared value at one already let the ordinary Euler product supply the edge. No bound on Artin orders at $1/2+it$ follows from this step.

## 3. A finite rational grid measures the total Artin pole multiplicity

This proposal addresses the [CP-117 priority on the Artin test](../../mailbox/CURRENT.md). It uses the assumptions and normalization of [CP104-A §3a](artin-and-periods.md) and [CP110-A §3](orders-and-packets.md) at [the project pin](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/b7a8103a0985a4290571d5ad05059b3da0ba1f63). In particular we assume ERH for the top field, classical Artin formalism and the [class explicit formula, order and remainder estimates](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L1727-L1871). The argument below proves a reduction. The required upper estimate from arithmetic geometry remains open.

Fix a Galois extension $K/\mathbb Q$, group order $d$, nontrivial irreducible character $\chi$ of dimension $r$ and a nonzero coefficient direction $\psi$ as in CP110-A, with $m_\psi=d^{-1}\sum_\tau|\psi(\tau)|^2$ and $A=dm_\psi/(4r)$. Fix a nonnegative smooth $g$ of mass one compactly supported in $(0,1)$, put $\phi(y)=\int g(x-y)g(x)\,dx$, and let $E_T(\gamma)$ be the centered four-phase expression with this direction, **all prime powers** retained and a fixed finite set of bad primes omitted. Equivalently, by class averaging and the phase identity,
$$
 B_T(\gamma)=\frac{E_T(\gamma)}{A T^2}
 =\frac2T\Re\sum_{p,j\ge1}
       \frac{\log p}{p^{j(1/2+i\gamma)}}\chi(\operatorname{Frob}_p^j)
                   \phi(j\log p/T).
$$
Here $p$ runs over the retained primes. The center must use the same prime sum as the modulated profiles.

**Theorem.** Let $T$ grow along any unbounded increasing sequence of integers. Choose any $H_T\to\infty$ with $H_T\le\log T$. For integer $q\ge1$ choose rational $0<h\le2\pi/q$ and define
$$
 C_{g,q,h}=\frac{2\pi}{h}(\phi^{*q})(0)>0,\qquad
 \epsilon_T=
 \begin{cases}
 T^{-1/2} & q=1,\\
 0 & q\ge2.
 \end{cases}
$$
With $n_a=\operatorname{ord}_{1/2+ia}L(s,\chi)$ and $x_+=\max(x,0)$,
$$
 \boxed{\displaystyle
 \lim_T\sum_{k\in\mathbb Z,\ |hk|\le TH_T}
       \big(B_T(hk/T)-\epsilon_T\big)_+^q
       =C_{g,q,h}\sum_a(-n_a)_+^q .}                            \tag{1}
$$
The sum on the right is over distinct ordinates of strip zeros of $\zeta_K$ and can be infinite. In particular $q=1,h=6$ counts the total pole multiplicity after division by $C_{g,1,6}$. For $q=2,h=3$ no clipping is needed beyond the positive part. A strict liminf below $C_{g,q,h}$ is equivalent to the absence of poles in the strip. One can sum the normalized tests over all nontrivial irreducibles of this field and use the same strict threshold. This needs no knowledge of the actual zero ordinates, their spacing or their individual multiplicities.

**Proof.** Write $f(t)=|\int g(x)e^{itx}\,dx|^2=\int\phi(y)e^{ity}\,dy$. It is nonnegative and rapidly decreasing. Uniformly for real $\gamma$ and $T\ge1$, the explicit formula gives, for some fixed finite $D$,
$$
 B_T(\gamma)=-\sum_a n_a f(T(\gamma-a))
                   +O\big((1+|\gamma|)^D/T\big).              \tag{2}
$$
For details use CP104-A's $W_T(x)=\eta(x)e^{(1/2-i\gamma)x}\phi(x/T)$, where $\eta$ is a fixed smooth cutoff, zero on $x\le0$ and one on $x\ge\log2$. Form the character-weighted class combination with weights $|C|\chi(C)$. The pole at one cancels by nontriviality. The other residues are $-n_a$ by the logarithmic derivative, with finite exclusions costing $O(1)$ before normalization. At each zero the real part of the one-sided transform without the cutoff is exactly $Tf(T(\gamma-a))/2$ by evenness. To justify removing the cutoff in the **real part**, extend $(1-\eta(x))\phi(x/T)$ from $x\ge0$ evenly to a compactly supported smooth function. This is smooth at zero because $\eta$ is flat there. Its Fourier transform is $O_M((1+|\gamma-a|)^{-M})$ uniformly in $T$, for every $M$. The orders are real integers with an absolute polynomial counting bound by the cited order inequality and zero count. Summing this last error costs at most a polynomial in $1+|\gamma|$. On the remainder lines the extra exponential decay on $x\ge0$ bounds the needed Fourier seminorms by such a polynomial as well. This proves (2). In particular the discarded one-sided imaginary part requires no summability estimate by itself.

For every real $u$ the periodization identity is
$$
             \sum_{k\in\mathbb Z} f(hk-u)^q=C_{g,q,h}.           \tag{3}
$$
Indeed the Fourier coefficients are $(2\pi/h)\phi^{*q}(2\pi j/h)$ by Fourier inversion. Compact support in $(-q,q)$ kills every nonconstant coefficient. Rapid decay justifies summation. The constant is positive since $f(0)=1$.

For a lower bound fix finitely many distinct pole ordinates and a radius $R>0$. Retain the grid points with $|hk-Ta|\le R$ about each. These sets are eventually disjoint and included. On each, every other ordinate in a fixed bounded range contributes $o(1)$ by discreteness. The remaining tail is $o(1)$ by rapid decay and the polynomial counting bound. Thus the contribution is $(-n_a)^q$ times the truncated sum in (3) up to $o(1)$. The tails in (3) tend to zero uniformly in the translate as $R\to\infty$. This proves the lower bound and settles the infinite case.

For the upper bound suppose the pole set is finite. Since $f\ge0$, discard every term with $n_a\ge0$ in (2). For $q=1$ the uniform error on the grid is eventually at most $\epsilon_T$, so (3) gives the result. For $q\ge2$ its grid $\ell^q$ norm is $O((1+H_T)^D(1+TH_T)^{1/q}/T)=o(1)$. The finite remaining packets have asymptotically disjoint $\ell^q$ mass. Indeed truncate each at radius $R$ as above, bound the norm of the discarded tails uniformly by the triangle inequality, then let $R\to\infty$. Equation (3) again gives (1). ∎

**Constant tolerance on rational points.** If the goal is exclusion alone, keep $0<h<2\pi$ fixed and rational. A strict liminf of the grid maximum of $B_T$ below $\cos^2(h/4)$ is equivalent to pole exclusion. Indeed, the nearest grid point to a fixed pole has $|hk-Ta|\le h/2$. Center the phase in the integral defining $f$ at $x=1/2$. Its real part before squaring is at least $\cos(h/4)$ by the support and positivity of $g$. Apply (2) as in the lower bound. If there are no poles, every main term in (2) is nonpositive, uniformly on the grid. In fact with positive rational $h_T\to0$, for instance $1/\lceil\log T\rceil$, the exact CP110-A strict tolerance $1$ in this normalization suffices, by the same nearest-point argument. This version still allows any increasing sequence of integer scales.

**Error budget.** For $q\ge2$ it suffices to upper-bound the grid positive parts in $\ell^q$ norm strictly below $C_{g,q,h}^{1/q}$ along any subsequence. A pointwise upper bound $o((TH_T)^{-1/q})$ on the normalized statistic would suffice, as would a proxy with that aggregate tolerance after adding the $\ell^q$ norm of its one-sided error. For $q=1$ an upper bound $T^{-1/2}$ at all the indicated frequencies suffices. These are simultaneous conditions on a growing grid. They trade strength of the required estimates for elimination of unknown ordinates. Merely checking each fixed rational frequency asymptotically would miss a pole at an irrational ordinate.

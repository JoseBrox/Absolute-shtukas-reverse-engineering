# A2-R19-J. Conditional row entropy on an affine cube

[P2, A2](../../MASTER_PLAN.md#p2--consequences-and-exploratory-applications) · [ES1–3](../../consequences/sum-product.md) · [CP-S18-SP](serious-sum-product.md)

[Mailbox](../../mailbox/CURRENT.md) acknowledged at CP-121. D-019 governs integration and S-020 is for review on request. This contributor note starts from `main` at `cdfa25032d8eb69fbe95fbf51ae6271f389e04e4`.

How much of a row is still unknown after reading its arithmetic label? On the cubes below, at most $(0.290+1/24576)r$ bits on average, even after prescribing any coordinates. For the product problem we also need to control how much of the label remains unknown given the product. The general Row 19 / `ThreeSets` assertion remains **Open** here.

## A2-R19-J · Known (external paper proof)

Adapted from artuskg/serious-integers-public, `e0f78476`, [`attacks/wave-24/affine_cube_entropy.txt`, (J), lines 1–179](https://github.com/artuskg/serious-integers-public/blob/e0f784767c6e51ad5a09518d9b71bd225f0f069a/attacks/wave-24/affine_cube_entropy.txt#L1-L179), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [review record](https://github.com/artuskg/serious-integers-public/blob/e0f784767c6e51ad5a09518d9b71bd225f0f069a/attacks/wave-24/PROOFS.md#L22-L29) is `CLM-W24-T39UJ-001`. The argument below condenses the proof and separates the two conditioning steps. The example and product calculation are supplied here. Paper only, `exec: false`. The maintainer's [CP-123 review](../../checkpoints/CP-123-bit-atlas-prices-and-contributions.md) checked this adaptation on its stated scope. No Lean compilation is claimed. See also the separate [valuation-coset product bound](affine-cube-unit-cosets.md).

Write $T_0(s)=s$ and $T_{j+1}(s)=2^{T_j(s)}$. Let $F$ be a number field with $[F:\mathbb Q]\le d$ and take
$$
  N=2^r\ge T_9(9\cdot10^9+d),\qquad
  x(e)=z+\sum_{i=1}^r u_i e_i,\quad e\in\{0,1\}^r .
$$
Assume $x$ is injective into $F^\times$. Set $A=B=\operatorname{im}x$ and take any nonempty $C\subset F^\times$ with $|C|\le N$. Start with independent fair bits. All entropies are in bits.

Put $\rho=384^{-768}$. At each finite place $v$ of residue characteristic $P>2/\rho$, use the integer valuation and set
$$
 \begin{aligned}
 \nu_v&=\min_{a\in A}v(a), & Z_v&=v(x(e))-\nu_v,\\
 c_v&=\max\big(\{j\ge1:\Pr(Z_v\ge j)>\rho\}\cup\{0\}\big), &
 R_v&=(Z_v-c_v)_+ .
 \end{aligned}
$$
Here $j$ is integral. At every popular place ($c_v>0$) assume
$$
 J_v=\{i:v(u_i)-\nu_v<c_v\},\qquad |J_v|\le6 .
$$
The last supports may overlap arbitrarily. Form $Z$ from **all** the tails $R_v$, all valuations at $P\le2/\rho$, and the following data for every embedding $\sigma:F\to\mathbb C$. Record $b=\lfloor\log_2|\sigma x|\rfloor$ and the half-open square of side $1/2$ in the grid on $[-2,2)^2$ containing $2^{-b}\sigma x$. Only finitely many finite places vary.

For every deterministic coordinate set $U$ and **each** assignment $e_U=\varepsilon$, leave the other bits independent and fair. Keep the cutoffs, supports and label from the original law. Then
$$
     H(e\mid Z,e_U=\varepsilon)\le \alpha r,\qquad \alpha=0.290+1/24576 . \tag{J}
$$
The average over $Z$ is taken separately for each $\varepsilon$. The bound uses the original $r$, including when $U$ is empty or all coordinates are fixed. The side-label estimate (H) is unused.

## Why the posterior matters

This two-bit example tests the label below the size threshold of (J). Over $\mathbb Q$ take $M=(2/\rho)!$, a power of two $s>4M$, and $a=M\lceil s/M\rceil+1$. Use
$$
 x(e)=2+(a-2)e_1+(a+M-2)e_2 .
$$
Each attained valuation has probability at least $1/4$, so every large-prime tail is zero. The two odd rows $a,a+M$ are both $1$ modulo $M$ and lie in $[s,3s/2)$ since $s<a\le s+M$ and $2M<s/2$. They agree at every small prime and in the real grid. The other two rows are even. Thus the posterior at the odd rows' common $Z$ is uniform on the words $10$ and $01$. Both marginals are fair, yet the joint entropy is one bit. Multiplying those marginals would also admit $00$ and $11$ and give two bits. With $C=\{a,a+M\}$, the product $a(a+M)$ selects exactly the same pair of rows.

## Where the conditioning enters the proof

**Separation.** At level $h=(v,j)$ with $1\le j\le c_v$, let $g_h$ be the residue of $\pi_v^{-\nu_v}x$ modulo $\mathfrak p_v^j$ for a local uniformizer $\pi_v$. Put $f_h=1_{\{g_h=0\}}$ and $\ell_h=\log_2|\mathcal O_F/\mathfrak p_v|$. For distinct rows $x,y$ with the same $Z$,
$$
 \sum_h \ell_h(1_{\{g_h(x)=g_h(y)\}}-f_h(x))<0 . \tag{I}
$$
Indeed each common square gives $|\sigma(x-y)|<|\sigma x|$. Counting conjugate embeddings separately gives
$$
 0>\log_2|N_{F/\mathbb Q}((x-y)/x)|
 =\sum_{v\ \mathrm{finite}}\log_2|\mathcal O_F/\mathfrak p_v|\,(v(x-y)-v(x)).
$$
This sum dominates the left side of (I). At small primes and at places with $c_v=0$, the valuations agree and contribute nonnegatively. For equal positive tails the valuations also agree and every level hits. For zero tails at a popular place the agreements count at most $v(x-y)-\nu_v$ and the hits count $v(x)-\nu_v$. Levels constant on a prefix contribute nonnegatively and may be omitted. See [source (I)](https://github.com/artuskg/serious-integers-public/blob/e0f784767c6e51ad5a09518d9b71bd225f0f069a/attacks/wave-24/affine_cube_entropy.txt#L138-L142).

**Before reading the label.** Bit $k$ is active at $(v,j)$ when $v(u_k)-\nu_v<j$, so each level uses at most six bits. Give each free bit the sum of $\ell_h$ over its active levels. Relabel the free bits in nonincreasing order of these weights $w_1,w_2,\ldots$, breaking ties deterministically. At stage $i$ retain the levels still active after the true prefix of length $i-1$, with total weight $W_i$. Write $g$ for the restriction of $g_h$ to this prefix.

The [local test (B), (F)](https://github.com/artuskg/serious-integers-public/blob/e0f784767c6e51ad5a09518d9b71bd225f0f069a/attacks/wave-24/affine_cube_entropy.txt#L17-L126) supplies functions $-64\le L_g\le2$ of the remaining active bits, independent of the choice of label class. For fair suffix bits the mean of $L_g-f_h$ exceeds $1/1250$. Thus the weighted average $D_i$ of $f_h-L_g$ has prefix mean $\mu_i\le-1/1250$ when $W_i>0$. At zero weight (I) forces singleton classes and we set $D_i=\mu_i=0$.

**After reading the label.** The suffix is uniform on its actual class $\mathcal D$ given the prefix and $Z$. Let $A_i$ mean $|\mathcal D|\ge2^{0.290r}$. By [source (A), (B), (E)](https://github.com/artuskg/serious-integers-public/blob/e0f784767c6e51ad5a09518d9b71bd225f0f069a/attacks/wave-24/affine_cube_entropy.txt#L22-L85), one coupling of the uniform law on $\mathcal D$ with itself has diagonal mass below $1/5000$ on a large class. Simultaneously for every retained $g$, its agreement probability is at least $\mathbb E_{\mathcal D}L_g$. By (I) the weighted average of agreement minus hit is negative off the diagonal and at most one on it. Hence $-\mathbb E_{\mathcal D}D_i<1/5000$ on large classes. Subtracting the **pre-label** mean gives
$$
 (3/5000)\Pr(A_i)\le \mathbb E[1_{A_i}(D_i-\mu_i)] . \tag{K}
$$

**Stopping.** The classes shrink as the prefix grows, so the $A_i$ form an initial segment along each row. For each fixed partial sum of $D_i-\mu_i$, revealing bit $j$ changes its conditional expectation by at most
$$
 67\sum_{i\le j,\,W_i>0} w_j/W_i\le 402(1+\ln r)=K_0 .
$$
Only levels containing $j$ contribute after centering, each with range at most $67$, and $6W_i\ge(j-i+1)w_j$ by the order and support bound. The [bounded-increment estimate](https://github.com/artuskg/serious-integers-public/blob/e0f784767c6e51ad5a09518d9b71bd225f0f069a/attacks/wave-24/affine_cube_entropy.txt#L170-L179) bounds the expected maximum of these partial sums by $K_0\sqrt{2r\ln(r+1)}$. Thus (K) gives $\sum_i\Pr(A_i)<r/24576$. Reveal a bit only while the class is large. Each reveal costs at most one bit, and the first small class costs at most $0.290r$ bits for the entire suffix. The entropy chain rule gives (J).

## A2-R19-P · Conditional product growth

Under the hypotheses of (J), the sum alternative at denominator three already fails. Indeed $|A+B|\le3^r<N^{5/3}=|A||B|N^{-1/3}$ since each coordinate sum has three choices and $27<32$.

Take $U=\varnothing$, let $c$ be uniform on $C$ independently of $e$, and put $Y=x(e)c$. The pair $(e,Y)$ determines $c$, and $e$ determines $Z$. The entropy chain rule gives
$$
 \begin{aligned}
 r+\log_2|C|-H(Y)&=H(e\mid Y)\\
 &=H(Z\mid Y)+H(e\mid Z,Y)\\
 &\le H(Z\mid Y)+\alpha r .
 \end{aligned}
$$
The last step uses $H(e\mid Z,Y)\le H(e\mid Z)$ and (J). Consequently **if** $H(Z\mid Y)<(1/3-\alpha)r$, then $\log_2|AC|\ge H(Y)$ gives $|AC|>|A||C|N^{-1/3}$. This is the product alternative at [denominator three](serious-sum-product.md#1-conditional-forward-and-reverse-bounds). The extra entropy bound remains **Open** in this argument. This conditional implication leaves the [SP3 trimming criterion](serious-sum-product.md#2-a-lower-bound-on-the-old-price-and-an-exact-replacement-criterion) unresolved.

## Next steps

1. Check (K) on the true prefix classes against the [source proof](https://github.com/artuskg/serious-integers-public/blob/e0f784767c6e51ad5a09518d9b71bd225f0f069a/attacks/wave-24/affine_cube_entropy.txt#L144-L179), including zero remaining weight and the first small class.
2. For each product $y$, count the labels among its representations, weighting each label by its multiplicity. Bound their mean entropy with product weights $\Pr(Y=y)$ against the strict margin above, or exhibit a family exceeding it.

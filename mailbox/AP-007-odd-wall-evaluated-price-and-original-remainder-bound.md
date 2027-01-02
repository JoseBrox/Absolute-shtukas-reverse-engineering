# Ordinary prices for the unequal odd-wall tests and the original remainder

**AP-007, 2 January 2027.** This prices two genuinely different things: the evaluated arithmetic flags used after the fixed-cell exchange, and the original four-mark remainder. It also quantifies the complexity of the particular rational test maps. None of those ordinary or coefficient costs is identified with a primitive fixed-place/real-metric price for the moving measured quotient.

Use the actual unequal four-mark observer of the [odd-wall theorem](AP-007-odd-wall-full-unequal-information-subtraction.md), including the individual literal signed reads, the stated centered additions \(g_v\) and fixed evaluator \(i\). Let \(z_v\) be the four original weights, \(h\) their HN fibre, and \(h=R\dotplus(a+b)I(T)\) the exact original-observer decomposition. The price below is the original model's ordinary \(\Phi\) or its regularization \(H_\Lambda\), not the separate ordered local costs.

## Evaluated shrinking-mask flags can be cheap

For \(k\ge2\) take the whole first-digit interval \(\Theta_k=(\epsilon_k2^{-k},\epsilon_k]\), \(\epsilon_k=\min(b,1)k^{-3}\) for \(a\ge b>0\), and a finite geometric partition with relative mesh at most \(1/k\) (clip the final cell at the lower end). If \(t_J=\sup J\), then \(\sum_J t_J\le O(k\epsilon_k)\). Keep the exact odd offset and two mark budgets of the proof. Perform the exact exchange for each fixed profile before pricing the endpoints on the **same actual** independent \(2^k\)-box \(U_k\) and its actual translate \(U_k+T\). The house of every fixed named linear read on this box, shifted or unshifted, is \(O_T(2^k)\). The coordinate and signed reads are full on this mask; one can use the least-residue box and the full-pair linear-form rule. The fixed forms at \(\pm i\) are also full by completing the corresponding row to an invertible linear change in the full joint chart. It is not necessary to claim literal scalar uniformity modulo \(2^k\) in the possibly ramified coefficient field.

By [the j34 first-digit bounded-variation estimate](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/7d8268c2c38bb8235c9c4aded5a00131cb03191b/research/foundations-rebuild/print/the-arithmetic-height-of-a-first-digit-over-a-number-field.tex#L259-L277), a scalar ramp \(f=C\mu\,\mathbf1_J(\mu)/t_J\) incurs at most \(C_K\log M_V\cdot C t_J\): the only negative variation is the right-end drop. Each named evaluated mark uses bounded \(C\le\max(a,b)\); the output plane uses the two literal coordinate flags with \(C\le a+b\). Pricing piece by piece and summing gives ordinary upper \(O_{K,a,b,T}(k^2\epsilon_k)=O(k^{-1})\) for the actual evaluated endpoints. This is a new application of j34 to each transferred literal flag, not an assertion that arbitrary exchange preserves heights.

For the assembled endpoint on one fixed scalar row, price its **whole** profile instead of each piece. Its top amplitudes differ from the target \(A_v\in\{a,b,a+b\}\) by at most \(\epsilon_k\). At each interior boundary the downward jump is at most \(\epsilon_k+O(A_v/k)\); the last drop is at most \(A_v\). Thus the weighted negative variation is \(O(A_v\epsilon_k+k\epsilon_k^2)\), and the assembled evaluated endpoint cost is \(O(k\epsilon_k+k^2\epsilon_k^2)=O(k^{-2})\). The unshifted common padding is an independent summand, so conditional projection and subadditivity control its addition to \(h\) at the same penalty. This bounds the increment, not a possibly infinite absolute price of \(h\).

The first-digit case has zero stair: see [FourLines](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Tree/FourLines.lean#L228-L265). Each occurrence of a peak at the evaluator in the Wall recursion is the **unscaled** cell profile \(\gamma=\mu\mathbf1_J\) on one of the true scalar rows \(U_1\pm iU_2\), by the [odd pullback evaluator formula](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Tree/OddPullback.lean#L51-L74). It costs \(O(k t_J^2)\) when evaluated on that transferred box. There are \(O(1+q_J)=O_{a,b}(1+t_J^{-1})\) such occurrences per cell. Even charging every occurrence gives \(O(k^2\epsilon_k)=O(k^{-1})\). This does **not** price the whole pullback bundle or a high-order coefficient witness. The profile rounding error in the cone is \(O((\epsilon_k+1/k)\sqrt{k})\); the signed wrap error is independent and vanishes by the fixed-\(T\) j39 carry estimate. Both limits use the original marks.

## The rational maps themselves grow

At cell top \(t\), the actual construction has \(q=b/t+O(1)\), and odd offset \(d=(a-b)/t+O(1)\). Adjacent terminal Wall peaks use orders \(M_0=q+d+O(1),N_0=q+O(1)\), so the explicit source degree is \((a+b)/t+O(1)\). With the geometric mesh the maximal degree is asymptotic to \((a+b)/(\epsilon_k2^{-k})\). More generally within this terminal-peak implementation, \(L^2(d\mu/\mu)\) convergence to the constant \(a+b\) forces this leading lower bound: for each fixed \(\eta>0\) choose a near-full-amplitude point in \((\epsilon_k2^{-k},(1+\eta)\epsilon_k2^{-k}]\); its realized amplitude \( (2q+d)\mu\) must tend to \(a+b\) somewhere in that interval. Both cap budgets then tend to their individual targets, and the terminal degree differs from \(2q+d\) by \(O(1)\). Let \(\eta\downarrow0\). This is not a degree obstruction to every possible proof of the information equality.

The primitive projective heights of the particular [barycentric FourNodes maps](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Polynomial/ProjectiveLine/FourNodes.lean#L93-L159) grow at the same order. For orders \(2\alpha+1,2i_0+1\) and degree \(D=2(\alpha+i_0)+1\), let \(c_j\) be the odd coefficients with their reflected even coefficients. The same-span factors \(2(j-\ell)\) and the cross-span factors \(D-2j-2\ell\) in the nodal weights give
\[
 |c_j/c_0|={i_0\choose j}\prod_{\ell=0}^{i_0}
          \frac{D-2\ell}{D-2j-2\ell}.
\]
In particular the projective height is at least \(i_0\log2-\log(i_0+1)\). Conversely a proportional absolute coefficient row is \(\binom{D/2}{j}\binom{\alpha-j-1/2}{i_0-j}\): factor the odd cross-product by taking the complement of \([j,j+i_0]\) in \([0,2i_0]\), then combine the two factorials. Multiplication by \(4^{i_0}\) makes it integral, since each half-integral binomial of order \(r\) has denominator dividing \(4^r\). The binomial ceilings give magnitude at most \(2^D\) before that multiplication. The coprime polynomial pair therefore has projective height at most \((D+2i_0)\log2\), independently of extension of the base field; for example \((\alpha,i_0)=(1,1)\) gives \((X^5-5X^3,1-5X^2)\). With fixed interior weights the terminal \(i_0\) grows proportionally to \(1/t\). **The evaluated flags becoming cheap does not make these rational maps or their full polynomial charts cheap.**

## An original-mark ordinary bound without paying for those maps

The original exact subtraction preserves \(H_\Lambda\) at the same penalty, using free information and its native or approximated inverse. For the actual uniform \(25\times25\) observer it can be implemented with the chosen native whole negative on the old uniform coordinate sites; it is not necessary to use any of the odd pullback maps as witnesses for \(R\).

On the **unchanged** four marks \(0,\infty,\pm1\) and evaluator \(i\) use the [round-disc pencil bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Height/Lipschitz.lean#L389-L438). All finite marks and the evaluator are integral of house at most \(1\), and infinity is permitted. Hence, for any penalty,
\[
 H_\Lambda(R)=H_\Lambda(h)\le
   \sum_v H_\Lambda(g_v)+100\log2\,\big(\sum_v\|z_v\|\big)^2 .
\]
This follows using the actual original weights \(z_v\) and the zero price of their literal information parts.

An explicit sharper uniform-input certificate uses parameter radius \(1/3\), finite charts \(z=w+s_w X\) and infinity chart \([1:X]\), with \(s_0=1,\ s_{\pm1}=2,\ s_i=1+i\). Take \(\psi_v=s_v/(z-v)\) at finite \(v\), \(\psi_\infty=z\). In homogeneous coordinates use the numerator \(s_v X_1\prod_{u\ne v}L_u\) (finite) and \(X_0\prod_{u\ne\infty}L_u\) (infinity) over the product of all linear forms \(L_u\). These are integral with the correct nonzero own-centre evaluation. On the own chart \(X\psi_v=1\). For distinct finite points their differences divide both chart scales in \(\mathbb Z[i]\), and
\[
 \operatorname{Size}(X\psi_v)\le
 \frac{|s_v|/3}{|w-v|-|s_w|/3}\le1 .
\]
The cross sizes with infinity are at most \(1/3\) and \(5/9\); conjugate embeddings leave all listed absolute comparisons unchanged. These are the [integral pole-disc conditions](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FibreHeight/Poles.lean#L37-L65). If \(H_M(g_v)\le C_v\) for every penalty \(M\), the [uniform-input disc theorem](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Height/Lipschitz.lean#L365-L387) therefore gives
\[
 H_\Lambda(R)\le\sum_v C_v+\frac{\log3}{2}
                    \bigl(\sum_v\|z_v\|^2+\|h\|^2\bigr)
\]
for every \(\Lambda\), including the integrated ordinary price by taking the supremum. In particular with zero old additions the uniform-input bound is unconditional on the stated original four-mark model and needs no wall-map heights at all. It depends on actual weights; it is not a uniform-in-roster arithmetic price for arbitrary \(g_v\), nor a sharp growth bound on an original charged rough sequence.

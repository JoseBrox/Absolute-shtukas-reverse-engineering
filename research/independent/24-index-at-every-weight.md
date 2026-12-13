# IR22 — The marked boundary index at every retained weight

BN-01 and BN-06, F0.5c. Use the actual all-channel domain and the indexed lattice, period and mixed comparison hypotheses of IR21 for primitive positive triples $a+b=c>32$. As there, let $h=\log c$, $W=\log\operatorname{rad}(abc)$, $d_p=v_p(abc)$, and $K=\lfloor(1+h)^{1/5}\rfloor$. Write $I_k$ for the index of the actual CB98 finite boundary lattice in the full scaled dual and $\mathcal D_k$ for its degree with the original CB100 Deligne norm. The estimate uses the actual local image lattice of A32 and the same rational period specialization as AP65. [CP-IR21](../../checkpoints/CP-IR21-abundant-positive-degrees.md) · [CB98](../grh-comparison/91-compact-support-and-jet-determinants.md#cb98-the-compact-support-detector-as-an-exact-common-rational-evaluation-line) · [A32 odd-prime lattice at `c79e72d`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c79e72d0aa6e0c1473897feede7d03ab0b49c654/research/kummer-frobenius/A32/odd-primes.md)

**Theorem on the pinned arithmetic inputs.** For every even $4\le k\le K$, let $j^0_{p,k}$ be the intrinsic cyclotomic order of CB62, with infinity allowed. Put

$$
T_k=\sum_{\substack{p\mid abc\\p\,\mathrm{odd}}}
     \min\bigl(j^0_{p,k},(2d_p-k-1)_+\bigr)\log p,
\qquad
\mathcal E_k=\frac hk+k\sqrt{1+h}\log(2+h)+k^2\log(2+k)+\sqrt{1+h},
$$

where $x_+=\max(x,0)$. Uniformly over these weights and triples,

$$
\begin{aligned}
\log I_k&=T_k+O(\mathcal E_k),\\
\mathcal D_k&=W-h-T_k+O\bigl(\mathcal E_k+k\log(2+k+h)\bigr).
\end{aligned}
\tag{IR22.1}
$$

The mean absolute error in each identity over the full weight interval is $O(h/K)$ as $h\to\infty$.

## 1. A two-sided local bound at every active prime

For this section write $d=d'_p$ for the corrected active depth, with $d'_p=d_p$ at odd $p$ and $d'_2=d_2-4$ at active two. Use the AP65 classes $X,Z=Z_{\rm an}+C$ in the actual zero-valuation rational space, with $C$ the normalized cyclotomic bottom, and the AP69 marked relation $H=X-r_pZ$. Here $v_p(r_p)\ge d$, with equality at odd $p$. Let $L_p$ be the true integral-image lattice in that space and $L_p^{\rm quot}$ its image modulo the saturated $H$-line. Write

$$
s=\operatorname{ord}_{L_p}H,\qquad z=\operatorname{ord}_{L_p}Z,
\qquad b_{p,k}=\operatorname{ord}_{L_p^{\rm quot}}\bar Z .
$$

Let $j=j_{p,k}$ denote the raw cyclotomic order, allowing infinity where the bottom vanishes. Use the nonnegative weight allowances $E,E_0,A'_{p,k},L^*_{p,k},F_{p,k}$ of CB47 and AP69, with $E_0=E+|v_p(c_k)|$ where $c_k$ is the actual multiplier of the raw bottom. AP69.3 gives $\operatorname{ord}_{L_p}X\ge d-E$ and $\operatorname{ord}_{L_p}Z_{\rm an}\ge 2d-E$. AP54 gives the interval $[v_p(c_k)+j,v_p(c_k)+j+A'_{p,k}]$ for $\operatorname{ord}_{L_p}C$ when the bottom is nonzero. Therefore

$$
b_{p,k}\ge z\ge\min(j-|v_p(c_k)|,2d-E),\qquad s\ge d-E_0.
\tag{IR22.2}
$$

The latter bound uses $v_p(r_p)\ge d$ in $H=X-r_pZ$, including at two. The lower bound omits the cyclotomic term when $j=\infty$. [CB47](../grh-comparison/28-cyclotomic-inverse-mass.md#cb47-all-noncyclotomic-exceptional-allowances-are-summable) · [AP69.2–3 and AP54 saturation at C39](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/42-all-active-inverse.md)

If $j+|v_p(c_k)|+A'_{p,k}<2d-E_0$, the analytic part has strictly higher order than $C$, so $z=\operatorname{ord}_{L_p}C$. The condition $d+c_p+s>z$ of AP69.2 holds, where $c_p=v_p(3\,2^{k-1})$. Thus $b_{p,k}\le z+d+v_p(u)-s-a_p^{\rm top}\le j+O(F_{p,k})$, with $a_p^{\rm top}$ the top unit-log exponent of AP69 and $u$ its actual normalized scalar. In this case $j<2d$. In all other cases the nonbottom minor of AP69b gives

$$
b_{p,k}\le3d+L^*_{p,k}-s\le 2d+L^*_{p,k}+E_0.
$$

For finite $j$ in this second case, $2d-j\le |v_p(c_k)|+A'_{p,k}+E_0$. For infinite $j$, the upper bound applies directly to the depth $2d$. With (IR22.2) this proves the uniform local formula

$$
b_{p,k}=\min(j_{p,k},2d'_p)+O(F_{p,k}).
\tag{IR22.3}
$$

The nonbottom minor gives the same estimate at a zero bottom. Replacing the cap $2d'_p$ in (IR22.3) by $(2d'_p-k-1)_+$ costs at most $k+1$ per prime. The next step removes this loss at the large good primes.

## 2. A constant error at good primes above twice the depth

Let $S_k$ be the weight-normalization set of CB47.2, including every $p\le k+2$. Suppose $p\notin S_k$ and $p>2d$, where now $p$ is odd and $d=d'_p=d_p$. We use the good-normalization locus of CB39 and AP65. Put $M=k+1$. If $2d\le k$, the two actual directions are independent modulo $p$ by CB39, so $b_{p,k}=0$ and the new cap is zero. If $d\ge M$, then $p\nmid 2d$ and the residues of $d,2d$ lie outside the excluded ranges of A32's primitive-residue formula. AP54's allowance is zero and the multiplier of the raw bottom is a unit, so A32's $\nu$ is $j_{p,k}$. With $m=\min(j_{p,k},2d-M)$, that formula gives $b_{p,k}=m+1$ or $m+2$. [CB39](../grh-comparison/22-marked-rank-two-arithmetic-quotient.md#cb39-exact-joint-mod-p-detector-and-the-local-quotient-inverse-problem) · [AP65 at C39](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/39-faithful-marked-quotient.md#ap65a-the-two-actual-vectors-and-cancellation-at-2) · [A32 primitive-residue formula](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c79e72d0aa6e0c1473897feede7d03ab0b49c654/research/kummer-frobenius/A32/odd-primes.md#a-closed-order-formula-on-primitive-valuation-residues)

It remains to consider $k/2<d\le k$. Let $V$ be the integral moment basis matrix of A32 at the actual Tate coefficient with $D=2d$. In the raw Hodge coordinates, $S=V\operatorname{diag}(p^{-n})$, $1\le n\le M$, is invertible over $\mathbf Z_p$. After removing the row units of A32, its reduced columns are nonzero scalar multiples of $A(1/n)$, where $A(x)=(1,x,\ldots,x^k)^t$. Write $A(\infty)=e_k$. Applying $S^{-1}$ gives coordinates in these normalized columns. Dividing coordinate $n$ by $p^n$ then gives its actual lattice coordinate. We use both coordinate steps, since the minor estimate depends on the individual denominators. [A32 primitive-valuation basis](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c79e72d0aa6e0c1473897feede7d03ab0b49c654/research/kummer-frobenius/A32/odd-primes.md#when-pnmid-d)

By the leading terms in AP65.1 in the same Hodge coordinates, $p^{-d}X$ reduces to a unit multiple of $A(1/d)$ after removing the row units. Since $1\le d\le k$, its normalized-column coordinates reduce to a unit multiple of the $d$-th coordinate vector. The actual $X$ is integral here by the good-normalization moment calculation in CB39. After the division by $p^n$, its lattice coordinate $X_d$ is a unit and for $n\ne d$ one has

$$
v_p(X_n)\ge d-n+1 .
\tag{IR22.4}
$$

Likewise $p^{-2d}Z_{\rm an}$ reduces to a unit multiple of $A(1/(2d))$ in the row-scaled raw Hodge coordinates. If $C\ne0$, its raw valuation is $M+j$ as in A32, and its leading vector is a unit multiple of $A(\infty)$. One can also see the valuation by applying the normalized-column basis to the raw bottom direction. Its last coordinate reduces to a unit by the Vandermonde determinant with $A(\infty)$ appended, so division by $p^M$ gives exactly the bottom order $j$ from AP54.

Set $m=\min(j,2d-M)$. Here $2d\ge k+2$, since $k$ is even. The normalized-column coordinates of $p^{-(M+m)}Z$ are integral, and their reduction is a nontrivial combination of the coordinates of the two new nodes $1/(2d),\infty$. When the raw valuations differ, only the node of lower valuation contributes. When they agree, both contribute with unit coefficients. For any two of the column indices in $\{M-2,M-1,M\}$, the two new nodes remain independent after projection onto those two coordinates. Indeed append the two new columns to all the basis columns outside the projected pair. The determinant is a nonzero Vandermonde determinant, expanded on the last row for the column at infinity. The points are distinct because $M<2d<p$. Choose two indices in that set other than $d$. At least one of them, say $n$, has nonzero reduction for $p^{-(M+m)}Z$ in the normalized-column coordinates. In actual lattice coordinates this gives

$$
\operatorname{ord}_{L_p}Z\ge m,\qquad
v_p(Z_d)\ge M+m-d,\qquad v_p(Z_n)=M+m-n .
$$

These are statements about the actual $Z$, including the possibility of cancellation in one of the selected coordinates. Since $X$ is primitive and $v_p(r_p)=d>0$, the perturbation $r_pZ$ has positive order and $s=0$. In the $(d,n)$ minor of $X\wedge Z$, the product $X_d Z_n$ has valuation $M+m-n$, and by (IR22.4) the other product has valuation at least $M+m-n+1$. The wedge formula AP69.1 gives $b_{p,k}\le M+m-n\le m+2$. The lower bound $b_{p,k}\ge\operatorname{ord}_{L_p}Z\ge m$ proves, for the entire good-prime range under consideration,

$$
b_{p,k}=\min(j_{p,k},(2d_p-k-1)_+)+O(\mathbf1_{2d_p>k}).
\tag{IR22.5}
$$

## 3. Summing and restoring the actual marked index

For the primes in $S_k$, the total $O(F_{p,k}+k)$ error in (IR22.3) and its cap change, weighted by $\log p$, is $O(k^2\log(2+k))$ by CB47.2 and $\sum_{p\in S_k}\log p=O(k\log(2+k))$. This includes the possibly active dyadic place, where $j_{2,k}=0$, and the exceptional ternary comparison. For $p\notin S_k$ with $p\le2d'_p$, CB47 gives $F_{p,k}=O(k)$. Split these primes at $Y=\sqrt{1+h}$. For $p\le Y$ there are at most $Y$ integers to count and each has log at most $\log(2+Y)$. For $p>Y$ in this set one has $d'_p>Y/2$, so their log sum is at most $2\sum_p d'_p\log p/Y\le6h/Y$. The total error from these primes is $O(k\sqrt{1+h}\log(2+h))$. Over all other active primes the error in (IR22.5) has log sum $O(h/k)$, since $2d_p>k$ is necessary for any error. Here the total weighted depth bound is $\sum_p d'_p\log p\le3h$.

The transfer to $I_k$ uses both sides of the actual lattice comparison. Write $Q_p^0=p^{a_{p,k}}\mathbf Z_p\bar z$ in the CB41 rational generator with $f(\bar z)=1$. By AP69a its image before the $p^{a_{p,k}}$ scaling equals the class of $Z$ up to a unit. The same reduced factor occurs on both sides of the CB98 finite evaluation, so at an active prime the index exponent is $a_{p,k}+b_{p,k}^{\rm mix}\ge0$, with $b_{p,k}^{\rm mix}$ the order on the full mixed lattice. At inactive primes the index exponent is zero. The CB41.1 inclusions give

$$
-v_p(G_*)-v_p(u_0)\le a_{p,k}\le v_p(D_k^{\rm clr})-v_p(u_0),\qquad u_0\in\{1,3\}.
$$

Moreover CB49 and AP70.5 give

$$
b_{p,k}\le b_{p,k}^{\rm mix}\le b_{p,k}+v_p(D_k^{\rm clr}d'_p).
$$

Thus replacing the actual index by the sum of the zero-valuation orders has error bounded by $O(\log D_k^{\rm clr}+\log G_*+\log\operatorname{lcm}_{p\,\mathrm{active}}d'_p+1)$. This is $O(k\log(2+k)+\log(2+h)+\sqrt{1+h})$ by AP20 and CB41. These are absolute bounds on the comparison errors, so they apply even if an individual $b_{p,k}$ is negative. [CB41.1](../grh-comparison/23-weight-four-real-quotient.md#all-place-rational-comparison-at-weight-four) · [CB49](../grh-comparison/29-mixed-extension-lower-bound-test.md#cb49-exact-order-in-the-full-mixed-integral-image) · [AP70.5 at C39](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/43-mixed-coefficient-quotient.md#ap70c-exact-active-place-realization-with-the-original-marked-kernel-retained)

At odd $p$, CB62 gives $j_{p,k}=j^0_{p,k}+v_p(2^k-1)$. Replacing $j$ by $j^0$ in any of the caps changes the sum by at most $\sum_{p\,\mathrm{odd}}v_p(2^k-1)\log p\le k\log 2$. At two the raw order is zero, so it contributes no main term. Every odd contact prime is active in the specified domain. This proves the index identity in (IR22.1). Finally CB46 and CB100 give the exact real-norm comparison used in IR21, with the original forward covolume and $\log\|\eta\|$ errors bounded by $O(k\log(2+k+h)+\log(2+h))$. The log active radical differs from $W$ by at most $\log 2$, and the degree subtracts the actual $\log I_k$. This proves the degree identity. [CB62](../grh-comparison/37-cyclotomic-uniformizer-irregularity.md) · [CB46](../grh-comparison/27-all-weight-real-rank.md) · [CB100](../grh-comparison/95-real-deligne-compact-support-and-second-digit.md#2-the-real-metric-obtained-from-the-dual-coefficient)

## 4. A sharper summed index criterion

Put $B_k=\sum_{p\,\mathrm{odd},\ d_p\ge k+1}\log p$ and $\mathcal E'_k=\mathcal E_k-h/k$. On the good prime range of Section 2, the middle-depth minor gives $b_{p,k}=m$ if the raw orders of the analytic part and the cyclotomic part differ, with the zero bottom included by giving it infinite order. In fact the leading node of $Z$ is then a single new point, and its $M$-th normalized-column coordinate is a unit by the Vandermonde determinant with the first $M-1$ basis nodes. Since $d\le k<M$, one can take $n=M$ in the minor proof, giving $b_{p,k}\le m$ as well as the lower bound. If the two raw orders are equal, $m=2d-M\ge1$, and the bound $b_{p,k}\le m+2$ is at most $3m$.

At depths $d\ge M$, A32's primitive-residue comparison gives $b_{p,k}=m+1$ except for the possible cancellation at equality of raw orders, which gives $m+2$ with $m\ge1$. Thus in this range $m+1\le b_{p,k}\le3m+1$. The shallow range has $b_{p,k}=0$. Summing these bounds supplies one extra $\log p$ for each good prime with $d_p\ge k+1$. The missing terms in $B_k$ at the exceptional primes are absorbed by the same weighted $O(F_{p,k}+k)$ allowances as in Section 3. Restoring the two-sided lattice comparisons and removing the elementary smoothing as before proves

$$
T_k+B_k-O(\mathcal E'_k)\le\log I_k\le3T_k+B_k+O(\mathcal E'_k).
\tag{IR22.6}
$$

For the summed absolute error in (IR22.1), charge a good prime's constant error in (IR22.5) only to the weights with $k<2d_p$. There are at most $2d_p$ such weights, so the total log-weighted cost over all weights and good primes is $O(\sum_p d'_p\log p)=O(h)$. The other errors from the index transfer and smoothing are included in $\sum_k\mathcal E'_k=O((1+h)^{9/10}\log(2+h))=o(h)$, using $K=O((1+h)^{1/5})$. The summed real comparison error is $O(K^2\log(2+K+h))=o(h)$ as well. This gives summed absolute errors $O(h)$ in (IR22.1) and the announced means $O(h/K)$.

Finally, since $T_k,B_k\ge0$, summing (IR22.6) yields the equivalence along any family on the stated domain as $h\to\infty$

$$
\sum_k\log I_k=o(h)
\quad\Longleftrightarrow\quad
\sum_k T_k=o(h)\ \text{ and }\ \sum_k B_k=o(h).
\tag{IR22.7}
$$

This criterion concerns the actual unnormalized sum of finite indices in logarithmic form. The global degree and supported comparison gates require further estimates.

**Reproducibility.** The pinned A32 script `check_odd_primes.py` has SHA-256 `364d5ea4d0f3c890f1c10a4aa65253510d9c6928bf7011f4e408ff14760e7950`. Running `python3 -B check_odd_primes.py` with Python 3.12.14 on the pinned copy checks 297 pairs of bases in both directions and 2,053,072 Frobenius divisibility inequalities. These finite checks concern the A32 basis and coefficient formulas. The marked quotient, the middle-depth minor argument, and the index transfer use the proofs and comparison inputs above. [Pinned A32 checker](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c79e72d0aa6e0c1473897feede7d03ab0b49c654/computations/A32/check_odd_primes.py)

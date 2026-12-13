# IR41 — The full signed theta trace obstructs the homogeneous mark

**BN-03/04.** At the $215/96$ cusp, the failure in [IR40](42-strict-traces.md) survives the actual division indices, both moving signs, the isolated section, the smoothing with $13$, and the signed combination of the marked plane. This tests a single value after integration. The proof does not prescribe a separate value on each positive row.

## 1. Statement

Use the split fourth symmetric coefficient of [AP171](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/105-five-finite-gauge-and-exterior-defect.md) at $M=5^n$, $n\ge1$, specialized from the first-order disk to its marked point. Write $t=5^d u$, $q=t^2$ for the chosen half-nome and nome, where $d=2$ or $5$. The two native Frobenius endpoints have different values of $u$. Its residue in both cases is $23\bmod25$. Take the compatible roots and the field $L'$ of IR40 (1), with $U_n^M=u$ and $X=r_n^d U_n$, so $X^M=t$. Write $x=X^{M/5}$, $\zeta=\zeta_5$ and

$$
 \mathcal D_{d,j}=[\zeta]_5^j\cup K_5\left(
                    \prod_{b=0}^4(1-x\zeta^b)^{b^j}\right)
                 \in H^1_{\rm et}(L',\mathbb F_5(j+1)).
$$

For the three pairs $(d,j)=(2,1),(5,3),(5,4)$ this is nonzero by IR40. The $\mathcal D_{5,3}$ test uses the case $v=i+1$ at $i=4$, so there is no principal-unit condition there.

The mark of interest in the [RA157](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/65ef8d73a418d0bf1ed0e43fdadbabb6d37d2030/research/relative-addition-geometry/54-formal-boundary-residual-and-secondary-stencil.md) normalization is

$$
                 v=96g_a+119g_b-215g_c.
$$

Write $n_+,n_-$ for the two integers $96,119$ placed in order of the moving signs. The isolated label is $c$. Indeed [AP19](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/09-eisenstein-arithmetic-lattice.md) uses the Legendre parameter $96/215$ and labels $T_1,T_0,T_x$ by $a,b,c$. Dividing the Legendre coordinate by the parameter changes it to the $215/96$ chart, in which the old $T_x$ goes to the isolated root at one. Both orderings of the other two labels give the same nonvanishing conclusion.

**Theorem IR41.1.** On the oriented scalar support and integral trace assumptions of [IR36 §§2–3](38-supported-map.md), the projected, integrated, smoothed positive contribution of $v$ after reduction modulo five and extension to $L'$ is as follows. The projection takes $j$ bottom factors and $4-j$ factors of the specified endpoint top.

| Depth $d$ | Bottom count $j$ | Integrated value |
|---|---|---|
| $2$ | $1$ | $64(n_+-n_-)\mathcal D_{2,1}$ |
| $5$ | $3$ | $256(n_+-n_-)\mathcal D_{5,3}$ |
| $5$ | $4$ | $128(n_+-n_-)\mathcal D_{5,4}$ |

Every displayed value is nonzero. The full prescribed trace gives the same table after including the zero row and the monomial terms. **Every** raw class on the corresponding positive supports has zero projected trace in the indicated test. The first row of the table still gives an obstruction if all the positive supports of the two Frobenius endpoints are combined in one coordinate and arbitrary corrections on them are allowed in the common split coefficient. In that case the single top chosen three times is the depth-two top.

## 2. Scope of the raw test

For the pair $(d,j)$ put $i=j+1$. Every relevant positive row has equation $Z^M=5^w c'$ with $w\ge d\ge i$ and $c'\in\mathbb Z_5^\times$. The raw side of IR40 therefore gives zero for every projected class after the single common extension (1) there. This continues to hold for sums with integral coefficients and for an inverse-precision sum converging in the stated cochains, by reduction.

There is also a test for a single Cartier product of **distinct** positive factors in the same projective-line coordinate. Take its one-generator logarithmic support with the same oriented scalar Thom comparison, using the whole Cartier quotient. Restrict the resulting degree-one class to each of the factor rings. All these restrictions have zero sums on their respective blocks of generic roots modulo five. The integration of the product support is a linear combination of those sums. Indeed after the localization of IR36 §3 the trace is module-linear over the base, and the coordinate change $Z\mapsto\zeta_M Z$ preserves the entire equation, the Cartier orientation and the hyperplane integral. Thus the trace on generic idempotents is constant within each block. This proves the assertion even without identifying relative scalar factors between distinct blocks. There is no integral decomposition into disjoint factors in this argument.

For the first line of the table every positive factor from **either** Frobenius endpoint has $w\ge2$. The full symmetric coefficient splits on the common chart. The projected test therefore vanishes on all such raw corrections, including corrections using the other endpoint's supports. The weighted input from the depth-five endpoint has no monomial containing the depth-two top and thus does not enter this projection.

The possible isolated block $Z^M=-1$ is disjoint from all positive blocks over $O_n$, since the constants differ by units. In a support comparison one may restrict to the open deleting this block. By excision the positive-support fiber is unchanged. In fact on the complement of the positive support and on the overlap in the resulting Zariski cover, the positive equation is a unit and the corresponding fiber is zero. This applies both to the root-support and the ordinary open-complement fibers. Thus corrections on the isolated block cannot change a test of the **specified ordinary supported transfer** on the positive part. If one allows unspecified corrections there and asks solely for a total trace on the enlarged space, the vanishing statement of §2 concerns only the positive part. In particular we do not allow arbitrary additional supports of smaller contact in this test.

## 3. Complete finite sum

We use the torsion labels $0,+,-$ denoting $-1,t,-t$. The actual division and smoothing formulas are [RA192](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/65ef8d73a418d0bf1ed0e43fdadbabb6d37d2030/research/relative-addition-geometry/80-complete-theta-row-mixing-and-integral-reference.md), with the ordinary-power and level-four normalization of [AP34](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/17-full-tate-moment-comparison.md) and [AP42](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/23-higher-boundary-detector.md). The rows are

$$
 Z^M=\epsilon t^a,\qquad 0\le a<2M,\qquad
                   Z_b=\epsilon X^a\zeta_M^b \quad(0\le b<M).
$$

The moving labels use their indicated sign and odd $a$, and the isolated label uses sign $-$ and even $a$. The top is $2a$, and the bottom point is $\zeta_M^{4b}$ in this splitting, including the wrap of the section. After reducing modulo five the coefficient of the selected monomial is

$$
         c_j a^{4-j}b^j[\zeta]_5^j,\qquad
                 c_j=\binom4j2^{4-j}4^j .
 \tag{1}
$$

For $j=4$ the factor with exponent zero equals one even on the zero row.

Over $L'$ every signed monomial in $q,Z_b$ is a fifth power by the next radicals in the tower. This includes the monomials introduced by all $q$-shifts of the smoothing denominator. Thus they contribute zero even for $j=4$ and $M=5$, when $\sum_b b^4$ need not vanish modulo five. The zero row has coefficient zero for $j=1,3$. For $j=4$ its factor $1-Z_b$ gives the quotient $(1-(-1)^5)/(1-(-1))=1$ by the same norm and fourth-power sum as in IR40 §5. This keeps the actual isolated cyclotomic term in the test. The integral reference cocycle of RA192 §3 also restricts to zero here, since the cyclotomic character is one and the Kummer shift of the parameter vanishes on the absolute Galois group of $L'$.

Now use

$$
        g(q,Z)=(1-Z)\prod_{m\ge1}(1-q^m Z)(1-q^m/Z).
$$

The two exponent sequences are $\ell=a+2Mm$ for $m\ge0$ and $\ell=2Mm-a$ for $m\ge1$. In the second one replace $b$ by $-b$ modulo $M$. The coefficient (1) is then the same with $a$ replaced by $\ell$, since the total degree is four. Every positive $\ell$ of the indicated parity occurs twice. At fixed precision the products converge. Sufficiently high indices are trivial in the Kummer test, since a unit differing from one in valuation strictly above $n+1/4$ admits a $5^n$-th root by logarithm and exponential.

For each copy of $\ell$ multiply the units over each fiber with fixed $b\bmod5$. This gives $1-\epsilon x^\ell\zeta^b$. Its weighted sum vanishes at every $\ell\ge2$, by IR40 applied to $v=d\ell$. For $\ell=1$ the two moving signs give opposite answers. Indeed in $p=5$ Kummer classes, with $A_j$ as in IR40 (5),

$$
 A_j(x)A_j(-x)=\prod_b(1-x^2\zeta^{2b})^{b^j}
              \equiv A_j(x^2)^{2^{-j}}\pmod{L'^{\times5}},
$$

and the right side is trivial by the same contact test.

Finally take $C=13$. In the denominator $g(q,Z^C)$, restoring the fundamental interval by $q$-shifts introduces only the monomials already tested. The map $(a,b)\mapsto(Ca\bmod 2M,Cb\bmod M)$ permutes each marked parity set and the old coefficient is $C^{-4}$ times the new one. The complete smoothed moment therefore gives $C^2-C^{-4}$ times the $g$-moment. This factor is $3\bmod5$. The conversion to the individual torsion-label classes divides by $-4\cdot4!\cdot(C^2-C^{-4})$, a unit. Thus on the labels $+,-,0$ the answers are, respectively,

$$
        -\frac{c_j}{2\cdot4!}\mathcal D_{d,j},\qquad
        +\frac{c_j}{2\cdot4!}\mathcal D_{d,j},\qquad 0 .
 \tag{2}
$$

This computes the finite sum directly, including the smoothing. No reduction of an equality known only in rational cohomology is involved.

## 4. The integral column and joint obstruction

The AP19 coefficients are $b_4=-4/189$, $r_4=-31/32$. The eigenvalues of the inverse residue matrix are $-24$ on the sum-zero plane and $252/5$ on the sum line. Since $96+119-215=0$, the raw coefficients of the homogeneous column are $-24$ times $(96,119,-215)$. Thus **the column used here is integral at five with no extra factor of five**. Formula (2) gives $c_j(n_+-n_-)\mathcal D_{d,j}/2$. For $j=1,3,4$ the values $c_j$ are $128,512,256$, giving the table. On the integral sum column $5(g_a+g_b+g_c)$ the answer is zero by (2). The homogeneous test is independent of the treatment of the denominator on the sum line.

For a proposed comparison with simultaneous cup homotopies, assume the stipulated forgetful square from the two joint cup fibers to this underlying supported comparison. Applying the induced map of fibers carries the joint connecting class to the connecting class of the underlying transfer. By §2 the tested generic trace annihilates the image of the raw source in cohomology. It therefore factors on the cokernel embedded by the connecting morphism into the next cohomology of the comparison fiber. Its value on the homogeneous column is nonzero by the table. This proves an underlying obstruction to any simultaneous lift with that realization, before the choice of the two paths. A different operation lacking this underlying column, or an altered trace or support prescription, would need its own test. No arithmetic degree estimate is inferred.

See [CP-IR41](../../checkpoints/CP-IR41-marked-trace.md) for reproduction.

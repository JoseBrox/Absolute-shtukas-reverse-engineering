# IR6 — Finite Hodge obstructions on the unsplit Cartier chart

BN-03/04, F0.5c-C/E, on the three actual positive $p=5$, $l=1$ rows. Use the coefficient splitting of AP171 and its genuine fourth symmetric row, and keep the chart before adjoining the second root $W^M=1-r^vV$. With $M=5^n$, $n=1,2$, the contacts are $v=(1,5,2)$ in root, first Frobenius, second Frobenius order. Write $a=u_i$ for the unit of the positive row, $f=V^M-a$, $U=1-r^vV$ and $\eta=V^4/T_i^2$. The splitting root satisfies $T_i^M=u_i^2$. The first-bottom class is $\alpha=[A]_M\cup K_M(U)$, with $A=\eta^{32}$, as in RA199. We test this class before the weighted trace. [AP171](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/105-five-finite-gauge-and-exterior-defect.md) · [RA199](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/65ef8d73a418d0bf1ed0e43fdadbabb6d37d2030/research/relative-addition-geometry/86-exceptional-bockstein-correction.md)

## The ordinary exceptional companion

Let $A_0$ be the $5$-flat coefficient base with the $T_i$ included, before adjoining $r$. We may freeze the relative parameter at the marked point. Put

$$
q_r=r^M-5,\qquad R=A_0\langle r,V^{\pm1}\rangle/(q_r),\qquad
S=R/(f),\qquad E=R/(5^v),\qquad I=R/(f,5^v).
$$

Use the $5$-completed chart where $U$ is a unit. The ordinary cotangent complexes over $A_0$ are the completed regular-relation complexes in degrees $-1,0$. Their form generators are $dr,dV$. Their relation generators are $q_r,f$ on $S$, $q_r,q_c$ on $E$, and $q_r,f,q_c$ on $I$, where $q_c=5^v$ denotes the exceptional relation. Monicity of $q_r,f$ gives the finite free power bases, and $5^v$ is regular on $S$. We write $q_f$ for the cotangent generator of $f$.

The multiplicative ordinary syntomic Hodge map, followed by relative projection, sends weight $k$ to $\bigwedge^kL_{-/A_0}[-k]$ with derived coefficient reduction. In weight one the integral Bockstein of an $M$-torsion section $[G]_M$ is $K(G)$, whose Hodge image is $d\log G$. We use AP176's comparison on these ordinary rings. In Bhatt–Lurie, the multiplicative filtered construction is Construction 5.5.3, Notation 5.5.4 and Remark 5.5.7, the weight-one comparison is Theorem 7.5.6, the map on units is Theorem 7.6.2, and the syntomic Hodge map is Remark 8.4.16. [AP176](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/109-ordinary-weighted-cup-overlap-obstruction.md) · [Bhatt–Lurie, arXiv:2201.06120v1](https://arxiv.org/pdf/2201.06120v1)

On $S$ the cotangent differential is diagonal with entries $Mr^{M-1}$ and $MV^{M-1}$. These are nonzerodivisors. Write $y$ for a lift of the Hodge representative of $[A]_M$ in the relation module. Its Bockstein $d(y)/M$ equals $128\,dV/V$ modulo the integral cotangent differential. Subtracting $M$ times a relation vector adjusts the equality to hold on the nose and preserves $y\bmod M$. Since $d q_f=MV^{M-1}dV=Ma\,dV/V$ on $S$, injectivity then gives

$$
[A]_M\longmapsto (128/a)q_f\pmod M.
\tag{IR6.1}
$$

The same calculation gives $(4/a)q_f$ for $[\eta]_M$. Coefficient reduction on $S$ is computed termwise by $5$-flatness.

On $I$ compose the derived coefficient reduction with the canonical projection to ordinary coefficients $I/M$. This projection commutes with the maps from $S$ and $E$. In $\bigwedge^2 L_{I/A_0}$ over $I/M$, every differential vanishes: the derivatives of the two monic equations are multiples of $M$, and $d q_c=0$ relatively. Hence its $H^{-1}$ has independent $q_f\otimes dr$ and $q_f\otimes dV$ coordinates. By (IR6.1) and the image $d\log U$, the class $\alpha$ has these coordinates, up to the common exterior sign,

$$
-\frac{128}{aU}\bigl(v r^{v-1}V,\ r^v\bigr).
\tag{IR6.2}
$$

Every class from $H^1_{\rm syn}(E,\mathbb Z/M(2))$ maps to zero in both coordinates because the relation module of $E$ has no $q_f$. This uses the natural map to the ordinary coefficient tests even though $E$ and $I$ can have coefficient Tor. The power basis over $A_0/(M,5^v)$ gives the exact additive orders in the table.

| Precision | Coordinate | $v=1$ | $v=5$ | $v=2$ |
| --- | --- | ---: | ---: | ---: |
| $M=5$ | $q_f\otimes dr$ | 5 | 1 | 5 |
| $M=5$ | $q_f\otimes dV$ | 5 | 1 | 5 |
| $M=25$ | $q_f\otimes dr$ | 5 | 5 | 25 |
| $M=25$ | $q_f\otimes dV$ | 5 | 25 | 25 |

Thus the prescribed $\alpha|_I$ has no unscaled ordinary exceptional companion at five of the six endpoints. At $M=25$, $v=2$, even $5\alpha|_I$ has no companion at the original precision. RA199's matching path after inclusion into coefficients modulo $M^2$ is compatible with this obstruction, since inclusion followed by reduction to $M$ is zero. At $M=5$, $v=5$, one has $U=1-5V$ and $d\log U=0$ after ordinary reduction. The test at that endpoint requires a finer Kummer or Bockstein invariant.

## The total log-support exterior grade

Now use the relative base $B$ of AP181 with $r$ in the base and logged. Before adjoining $W$, put $R_B=B\langle V^{\pm1}\rangle$ on the same unit chart, $F=5^v f$ and $T_g=R_B/(g)$ for $g=F,f$. Write $L_g$ for the relative Gabber log cotangent complex with one additional log generator for $g$. Its explicit free presentation is

$$
L_g=\bigl[R_B q_g\longrightarrow R_B\,dV\oplus R_B e_g\bigr],\qquad
dq_g=g'(V)dV-g e_g.
$$

Here $e_g$ is the relative logarithmic differential. Adjoin a free logged variable and impose its equality with $g$ to obtain this presentation by the regular-relation complex. Under the total-to-strict map $e_F\mapsto e_f$ and $q_F\mapsto5^v q_f$, since $5^v=r^{Mv}$ belongs to the logged base. The strict relative residue cotangent uses $L_{T_f/B}$ without the additional generator. [AP181](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/114-total-cartier-log-support-correction.md) · [Koshikawa–Yao, Theorem 2.11 and Proposition 4.5](https://arxiv.org/pdf/2306.00364v1)

For all $k\ge1$ there is an explicit residue quasi-isomorphism of relative exterior complexes

$$
\operatorname{cofib}\bigl(\bigwedge^k L_{R_B/B}\longrightarrow\bigwedge^k L_g\bigr)
\simeq \bigwedge^{k-1} L_{T_g/B}.
\tag{IR6.3}
$$

Read the right side as an $R_B$-complex by restriction of scalars. Represent the cofiber by quotienting the termwise inclusion of the ordinary exterior forms. For an ordinary form $\omega$ of degree $h<k$, the two terms without and with the log form are $\gamma_{k-h}(q_g)\omega$ and $\gamma_{k-h-1}(q_g)\omega\wedge e_g$. In the filtration by ordinary form degree, their differential is multiplication by $\pm g$. The regularity of $g$ gives zero kernel and quotient $T_g$ in the second term. The residue map sends $\gamma_j(q_g)\omega\wedge e_g$ to $\gamma_j(q_{T_g})\omega\bmod g$ and annihilates terms without $e_g$. Its horizontal differential is induced by $g'(V)dV$, which is precisely the differential in $L_{T_g/B}$. This proves (IR6.3) by the finite filtration. The proof uses divided powers of relation generators and applies without a factorial denominator.

The induced residue comparison for $F\to f$ multiplies the coefficient of $\gamma_j(q_{T_f})\omega$ by $5^{jv}$. After derived reduction modulo $M$, projection to the ordinary coefficients on both sides commutes with this comparison. In $S/M$ the strict exterior differential vanishes. Therefore the $q_{T_f}\,dV$ coordinate of the image from the weight-three log cofiber is constrained to $5^v(S/M)$. The prescribed first-bottom Hodge class has coordinate $-128r^v/(aU)$ by (IR6.1) and relative projection, which removes $dr$. Its order in $S/(M,5^v)$ is

$$
5^{\max(0,\min(n,v)-\lfloor v/M\rfloor)},
$$

since $r^v=5^{\lfloor v/M\rfloor}r^{v\bmod M}$ in the free power basis. The profiles are $(5,1,5)$ at $M=5$ and $(5,25,25)$ at $M=25$. Thus the specified unscaled strict class cannot lift through this total-log Hodge comparison at the same five endpoints. This is a restriction on a comparison with the prescribed strict residue, in addition to the ambient transfer already constructed in AP177. [AP177](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/110-ambient-blowup-supported-row-transfer.md) · [AP125](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/69-absolute-cartier-residue-and-base-transfer.md)

## Higher sectors and scope

For $1\le j\le4$, the genuine AP171 split projection is

$$
\alpha_j=\binom4j2^{4-j}[\eta]_M^j\cup K_M(U).
$$

The ordinary test in $\bigwedge^{j+1}L_{I/A_0}$ over $I/M$ reads the $\gamma_j(q_f)dV$ coordinate

$$
-j!\binom4j2^{4-j}(4/a)^j\frac{r^v}{U}.
\tag{IR6.4}
$$

The factorial comes from multiplying the relation vector $j$ times in the divided-power algebra. All the displayed scalar factors outside $r^v/U$ are units at five. This gives the same ordinary $dV$ obstruction profile for each $j$. For direct log support use $k=j+2$ in (IR6.3), which imposes divisibility by $5^{jv}$ on (IR6.4). The detected order is $5^{\max(0,\min(n,jv)-\lfloor v/M\rfloor)}$. In particular at $v=1,M=25$ the order in the direct log test increases from $5$ at $j=1$ to $25$ for $j=2,3,4$, whereas the ordinary intersection detects order $5$ there.

The ordinary exclusions use the actual AP176 syntomic Hodge map. Application of the log-support obstruction to a higher gauge requires that its graded residue realize (IR6.3) and carry the specified AP171 projection to (IR6.4). AP181 and AP125 supply the explicit relative and fixed-base scalar interfaces. Adjoining $W$ trivializes $K_M(U)$ and removes these tests, so the unsplit qualification is essential. The full higher comparison with the original gauge, both native endpoint arrows and source ideals, and both integral marked cup homotopies remain open.

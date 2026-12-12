# IR36 — An obstruction to the supported weighted morphism with its proper source

BN-03/04. The difference between a morphism and the value of that morphism on one section is decisive here. We show that a lift of the [AP177](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/110-ambient-blowup-supported-row-transfer.md) morphism over its original ambient space would force **separate** agreement on the generic branches of the Cartier residue. [IR35](37-branch-periods.md) rules this out on the actual fourth symmetric coefficient. The argument allows arbitrary exceptional corrections in the same mapping problem.

## 1. Map, supports and conclusions

Keep the notation and hypotheses of IR35, with coefficient prime and residue prime five, $M=5^n$, $\Lambda=\mathbb Z/M$. On $X=\widehat{\mathbb P}^1_B$ the original divisor $C$ has equation

$$
t=Z^M-5^v a
$$

on the affine chart and is disjoint from infinity. Write $U=X-C$, $j_U:U\to X$. Under $Z=r^v V$ the equation pulls back to $5^v(V^M-a)$. In the ambient blowup its total Cartier divisor is $D+M E$, where $D$ is the strict transform and $E$ the exceptional divisor. We keep the original **single** generator, including the multiplicity. There is no independent logification by $D$ and $E$.

Work in the ordinary solid syntomic gauge category of [Kipp, Theorem 4.1.3](https://arxiv.org/abs/2608.15744) with finite coefficients. Braces denote Breuil–Kisin twists and we use cohomological shifts throughout. Denote the proper pushed unit of $D\to X$ by $K_X(D)$. The logarithmic and open-complement supports are respectively

$$
L_X=\operatorname{fib}\big(\mathbf1_X\to
       \operatorname{Tot}_b h_{b,*}\mathbf1_{H_b}\big),\qquad
 A_X=\operatorname{fib}\big(\mathbf1_X\to j_{U,*}\mathbf1_U\big).
$$

Here $H_\bullet$ is the saturated infinite five-power root nerve for the single Cartier chart and $h_b:H_b\to X$ its maps. One can form the diagram on the Cartier trivializations and glue, as it is the ordinary diagram on the complement. In particular restriction gives $L_X\to A_X$. Mapping from the unit gives the actual cochain fibers of [AP125–126](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/69-absolute-cartier-residue-and-base-transfer.md). This use of ordinary solid objects needs no general logarithmic six-functor theorem.

For the projected cup $\alpha=\alpha_j$ in IR35 (2), put $i=j+1$. The weighted AP177 map on this projection is

$$
f_\alpha:K_X(D)\xrightarrow{\cup\alpha}
 K_X(D)\{i\}[1]\xrightarrow{g_D} A_X\{i+1\}[3].
$$

The second arrow uses the actual ambient blowup transfer of AP177 §§1–3. The projection is taken after the original finite splitting of [AP171](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/105-five-finite-gauge-and-exterior-defect.md). In particular the arrow is tested on its given proper source, prior to forgetting the weight section, the unit Kummer factor or the individual input.

**Theorem IR36.1.** On the scalar residue and orientation inputs of §2 the image of $5^s f_\alpha$ in

$$
\pi_0\operatorname{cofib}\left(
   \operatorname{Map}_X(K_X(D),L_X\{i+1\}[3])\to
   \operatorname{Map}_X(K_X(D),A_X\{i+1\}[3])\right)
 \tag{1}
$$

is nonzero for every row and exponent in IR35.1. The maps inside the cofiber are mapping spectra. Equivalently this is the nonzero connecting obstruction in degree one of their comparison fiber. In particular,

* at $M=5,25$ the original positive $\ell=1$ rows of contact one and two are obstructed at their given precisions, as they are at every later level,
* a simultaneous scalar multiple of the fourth symmetric map on **all** positive moving contacts with the individual sources retained can lift only for the zero scalar in $\Lambda$. The least power $5^s$ that can work uniformly is exactly $s=n$,
* for $n\ge4$, already $4M/125+O(1)$ of the odd moving indices per sign require the last nonzero scalar test in IR35 (3), which fails on each of them. The same test applies to a prescribed full smoothed input of [RA192](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/65ef8d73a418d0bf1ed0e43fdadbabb6d37d2030/research/relative-addition-geometry/80-complete-theta-row-mixing-and-integral-reference.md) if its projected generic periods and integrated normalization are the ones in IR35 §6.

The proof also applies to a map of twisted cochain diagrams natural for the tests below, compatible with multiplication by classes from the base, and with the same residue and integration. A full lift with both marked homotopies and these realizations would give such a map on forgetting the homotopies and projecting. This is a necessary test of the higher comparison. It is not a classification of lifts in a different comparison category.

## 2. Scalar inputs and their domains

We identify the precise prior results used here.

1. The unit mapping spectra on ordinary objects recover syntomic cohomology. For the proper sources we use proper base change and the projection formula. These are Kipp, Theorem 4.1.3(C),(D),(E),(G) with the six-functor formalism. For finite coefficients apply derived reduction on the unit. This is an exact finite operation.
2. On the regular-equation charts the scalar Thom identification of [GT37](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a26553bc902baaeecc984869e18ca43cecc0be38/research/grh-comparison/62-vertical-cartier-endpoints.md) §1 and AP125, with its normal first Chern orientation, gives in weight $b$

$$
\operatorname{Map}_X(\mathbf1_X,L_X\{b\})
    \simeq R\Gamma_{\rm syn}(C,\Lambda(b-1))[-2].
 \tag{2}
$$

Here and below the mapping spectrum is written as the corresponding complex in cohomological notation. The comparison is natural on Tor-independent pullbacks of the equation. It uses the entire Cartier quotient. The native canonical and divided Frobenius comparisons enter before the scalar syntomic realization. No such identification for arbitrary higher coefficients is assumed.
3. On $X$ the map from (2) to ordinary cochains followed by projective-line integration is the monic trace for $C$, by the forget-support Gysin identification in GT37 §3 and AP125–126 followed by [AP164–166](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/100-finite-power-row-gauge-transfer.md). For $g_D$ this composite is the monic trace for $D$ by AP177 §3. Both use the same positive orientation. In particular the unweighted traces carry the unit to $M$, are invariant under simultaneous unit change of coordinate, and commute with the base action.

For clarity, the following verifies the chart hypotheses for the additional tests, beyond the initial AP171 calibration. The base and its monic cyclotomic extension are finite five-flat complete intersections over $\mathbb Z_5$. The affine charts of the projective line and the one-variable test spaces in §4 are quasisyntomic. The added prelog chart is a single free generator with regular equation for its value. Every Cartier equation used below is regular before coefficient reduction, including a product of the form $d u$ times a unit where $u$ is a smooth coordinate and $d$ a vertical nonzerodivisor dividing a power of five. These quotients are complete intersections with bounded five-power torsion. The free-root extensions at finite stages are monic finite free complete intersections. The completed union is quasisyntomic, with the same bound on torsion. Unit root ratios in the saturated nerve give the same flatness statement.

In particular the proof of (2) on these charts uses the regular-equation form of GT37. Over a fixed perfect prism resolve the affine test ring as a polynomial algebra resolution over the ring with the Cartier coordinate. Adjoin the free prelog generator termwise. The derived center is the ordinary quotient by regularity. The regular deformation charts are obtained by derived pullback from the coordinate pair, locally $sx=t$ and the complementary chart. The two-open projective pieces use finite Zariski descent. Thus the same polynomial resolution and oriented normal-line comparison apply, by [BLMP, Construction 3.13 and Theorems 3.20–22](https://arxiv.org/abs/2312.13129) and [Park, Construction 4.2 and Corollary 4.4](https://arxiv.org/abs/2404.04082). Equivalently use AP125's derived exterior comparison for both deformation squares. One may take as perfectoid cover on the base the extension from $\mathbb Z_5$ to $\mathcal O_{\widehat{\overline{\mathbb Q}_5}}$, pulled back to each test ring. This extension is five-completely faithfully flat and quasisyntomic by passage through finite DVR extensions. Its completed Čech terms receive a map from the perfectoid ring, and flatness and bounded torsion preserve the ordinary Cartier intersections. Descent of the ordinary cochains commutes with the limit along the root nerve. For the forget-support normalization on $X$, the compact deformation comparison in GT37 §3 uses the pullback of the same regular immersion, with the Chern class on the normal line and its trivialization at infinity. These uses of the scalar inputs require neither smoothness of the special fiber of the divisor nor purity for the singular raw-to-strict map.

For a map $w:Y\to X$ there is a natural map $w^*L_X\to L_Y$ in the required direction. Pull back the cone at each vertex and use the adjunction maps $w^*h_{b,*}\to h'_{b,*}w_b^*$, then the limit property. The root rings here are five-completely flat over the ambient ring, so the derived pulled nerve on the tests is the nerve of the pulled equation. The resulting map on sections is ordinary restriction of root cochains. On $K_X(D)$ proper base change is an equivalence with the pushed unit of the derived inverse image. This argument makes no assertion that pullback commutes with an unrestricted totalization.

## 3. Generic localization and the two trace normalizations

For a five-complete affine derived ring the formal and scheme complexes agree by [Bhatt–Lurie, (46)](https://arxiv.org/abs/2201.06120v1). Use [Bhatt–Mathew, Theorems 1.8 and 5.1](https://arxiv.org/abs/2202.04818v2). At modulus five, inverting $v_1$ of weight four in the graded syntomic complex gives the graded generic étale complex.

At modulus $5^b$ a common localizing generator can be chosen already on $\mathbb Z_5$. Indeed $\mathbb Z/5^b(4\cdot5^{b-1})$ is a trivial Galois line on $\mathbb Q_5$. Choose a generator lifting the generic image of $v_1^{5^{b-1}}$. By Theorem 1.8 on the regular DVR it lifts uniquely in degree zero to a syntomic class $\xi$, whose reduction modulo five is the prescribed power of $v_1$ by the same comparison. For all coefficient levels up to $b$, localization at this $\xi$ gives the generic comparison by induction on the coefficient triangles and exactness of filtered colimits. Its generic image is a graded unit at every level. The operations used here commute with multiplication by this base class with the corresponding twists. We use (2) **before** localizing, so do not pass a localization through a root totalization.

Base change to $B'=B\otimes_{\mathbb Z_5}\mathbb Z_5[\zeta_M]$, retaining all components. Define

$$
U_i=u_i T_i^{-(M-1)/2},\qquad V_0=\varepsilon U_i^\ell,\qquad
 z_l=r^v V_0\zeta_M^l,\quad l\bmod M.
$$

Then $U_i^2=T_i,\ U_i^M=u_i,\ V_0^M=a$. Both $C$ and $D$ split generically as products of $M$ copies of $B'[1/5]$, with roots $z_l$ and $V_0\zeta_M^l$ respectively. The coordinate map respects these labels.

After localization the two normalized monic traces are sums of components. For an explicit check independent of division by $M$ in $\Lambda$, take the **unweighted** integral trace of the same degree-$M$ map reduced at modulus $M^2$. The unit coordinate changes permuting the idempotents of the generic product give equal trace on each idempotent. Their sum has trace $M$. Thus at every geometric point each has trace one modulo $M$. This proves the degree-zero assertion after reduction. The projection formula gives the same normalization on arbitrary classes and twists, since every component is a copy of the base. Only the unweighted trace was used at the higher coefficient precision. The tested morphism stays at coefficient modulus $M$.

## 4. Separating the branches

Suppose $5^s f_\alpha$ lifts in (1). Its map on the unit gives

$$
\beta\in H^1_{\rm syn}(C,\Lambda(i))
$$

by (2), already before the cyclotomic extension. After that extension and localization, evaluate the lifted morphism on a generic idempotent $e_k$ of $D$. Let $\beta_{lk}$ be the component of this output on branch $l$ of $C$. We prove that it is zero for $l\ne k$.

Take the formal test

$$
Y_l=\operatorname{Spf}B'\langle u\rangle,\qquad
 Z=z_l+5^N u,\qquad N=v+3.
$$

The root differences $\zeta_M^j-\zeta_M^l$ for $j\ne l$ divide five in the cyclotomic integers, and $r^v$ divides $5^v$. In particular all $z_l-z_j$ are regular, and $5^N/(z_l-z_j)\in5B'$. On this test the literal pullback is

$$
t|_{Y_l}=5^N M z_l^{M-1}u
          \prod_{j\ne l}\left(1+\frac{5^N}{z_l-z_j}u\right).
$$

The final product is a unit. The equation is regular, so its derived center is the ordinary quotient. This quotient includes the full vertical factor. After inverting five it is exactly the section $u=0$ on branch $l$. The **derived** source $D\times_X Y_l$ has the same generic fiber since $C$ and $D$ are generically identified. For instance its equations are $V^M=a,\ r^v V=z_l+5^Nu$. In the five-flat monic algebra the second equation is regular because it is so after inverting five, where on the split branches it is a unit or a nonzero constant times $u$. No Tor truncation of the original conductor intersection is used.

By §2, evaluation of the lifted morphism on $e_k$ restricts to the evaluation on its restriction in the source over $Y_l$. This restriction vanishes after localization if $k\ne l$. On the residue side, Tor independence for the Cartier pullback identifies the restriction after localization with $\beta_{lk}$ by (2). This proves the off-diagonal vanishing.

Now forget support and integrate over $X$ on input $e_k$. The prescribed equality of morphisms and §3 give

$$
\beta_{kk}=\sum_l\beta_{lk}
     =\operatorname{Tr}_D(5^s\alpha e_k)=5^s\alpha_k .
$$

Summing the source idempotents gives the unit. Thus the original $\beta$ agrees with $5^s\alpha$ separately on each generic branch, in particular on the embeddings into the simultaneous splitting field in IR35. This contradicts IR35.1 and proves (1).

Any putative earlier scalar lift could be multiplied by the remaining power of five to give a lift at the last nonzero scalar. The rows in IR35 (3) exclude this at every $n$, while $5^n$ gives the zero morphism when the whole input is scaled. This proves the uniform assertion. It does not construct an unscaled homotopy for a fixed independently normalized mark.

## 5. Scope

This obstruction is detected on the first or second bottom projection of the actual weighted cup. The source and target remain those of AP177 with its required raw logarithmic comparison. Allowing an exceptional correction, changing a nullhomotopy or keeping the full derived overlap in this same mapping problem cannot remove its nonzero image in (1). Neither the native Frobenius arrows nor the two marked homotopies have to be identified with one another to draw this conclusion. A proposed simultaneous lift that has the indicated forgetful realization already fails the projected primary test.

The proof needs individual proper inputs or the corresponding natural operations on the test spaces. It does not apply just from equality of total traces or from a class defined after mixing and forgetting the row inputs. It also does not test a different log structure on the base that has no map to the specified raw residue with these properties. No inference of global positivity, or of impossibility of every arithmetic KS operation, follows. [CP-IR36](../../checkpoints/CP-IR36-supported-map.md) records the remaining tests.

# CP-S-Struct.2 — Integral self-dual relations: linking defect and actual Hodge costs

Explicit maintainer request, 14 December 2026; F0.7b/F0.5c-E,H, main 46e96f931974e0c58b866f562da6e9ad4ae8eefe, issue #37. Motivated by Alex's supplied toolkit §16.4 (field-level isotropic reduction/self-dual linear relations), extended independently below to integral composition and its actual weight-four Hodge test. Do not redistribute the private source. Credit H for the genuine native pure coefficients, neighboring sections and true metrics in [AHE41--44](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6873cd3c3e6d40fdf73f2e603abfa503a5868fa7/research/arithmetic-hodge-extension/27-selected-hodge-flags-and-joint-cost.md) and [AHE46](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6873cd3c3e6d40fdf73f2e603abfa503a5868fa7/research/arithmetic-hodge-extension/29-output-specific-weighted-hodge-comparison.md). These are selected *pure Hodge* arrows, not the original two higher supported marks.

## S-Struct.2a. Exact integral composition and its linking form

Let $R$ be a DVR, $K$ its fraction field, and $V$ a finite free module with a unimodular symmetric or alternating bilinear form $\beta$. All orthogonals use this form. For saturated isotropic submodules $I,J$ define the two integral self-dual relations
$$
 R_I=\{(x,y):x\in I^\perp,\ y-x\in I\},\qquad R_J\ \text{analogously}.
$$
Their actual composition uses one common intermediate *integral* element $y$. Put $S=I+J$, $S'=S_K\cap V$, $T=S'/S$, and $K_0=I\cap J$. Then the composition and its saturation in $V\oplus V$ are
$$
 C=R_J\circ R_I
  =\{(x,z)\in I^\perp\times J^\perp:z-x\in S\},\qquad
 C'=\{(x,z)\in I^\perp\times J^\perp:z-x\in S'\}.
 \tag{R1}
$$
Indeed, a decomposition $z-x=i+j$ gives the middle $y=x+i=z-j$, which automatically belongs to both required orthogonals. This also proves the formula over the fraction field, hence the saturation assertion. Over $K$ the composed relation is self-dual for $\beta\oplus(-\beta)$: the pairing cancels on the common middle, the matching equation has image $I_K^\perp+J_K^\perp=(K_0)_K^\perp$, and the discarded middle kernel is $(K_0)_K$. Dimension counting therefore gives $\dim_K C_K=\dim_K V_K$. By saturation, $C'$ is self-dual as a lattice relation. $C$ need not be saturated.

The exact finite defect of composing first and saturating afterwards is
$$
 C'/C\simeq \frac{S'\cap(I^\perp+J^\perp)}{S}.
 \tag{R2}
$$
This is the image of the difference map $(x,z)\mapsto z-x\bmod S$; its kernel is exactly $C$. Its image has the claimed form since every vector of $I^\perp+J^\perp$ has such a decomposition. A useful additional description is as the radical of a *finite linking form*.

In fact there is a perfect pairing
$$
 \lambda:T\times K_0^\perp/(I^\perp+J^\perp)\longrightarrow K/R,\qquad
 \lambda([t],[u])=\beta(i,u)\bmod R,\quad t=i+j,\ i\in I_K,\ j\in J_K.
 \tag{R3}
$$
Changes in the rational decomposition add elements of $(K_0)_K$; $u$ annihilates them. Changing $t$ by an integral element of $S$ gives an integral difference. For $u\in I^\perp$ the value is zero, and for $u\in J^\perp$ it is $\beta(t,u)\bmod R=0$. Thus the pairing is well defined.

To prove perfectness reduce first by $K_0$: it is saturated and isotropic, and $K_0^\perp/K_0$ is unimodular. Indeed choose a basis for $K_0$, use unimodularity and primitivity to find dual partners, and split off the resulting perfect block. The images of $I,J$ remain primitive and meet in zero. In this reduced lattice, identify $S=I\oplus J$. Restriction of $\beta$ identifies the image of $V$ in $I^*\oplus J^*=S^*$ with $(S')^*$, since $S'$ is primitive. The map $u\mapsto(\beta(-,u)|_I,0)$ modulo this image is onto the cokernel: subtract an extension of the $J$ functional using primitivity of $J$, then extend the $I$ functional. Its kernel is $I^\perp+J^\perp$. The finite cokernel $S^*/(S')^*$ is canonically paired perfectly with $S'/S$ by evaluation modulo $R$ (diagonalize the lattice inclusion). That pairing is precisely (R3).

Restrict the second entry to $S'\subset K_0^\perp$ to obtain a pairing $\lambda_T:T\times T\to K/R$. Then
$$
 \boxed{C'/C=\operatorname{rad}_{\rm right}(\lambda_T).} \tag{R4}
$$
This follows from (R2) and perfectness of (R3). For alternating $\beta$ the linking form $\lambda_T$ is symmetric modulo $R$, since
$\beta(t,t')=\beta(i,j')+\beta(j,i')=\lambda_T(t,t')-\lambda_T(t',t)\bmod R$.
For symmetric $\beta$ it is skew-symmetric, by the same calculation with a plus sign (alternating if 2 is invertible). Thus dimensions of the two isotropic kernels, even their sum over $K$, are not sufficient to determine the integral composition cost.

For example, for orthogonal $I,J$ the linking form vanishes, and the defect is all of $T$, including the saturation example of two nearby lines from the preceding discussion. For distinct primitive lines $I=Ri,J=Rj$, write $j=u i+\pi^m w$ in a basis $i,w$ of $S'$, where $m=\operatorname{length}T$ and $u$ is a unit if $m>0$. In the alternating case the linking form on the generator $w$ is $-u\pi^{-m}\beta(i,w)$; the composition defect length is $\min(m,\operatorname{ord}_\pi\beta(i,w))$. For symmetric unimodular form and residue characteristic odd, a cyclic $T$ has zero alternating linking form and the defect length is $m$. These are exact local composition formulas, not continuous deformation or global positivity statements.

This result supplies a useful integral replacement for the field-level rule: a pairing-preserving relation may legitimately avoid choosing a single global inverse on its full source, but it cannot freely discard its saturation/linking defect. The following actual test is more informative than a generic example.

## S-Struct.2b. The actual selected native weight-four Hodge relation

Use H's genuine pair $s_\pm=s_0\pm a$ of neighboring sections of the actual integral Hodge sequence, with nonzero $a:B\to IW$. At a bad place of the chosen stable field use the root chart $R=A[z]/(z^m-\pi_v)$, chosen jump $j/m=\theta_v$ in $(0,1)$, actual local Hodge basis $X=z^j w$, $Y=f=s_0(b)$, and
$$
 \alpha=t_v z^{-j},\qquad a(b)=t_v w,\qquad v(t_v)\ge1.
$$
This is a nonzero integral element of $R$ of grade $-j$. At a good place take $R=A$, $j=0,m=1$, $X=w$, $\alpha=t_v$. The actual pure native coefficient is $V=\operatorname{Sym}^4(RX+RY)$, with its genuine symmetric cup into the fourth power of the determinant line. In the generic fiber, trivialize this line by $(X\wedge Y)^4$ and normalize the symmetric form by
$$
 \beta(u^4,v^4)=\det(u,v)^4 .
$$
This is H's actual symmetric cup (use the integral multiplier 12 at primes 2 and 3); scaling by a nonzero scalar does not change orthogonality. At primes at least 5 it is perfect over the native root DVR with that determinant twist. At 2 or 3 below we compute *rational* self-dual relations intersected with the actual lattice, not a false perfect integral pairing. At all primes the cup against a pure fourth power is integral in these units: for $e_i=X^iY^{4-i}$,
$$
 \beta(e_i,(Y+\alpha X)^4)=(-\alpha)^{4-i},\qquad
 \beta(e_i,(Y-\alpha X)^4)=\alpha^{4-i}.
 \tag{R5}
$$
This follows by symmetric polarization of the underlying determinant; the multiplier 12, if used, is common to the equations.

Consider the two actual pure isotropic lines in $V$,
$$
 I=Ru,\quad J=Rv,\qquad u=(Y+\alpha X)^4,\quad v=(Y-\alpha X)^4.
$$
(The symbol $v$ for a vector here is distinct from a finite place.) Both are homogeneous of grade zero, primitive (their $Y^4$ coefficient is 1), isotropic, and independent over the fraction field since $\alpha\ne0$. Let
$$
 w_0=\frac{v-u}{8\alpha}=-XY^3-\alpha^2 X^3Y .
$$
Then $S'=Ru\oplus Rw_0$: the first two coefficient rows of this pair have a unit determinant. Since $v=u+8\alpha w_0$,
$$
 S'/S\simeq R/(8\alpha)
$$
with generator $w_0$ of grade $j$. For odd residue characteristic and perfect pairing, this cyclic defect could be detected by (R4); here an explicit simultaneous middle test works at **all** primes, including the dyadic and ternary ones without assuming perfect cup there.

Take
$$
 x_0=\alpha^2 e_3+\alpha^3 e_4,\qquad z_0=x_0+w_0.
$$
By (R5), $\beta(x_0,u)=-\alpha^3+\alpha^3=0$ and $\beta(z_0,v)=2\alpha^3-2\alpha^3=0$. Thus the actual pair $(x_0,z_0)$ lies in $C'$, and its difference is the generator $w_0$. Equation (R2), which only uses the rational orthogonals and integral lattices, now shows
$$
 \boxed{C'/C\simeq R/(8\alpha)\text{ in generator grade }j.}\tag{R6}
$$
No arbitrary change of metric or of the selected section is involved. The middle lift is unique over the fraction field because $I_K\cap J_K=0$. For this pair its middle is $x_0-u/(8\alpha)$, so the exact denominator is sharp; every pair in $C'$ has its unique middle integral after clearing by $8\alpha$. The latter follows because $(8\alpha)S'\subset S$, or by solving the two coefficients in $S'=Ru+Rw_0$. This proves the least root clearing exponent, not merely a bound on a determinant. The composition is nonzero and pairing-preserving over the fraction field; $C'$ is its saturated relation. It is not a map to two independent copies of the output line of AHE44.

### Exact coarse, root, and original-base costs

At a bad place set $s_v=v(8t_v)$, in the original DVR valuation. The defect above has root exponent $E=m s_v-j>0$. Its *degree-zero* length is $s_v-1$: indeed the monomials $z^{m-j+tm}w_0$ (for $t\ge0$) are the complementary grade-zero powers, and those of exponent below $E$ give exactly $s_v-1$ factors in the length. More explicitly the invariant of this cyclic graded quotient is an original-DVR cyclic module killed by $\pi_v^{s_v-1}$, since the free line with generator $w_0$ has invariant generator $z^{m-j}w_0$. At a good place its length is $s_v$. Grade invariants are exact; the unique middle of an invariant pair is invariant. Thus these are also the precise least clearing exponents of the middle lift on the respective coarse lattice. They apply to the saturation of the actual invariant composition, because the upstairs saturated quotient is torsion-free and the finite invariant defect is exact. The full root-module clearing exponent normalized to the original valuation is $s_v-\theta_v$ at a bad place. Clearing the entire native chain by an original-base scalar requires the integer ceiling $s_v$, not the cheaper coarse exponent.

These comparisons are on the actual root and degree-zero lattices with their respective twists. We do not assert that the coarse symmetric cup is unimodular or that the rational perfect relation becomes a pairing-perfect free inverse at the wild primes. The saturated relation and raw composition are distinguished by (R6).

### Real middle lift in the actual Hodge metric

At an embedding use H's orthogonal unit Hodge vectors $W_0,V_0$, $Y=V_0+y W_0$, and physical nonzero section difference $x W_0$, with $|x|,|y|\le C_0$ on the actual bounded-metric deficit family of AHE43--46. Replace the local formal $\alpha,X$ in the rational construction by $x,W_0$. The generic relations use the same isotropic lines; all determinants may be normalized by their common determinant line. Give the input pair the product of the actual symmetric quotient Hodge metrics, restricted to the rational relation, not an optimized new metric. The middle map is a single global rational linear map, defined by the unique decomposition of the difference in the two lines.

The smallest singular value of the two-column map $[u,v]$ is bounded below by $c(C_0)|x|$ when $0<|x|\le C_0$: change from the orthogonal basis to $Y,W_0$ by a uniformly bounded shear and inverse shear, and read the first two monomial coefficients, $d_0=\lambda+\mu,\ d_1=4x(\lambda-\mu)$ for a difference $\lambda u+\mu v$. Hence the unique middle has operator norm at most $C(C_0)(1+1/|x|)$ on the actual pair relation. All norms of the fixed-degree monomials are those of H's symmetric quotient metric (squared norm $1/\binom4i$ in orthogonal Hodge units).

For the reverse lower bound use the explicit pair $(x_0,z_0)$ of (R6) with $W_0,Y,x$ substituted. Both vectors are uniformly bounded in this metric, since
$$
 w_0=-W_0Y^3-x^2 W_0^3Y,\quad
 x_0=x^2W_0^3Y+x^3W_0^4 .
$$
The unique middle is $x_0-u/(8x)$, whose norm is at least $1/(8|x|)-O_{C_0}(1)$, since $\|u\|=\|V_0+(y+x)W_0\|^4\ge1$. For sufficiently small nonzero $|x|$ this gives a lower bound of order $1/|x|$ on the operator norm. On the remainder of the bounded range $-\log|x|$ is bounded, so the positive log of the actual norm satisfies uniformly
$$
 \log^+\|\mathrm{middle}\|_\sigma=-\log|x_\sigma|+O_{C_0}(1).
 \tag{R7}
$$
This is the actual cost of recovering the common middle from a saturated relation, not the cost of retaining the unsaturated fiber product as source. Using the latter would retain the finite index (R6) and its own metric rather than supply the independently prescribed saturated outputs for free.

Write $h_F$ for H's normalized height, $\bar n=\log N(I)/[K:\mathbb Q]$, $\bar\theta=\sum_{v\ {\rm bad}}\theta_v\log Nv/[K:\mathbb Q]$, and $d_a$ for the actual divisor degree of the section difference as in AHE44. The product formula (44.1) gives
$$
 [K:\mathbb Q]^{-1}\sum_\sigma\log|x_\sigma|=d_a-2h_F-\log\pi_{\mathbb R}.
$$
Combining the exact finite bounds with (R7) proves the three cost comparisons on this actual family:
$$
 \begin{aligned}
 \operatorname{cost}_{\rm coarse}(\mathrm{middle})&=2h_F-\bar n+O_{C_0}(1),\\
 \operatorname{cost}_{\rm root}(\mathrm{middle})&=2h_F-\bar\theta+O_{C_0}(1),\\
 \operatorname{cost}_{\rm original\ base\ clearing}(\mathrm{middle})&=2h_F+O_{C_0}(1).
 \end{aligned} \tag{R8}
$$
Here the positive-log costs use the actual lattices and real pair norm just defined; the finite factor 8 instead of 2 contributes $3\log 2$, absorbed in the stated bounded term. The single middle map is rational and global; no independent local choices are needed. Keep the actual fixed-field and stable-model assumptions of H. The real boundedness hypothesis holds on the rational semistable/fixed-field deficit families of AHE43, with their actual field constants.

The coarse relation convention can improve the selected weight-four coarse joint-map charge $2h_F+O(1)$ of AHE44 by the conductor term, but the object is different: it is a self-dual relation with a prescribed intermediate coefficient, not two independent Hodge outputs or the original supported comparison. This result quantifies exactly why a native/base-cleared lift of this relation does not evade the height-sized barrier. Do not infer a lower Hodge-size inequality or independent degree by ignoring the conductor/saturation cost or changing the output metric. It is a useful exact same-object comparison test.

## Scope and next decision

The linking-defect formula is a general integral composition tool whenever the actual pairing is perfect and the isotropic sublattices are primitive; the explicit pure Hodge calculation treats all primes with the actual (possibly nonperfect integral) cup. The cost in (R8) is for the unique middle of these two actual selected relations. It does not exclude different relations, differently typed output-specific maps (AHE46), or derived relations on C/E's original coefficient. A new actual relative correspondence would have to exhibit its two maps, isotropic kernels, pairing and both original homotopies, and calculate the corresponding induced/saturated image and higher Tor/conductor terms. The theory here gives a precise finite defect and real-norm test for a candidate, not an assumed identification with the original relative addition geometry. No independent degree, higher syntomic comparison, or promotion of RAG-P1/AHE-P1.

**Verification and refresh.** [Exact checker](../../computations/support/structural-tests.js) and [executed output](../../computations/support/structural-tests-output.json) include 12,480 homogeneous invariant-length/base-clearing cases, 80 actual polynomial Hodge coefficient and exact Smith-span/denominator checks, and 90 finite cyclic linking-radical tests. All passed. These tests are on the indicated identities and valuation examples, not a new numerical real AGM calculation or kernel replay. The real norm inequalities are symbolic in the true Hodge metric on AHE43's bounded family. At publication main advanced to CP088, 892a78a4d96190986512de07efebb37f242a85eb, with H10 unchanged and H-009/E-042 active. The proof uses the pinned H10 pure coefficient, not CP088's new joint pressure order or unbuilt higher marked arrows. No new workstream activated.

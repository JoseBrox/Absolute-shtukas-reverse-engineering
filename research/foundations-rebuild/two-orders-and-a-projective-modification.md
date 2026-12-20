# Two orders and a projective modification

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/94354d1aca9b17d26ca9b8c0ff67213139c29c59/research/foundations-rebuild/two-orders-and-a-projective-modification.md).*

**AP-007.12d.** The moving six coordinates in the [181-reader comparison](the-integral-pencil-of-the-181-readers.md) can be constructed from the inclusion of two orders in $\mathbf Q^3$,
$$
 \begin{split}
 R&=\{(x_0,x_1,x_\infty)\in\mathbf Z^3:
              x_0\equiv x_1\bmod d,\quad x_1\equiv x_\infty\bmod m\},\\
 R^+&=\{(x_0,x_1,x_\infty)\in\mathbf Z^3:x_0\equiv x_1\bmod d\}.
 \end{split}                                                         \tag{1}
$$
The original parameters are $d=2,m=7$. The construction works for coprime integers $d,m>1$. It uses only one multiplication between lattices and its signed transpose. We will derive this multiplication from a modification of an arithmetic curve. The center of the endomorphism sheaf recovers the modified curve from the comparison.

This gives a second source of a positive metric, using the trace of the order and the two parameter points as coordinates. There is also a sharp obstruction. **No metric making the three rational support spaces orthogonal agrees even conformally with the native word metric on this comparison.** Recovering the algebra of the comparison and recovering all its measured geometry are different problems.

## 1. The multiplication

Work in the split rational algebra with components numbered $0,1,\infty$. Put $\mu=(-d,dm,m)$ and $r=t-s$. Take the linear family
$$
     \mu R^+\xrightarrow{\ (t,r,-s)\ }R
$$
by componentwise multiplication. Both congruences in the target hold because the corresponding two entries are divisible by the modulus. Use the bases
$$
 \begin{array}{c|ccc}
  R&(-d,0,0)&(0,0,-m)&(1,1,1)\\
  \mu R^+&(-d,dm,0)&(0,d^2m,0)&(0,0,m) .
 \end{array}
$$
They span by (1). In these bases the matrix is
$$
         M=\begin{pmatrix}
              g&dmr&0\\ dr&d^2r&s\\ dmr&d^2mr&0
            \end{pmatrix},\qquad
           g=t+mr,\qquad \det M=-d^2mstr.                            \tag{2}
$$
Indeed $(x_0,x_1,x_\infty)$ has target coordinates $((x_1-x_0)/d,(x_1-x_\infty)/m,x_1)$. The multiplier rings of the two lattices are exactly $R^+$ and $R$ since they are principal fractional modules over those rings. Passing between the orders removes the congruence at $m$.

Use the alternating block $\left(\begin{smallmatrix}0&M\\-M^t&0\end{smallmatrix}\right)$. At $d=2,m=7$ append six copies of $sJ$ and the fixed zero block of size 163. By [AP-007.12b (1)](the-integral-pencil-of-the-181-readers.md#1-one-basis-for-the-family) this gives both original forms in one integral basis. The congruence in that note, or the labelled embedding of its support, is still needed to evaluate them on individual readers.

## 2. Starting with the arithmetic curve

Let $X=\mathbf P^1_{\mathbf Z}$ with coordinates $s,t$ and take
$$
          D=V(d^2m\,s t(t-s)).
$$
It consists of the three disjoint horizontal sections $H_0,H_1,H_\infty$ at $[1:0],[1:1],[0:1]$, together with $V_{d^2}=\mathbf P^1_{\mathbf Z/d^2}$ and $V_m=\mathbf P^1_{\mathbf Z/m}$. These two vertical parts are disjoint. A local function is a tuple on the five components with equal restrictions at the six intersections, using the full rings of thickness $d^2$ and $m$. Indeed the ideals of the horizontal union and the vertical union intersect in their product, since the horizontal equation is a nonzerodivisor even after reduction modulo $d^2m$. Apply the exact sequence for two ideals.

Make the following finite modification, with resulting algebra $E$ over $\mathcal O_D$.

1. Drop the compatibility of $H_0$ with $V_m$.
2. Drop the compatibility of $H_\infty$ with $V_{d^2}$.
3. On $V_{d^2}$ enlarge its sheaf of rings inside the localization away from $g=0$ by adjoining
$$
                        \epsilon=d\,t/g .
$$
Keep the other four compatibilities.

The last operation is well-defined. The section $g$ is a nonzerodivisor on the thick component and $t$ is invertible in local coordinates along $g=0$, since $(d,m)=1$. This section misses $H_0,H_1$ there. It can meet $H_\infty$, which is why the second separation matters. We have $\epsilon^2=0$. Modulo the original sheaf of the thick component the extra functions form one copy of $\mathbf Z/d$ on $g=0$. Indeed on the chart $t=1$ the multiplier $a$ satisfies $ad/g$ regular exactly when $a\in(d,g)$, as is seen by restriction modulo $g$ where the annihilator of $d$ is $(d)$.

Thus $E/\mathcal O_D$ has a filtration with factors $\mathbf Z/m$, $\mathbf Z/d^2$, $\mathbf Z/d$ at the indicated sections. This is a statement on the surface, before taking global sections. The successive quotients follow by taking the differences across each dropped compatibility, then the extra functions on the thick component. Write $\widetilde D=\operatorname{Spec}_D E$.

## 3. Global sections recover the multiplication

Use the primitive coordinates $(1,0),(1,1),(0,1)$ for the tautological line on the three sections. Claim
$$
     \boxed{\quad H^0(E)=R,\qquad H^0(E(-1))=\mu R^+,\qquad
                   H^1(E)=H^1(E(-1))=0.\quad}                       \tag{3}
$$
In the first two identifications take restriction to the three horizontal sections. Both restrictions are injective.

Here are the details. On $V_m$ the untwisted sections are constants, and the negative twist has none. On the enlarged $V_{d^2}$ the untwisted sections are
$$
                     a+b\,d t/g,\quad
          a\in\mathbf Z/d^2,\quad b\in\mathbf Z/d .
$$
For the negative twist they are $d b/g$ with $b\in\mathbf Z/d$. Indeed these sections lift every section of the extra quotient just computed, and the original sheaves have the usual line bundle cohomology. The first cohomology vanishes on each piece for both twists. For the matching sequence the maps from the horizontal sections onto all four groups of differences are surjective on global sections. At $H_1$ use the Chinese remainder theorem and at the other two sections there is just one condition each. This proves both vanishing claims.

For degree zero the two values on the thick component at $0,1$ are $a,a+db$. They produce exactly the first congruence in (1), with unique $a,b$. The constant on $V_m$ produces the second congruence with unique value. This proves the first identification as a ring.

For degree $-1$ write the three horizontal values as $x_0,x_1,x_\infty$. The equations are
$$
       x_0\equiv -db/m,\quad x_1\equiv db\pmod{d^2},\qquad
       x_1\equiv x_\infty\equiv0\pmod m .
$$
The inverse of $m$ in the first equation is taken modulo $d^2$. Equivalently
$$
   (x_0,x_1,x_\infty)=(-d y_0,dm y_1,m y_\infty),
                  \qquad y_0\equiv y_1\bmod d .
$$
Again the vertical values are unique, proving (3).

Apply the diagonal resolution of [AP-007.12c §1](recovering-integral-relations-on-the-projective-line.md#1-the-paired-correspondence) to $E$ before adding a pairing. It gives the map $t\,m_s-s\,m_t$ on the two global modules. On each horizontal section this is multiplication by $t,t-s,-s$, respectively. By injectivity in (3) this is exactly (2). In particular
$$
        0\longrightarrow(\mu R^+)\otimes\mathcal O_X(-1)
         \xrightarrow{M}R\otimes\mathcal O_X
         \longrightarrow E\longrightarrow0.                         \tag{4}
$$
The structure sheaf of the modified curve suffices. No auxiliary choice of line bundle on that curve was made.

## 4. The conductor and the recovery of the curve

Let $\mathfrak c$ be the conductor, the ideal of $a\in\mathcal O_D$ with $aE\subset\mathcal O_D$. In addition to the ordinary gluing of $\mathcal O_D$, impose the following conditions on $a$.

* On $H_0$ it is divisible by $m$, and on $V_m$ it vanishes on $H_0$.
* On $H_\infty$ it is divisible by $d^2$.
* On $V_{d^2}$ it belongs locally to $I_\infty(d,g)$, where $I_\infty$ is the ideal of $H_\infty$ there and $g$ is written in a local trivialization.

For the first two separations the values on the two sides must vanish on the separated intersection, since multiplication by $E$ can vary the two values independently. On the thick component write a function vanishing on $H_\infty$ as $u a'$ with $u$ a local generator of $I_\infty$. Its product with every enlarged function must still be regular and vanish there. Since $u$ is a nonzerodivisor this says $a'\epsilon$ must be regular, which gives $(d,g)$ as in §2. These conditions suffice as well. In particular at the native point over 2 with $t=1$ the vertical ideal is
$$
                s(2,8-7s)=s(2,s)\quad\text{in }(\mathbf Z/4)[s].
$$
Keeping only the reduced crossing would miss this product. On the enlarged component $(d,g)$ is generated by $g$ near $g=0$ since $t$ is a unit. Thus $\mathfrak c$ is invertible as an $E$-module, with the other local generators given by the separated branches or by 1 away from the modifications.

Let $\mathcal P$ be the principal parts sheaf in AP-007.12c. The submodule killed by the cubic equation $f=d^2mstr$ identifies with $\mathcal O_D(2)$ by division by $f$ in the twist $-1$. Consequently
$$
       \mathcal H om_X(E,\mathcal P)=\mathfrak c(2).
$$
Indeed any $\mathcal O_D$-map $E\to\mathcal O_D$ is multiplication by its value on 1. This holds away from the finitely many modified points and extends by the absence of nonzero sections supported only at those points in $\mathcal O_D$. For example at such points a local equation of a transverse section avoiding the component directions is a nonzerodivisor. Equivalently use that $D$ is a Cartier divisor in a regular surface and has no embedded points. The allowable multipliers are exactly the conductor.

It follows from (4) and its transpose that the alternating block in §1 has cokernel
$$
                      E\oplus\mathfrak c(2)
$$
with the hyperbolic pairing, given up to sign by $(x b'-x'b)/f$ modulo regular sections. With $k$ extra planes $sJ$ the sheaf also has $2k$ copies of $\mathcal O_{H_\infty}$ with their own pairing. The **center of the endomorphism sheaf** of this entire torsion sheaf is $E$, independently of $k$. Indeed all three types of summands are $E$-modules, using projection to $H_\infty$ for the last type. Every $\mathcal O_D$-map between them is $E$-linear. The commutator with an element of $E$ is supported at finitely many closed points and the targets have no such nonzero sections. For $E$ this follows by injection into the product of the horizontal sections, the unchanged vertical part and the localization of the thick part away from $g$. For the conductor it follows from its inclusion in $\mathcal O_D$. The regular summand $E$ now forces each central endomorphism to be scalar multiplication on every summand, by considering all maps out of that summand. All such scalars are central.

Thus the modification is intrinsic to the torsion sheaf on the specified projective line. In this family one can go back from the modified curve to the alternating comparison by (3), its dual and the specified extra copies at infinity. A constant free radical is restored separately.

## 5. A metric and a failure of descent

The algebra in (1) has a positive trace pairing because its rational algebra is split. On $H^0(E)$ this is the ordinary sum of products on the three sections. On $H^0(E(-1))$ use the same sum with the tautological lines viewed as subspaces of the two parameter coordinates with their equality pairing. In primitive coordinates the weights are $1,2,1$. These prescriptions use the ring, the horizontal restrictions and the two parameter coordinates. They do not refer to an inner product on the original reader array. The adjoint target in the transpose presentation is the dual of $H^0(E(-1))$ and uses its dual form. For $sJ$ summands use the two coordinates on each plane with the equality pairing.

By the indices in (1), the determinant norms on the two global lattices in order $R,\mu R^+$ are $dm$ and $d^3m^2\sqrt2$. On the target of the alternating presentation the determinant norm is therefore
$$
                          \frac1{d^2m\sqrt2}.
$$
The degree at $p$ of this target in the convention of [AP-007.12a](integral-relations-and-their-determinant-lines.md#2-a-degree-forced-by-integral-modifications) is $v_p(d^2m)+\tfrac12v_p(2)$. In the top Pfaffian norm the entire coefficient $d^2m$ cancels. With $k$ extra planes the norm at a real parameter is $|s^{k+1}t(t-s)|/\sqrt2$. More precisely the singular values of $M$ are the three numbers $|t|,|t-s|/\sqrt2,|s|$ by multiplication on the three sections. Each occurs twice in the alternating block with its dual metrics. These are geometric values for this particular choice of retained points.

Compare at $d=2,m=7,k=6$ with [the word metric](the-integral-pencil-of-the-181-readers.md#4-the-metric-from-the-same-words). Any positive form on the dual support making the three rational summands orthogonal makes the two nonzero exterior 16-forms at $[1:0]$ and $[1:1]$ orthogonal. One uses the entire summand at 1 and none at 0, the other uses the entire summand at 0 and none at 1. This is invariant under congruence, since the rational summands are the images in the dual of the three complementary kernel decompositions, equivalently the annihilators of the other two kernel spaces. But their inner product in the actual word metric is the nonzero rational number in AP-007.12b §4. Hence even a single overall rescaling and a change of integral basis cannot identify these metrics while preserving the pencil.

The projective construction gives an integral arithmetic object producing the comparison and an independent degree. The discrepancy shows exactly what an orthogonal decomposition by the three support points loses. The original word presentation couples different points. A theory required to recover that metric must preserve information about such couplings. Paper proof.

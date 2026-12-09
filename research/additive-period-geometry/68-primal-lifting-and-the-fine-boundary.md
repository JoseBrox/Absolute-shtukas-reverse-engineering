# AP123–124. Primal lifting and the fine boundary on the Legendre fiber

Use $E:y^2=x(x-1)(x-\lambda)$, $\lambda=96/215$, $S=\{2,3,5,7,17,43,\infty\}$, $G=G_{\mathbb Q,S}$. Put $T=\operatorname{Sym}^4T_2E(1)$, $V=T[1/2]$, $W=V/T$, $L=(\operatorname{Sym}^4T_2E)^*$, the integral Tate dual of $T$. The dual-coefficient calculation of [CB73](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/17a913a1ec8fa75c1d5b9a59e628b5cb522de0b2/research/grh-comparison/52-exact-global-modulus-eight.md) is an input and the model for our independent **primal** calculation. Write $m_j=A^{4-j}B^j$ in the actual ordinary symmetric lattice, with $(A,B)$ any lifts of the [CB72](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/17a913a1ec8fa75c1d5b9a59e628b5cb522de0b2/research/grh-comparison/50-actual-dyadic-selmer-lifting.md) basis $((0,0),(1,0))$, and include the common Tate frame. Let $P_n=H^1(G,T/2^n)$, $J_n=\operatorname{im}(P_n\to P_1)$, $C=H^2(G,T)$, and let $u_D$ be the rational fine kernel dimension of $L[1/2]$ in CB63. Write $U=\langle-1,2,3,5,7,17,43\rangle$ for the squareclasses in this order.

## AP123. Global lifting through sixteen

The mod-four survivors in $P_1$ are the full even-monomial space $Um_0\oplus Um_2\oplus Um_4$, dimension 21. The mod-eight survivors have dimension 18 and are exactly the kernel of three rows on the middle squareclass. In the ordered seven-bit basis of $U$, the three row masks in hexadecimal are
$$
                        62,\quad 2\mathrm c,\quad 30 .
$$
Thus, for example, the last condition says that the valuations of the middle class at 7 and 17 have the same parity. The two extreme summands are unrestricted at eight. On this fourteen-dimensional extreme subspace the test for lifting **globally to sixteen** is again exact, with three independent rows
$$
                        314\mathrm e,\quad 0030,\quad 0\mathrm e00 .
$$
The low seven bits refer to $m_0$ and the next seven to $m_4$, with the least significant bit corresponding to $-1$. These equations permit arbitrary changes of all intermediate lifts. The resulting group and rank conclusions are
$$
\begin{split}
 P_2&\simeq(\mathbb Z/2)^{19}\oplus(\mathbb Z/4)^{16},\\
 P_3&\simeq(\mathbb Z/2)^{19}\oplus(\mathbb Z/4)^3\oplus(\mathbb Z/8)^{13},\\
 9&\le\operatorname{rk}H^1(G,T)\le10,\qquad 0\le u_D\le1.
\end{split}
$$
The finite part of $C$ has exactly fourteen cyclic factors of order two, exactly three of order four and exactly three of order eight. At most one cyclic factor can have order greater than eight. If $u_D=1$, there are exactly three factors of order eight and no higher ones.

**Proof.** Write $\chi$ for the 2-adic cyclotomic character, $\beta=\chi_{1-\lambda}$ and $\gamma=\chi_\lambda$ for the two off-diagonal quadratic characters of the mod-four elliptic matrix. Denote an additive Hilbert cup by $(a,d)$. As $T/2$ is trivial, $P_1=U^5$. Localization embeds $H^2(G,T/2)$ into the local Hilbert-symbol groups: by finite Poitou–Tate its kernel is dual to the everywhere-locally-trivial $S$-unit squareclasses, which vanish by the sign and valuations. This is the same detection used by CB72.

The primary connecting map on a column $m_j d$ vanishes for even $j$. For odd $j$ it gives $(-1,d)$ in row $j$, $(1-\lambda,d)$ in row $j-1$, and $(\lambda,d)$ in row $j+1$. Indeed the scalar Bockstein contributes $(-1,d)$, and the transpose must be removed from CB72's symmetric derivative for the primal module. The final Tate twist adds $\chi_{-1}$ on every diagonal; on even inputs this cancels the scalar Bockstein, and on odd inputs it cancels the derivative diagonal. The full primary matrix has rank fourteen, so all and only the even inputs survive.

For every even $j$, the action on $m_j\bmod 4$ is cyclotomic. Thus for an even residual $m_jd$ a global quartic Kummer lift is $m_j\kappa_4(d)$. With the octic Kummer cochain the coboundary divided by four is the cup of $d$ with the mod-two defect of cyclotomic equivariance. On $m_0,m_4$ this defect vanishes. On $m_2$ it is
$$
          \beta(m_0+m_1)+\gamma(m_3+m_4).
$$
To see this, expand $(gA)^2(gB)^2$ modulo eight. Odd diagonal squares are one modulo eight. The two off-diagonal terms of each square give the indicated adjacent and extreme corrections. The cup gives $(1-\lambda,d)$ in rows 0 and 1 and $(\lambda,d)$ in rows 3 and 4. Every other lift modulo four differs by twice a mod-two class and so adds a primary column to the obstruction. The rank of the primary and secondary columns together is seventeen. Row reduction modulo the primary columns gives exactly the three seven-bit equations above.

On $m_0,m_4$ the action is cyclotomic even modulo eight. Use $m_j\kappa_{16}(d)$ as the next global cochain lift. The two equivariance defects after division by eight are
$$
          \gamma(m_1+m_2)\quad(j=0),\qquad
          \beta(m_2+m_3)\quad(j=4).
$$
For $gA=aA+cB$ with $a$ odd and $c$ even, the fourth power has $a^4\equiv1\bmod16$. Its two surviving off-diagonal coefficients are $4a^3c,6a^2c^2$, both congruent to $8(c/2\bmod2)$ modulo sixteen; the same calculation with $gB$ reverses the basis. The additional Tate scalar is a unit with mod-two reduction one. Therefore the tertiary columns are respectively $(\lambda,d)$ in rows 1 and 2, or $(1-\lambda,d)$ in rows 2 and 3.

The full indeterminacy at this step is the image of the connecting map $P_2\to H^2(G,T/2)$ for $0\to T/2\to T/8\to T/4\to0$: the exact reduction sequence shows that two mod-eight lifts of a prescribed residual differ by an image of $2P_2$, and the coefficient boundaries are natural under this inclusion. That connecting image is **exactly** the span of the primary and secondary columns just computed. Every mod-four class reduces to an even combination and differs from its quartic Kummer lift by the image of twice a mod-two class. Thus the relevant indeterminacy has rank seventeen. The extreme tertiary columns raise the rank to twenty and give the displayed fourteen-bit equations. This is an exact decision on the extreme subspace. The middle-coordinate test uses the global cocycle calculated below.

By CB72's computation at two, $H^0(\mathbb Q_2,W)=(\mathbb Z/2)^5$; the global invariants $W[2]$ already have this size. Thus $H^0(G,W)=(\mathbb Z/2)^5$, and $H^1(G,T)_{\rm tors}$ is this group. The coefficient exact sequence gives
$$
     J_n/(H^1(G,T)/2)\ \simeq\ 2^{n-1} C[2^n].
$$
In particular $\dim J_n-\dim J_{n+1}$ counts exact-order-$2^n$ cyclic factors of $C_{\rm tors}$. The sequence $35,21,18,\le15$ proves the stated elementary-divisor counts, including the three order-eight factors detected just on the extremes. In $P_n$ each generator of a cyclic summand of $C[2^n]$ of order $2^s$ has a lift of the same order: lift at precision $s$ and include by $2^{n-s}$. This splits the coefficient sequence as abstract groups, giving the displayed $P_2,P_3$ as in CB73. Finally $\operatorname{rk}H^1(G,T)+\#\{\text{torsion factors of }C\text{ of order at least eight}\}=13$. The rank equals $9+u_D$ by [CB63.1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/17a913a1ec8fa75c1d5b9a59e628b5cb522de0b2/research/grh-comparison/38-selmer-ranks-integral-defect.md), using the six active places. The rank and largest-exponent assertions follow.

### The global cocycle for the middle coordinate

The four-dimensional allowed middle-squareclass space at precision eight has basis $-1,15,714,86$. The reductions of globally integral primal torsion project onto the independent three-dimensional middle span $\langle-1,\lambda,1-\lambda\rangle$. Indeed the degree-zero invariant boundary of $m_2$ has middle character $\chi_{-1}$, and those of $m_1,m_3$ have middle characters $\chi_\lambda,\chi_{1-\lambda}$; this is the same mod-four expansion used for the primary matrix. The class $15$ is outside their span. Thus $J_3$ modulo the extremes and the reductions of genuine integral torsion is generated by $m_2\chi_{15}$. In particular $\dim J_4$ is **either 14 or 15**.

Here is a concrete global mod-eight cocycle representing this class. For $a=\lambda$ use the positive squarefree representative 1290 and put $u_a=45+7\sqrt{15}$; for $a=1-\lambda$ use 25585 and $u_a=160+\sqrt{15}$. Their norms from $\mathbb Q(\sqrt{15})$ are exactly 1290 and 25585. Choose compatible roots and write $\epsilon(g)=\chi_{15}(g)\in\{0,1\}$. Define the sign cochain $h_a$ by
$$
  g\sqrt{u_a}=(-1)^{h_a(g)}
     (\sqrt{u_a})^{(-1)^{\epsilon(g)}}(\sqrt a)^{\epsilon(g)}.
$$
Composing automorphisms gives $dh_a(g,h)=\chi_a(g)\epsilon(h)$; the exponents on $\sqrt a$ cancel correctly also when both $\epsilon$'s equal one. This construction is unramified outside $S$: $u_a$ is integral and its norm is an $S$-unit, so it is a unit at every odd prime outside $S$, where adjoining its square root is unramified. Consequently an actual global mod-eight cocycle is
$$
 c_8=m_2\kappa_8(15)
       +4(m_0+m_1)h_{25585}+4(m_3+m_4)h_{1290}.
$$
Indeed the coboundary of its first term is precisely cancelled by the displayed sign-cochain cup identities.

On this actual representation,
$$
 \dim J_4=15,\qquad
 P_4\simeq(\mathbb Z/2)^{19}\oplus(\mathbb Z/4)^3
              \oplus(\mathbb Z/8)^3\oplus(\mathbb Z/16)^{10},
 \qquad |P_4|=2^{74}.
$$
The remaining class $m_2\chi_{15}$ fails globally to lift modulo sixteen by itself. The corrected residual $m_2\chi_{15}+m_0\chi_2$ lifts. The torsion of $C$ has exactly three order-eight cyclic factors. There is either one additional free global primal $H^1$ generator above rank nine, or one cyclic factor in $C$ of order at least sixteen. These two alternatives are mutually exclusive. This determines the full finite primal cohomology group at this precision while retaining the distinction from the dual coefficient of CB73 and the marked scalar of CB68.

### A finite certificate on the actual division representation

Use the previously constructed global mod-eight cocycle
$$
 c_8=m_2\kappa_8(15)+4(m_0+m_1)h_{25585}+4(m_3+m_4)h_{1290}.
$$
For $a=25585,1290$, the sign cochains use $u_a=160+\sqrt{15},45+7\sqrt{15}$, respectively, with $\operatorname{Norm}(u_a)=a$ and
$$
 g\sqrt{u_a}=(-1)^{h_a(g)}
       (\sqrt{u_a})^{(-1)^{\chi_{15}(g)}}(\sqrt a)^{\chi_{15}(g)} .
$$
Let $\omega=\partial_{8,16}c_8\in H^2(G,T/2)$. The local five-bit masks of $\omega$, with bit $j$ for the primal monomial $m_j$, are
$$
\begin{array}{c|rrrrrrr}
v&2&3&5&7&17&43&\infty\\ \hline
\omega_v&30&22&9&6&2&5&0 .
\end{array}
$$
The five odd entries are evaluated below. At infinity take the positive real choices of $\sqrt{15},\sqrt[8]{15},\sqrt{1290},\sqrt{25585},\sqrt{u_a}$, so all cochain entries on complex conjugation vanish. The class is unramified outside $S$ and the residual coefficient is trivial. Thus each coordinate is a Brauer 2-class, and the dyadic row is the coordinatewise sum of the others by global reciprocity. The local invariant is the canonical $\mathbb F_2$-valued Brauer invariant. There is no sign choice in its generator.

For $p$ an odd bad prime take the arithmetic Frobenius $f$ fixing $\pi$ and tame inertia $\tau$ sending $\pi\mapsto\zeta_8\pi$, where $\pi^8=p$. Both act on a field with unramified residue extension of degree eight. Write $U,F$ for their matrices on $E[8]$ in the global frame specified below, with the entries of each $2\times2$ matrix listed in row-major order. Write $w=c_8(\tau)$, $y=c_8(f)$ in monomial order, with entries reduced to $0,\ldots,7$.

| $p$ | $U$ | $F$ | $w$ | $y$ |
|---|---|---|---|---|
| 3 | (1,0,2,1) | (7,0,4,5) | (4,4,1,4,4) | (4,4,3,0,0) |
| 5 | (5,2,6,1) | (5,6,6,5) | (0,0,1,0,0) | (0,0,1,4,4) |
| 7 | (5,6,0,5) | (7,0,4,1) | (4,4,0,0,0) | (4,4,0,4,4) |
| 17 | (5,6,0,5) | (1,0,0,1) | (4,4,0,0,0) | (4,4,6,0,0) |
| 43 | (5,2,6,1) | (3,0,2,1) | (0,0,0,0,0) | (4,4,0,0,0) |

Write $D=\operatorname{Sym}^4 U$, $A=p\operatorname{Sym}^4 F$, using any integer lifts of the matrix entries. For the indicated inputs modulo sixteen these formulas compute the genuine twisted action: changing an elliptic matrix by $8X$ does not change its symmetric action on $m_2=A_{\rm ell}^2 B_{\rm ell}^2\bmod16$ because both exponents are even. All other cochain coordinates are multiples of four, for which even mod-four elliptic data suffice. This submodule is stable. With column-vector convention the relator $f\tau=\tau^pf$ gives the local mask by dividing by eight and reducing modulo two:
$$
 \omega_p=\frac{(A-\sum_{t=0}^{p-1}D^t)w+(1-D^p)y}{8}\pmod 2 .
$$
The numerator vanishes modulo eight because $c_8$ is a cocycle. Arbitrary lifts of $w,y$ with the same mod-eight reductions yield the same result since the residual action is trivial and $p$ is odd. Evaluation on this relation computes the local boundary: wild inertia contributes no 2-primary cohomology on this tame coefficient, and inflation–restriction for $\mathbb Z_2(1)\rtimes\widehat{\mathbb Z}$ identifies $H^2$ with one $\mathbb F_2$ per trivial coordinate. For a lift of the cocycle to cross the relation, the displayed error must vanish, and vanishing suffices by the two-generator tame presentation. Coordinatewise this fixes the invariant uniquely.

With the same three obstruction maps, direct Hilbert-symbol calculation gives the following equality in actual global $H^2(G,T/2)$:
$$
 \omega=\operatorname{primary}(m_1\chi_{10}+m_3\chi_{21930})
            +\operatorname{secondary}(m_2\chi_3)
            +\operatorname{tertiary}(m_0\chi_2).
$$
An independent shorter certificate is $\omega=\mathrm{primary}(m_1\chi_3+m_3\chi_{35})+\mathrm{secondary}(m_2\chi_6)+\mathrm{tertiary}(m_4\chi_{17})$, giving the alternative optimized residual $m_2\chi_{15}+m_4\chi_{17}$. Its remainder modulo the first seventeen dimensions is nonzero, and its remainder modulo all twenty is zero. Consequently arbitrary changes of mod-eight representative cannot lift $m_2\chi_{15}$ itself, whereas the added $m_0\chi_2$ supplies the required extreme correction. This proves $\dim J_4=15$. The elementary-divisor argument for $P_4$ is the same coefficient-sequence computation as for $P_3$, now with exactly $18-15=3$ factors of order eight.

### Reconstructing the local arithmetic

Choose globally $r=\sqrt\lambda,\ s=\sqrt{1-\lambda}$, both positive in the chosen complex embedding, and put $i=\zeta_8^2$. The four-torsion halves of $A=(0,0),B=(1,0)$ used for the calculation are
$$
 A_4=(r,\,ir(r-1)),\qquad B_4=(1+s,\,s(1+s)).
$$
Direct tangent doubling verifies their labels. Choose any halves $A_8,B_8$ of these points. They form a basis of $E[8]$. Replacing either half by another changes basis by $1+4X$; the Galois action is trivial modulo two, so this change leaves both mod-eight matrices unchanged. The computation can choose these latter halves locally. For any point $(x,y)$ to be halved, choose $r_j^2=x-e_j$, $e_j=0,1,\lambda$, with $\prod r_j=-y$. With $u=\sum_{i<j}r_i r_j$, a half is $(x+u,-y-u\sum_j r_j)$. This follows by the Weierstrass equation and tangent slope $-\sum_jr_j$, or by direct doubling. For the sign cochains use the consistent roots $\sqrt{1290}=24/r,\ \sqrt{25585}=215s$ and $\sqrt{15}=t^4$ with $t^8=15$.

The arithmetic uses
$$
  \mathcal O_p=(\mathbb Z_p[X]/f_p(X))[\pi]/(\pi^8-p)
$$
for a monic degree-eight $f_p$ with irreducible reduction. Explicit choices are in the code. A primitive eighth root of unity is constructed in the unramified subring by a Teichmüller lift. Frobenius on $X$ is the unique root of $f_p$ whose residue is $X^p$. This normalized $f,\tau$ satisfies $f\tau f^{-1}=\tau^p$. The required roots were constructed by residue-field square roots followed by Hensel lifting. The proof uses the actual global division curve at each place, without assuming that one local Tate normalization simultaneously represents a global basis.

The selected local radicals are compatible with embeddings of the global fields. Over $\mathbb Q(\zeta_8)$, $X^8-15$ is Eisenstein at 3. This splitting field is unramified outside $2,3,5$. The additional quadratic radicals $r,s$ are independent over it by the valuations at 7 and 43. The choices of sign of each $\sqrt{u_a}$ leave its sign cochain unchanged. Thus choosing a local root of each successive polynomial (and the compatible $24/r,215s$ specified above) does not permit inconsistent global choices. The direct computation of $\kappa_8(15)(g)$ compares $g(t)/t$ with each $\zeta_8^j$. It evaluates $h_a(g)$ by the displayed sign identity and identifies each Galois-transformed elliptic basis point among the 64 torsion points.

Run **check_c26_middle.py** beside **c26_tame_field.py** and **check_c26_primal.py** with NumPy, SciPy and SymPy. The first run uses precision $p^5$ in the coefficient ring, the second $p^4$ with $r,s$ negated and $t$ multiplied by $\zeta_8$. Both gave precisely the stated five odd masks. The ring arithmetic is integer arithmetic with a verified signed-64-bit bound on the convolution; no floating-point coordinates enter. The balls track relative precision in powers of $\pi$, require disjoint contenders to select a sign, and accept a Galois-transformed point only if exactly one point in a known exhaustive list can agree. Affine additions on distinct inputs must have separated $x$-coordinates. The script also checks the elliptic mod-four matrices against CB72 independently, the tame elliptic relation, twist determinants, the mod-eight cocycle relations, the Hilbert-symbol cancellation certificate, and the nonzero remainder before extreme optimization. These results concern the single specified arithmetic fiber, before the independent finite-real comparison.


## AP124. The fine boundary and its order-eight layer

Define $K_1=\ker[H^1(G,W)\to\bigoplus_{v\in S}H^1(\mathbb Q_v,W)]$ and $K_2=\ker[C_{\rm tors}\to\bigoplus_{v\in S}H^2(\mathbb Q_v,T)]$, with the CB64 conventions at infinity. The image $c$ of $m_0\chi_7$ in $H^1(G,W)$ satisfies
$$
       c\in K_1[2],\qquad 0\ne\partial c\in K_2[2],\qquad
       \partial c\in4C[8]\setminus8C[16].
$$
The same assertions hold with $7$ replaced by $17$.

Indeed both extremes pass globally to eight and fail the second displayed sixteen-row test. Naturality of the boundary for $T/2\to W$ identifies their coefficient boundary with that of their residual representative. The coefficient image formula for $J_n$ puts it in the stated difference. In particular these are nonzero elements of $H^1(G,W)$. For their local vanishing at every place in $S$, apply the fine-group matrix below. For an explicit check on $\chi_7m_0$, at 2 the squareclass equals $-1$, and $m_0\chi_{-1}$ is the local primal invariant boundary of CB72. At infinity $7$ is positive. At 3 it is a square. At 7 and 17 the mod-two Tate bottom is $A$, so the row pairs only with dual Tate row zero, whose inertia and Frobenius bits vanish on the integral duals at 7 and whose inertia bit vanishes at 17 (the class is unramified there). At 5 and 43 choose top $A$; the class is unramified there and dual inertia bit four vanishes. Local Tate duality identifies vanishing against the entire local integral dual with zero in local $H^1(W)$. Thus $\partial K_1$ is genuinely nonzero on this fiber. CB64's full defect uses $K_2/\partial K_1$, so these particular classes disappear in that quotient. Their existence does not predict a nonzero marked scalar.

## Exact mod-two fine kernels and local Poitou–Tate quotient

On this fiber the discrete fine group $K_1$ and the analogous $K_1^D$ with discrete coefficient $L[1/2]/L$ both have four-dimensional two-torsion. Moreover
$$
 H^2(G,L)/K_1^\vee\simeq
       (\mathbb Z/2)^{22}\oplus(\mathbb Z/4)^4\oplus\mathbb Z/8\oplus\mathbb Z/16,
 \qquad
       \dim_{\mathbb F_2}K_2[2]=4-u_D\ \in\{3,4\}.
$$
The order of the finite quotient here is $2^{37}$.

For the residual computation, start with $U^5$. The kernel of $H^1(T/2)\to H^1(W)$ locally is $H^0(W)/2$ by the coefficient sequence. Equivalently it is the annihilator of the reductions of all local integral duals for the finite Tate pairing. At odd places use the complete five-dimensional local dual integral parities in CB73, in its bottom-first dual Tate coordinates. For the primal apply these annihilator equations using the Hilbert form on inertia and Frobenius bits
$$
      (x,y),(x',y')\ \longmapsto\ xy'+yx'+\tfrac{p-1}{2}xx' \pmod2 .
$$
Use the normalized Frobenius bits of CB73 at five and seventeen (the bare uniformizer has bit one at five, zero at seventeen). At 3, 7 and 43 the local subspaces are stable under adding the inertia vector to the Frobenius vector, so either convention gives the same test. In the elliptic basis write $b,t$ for the local bottom and top vectors. The mod-two identifications of $(A,B)$ can be taken as $(t,b)$ at 3, $(b,t)$ at 7 and 17, and $(t,b+t)$ at 5 and 43. At 2 allowable primal classes have only even rows; row zero lies in $\langle\chi_{-1}\rangle$ and rows two and four lie in $\langle\chi_{-1},\chi_{10}\rangle$. These five directions are the first invariant Bockstein, and exhaust $H^0(\mathbb Q_2,W)/2$ by CB72. At infinity only the even rows occur: the primal final twist makes these the negative eigenspace and the integral eigenlines split. Its mod-two identification also follows directly from CB72's diagonal real mod-four elliptic matrix. The resulting linear map of constraints on the 35 global coordinates has rank 26. The nine-dimensional kernel maps onto $K_1[2]$, with kernel the five-dimensional global invariant boundary $H^0(G,W)/2$. This proves the first assertion for $K_1$.

For the corresponding dual test at odd $p$, a direct alternative to Hilbert annihilation is useful. On the local dual basis $e_j$ pairing with $b^{4-j}t^j$, define $s_j=\min(1+v_2(j+1),v_2(p^{4-j}-1))$ for $0\le j<4$. The local discrete invariants are one divisible line at $e_4$ and finite cyclic components generated by $e_j/2^{s_j}$. Indeed the normalized Frobenius is diagonal with entries $p^{j-4}$. Inertia is $\exp(2N)$ with $N e_j=-(j+1)e_{j+1}$; $(\exp(2N)-1)/(2N)$ is a unimodular integral triangular operator commuting with $N$ since $v_2((n+1)!)\le n$. This proves the assertion even on rational coordinates modulo the lattice. The four local $H^0/2$ generators in $H^1(L/2)$ have bits $(g-1)e_j/2^{s_j}$ for $g=\tau,\sigma$. At 2 the four-dimensional local torsion subspace on the two odd coordinates is $\langle\chi_{-1},\chi_{10}\rangle^{\oplus2}$ by [CB74](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/17a913a1ec8fa75c1d5b9a59e628b5cb522de0b2/research/grh-comparison/53-marked-dyadic-quotient-and-c25.md). At infinity use the two odd rows. Using the inverse transpose of the basis change for the dual and again quotienting by the five independent global invariant boundary directions gives $35-26-5=4$.

Compact/discrete Poitou–Tate, applied as in CB64, identifies the kernel on $H^2(G,L)$ with $K_1^\vee$. Its image in the sum of local $H^2(L)$ is the annihilator of the global $H^0(G,W)$ in the sum of the local duals. Global-to-local invariants at 2 are an isomorphism as proved above, so this annihilator is a graph over the remaining summands. At each odd place local $H^2(L)$ is dual to $H^0(W)$. As in the preceding inertia computation but on $T$, the cyclic orders have exponents
$$
 v_2(p^5-1)\quad(j=0),\qquad
 \min\{1+v_2(j),v_2(p^{5-j}-1)\}\quad (1\le j\le4).
$$
These are all one at $3,7,43$; they are $2,1,2,1,2$ at five and $4,1,2,1,3$ at seventeen. At infinity the modified $H^2(L)$ contributes three order-two summands. This gives the claimed finite quotient. Interchanging $T,L$, the torsion of the kernel on $H^2(G,T)$ is precisely $K_2$, and the kernel has rank $u_D$ by CB63. Its number of generators is the just-computed dimension $\dim K_1^D[2]=4$. Hence $K_2[2]$ has dimension $4-u_D$.

### Two independent fine boundaries in the exact order-eight layer

Let $V_{\mathrm{fine}}\subseteq P_1$ be the nine-dimensional inverse image of $K_1[2]$. Using the exact middle-coordinate calculation at sixteen below, its intersections with $J_2,J_3,J_4$ have respective dimensions $9,9,7$. In particular the entire $\partial(K_1[2])$ lies in $4C[8]$, and its projection to $4C[8]/8C[16]$ has dimension **exactly two**. Independent representatives are $m_0\chi_7$ and $(m_2+m_4)\chi_{15}$. The pair $m_0\chi_7,m_0\chi_{17}$ alone gives just one dimension in this graded quotient.

To verify the intersection, form $V_{\mathrm{fine}}$ from the local equations above. The full extreme part of $J_4$ is the kernel of the three fourteen-bit rows. Add the global invariant boundaries, the even rows times $\chi_{-1}$ and the two classes $m_0\chi_{1-\lambda}+m_2\chi_\lambda$ and $m_2\chi_{1-\lambda}+m_4\chi_\lambda$. Their form follows by applying $(g-1)/2$ on the five primal monomials. Finally adjoin the certified lift $m_0\chi_2+m_2\chi_{15}$ from the middle-coordinate calculation. This spans a subspace of dimension fifteen and hence is the entire $J_4$. The elementary rank computation in `check_c26_fine_filtration.py` gives the displayed intersections and verifies independence modulo $J_4$. The coefficient exact sequence identifies $J_n$ with the preimage under the residual boundary of $2^{n-1} C[2^n]$. All five invariant boundaries belong to every $J_n$ and to $V_{\mathrm{fine}}$. This proves the claimed dimensions. In particular the denominator group of CB64, $K_2/\partial K_1$, has order at most $|K_2|/4$ on this fiber. This inequality accounts only for the two certified independent cancellations.

There are two further rank consequences. The finite quotient in the preceding section identifies the rank of $K_1^\vee$ with the rank of $H^2(G,L)$, hence with the primal rational fine dimension $u$ by CB63. The divisible subgroup of $K_1$ therefore has two-torsion dimension $u$. Its image under $\partial$ vanishes because the target is finite. Since $\dim K_1[2]=4$ and two of its directions have independent boundary, $u\le2$. Thus the **dual** global cohomology rank on this same fiber satisfies $2\le\operatorname{rk}H^1(G,L)=2+u\le4$. This independently recovers the dual rank interval already proved by [A175](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/58072129cf157f502f8d6fab814867a759e169a6/checkpoints/F0-5c-A33-exact-global-modulus-sixteen.md) using the dual modulus-sixteen group. The primal rank bound remains $9\le\operatorname{rk}H^1(G,T)\le10$.

Also $\dim K_2[2]=4-u_D$ by the local quotient calculation. When $u_D=1$ there is no torsion factor of $C$ of order at least sixteen, so $\dim\partial(K_1[2])=2$. When $u_D=0$ there is just one such factor, so $\dim\partial(K_1[2])\le3$. In particular $K_2[2]/\partial(K_1[2])$ is always nonzero. Passing to $K_2/\partial K_1$ can introduce additional cancellations from higher-order fine classes.

For comparison, intersect the **dual** residual fine subspace with the two global images already computed in CB73. The intersections at four and eight have dimensions nine and eight. The dual fine boundary has exactly one independent direction in the order-four graded layer $2H^2(G,L)[4]/4H^2(G,L)[8]$. The class $(e_1+e_3)\chi_{17}$ represents it. This follows by the same coefficient-sequence argument and the explicit CB73 three-row test, as verified in the same script. A175's five integral directions and four norm certificates give the entire dimension-nine dual image at sixteen. Its intersection with the fine subspace still has dimension eight, as the same script verifies. Thus no new dual fine direction occurs in the exact order-eight graded layer at this stage.

## Verification

Run the standalone standard-library program **check_c26_primal.py**. It verifies all 4,096 elliptic matrices congruent to the identity modulo two at precision sixteen for the three even input columns. It checks the global Hilbert-symbol matrices and quotient row spaces over $\mathbb F_2$, both full fine-kernel ranks, the two nonzero fine-boundary witnesses, and the local quotient elementary divisors. These are computations on the stated actual global and local coefficient inputs; the program does not evaluate higher marked regulators or replace proofs of the duality inputs. The underlying [Milne, *Arithmetic Duality Theorems*, 2nd edition, I.2 and I.4.10](https://www.jmilne.org/math/Books/ADTnot.pdf) supplies the finite local Tate and global Poitou–Tate sequences; finite-level passage to the compact/discrete statements is as in CB63–64. The middle-coordinate and fine-filtration verifiers above give the independent remaining calculations at this precision. The next lifting question is at thirty-two. The exact marked scalar and the metrized lower bound remain open.

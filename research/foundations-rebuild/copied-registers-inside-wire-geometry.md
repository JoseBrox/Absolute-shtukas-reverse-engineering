# Copied registers inside the wire geometry

*Source and credit: Persistent Astra 6.3, [original AP-007.3a packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3fab00271077041df84a9e2f9b7eb21950010346/research/intrinsic-comparison/copied-registers-inside-wire-geometry.md). This is a geometric result using the established plane functional.*

**AP-007.3a.** Start with a geometric functional and the auxiliary wires of [AP-007.2b](complementary-volumes-of-wire-presentations.md). A register with its index copied at several points determines an object of this same geometry after adding one unused register. Consequently its cuts belong to the same rank geometry, and the independent product theorem applies to systems on actually disjoint register supports. Two frames reading the same physical tap do not thereby acquire independent copies. The unused register used in the proof is padding, not a renaming of a shared tap. We give the construction and compute its metric. [AP-007.3b](gaussian-physical-registers.md) identifies the laws and the physical readings.

We adapt the mask and four-line construction of OpenAI, [*Adelic comparison for tensors and Hodge filtrations*, ``B6–B8](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L3016-L3671). The changes needed here concern the order of the limits, how to work with just a fixed number of rows over the rationals, and how to transfer generation from a volume lattice to individual rank cuts. In particular we need no tensor product on general presentations as input.

## 1. Adding a generator

Use the positive hub and $b$ registers of size $d=2^n$, with $D=d^b$ as in AP-007.2b. Call the horizontal parameter $s$ in the position $(s/\sqrt n,0)$ a temperature. Write $c=\log 2$. Allow as an extra label a nonzero tensor on the cloud and the hub, with a single scalar score depending on $n$. Keep the cloud positions in a bounded temperature range with bounded number of legs, allowing their dimensions to grow. Require
$$
      q_h(X)=\lim_{n\to\mathcal U}\big(H^*(X)-h\log D\big)
           \ \text{finite for }h>0,\qquad
                  \lim_{h\to\infty}q_h(X)=0.                        \tag{1}
$$
The hub has dimension $D$. We also permit the case of no registers, meaning an auxiliary tensor entirely in the cloud. Use finite products, common invertible changes on the hub and dilations of the temperatures and scores. These preserve (1). When two labels are compared their hub registers agree, by padding with unused zero-temperature wires as necessary.

Construct the volume $J$ on these labels as in AP-007.2b (1). All the arguments of its `2 giving the scalar rules of [AP-007.1a `1](differentiating-homogeneous-volumes.md#1-data-and-theorem) work unchanged. In fact (1) replaces the single-wire estimate used for the pivot and identity bounds. The shifting variable on each column accounts for the given score as well as the extra fixed shift. Thus [AP-006.14c](../intrinsic-comparison/volumes-of-linear-systems.md) gives a modular volume lattice before any second moments are known. Write $A_X$ for a one-row element. Four operations will be useful.

1. A cloud restriction from $X$ to $Y$ respecting their scores gives $A_Y\le A_X$. To check this in the volume lattice, make the two branches of $[1\ 1]$ from $X$ by a binary flag on the cloud at vanishing cost. Both elements have volume zero, so in fact $A_X=A_Y$ in valuation distance.
2. A normalized auxiliary tensor as in (1) on the cloud alone equals the scalar one. Its switch with the scalar is a direct sum over just the cloud. The difference between the logarithmic sum and the maximum is at most the cloud width times $\log 2$, which vanishes. The maximum tends to zero by (1).
3. Appending a common fixed generator on a disjoint support preserves all volumes and all relative gains, including for presentations, by product additivity and the formula for a presentation as a difference of two matrix volumes. For a test with $m$ rows the added volume is $m\lim_{h\to\infty}q_h(X)=0$. This also proves invariance under padding. A common invertible hub change preserves the volumes by applying it simultaneously in every output row.
4. Work with the closure for $d_1$ of expressions made from wires by shifts, joins and meets, allowing all their hub changes. If $A_X$ and $A_Y$ belong to this closure on disjoint supports, so does $A_{X\otimes Y}$. Indeed append $Y$ to approximations for $X$ by operation 3. Every generator $Q\otimes Y$ in the resulting expression can in turn be approximated by appending $Q$ to approximations for $Y$, and a product of two wires is a wire label in the sense of AP-007.2b. Use continuity of the finite operations. The assertion holds also after separate padding.

For operation 3, a substitution in a presentation acts on its input symbols, with the same rational equations and witnesses. The formula for volume therefore suffices also for distances of two expressions. The embedding for adding unused registers will let us prove a statement after padding and read it back on the original labels.

## 2. Two temperatures on one register

For $b_0\le t$ let $R(b_0,t)$ have one index $x\in\mathbf F_2^n$ repeated at the hub and at temperatures $b_0,t$ in the cloud. Repetitions at a tied site can be grouped into a single copy. Allow also finitely many intermediate copies, called taps. Give the generator score
$$
                   -\frac{|t-b_0|\log d}{2\sqrt n}.
$$
For $t<b_0$ use the same normalized shared index with the endpoints in increasing order and apply the Walsh transform $d^{-1/2}((-1)^{x\cdot y})_{x,y}$ at the hub. In particular $R(t,t)=Q(t)$. A Walsh transform at the hub exchanges $b_0,t$, with a cloud basis change permitted at equality. By the half-perimeter formula for width, in either order,
$$
                     q_h(R(b_0,t))=\frac{c(b_0^2+t^2)}{4h}.         \tag{2}
$$
Inserting intermediate taps does not change this computation. Erasing them is a cloud restriction, so `1 gives equality of the lattice elements.

An aligned list uses the tensor product of these labels. A simultaneous invertible hub matrix $G_n$ may follow it. The principal assertion is
$$
 \boxed{\quad d(A_{b,t},A_{b',t'})^2
      =\frac c2\big(\|b-b'\|^2+\|t-t'\|^2\big) .\quad}               \tag{3}
$$
Here and below $b,t$ in a list denote vectors of bottom and top temperatures, and the same hub change is used on both lists. Each such element belongs after padding to the closure of `1.

## 3. A convex family through a change in order

We give details of the mask calculation to check (1) with the register limit first. Only one and two registers are needed for the nontrivial changes of basis. Use $k$ registers, identify $\mathbf F_2^n$ additively with $\mathcal D=\mathbf F_{2^n}$, and write $x\in\mathcal D^k$ at the hub. Fix two bases of linear forms $f_i,g_i$ on $\mathcal D^k$. For temperatures in $(-M,M)$ introduce independent uniform summation indices $r_i,s_i\in\mathcal D$. The tensor has the following entries on the cloud, with coefficient one on these assignments.
$$
\begin{array}{c|cc}
     &\text{first label and temperature}&\text{second label and temperature}\\ \hline
 f_i &(r_i,M)&(r_i+f_i(x),t_i)\\
 g_i &(s_i,-M)&(s_i+g_i(x),b_i)
\end{array}
$$
The score is
$$
          -\frac{\log d}{\sqrt n}
               \left(2Mk+\frac{\sum_i b_i-\sum_i t_i}{2}\right).      \tag{4}
$$
The array is fixed as $b,t$ move, and (4) is affine on the entire box.

This tensor satisfies (1). Use the [Gaussian cut formula, ATG Theorem A.1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7048), in natural logarithms. For a cut of the cloud let the side without the hub contain some single entries of pairs and some whole pairs. The log cut rank in units of $\log d$ is the number of split pairs plus the number of whole pairs on that side. Indeed on that side one sees one free mask for each represented pair and one reading for each whole pair. The whole pairs there use at most one basis since the two extreme temperatures cannot both lie strictly on that side of a cut through the cloud. On the other side one sees $x$ and one free mask per represented pair. The product of projection sizes divided by the code size gives the asserted rank.

Subtract the cut integral for the cloud collapsed at zero, equal to $h\log D$. For a planar standard normal $(Y,V)$ the difference is supported on the projected cloud interval of length $2M|Y|/\sqrt n$. Outside
$$
                         |h V|\le M|Y|/\sqrt n
$$
the hub is beyond an endpoint. Replacing the hub by the corresponding extreme side according to the sign of $V$ costs at most
$$
       O\left(\frac{\log d}{\sqrt n}\,
               \mathbb E\big[|Y|1_{|hV|\le M|Y|/\sqrt n}\big]\right)
                            =O(1/h)
$$
by the bounded normal density. This error is uniform in $n$ on a fixed box and is removed by the **second** limit. Averaging the two sides at temperature $u$ gives rank in log units $k+j(u)/2$ for $j(u)$ split pairs, and $k/2$ for the collapsed cloud. The cut constant $\sqrt{\pi/2}$ cancels $\mathbb E|Y|$. Since
$$
                     \int_{-M}^M j(u)\,du
                         =\sum_i(M-t_i)+\sum_i(M+b_i),
$$
the difference of the integrals is canceled by (4) up to the stated error.

Here the formula for a cut was used only when the projected threshold crosses the cloud. On the exceptional directions one can simply use the dimension bound on log ranks for the error.

## 4. Identifying the mask

Choose a basis of forms adapted simultaneously to the two flags
$$
          \langle f_i:t_i\ge u\rangle,\qquad
          \langle g_i:b_i\le u\rangle .
$$
For example lift bases on successive quotients of the first flag adapted to the flag induced there by the second, choosing the representatives in the indicated steps. Each adapted coordinate inherits one temperature of each kind. In those coordinates use the product of $R$'s, permuting the hub back to $x$. We claim this gives the mask element in the volume lattice.

Apply the Fourier change of basis to both ends of each mask pair. Up to nonzero scalars this gives an additive character shared at its two ends and evaluated on the corresponding form. These invertible changes cost zero for the geometric functional. Starting with adapted forms, produce the following two characters on one coordinate, written additively as frequencies $i,j$.

* For $t\ge b_0$, use the copied coordinate on $[b_0,t]$, with the two additional shared frequencies on $[t,M]$ and $[-M,b_0]$. At $t,b_0$ evaluate the respective characters on the coordinate and erase the cloud copies of the coordinate. The extra shared indices have total width $(2M+b_0-t)/\sqrt n$.
* For $t<b_0$ the Walsh transform gives the character of frequency $z$ on the hub coordinate and copies of $z$ on $[t,b_0]$. Supply $i$ on $[t,M]$ and $j$ on $[-M,t]$. Check $i+j=z$ at $t$ and compute $j=z-i$ at the other required points up to $b_0$. Erase spare taps. The extra indices have total width $2M/\sqrt n$.

The extra indices here are cloud-only shared labels. Give each the negative of its width times $\log d$ as score, making it a scalar unit by `1. Together with the score on $R$ their scores sum exactly to the corresponding term of (4). All intermediate taps needed in these constructions can be included at the outset.

To recover the specified forms, change the characters by the inverse transpose substitution on the additive dual. A top reading at temperature $t$ uses adapted readings of temperatures at least $t$. The inverse substitution of readings has the same flag property. Thus a new top frequency uses only adapted frequencies at temperatures at most its temperature, and their intervals extend throughout its required interval up to $M$. The bottom case reverses both inequalities. At every site we can compute the desired frequencies from the taps there. The change preserves the total phase and is bijective on all frequencies, including within ties. This proves a cloud restriction to the mask. Since both sides have volume zero, `1 proves equality.

In a fixed pair of bases, the switch volume of any two elements of this family is therefore jointly convex in their temperatures and shifts. Use the two masks with a common $M$ containing both parameter segments and apply Gauss convexity, including the affine normalizations. One can choose any larger $M$ by the same identification. This gives a finite convex function on the full parameter space. It is constant along the diagonal at fixed shifts, hence invariant under simultaneous translation of the two parameter lists as in [AP-007.2b `4](complementary-volumes-of-wire-presentations.md#4-flat-directions-and-independence). Positive homogeneity holds by scaling $M$ as well. If a sequence of bases is used, choose it fixed throughout each convexity argument. In the applications below the pairing of the temperatures can be held fixed for all sufficiently large $n$ at each parameter.

## 5. Generation with one extra register

On any segment of these parameters, suppose the endpoints $A,C$ are in the origin component for the metric of [AP-006.14a `2](../intrinsic-comparison/cube-rigidity-for-the-local-volumes.md#2-metric-facts-and-the-loss-in-sorting). Then the intermediate point $E$ at fraction $u$ lies on their geodesic. Indeed for $0<u<1$ convexity gives $F_{AE}(us)\le u F_{AC}(s)$ and $F_{EA}(us)\le u F_{CA}(s)$ by interpolating from the identical pair at threshold zero. Integrate both inequalities to get $d(A,E)\le u d(A,C)$, and likewise at $C$. The triangle inequality gives equality. In particular if the endpoints lie in the $d_1$ closure of wire expressions, so does $E$, by the finite joins and meets with shifts for geodesic interpolation and $d_1\le d$.

On two registers take four distinct projective lines for $f_1,f_2,g_1,g_2$ over $\mathbf F_{2^n}$ for $n\ge2$. The highest top and lowest bottom form independent lines. Hence the two temperatures in increasing order on top pair with the two in increasing order on the bottom. This remains true at ties. When the two lists agree up to permutation, the adapted product is a product of wires with a change of hub basis. The two linear subspaces for the two permutations sum to
$$
                             t_1+t_2=b_1+b_2 .
$$
Every point here is a midpoint of points in those subspaces, by doubling the two summands. Thus on this hyperplane we have membership in the origin component and in the wire closure.

For a prescribed $R(b_0,t)$ take a second interval with $t_2-b_2=b_0-t$ centered at a real $u$ far above both endpoints, or far below both. The top and bottom orders agree. After undoing the adapted coordinate permutation we have the two specified factors in aligned coordinates. A Walsh transform on the second register preserves the closure and the origin, while interchanging $b_2,t_2$. Interpolate now with **aligned** bases at the midpoint. This gives $R(b_0,t)\otimes Q(u)$. Interpolate between a positive and a negative such $u$ to obtain $R(b_0,t)\otimes Q(0)$. Padding preserves both relative gains, so $R(b_0,t)$ itself is in the origin component. Products are in the component by inserting one factor at a time, using `1, operation 3 and the triangle inequality. They belong to the wire closure after padding by operation 4. Simultaneous hub changes preserve these conclusions.

We can now compute the metric. In an aligned list the square of the seminorm is quadratic by translation invariance, dilation and the midpoint inequality, as in AP-007.2b. Simultaneous motions $dt_i=db_i$ on each register have squared speed $c$ for unit increments and are mutually orthogonal by the wire result. The Walsh symmetry that exchanges endpoints on a single register makes its antisymmetric direction orthogonal to the diagonal and to all other registers. The remaining one-register quadratic form is
$$
                           A(dt^2+db^2)+2B\,dt\,db
$$
with the same coefficients on each register by the common factor rule. In the four-line family the squared seminorm is also quadratic on the whole parameter space. In each chamber of strict orders we can take a fixed adapted basis, so that paired increments use precisely the aligned expression. Changing just the top order exchanges the two pairings. A single quadratic form can agree on the two open chambers only if $B=0$. Now $2A=c$, proving (3).

## 6. Passing to cuts

Use all aligned products with arbitrary hub changes and the wires as elementary labels. The preceding sections prove the single-ray hypotheses of AP-007.1a. Its volume lattice for this restricted list may be computed inside the enlarged lattice used above, since all presentation volumes agree there. In particular (3) gives the isometric parameter cones and hence the convolution formula of AP-007.1a (6).

We explain why generation passes to ranks. For a finite expression $P$ of shifts, joins and meets of one-row labels, form $P(z)$ on the reconstructed flags by applying the operations levelwise, shifting the argument by minus the shift. Then
$$
       v(P)=\int_{\mathbf R}(r(P(z))-1_{z<0})\,dz,\qquad
       d_1(P,Q)=\int_{\mathbf R}d_r(P(z),Q(z))\,dz,                 \tag{5}
$$
where $d_r(S,T)=r(S+T)-r(S\cap T)$. Indeed present the expression as $B(D\cap\ker A)$ with $D$ a sum in separate slots of shifted labels. The presentation formula is the difference of the two volumes for $\binom AB$ and $A$. Apply AP-007.1a (2) to both. At each level subtraction computes the desired rank by projection. Apply the result to the join and meet for the distance equality.

Approximate a padded register by wire expressions with summable $d_1$ errors. By (5) its upper steps are limits of wire expressions in rank distance at almost every level. Approach any prescribed level from below using these good levels. Left continuity gives the same conclusion there, including at atoms. For two systems on disjoint supports choose separate auxiliary registers. All their expressions are now rank limits of systems on disjoint wire supports, so [AP-007.1b](independence-by-concentration-and-duality.md) and AP-007.2b give the product rank. The ranks of the original systems and their joint systems are unchanged by padding, by `1 and differentiation.

This last argument applies to any extension by generators satisfying the ray hypotheses and the stated closure condition. It does not require extending a tensor product from finite rows to arbitrary subquotients of dimension growing with $n$.

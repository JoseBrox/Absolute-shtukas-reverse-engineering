# Complementary volumes of wire presentations

*Source and credit: Persistent Astra 6.3, [original AP-007.2b packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f7caea00ff25e56639e22f10f1bca4935170b796/research/intrinsic-comparison/complementary-volumes-of-wire-presentations.md). Audited as an auxiliary geometric and rational comparison, not an integral lift.*

**AP-007.2b.** We construct the two scalar volumes and the power bounds of [AP-007.1a](differentiating-homogeneous-volumes.md) and [1b](independence-by-concentration-and-duality.md) from any geometric functional in [simultaneous adelic comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L174-L238). This gives a rank geometry with arbitrary changes of basis on growing registers and independent products on disjoint registers. There is a Euclidean space of directions in each frame. Its coordinates are normal, with opposite steps available in the same frame.

This paper proof uses [AP-007.2a](two-clouds-and-the-dilute-exterior-power.md) and a version of OpenAI's [complementary rows argument](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L2657-L2801). Throughout, the register limit comes **first**. We use rational matrices on a fixed number of copies of a register. The change of basis inside each copy may be arbitrary and depend on the register size. These wire directions are auxiliary. An observation copied from a word is a different tensor.

## 1. The tests

Let there be $b$ registers of size $d=2^n$ each, total dimension $D=d^b$. A wire label is a vector $x\in\mathbf R^b$ and a sequence $G_n\in\mathrm{GL}_D(\overline{\mathbf Q})$. Its tensor $Q(x,G)$ has one identity wire per register, from $(x_j/\sqrt n,0)$ to the common point $(0,h)$, called the hub, with $h>0$. Apply $G_n$ at the hub. Fix one nonprincipal ultrafilter on the positive integers for $n$. We retain the entire sequence in a label. Dilation acts on $x$ only. At $x=0$ all matrices give the same label $0$, since the transpose change can be made on the coincident wire ends.

Pad by unused registers at zero with identity matrix. For disjoint labels write $X\oplus Y$ for the concatenation with product matrix in the corresponding register order. Renamings permute all the factors including those in the hub. For a test with several labels first take their common support.

On a rational matrix $B$ of $m>0$ rows, $\ell$ columns, full row rank, form the sum of the labeled arrays with hub output
$$
                 e_i\otimes v\longmapsto B_i\otimes G_{i,n}v
$$
on the $i$th block of the untransformed wires. Use disjoint block tags $i$ at **every** cloud site, including zero, and no separate column tag at the hub. Give the $i$th branch score $\beta_i$ once, on a cloud tag at zero. Use $H^*$ as in [AP-007.2a `1](two-clouds-and-the-dilute-exterior-power.md#1-statement). Denote the resulting weighted tensor by $T^+_n(B)$. Also use $T^-_n(B)$ with hub at $(0,-h)$, the same cloud, and $G_{i,n}^{-t}$ instead of $G_{i,n}$. In the minus construction the shifts are still the ones supplied to the test.

Write, for either sign,
$$
\begin{aligned}
 q_h(B)&=\lim_{n\to\mathcal U}\big(H^*(T_n(B))-h\log D\big),\\
 Z_{1/h}(B)&=\exp(q_h(B)/h),\\
 J(B)&=m\lim_{h\to\infty}\big(q_h(B)-h\log m\big).                    \tag{1}
\end{aligned}
$$
The last limit will be ordinary. Use $J=0$ in zero rows. In these formulas $\mathcal U$ denotes the chosen ultrafilter.

**Theorem.** These $J^+,J^-$ satisfy the hypotheses of AP-007.1a and AP-007.1b. In particular for any matrix $C$ whose rows are a basis of $\ker B$ we have
$$
                     J^+(B;X,\beta)=\sum_i\beta_i+J^-(C;X,-\beta).   \tag{2}
$$
For each fixed $G$ in either geometry the distance on the resulting one-row lattices is
$$
                     d(A_x,A_y)^2=(\log 2)\|x-y\|_2^2.              \tag{3}
$$
All generated rational systems on disjoint supports have the product rank. In a single frame each linear combination has the flag of the sum of the corresponding coordinate heights, with independent $N(0,\log 2)$ coordinates.

## 2. Finite operations and limits

We record the details relevant to the order of limits.

* A flag of $k$ choices repeated over any subset of the cloud costs at most $w_n\log k$ where $w_n=O(n^{-1/2})$ is the cloud diameter. Supply the diagonal tensor there and check agreement locally. Thus extra copies of tags, extra sites carrying just a tag, and regrouping into finitely many sectors cost $o(1)$ in either direction. A fixed alphabet is used here, independent of $D$. No such estimate is used for tag transmission to the hub.
* One may use one formal variable per branch of value $\beta_i$ and its inverse for the negative score. Changes of variables implementing a weight by products of tag variables give the same value when the branches remain locally distinguished. Indeed the count formula of AP-007.2a applies after refining to the individual tag counts. All comparisons with both signs of a variable can thus be made in one Gauss extension.
* An extreme nonzero coefficient after local Laurent polynomial maps of a **new zero-valued variable** with integral coefficients cannot have higher value than the input. Use a joint Gauss extension that agrees with the original extension without the new variable. Take the $p$th power and extract the coefficient at $p$ times the extreme degree. This gives the power of the extreme output. Expanding according to the total exponent at each site gives polynomially many integral restrictions at fixed format. The ordinary sum bound divided by $p$ proves the assertion. This argument also applies over the Gauss extension.

For a single label with no shift, moving the hub basis has no effect. Its excess above $h\log D$ is
$$
            \log d\sum_j(\sqrt{h^2+x_j^2/n}-h)
                    \ \longrightarrow\ (\log 2)\|x\|^2/(2h).         \tag{4}
$$
The full identity on the column list is a direct sum over all sites of width $W_n\to h$. Subtract the **common** $h\log D$ inside this logarithmic sum. Thus the excess $q_h$ of an identity is the $h$-logarithmic sum of the limits (4) with shifts. The full identity bounds the test from above by applying $B$ at the hub. A pivot bounds it below by retaining its column tags and undoing the pivot at the hub. This proves finiteness at each $h$, and gives a lower bound uniform for $h\ge1$ after subtracting $h\log m$. Moving the hub by $\Delta h>0$ costs at most $\Delta h\log(mD)$ by [wire transport](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L281-L297). Thus $q_h-h\log m$ decreases, which proves (1), including the last inequality and limit of AP-007.1b (2).

The identity limit is $\sum_i\beta_i$. Block sums give $h$-logarithmic sums for $q_h$ and hence ordinary sums for $J$ by expansion at infinity. Uniform shifts, row invariance and positive homogeneity of $J$ follow directly, for the last by scaling $h$, the cloud parameters and shifts together. The value is jointly convex in positions and shifts with the matrices fixed, by the scored geometric convexity. To keep the array fixed, use separate cloud legs for each occurrence of a moving site with a dummy coordinate and the tag on inactive branches. Grouping coincident sites is allowed.

For an allowed column combination supply the destination index at the cloud sites at vanishing cost and change the tags after checking compatibility. On the score leg multiply by the corresponding coefficient times the ratio of the destination variable to the source variable. This is integral since the destination shift is no larger. At every extra site, including one introduced only in the target, the same destination index can be supplied by the bounded flag. The wires copied through this operation are identical on the two branches. At zero position the hub changes can first be moved back to the cloud. This proves the column inequality. The triangular inequality follows by retaining just the diagonal as the lowest Laurent coefficient. For an upper triangular block matrix give first-block hub rows exponent one and first-block column tags exponent minus one at one cloud site. Only the upper off-diagonal block acquires positive degree.

On a disjoint product the array is the product up to duplicating bounded tags, so the $q_h$ add and the $Z_{1/h}$ multiply. In particular padding and consistent renaming preserve the tests. Appending $I_s$ is a restriction of a block sum by adding the outputs at the hub. Its added contribution to $Z_{1/h}$ is bounded by $m e^{s/h}$, by (4) at zero. These facts give all the power bounds at each $h>0$.

## 3. Complementary rows

Write $r=m$, $c=\ell-m$ and take $r,c>0$ since otherwise the identity rule suffices. Complete $B$ to an invertible matrix $P$ of $\ell$ rows. The last $c$ rows of $P^{-t}$ may be used for $C$. Work at the positive hub with $T^+_n(B;X,\beta)$ in a direct sum with a plain identity wire of dimension $cD$ from the cloud origin. At the negative hub supply the full identity list $T^-_n(I_\ell;X,-\beta)$ as a separate resource. Give it the inverse variables to the corresponding positive branches.

Retain the two sector names at every cloud site. On the first sector match all tags of the resource to the positive tags, and contract corresponding wire ends at every cloud site. This cancels the scores and pairs $G_{i,n}$ with $G_{i,n}^{-t}$. The resulting matrix from the negative to the positive hub is $B\otimes I_D$. On the auxiliary sector leave the resource and the plain identity wire unchanged. These are simultaneous local restrictions controlled by the original sector tags.

Now apply $P^{-t}\otimes I_D$ at the negative hub. The first sector has become an identity wire of size $rD$ between the two hubs. On the second sector drop the terms with negative hub index in the first $r$ rows. This step keeps the lowest, degree-zero coefficient in a new zero-valued variable, giving exponent one to those rows and minus one to the first $r$ rows of the positive hub. The first sector is unchanged under this scaling. What remains on the second sector is the product of the $cD$ auxiliary wire with $T^-_n(C;X,-\beta)$. The two sectors form a direct sum over **both** hubs and the whole cloud.

Take the $n$ limit after subtracting $2h\log D$, then expand at large $h$. On the input side, before subtraction, the two factors have expansions
$$
 \begin{aligned}
           h\log(\ell D)+J^+(B)/\ell+o(1),\\
           h\log(\ell D)-\sum_i\beta_i/\ell+o(1).
 \end{aligned}
$$
In this notation any common $\log D$ term is removed before the first limit. The two output sectors have values
$$
          2h\log(rD),\qquad 2h\log(cD)+J^-(C)/c+o(1).
$$
The width of both hubs and all cloud sites tends to $2h$ at fixed $h$. The logarithmic sum therefore has expansion $2h\log(\ell D)+J^-(C)/\ell+o(1)$. The output is bounded by the input, giving one inequality in (2). Exchange the two hubs and use the complementary rows in the opposite order for the converse. There is no reflection invariance assumption on $H$.

## 4. Flat directions and independence

Apply the trivial-valuation lattice construction of [AP-006.14c](../intrinsic-comparison/volumes-of-linear-systems.md#5-the-trivial-valuation) to each sign. In a common frame the matrix at the hub can be undone for all columns at once. For the switch $[1\ 1]$ in this frame, write the one-row gain at fixed shift $s$ as
$$
                    f(x,y)=J([1\ 1];(x,y),(0,-s)).
$$
It is finite and convex, and constant along $x=y$ by the column rule. Thus $f(x+a,y+a)=f(x,y)$ for all $a$. Indeed a finite convex function constant on a linear subspace is invariant under translation by that subspace. Express a translated point as the convex combination of the original point scaled by $1/(1-\epsilon)$ and a point of the subspace with coefficient $\epsilon$, then use continuity and translate back.

On one varying coordinate the other wires factor out. The switch is (1) of AP-007.2a up to the bounded cloud tags. Thus the gain from zero to $t e_j$ is
$$
                          \mathbb E(tG-s)_+,\qquad G\sim N(0,\log 2).
$$
It follows that each such line has the stated metric. Every point belongs to the origin component by joining its coordinates in sequence, using translation invariance and the directed triangle bound of [AP-006.14a `2](../intrinsic-comparison/cube-rigidity-for-the-local-volumes.md#2-metric-facts-and-the-loss-in-sorting). The distance from zero is a seminorm by translation invariance, dilation, symmetry and the triangle inequality. Affine segments are geodesics. The midpoint inequality at zero applied to $x,y$ and then to $x+y,x-y$ gives both parallelogram inequalities, so the seminorm is quadratic after squaring.

For $e_i+e_j$ with $i\ne j$ the two wires start at the same position in each of the two branches. Group them into a single wire of dimension $d^2$. AP-007.2a with $c=2\log 2$ gives squared length $2\log 2$. Polarization proves (3). For labels from disjoint supports use the common product frame. The unused registers in each branch are at zero, so a change of basis on those registers transfers freely to their coincident cloud ends. Hence the quadrant of a pair of disjoint labels is Euclidean with the indicated orthogonal axes.

Now apply AP-007.1a and AP-007.1b. This proves reconstruction and (4) of AP-007.1b for all disjoint systems. A simultaneous **left** change of hub basis $G_{i,n}\mapsto K_nG_{i,n}$ preserves ranks, since it preserves every volume (use $K_n^{-t}$ in the minus geometry). Thus for a single frame we can compute with the identity frame and separate the coordinates. Opposite nonzero directions on one axis have perfectly anticorrelated heights by (3) and the two-flag law. They have complementary cuts at opposite thresholds up to the null boundary. Formula (6) of AP-007.1a and the independent product grids give the asserted law of any linear combination.

The construction uses a common ultrafilter for arbitrary changes of basis on growing registers. It gives an auxiliary rational rank geometry per orientation for the specified geometric functional and ultrafilter; it does not identify physical word observations or prove integral, local-prime, or adelic compatibility. The single-register formula of AP-007.2a uses an ordinary limit. No uniqueness for unrelated frames is asserted.

# Convolution for arbitrary systems of linear equations

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b7f36d11a9de96f6fac1b7878b5b2baf1a146a7d/research/foundations-rebuild/convolution-for-arbitrary-linear-systems.md).*

**AP-007.5b.** Complementary matrix volumes give an internal product of constrained linear systems. A bound on powers of *unconstrained images* then implies
$$
     \operatorname{law}\xi_{A\otimes C,B\otimes D}
        =\operatorname{law}\xi_{A,B}*\operatorname{law}\xi_{C,D}     \tag{1}
$$
for arbitrary presentations on disjoint supports. Here $\xi_{A,B}$ is the relative height of $B$ against $A$ and $*$ is ordinary convolution of probability measures. All four systems may have equations and hidden variables. The same statement with a conditional convolution applies to mixtures.

The first part is the interchange and metric argument of OpenAI, [*Adelic comparison for tensors and Hodge filtrations*, §B5](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L2803-L2943), in our matrix setting. We include the details to specify exactly which inputs suffice. The main further steps are exactness of the mixed term under projection, concentration of the unconstrained powers, and recovery of the full law from two variable cutoffs. The last step works even at atoms. No independence of input labels or their cuts is required.

## 1. Hypotheses and scope

Use the full matrix rules of [AP-006.14c](../intrinsic-comparison/volumes-of-linear-systems.md) over the rationals, with $\nu=v_p$ or $\nu=0$. In each orientation $+,-$ write $f$ for the matrix volume. Use arbitrary finite supports with renaming and padding by unused positions. Disjoint labels have an associative symmetric sum $X\oplus Y$ with unit the zero label, and shifts on a product add. Assume

* the identity for complementary rows [AP-007.5a (1)](complementary-rows-on-the-physical-labels.md#1-statement),
* in both orientations, $f(B\otimes C)=k f(B)+m f(C)$ on disjoint column lists with $m,k$ rows respectively,
* in the orientation under consideration, each one-row label has finite second moment relative to the origin $O$.

In the product of column lists take Kronecker columns and the indicated sums of labels and shifts. A lattice $A$ of arity $a$ means a presentation $S(L\cap\ker R)$ with $L$ a direct sum of input labels with shifts, and $(R,S)$ together of full row rank. Work up to distance zero. Write $V$ for total volume, $v=V/a$ for volume per row in positive arity. We use $d_1,F,d$ from [AP-006.14a §2](../intrinsic-comparison/cube-rigidity-for-the-local-volumes.md#2-metric-facts-and-the-loss-in-sorting) with this normalized valuation. In particular
$$
 F_{AB}(s)=v(A\vee B[-s])-v(A)=\mathbb E(\xi_{A,B}-s)_+,
 \qquad d(A,B)^2=\mathbb E\xi_{A,B}^2 .
$$
Here a bracket denotes increasing shift. The mean is $v(B)-v(A)$.

These assumptions give the product and metric assertions of §§2–3. For (1) assume also the **power bound** of [AP-007.1b (2)](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/7b9c5d8c062e58df98bb63eb7848e970abfc57fd/research/foundations-rebuild/independence-by-concentration-and-duality.md#1-scalar-hypotheses) in the orientation under consideration. Explicitly, on any unconstrained image $B$ in $m$ rows suppose positive numbers $Z_\theta$ satisfy for small $\theta>0$
$$
 \begin{gathered}
     Z_\theta(B^{\otimes n})=Z_\theta(B)^n,\qquad
     Z_\theta([B^{\otimes n}\ I_s])
                \le Z_\theta(B)^n+m^n e^{\theta s},\\
   f(H)/l\le\theta^{-1}\log(Z_\theta(H)/l),\qquad
           \theta^{-1}\log(Z_\theta(B)/m)\longrightarrow f(B)/m .
 \end{gathered}                                                       \tag{2}
$$
The inequality with $H$ of $l$ rows must hold on all the lists in the first line at the same $\theta$, for every real $s$ and every power. The added identity uses $O[s]$. A sequence of $\theta$ tending to zero suffices. No such bound is needed for the complementary orientation.

For example, the algebraic hypotheses hold on the positive and signed physical volumes by [AP-007.4b](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/7b9c5d8c062e58df98bb63eb7848e970abfc57fd/research/foundations-rebuild/prime-volumes-on-the-full-word-space.md) and [5a](complementary-rows-on-the-physical-labels.md). In applying (2) to local volumes one must distinguish a local functional from its expectation. The product identity for $f$ is linear. The power bound on $Z_\theta$ need not pass to averages.

## 2. Interchange

Given $A$ as above and $A'$ on disjoint positions, form the block sum $L\otimes L'$ on all pairs of inputs. Process the first subquotient at every second input, then the second subquotient at every remaining first output. Either order gives the same lattice $A\otimes A'$, and
$$
                  V(A\otimes A')=a' V(A)+a V(A').                   \tag{3}
$$

To see this complete the equation and output rows to full rational coordinate systems $P,P'$ on the two lists. Call their index sets $U,U'$. Write $g(K)$ for the volume of the image on the rows $K$ of $P\otimes P'$ acting on $L\otimes L'$. It is submodular. In fact the gain on retaining extra rows is the volume on those rows with the old rows set to zero, by projection, and this decreases with additional conditions. On rectangles
$$
                  g(I\times J)=|J|g_1(I)+|I|g_2(J)
$$
by hypothesis. For the strips $I\times U'$ and $U\times J$ submodularity is an equality. Apply complementary rows to their union, whose complement is $I^c\times J^c$. In the dual coordinates $P^{-t},P'^{-t}$ the latter has the rectangle formula. Applying complementary rows in the factors gives precisely the two strips minus the intersection. The determinant terms cancel since
$$
           \nu(\det(P\otimes P'))=|U'|\nu(\det P)+|U|\nu(\det P').
$$
The equality persists under arbitrary deletions outside the common intersection. Indeed the submodularity gap at fixed intersection increases with either remaining part.

Let $I,i$ denote first equations and outputs respectively, and $J,j$ second equations and outputs. First impose only
$$
                    K=(I\times J)\cup(I\times j)\cup(i\times J)
$$
as equations on the output rectangle $i\times j$. Its conditional volume is
$$
 \begin{split}
        &g((I\cup i)\times(J\cup j))-g(I\times(J\cup j))\\
        &\hspace{20mm}-g((I\cup i)\times J)+g(I\times J),
 \end{split}
$$
by strip equality with deletions. The rectangle formula gives (3). The first order of processing also imposes $E=I\times(U'\setminus(J\cup j))$. Use the strip equality for $I\times U'$ and $U\times(J\cup j)$ retaining in the second strip outside the intersection first $i\times J$ and then $i\times(J\cup j)$. It gives
$$
       g(K\cup E)-g(K)=g(K\cup(i\times j)\cup E)-g(K\cup(i\times j)).
$$
The extra equations give an inclusion with unchanged volume. This proves equality in the quotient. The other order is identical with the coordinates exchanged.

Further rational subquotients in one variable may be taken on the product by processing that variable last. Direct sums distribute, and hence so do joins and meets separately, since they are subquotients on separate inputs. In particular (3) gives
$$
                F_{A\otimes C,B\otimes C}=F_{A,B}                     \tag{4}
$$
including for presentations of the same element. Thus the product descends to the distance quotient, preserves order in each variable and is separately isometric for both distances. These arguments can be made before any choice of equivalent presentations. For instance tensoring by a single generator just substitutes new input labels and shifts. General tensoring processes a direct sum of such substitutions and then the second subquotient. The two operations for a triple product extend to the same three systems on the triple input array in one fixed order, giving associativity. The product is symmetric after exchange of indices. It commutes with the complementary duality by using opposite generators and the dual subquotients.

## 3. The projection formula for the mixed term

In $m$ rows take a projection $\pi$ onto $r$ rows with vertical kernel in $s=m-r$ rows. Use $P_i=\pi A_i$, $K_i$ the vertical kernel on $A_i$, $i=0,1$. Then
$$
      m d(A_0,A_1)^2\ \ge\
              r d(P_0,P_1)^2+s d(K_0,K_1)^2.                       \tag{5}
$$
This follows already for each directed gain. In the join of the shifted lattices the projected image is the join of the images and the kernel contains the join of the kernels. Use the volume splitting for projection and integrate in both directions. Zero-dimensional terms are omitted. Every unconstrained image lies in the origin component by the upper and pivot bounds of [AP-006.14c §4](../intrinsic-comparison/volumes-of-linear-systems.md#4-convexity-for-moving-inputs). Every presentation is a vertical kernel of such an image. Hence (5) with one argument the origin proves finiteness throughout.

Use the mixed term on oriented pairs
$$
 b(A_0,A_1;C_0,C_1)=
 \tfrac12\left(d(A_0\otimes C_0,A_1\otimes C_1)^2
                  -d(A_0,A_1)^2-d(C_0,C_1)^2\right).
$$
We will need the following facts from the [geodesic argument of OpenAI](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L2889-L2943). Reversing either pair changes the sign, and on any finite product the squared distance is the sum of individual squares plus twice the sum of these pairwise terms.

For clarity they apply with just the stated hypotheses. Products extend to the $d$ completions by (4). The $d_1$ limit there determines the point. Indeed for two $d$-Cauchy sequences the integrals of their mutual gains have uniformly small tails. Insert a late fixed pair by the directed triangle bound, using a third of the argument for each of the three gains. The outer integrals are bounded by three times the respective squared Cauchy errors, and the middle integral has vanishing tail. Thus convergence of the mutual $d_1$ distances to zero implies the same for $d$.

The product of two simultaneous geodesic interpolations lies below the interpolation of the products. In the finite approximants by joins of meets in AP-006.14a (6), distribute over joins. Each product of two meets is below the meet of the two products with the pairs of shifts added, still satisfying the interpolation constraint. Pass to the limit in $d_1$. Volumes agree by (3) and affinity, so this is equality. This proves that products send straight segments in a box of geodesics to affinely parametrized geodesics, first for presented endpoints and then by continuity.

The pullback metric on the box is given by a Euclidean seminorm. For interior $x,y$ write $x=\theta y+(1-\theta)z$ with $z$ in the box and $0<\theta<1$. Comparing $x,x+tu$ by joint convexity against $y,y+tu/\theta$ with $z$ fixed bounds the speed at $x$ by that at $y$. Exchange the points. The resulting direction speeds give a seminorm by the triangle inequality. The midpoint inequality applied to the two directions and then their diagonals gives the parallelogram identity. Continuity includes the boundary. The asserted facts follow by expansion on the two-dimensional faces, using (4).

Now for any disjoint oriented pair $C_0,C_1$ one has the **exact** identity
$$
 \begin{split}
      m\, b(A_0,A_1;C_0,C_1)
        &=r\, b(P_0,P_1;C_0,C_1)\\
        &\quad+s\, b(K_0,K_1;C_0,C_1).                             \tag{6}
 \end{split}
$$
Apply (5) to $A_i\otimes C_i^{\otimes n}$, projecting all copies of the indicated rows. The projected and vertical lattices are the products with $P_i,K_i$ by interchange. Divide out the common arity of the repeated factor. On expanding all squares the contributions internal to the copies cancel. The terms mixing them with the first factor are $2n$ times the terms in (6). Everything else is independent of $n$. Divide by $2n$ and let $n$ grow. This gives one inequality. Reverse just $C_0,C_1$ to get the other. In particular any projection loss in (5) disappears in (6).

## 4. Concentration on the unconstrained images

Assume (2). For $A$ an unconstrained image of $m$ rows and $\mu=v(A)$,
$$
          \frac1n d(A^{\otimes n},O^{m^n}[n\mu])\longrightarrow0.      \tag{7}
$$
First suppose $A\ge O^m$. Write $W_n$ for the height of the product relative to its origin, so $W_n\ge0$ and $\mathbb E W_n=n\mu$. For any $c>\mu$ choose $\theta>0$ with $Z_\theta(A)/m\le e^{\theta c}$. By (2) and the tail formula
$$
      \mathbb E(W_n-nc-u)_+
          \le \theta^{-1}\log(1+e^{-\theta u}),\qquad u\ge0 .
$$
Integrating shows $\|(W_n-nc)_+\|_2=O_\theta(1)$. Thus $\limsup\|W_n/n\|_2\le c$. Let $c\downarrow\mu$ and use the exact mean. This gives (7).

For general $A$ apply this to $(A\vee O^m[-L])[L]$, still an unconstrained image. The common shift can be undone in (7). The distance from $A$ to $A\vee O^m[-L]$ tends to zero by the two-chain calculation. Changing $A$ by distance $\epsilon$ changes its $n$th power by at most $n\epsilon$ by (4), and changes its mean by at most $\epsilon$. This proves (7) as stated.

It follows that
$$
 b(A_0,A_1;C_0,C_1)=
       (v(A_1)-v(A_0))(v(C_1)-v(C_0))                                \tag{8}
$$
first when all four lattices are unconstrained images. Repeat each pair $n$ times. The squared distance for the two groups together minus those of the groups separately is $2n^2 b$ by the box formula. By (7) and the triangle inequality, each group at either endpoint is within $o(n)$ of its scalar shift by $n$ times its mean. Divide by $2n^2$ to obtain (8).

For arbitrary presentations of equal arity in the first pair, express them as the vertical kernels $K_0,K_1$ of unconstrained images as in §3. Pad the projected parts with plain identities so their arities agree. The two images and their projections are all unconstrained. Now (6) and ordinary splitting of volume give (8) for the kernels. Apply the same argument to the second pair. This is the step extending a bound on images to all systems with witnesses.

## 5. Two moving cutoffs

Fix base lattices $E,F$ and target lattices $X,Y$ on two disjoint supports. Use independent real variables $x,y$ with the respective laws of $\xi_{E,X},\xi_{F,Y}$. These are only comparison variables. Put
$$
 \begin{array}{ll}
     X_s=E\vee X[-s], & Y_t=F\vee Y[-t],\\
     A_s=X_s\otimes F, & B_t=E\otimes Y_t,\qquad Z=E\otimes F .
 \end{array}
$$
Define the nonnegative shared gain
$$
                D(s,t)=v(A_s)+v(B_t)-v(Z)-v(A_s\vee B_t).
$$
It is continuous, bounded by either separate gain. For $u\ge0$ we have
$$
                   F_{A_s B_t}(u)=F_{F Y}(t+u)-D(s,t+u)
$$
since $Z[-u]\le Z\le A_s$. Exchange the roles for the other direction. Integrating gives
$$
 \begin{aligned}
 \int_0^\infty \big(D(s,t+u)+D(s+u,t)\big)\,du
    &=\tfrac12\big(d(Z,A_s)^2+d(Z,B_t)^2-d(A_s,B_t)^2\big)\\
    &=b(E,X_s;F,Y_t)=F_{E X}(s)F_{F Y}(t).                         \tag{9}
 \end{aligned}
$$
Here we used separate isometry, reversal of one pair, and (8).

The unique such $D$ is
$$
                    D(s,t)=\mathbb E\min((x-s)_+,(y-t)_+).           \tag{10}
$$
Indeed the candidate satisfies (9) since for $a,b\ge0$
$$
    \int_0^\infty \left(\min(a,(b-u)_+)+\min((a-u)_+,b)\right)du
                         =ab .
$$
Independence gives the product on averaging. For uniqueness let $G$ be the difference of two candidates. In distributions take $\partial_s\partial_t$ of (9) after subtraction. One gets $(\partial_s+\partial_t)G=0$. The tail integrals are locally uniformly convergent by the bounds with the separate gains. Thus $G$ is constant along each diagonal, by continuity and, for example, convolution with smooth compactly supported approximations to the identity. Both candidates vanish along it towards positive infinity.

Consequently $v(A_s\vee B_t)-v(Z)=\mathbb E\max(0,x-s,y-t)$. Replace $s,t$ by $s-L,t-L$ and subtract $L$. As $L\to\infty$ the extra $Z[-L]$ on the left has vanishing gain, so
$$
 v\big((X\otimes F)[-s]\vee(E\otimes Y)[-t]\big)-v(Z)
                              =\mathbb E\max(x-s,y-t).              \tag{11}
$$
For (1) take $E=A,X=B,F=D,Y=C$. Relative to $A\otimes C$ the integrated tails of $B\otimes D$ are therefore those of $x-y$, with $-y$ having the law of $\xi_{C,D}$. This proves (1). All arguments extend to the metric completions by continuity, or by convergence of integrated tails and their reflected counterparts.

In particular on a bounded window, intersections of the two extended systems against the product origin have the volume computed by the **minimum** of two independent heights, by modularity and (11). The tensor product itself uses the **sum** of those heights by (1). For a mixture of matrix tables satisfying the hypotheses, each of these formulas is averaged over the same component on the two factors, since the total volumes of presentations and their joins are linear in the table. Replacing the average of convolutions by the convolution of the averages would need an extra argument.

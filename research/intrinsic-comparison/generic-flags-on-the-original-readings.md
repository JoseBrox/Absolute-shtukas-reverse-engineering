# An intrinsic comparison on the original quarter and its three charts

**AP-006.10b · F0.7a / F0.7b.** We construct the simultaneous measurements, integral chart arrows and real degree on a restricted family on the actual sixteen letters. The inputs are [generic linear equations](arithmetic-of-generic-linear-systems.md) and ordinary Gaussian integration. We use neither released existence theorem nor a pre-existing table of measured lattices. In the first mixed diagram the quarter, both third-direction three-class reports, both crossed response readings, the signed bit split and the changes through the third chart all occur together.

There are **468** physical partitions in this family, **76** in the union of the three product descriptions. We use all chains of the family with arbitrary signed endpoints, and arbitrary mixed lists of them. The other 392 here are additional conditional readings outside that union. They do not replace the missing product partitions. We prove the chart identities below on actual marked subobjects. We do not realize the entire permutation action on words of [AP-006.4a](conditional-maps-on-the-original-marks.md), or identify the old auxiliary integral bases. Section 6 gives an obstruction to just adding further marks while preserving the scalar form of the construction.

## 1. Flags with a common arithmetic comparison

We need any number of standard normal flags $Z_a$, one per direction, such that in the split of **any two different** directions their scores are $Z,-Z$. Include the integral flags themselves at every depth. A single split of three directions would be impossible.

At a rational grid of masses use the output module of $d$ rows in AP-006.10a, with its weights divided by $d$, clearing the denominators. For each direction use a fresh $d$-by-$d$ array of independent arrows. A cut of mass $j/d$ is the image of its first $j$ columns. Each block entry is one generic arrow on equal-sized rows. This is a mark of the form (9) there, including simultaneous cuts in a single direction. All these cuts have (10) of that note, with one determinant allowance for mixed lists.

Here are the exact identification and refinement assertions.

* The finite approximations are arrays of independent uniform matrices of total size $dN$ at each prime power. Permuting directions does not change any limiting formula. Changing the denominator by a multiple takes a subsequence of precisely the same experiments on earlier cuts, hence preserves their **whole table**. Use common multiples to compare grids.
* For two directions, condition the matrices to be invertible and their mirrored flags to be complementary at all the finitely many requested boundaries. This event has probability bounded below independently of $N$. After the first basis change and a reversal, it suffices to have invertible diagonal pivot blocks in block Gaussian elimination on a uniform matrix modulo $p$. At every step the remaining Schur complement is uniform conditional on the preceding success. Each block succeeds with probability at least $\prod_{i\ge1}(1-p^{-i})$. Complementarity lifts to every finite depth. These opposite flags have a common basis on the grid, by using their successive intersections. The unconditional lengths converge in probability to constants, so the two-direction answer on **every** equation diagram is exactly the scalar calculation with reversed cells. This conditioning is used to evaluate a pair. It does not impose a new probability law on the whole table.
* Pass to all masses by the rank metric. The distance in one direction is the difference of masses and the depth-$n$ distance is $n$ times that difference. Give the direction the standard normal quantile profile. For every other direction it then has the reflected pair law. Use also an independent ordinary Gaussian space of scalar coordinates. At each scalar sample one may keep a different cut of each direction. The weight of an equation diagram is the integral of the conditional answer. The conditional answer is measurable by rational gridding and the rank and length contraction bounds for formulas. This is a table in the sense of AP-006.2, by the linear tests there. For (10) of AP-006.10a use fixed positive prices before integrating, then take the infimum. All prime sums follow by the finite tests. Every pair of cuts has primitive sum at each depth, by the conditional scalar answer.

In particular we can use scores
$$
                          L+bZ_a,\qquad b\ge0,                       \tag{1}
$$
where $L$ is a linear form in the independent scalar coordinates. Allow constants for shifts. Each pair of these scores has a Gaussian law in the rank and local senses, using covariance $+1$ for equal directions and $-1$ otherwise, in the $Z$ coordinates. Every list using at most two directions has the scalar answer on the entire list. If a sum in such a split has a negative residual coefficient in one direction, use the other direction with a positive coefficient. This rule uses the specified pair, since other choices of opposite flag can act differently on a third mark.

For a concrete multi-direction computation, condition first on the scalar coordinates. Given columns $v_j$ in $R^m$ at depth $n$, attach cuts with conditional masses $u_j$ and directions $a(j)$. A zero or full cut may be assigned any direction. Then the length of the image is
$$
 \min_{W\le R^m}\left\{\ell W+
       \sum_a\int_0^1\ell\left(
            \frac{W+\sum_{j:\,a(j)=a,\,u_j\ge t} Rv_j}{W}\right)dt
                     \right\}.                                     \tag{2}
$$
This follows directly by counting input vectors as in (2) of AP-006.10a. For each column position of each independent matrix take the tuple of input scalars using that position. The constraint that this tuple contribute inside $W$ has the displayed quotient length. Positions contribute independently to the count, and output rows are uniform on the joint span for a fixed input. Passing from finite grids gives (2). The $v_j$ may include different powers of the prime. Formula (2), or (7) of AP-006.10a with hidden rows, calculates interactions of nonsplit triples without a choice of basis relating them.

## 2. The physical core

Write the uniform inputs as $(i,j,k,l)$. Lower-case letters will denote either bits or their positive flags where clear. The control pair is $(i,k)$. Put $T=i\oplus k$, $D=(i,k)$. For $\epsilon=0,1$ use
$$
 C_\epsilon=(T,\ i\text{ if }T=\epsilon),\qquad
 U_\epsilon=\mathbf 1_{\{i=1,\ T=\epsilon\}} .
$$
Thus the original $U$ is $U_0$, the merged-side report $C$ is $C_1$ and the split-side report $C'$ is $C_0$. Our nine control labels are
$$
                  0,\ i,\ k,\ T,\ U_0,\ U_1,\ C_0,\ C_1,\ D .
$$

In this calculation **divide the scores by $\sqrt h$**, $h=\log 2$, so covariances and entropies are in bits. Put
$$
 s=H_{\rm bin}(1/4)/h,\qquad r=s-\tfrac12,\qquad
 v=r(1-r),\qquad e=2r-\tfrac12-r^2 .
$$
Use a scalar $D$ of variance two. For each of five different directions $i,k,T,J,K$ take the flag
$$
                      G_a=D/2+Z_a/\sqrt2.
$$
Here $J,K$ are auxiliary directions for the change through the middle chart. Use $i,k,T,J,K$ also as shorthand for these $G_a$. Distinct ones in any pair are independent standard normals with sum $D$ in their common split. Use a scalar $W$ of variance $1/4$ and a centered scalar Gaussian pair $(V_0,V_1)$ of variances $v$ and covariance $e$. All scalar groups are independent. This is possible since $0.31<r<0.32$ gives $|e|<v$. Write
$$
 J_0=J/2+W,\quad J_1=J/2-W,\qquad
 \boxed{\quad C_\epsilon=T+J_\epsilon,\qquad
                  U_\epsilon=rT+J_\epsilon+V_\epsilon.\quad}         \tag{3}
$$
These are sums in the split of $T,J$. In (1), $C_\epsilon$ uses direction $T$ and $U_\epsilon$ direction $J$, since $r<1/2$. In particular the quarter is an actual extra direction. It does not split on the common bit grid of $i,k$.

**Pair calculation.** Every positive pair has covariance equal to the mutual information of its physical labels, in bits. Indeed in the split of $T,J$ the three flags $T,J_0,J_1$ are independent with variances $1,1/2,1/2$. The variance of $U_\epsilon$ is $r^2+1/2+v=s$, and
$$
\begin{aligned}
 c(U_\epsilon,T)&=r,&
 c(U_\epsilon,C_\epsilon)&=s,&
 c(U_\epsilon,C_{1-\epsilon})&=r,\\
 c(U_0,U_1)&=r^2+e=2s-3/2,&
 c(C_0,C_1)&=1,& c(C_\epsilon,T)&=1.
\end{aligned}
$$
The pairings of $U_\epsilon,C_\epsilon$ with $D$ equal their variances. Either $i$ or $k$ sees the opposite direction to the residual in (1), hence has covariance $r$ with $U_\epsilon$ and $1/2$ with $C_\epsilon$. These are the mutual informations by the actual two-by-two tables and the fact that the joint label of two different singleton indicators has entropy $3/2$. All other entries follow by independence, equality or refinement. This realizes the **upper endpoint** $m=s h-h/2$ of the [quarter interval](information-and-the-quarter-pairing.md) in nats. It does not force that endpoint for the full problem.

## 3. Response readings and signed flags

For each control label $A$ above and two subsets $S_j,S_l$ of the four control letters that are unions of $A$-cells, take the reading
$$
             (A,\ j\text{ on }S_j,\ l\text{ on }S_l).
$$
All readings concern the original sixteen letters. For each response $b=j,l$ take independent scalar Gaussians $B_{xyd}$ of variance $1/8$ for $x,y,d\in\{0,1\}$, independently also of the previous data. Write $b[S]$ for the sum on $(x,y)\in S$ over both values of $d$. The score is
$$
                         F_A+j[S_j]+l[S_l].                          \tag{4}
$$
In particular the full responses are standard normals. The last index $d$ will allow us to compare these reports to a fixed half of the responses.

The family has $4+5\cdot16+2\cdot64+256=468$ distinct partitions. Indeed restricting to $j=l=0$ recovers $A$ and varying either response at a fixed control recovers its mask. Refinement is exactly refinement of the control and enlargement of both masks. The mutual information of two readings is the mutual information of the controls plus the probabilities of the two mask intersections, summed over the response bits. To see it subtract the joint entropy from the sum of entropies. The joint reading uses the joint control and the unions of the masks. Thus (4) gives mutual information for every positive pair, and variance equal to entropy.

For a chain all nontrivial control flags use at most two directions. In fact a chain using a singleton has only its split-side $C_\epsilon$ available as the next proper control refinement. A chain through $T$ uses at most one $C_\epsilon$. Thus every chain has a common split. Its successive increments, including the final increment to the full discrete reading, are independent Gaussians of the entropy differences since nested covariances equal the smaller entropy. For nonincreasing weights multiply the increments by those weights and sum. Equivalently use the nonnegative successive weight drops on the intermediate positive flags and the last possibly signed weight on the scalar full reading. This prescription gives (1) with a well-defined direction, using the $T,J$ split if both are involved. It is independent of deleting redundant levels. For physical subalphabets use the usual padding by zero weights, so unused bits are reported at zero. This also specifies literal opposite bit cuts in each named bit frame. Multiply all scores back by $\sqrt h$ for the original normalization.

On the first and third pairings each of the two factors has six choices. For control bit $i$ and response $j$, for example, they are trivial, $i$, $j$, both and the two reports of $j$ on one value of $i$. A product of two such choices is in (4), and these are all products in that pairing, by restriction to the other pair fixed. On the middle pairing the choices are the nine controls and the four ordinary masks on $j,l$. The three lists of 36 overlap in the 16 bit masks, giving 76. The [exact enumeration](../../computations/check_generic_quarter.py) uses the actual partitions.

There is an integral product calculation on the indicated factors. In pairing $12|34$ use the split of $i,k$ and the scalar response sums on disjoint $j,l$ leaves. The factor lists are independent on this common split, including the two complementary three-class reports of each factor. The same holds for $14|23$. In pairing $13|24$ the control list can use more than two directions. The response list is entirely scalar and independent of that table. Consequently conditioning on the scalar factor gives the product ranks of arbitrary generated rational expressions on the two factors, by imposing the scalar equation diagram in a basis and using row operations over $\mathbb Q$. Over a prime power, retain the actual scalar linear equations, including any nonunit factors. These statements also hold for products of flags with either sign, since adding the scores of disjoint factors agrees with the chain of the product reading at each level. All mixed lists can be evaluated together by Section 1. We make no tensor identification between two arbitrary copies of the nonsplit control list.

## 4. The three changes on one object

Use also $b_d$ for the sum on the last index $d$ of response $b=j,l$. Take an independent scalar $W_i$ of variance $1/4$ and put $i_0=i/2+W_i,\ i_1=i/2-W_i$. These are extra fixed tests of half the bit variance. The differences of these halves are realized using new scalar coordinates. They are part of this presentation, without a claim about all simultaneous word subdivisions.

Use these three transformations of names.

* $R_A$ interchanges $x,d$ on the $j$ leaves and $y,d$ on the $l$ leaves.
* $R_C$ interchanges $x,d$ on the $l$ leaves and $y,d$ on the $j$ leaves.
* $R_B$ interchanges the directions $i,J$ and $k,K$, and the scalar variables $W,W_i$. It fixes $T,D$ and all $j,l$ leaves.

Extend each action to the entire family (1) on these variables. These transformations generate a finite group $H$ and preserve the whole scalar and integral table. In particular with $P$ reporting $i$ and $j$ on $i=0$, $Q$ reporting $k$ and $l$ on $k=0$, and $P^\times,Q^\times$ using the opposite responses, one has
$$
 \begin{aligned}
 R_AP&=i+j_0,& R_AQ&=k+l_0,\\
 R_CP^\times&=i+l_0,& R_CQ^\times&=k+j_0,\\
 R_B C_\epsilon&=T+i_\epsilon,&
 R_B U_\epsilon&=rT+i_\epsilon+V_\epsilon .
 \end{aligned}                                                       \tag{5}
$$
These are identities in the corresponding splits. The transformations $R_A,R_C$ fix the quarter and both $C_\epsilon$. The transported $U_0$ in the middle chart uses $T$ and the even response with a private term, and is independent of the odd response there. This is a geometric realization of the displayed conditional score identities. It does not derive (3) from a physical permutation of finite words.

Make the transformations into internal integral arrows by the [finite enlargement of AP-006.4b](permutation-arrows-and-arithmetic-volume.md#2-the-finite-enlargement). Explicitly replace every marked object $S$ by $\bigoplus_{u\in H} uS$, normalize by $|H|$ and act by $(W_g x)_u=x_{ug}$. An arbitrary equation diagram with scalar coefficients is unchanged in normalized weight. With the new arrows it becomes an ordinary block matrix diagram on the earlier system, so its arithmetic comparison and the [real metric degree](metric-degree-and-the-ordered-comparison.md) apply on the same objects. For the degree one uses the normalized regular trace as there. This constructs a degree by continuation, independently of any choice of determinant volume on the finite approximations.

The map from chart $a$ to chart $b$ is $W_{R_b R_a^{-1}}$. It acts even on the marks which do not simplify in those charts. Its restriction to a common cut or intersection is the restriction of the same arrow. The product through a third chart agrees with the direct map on the whole module and at every depth. One can include the interchange of control inputs on the labels it preserves, by exchanging directions $i,k$ and the first two indices of response leaves. The interchange of the two $T$ sides by flipping $k$ is implemented by swapping the two $V$'s, negating $W$ and flipping $y$ on the leaves. These transformations and swapping the two responses still generate a finite group with the displayed changes.

### Checks on actual overlaps

Here $c$ is still in bits. Against the **fixed** test $i_1$ one has
$$
 \begin{aligned}
 c(U_0,i_1)&=r/2,&c(R_B U_0,i_1)&=0,\\
 c(C_1,i_1)&=1/4,&c(R_B C_1,i_1)&=1/2.
 \end{aligned}
$$
Thus the middle transition moves both marks, including their zero cuts. Each quadrant has the scalar Gaussian mass in the corresponding pair, which is strictly increasing in the correlation. Its local length is exactly depth times this mass. In addition
$$
 c(P,Q^\times)=1/4,\qquad c(R_AP,R_CQ^\times)=1/2 .
$$
The first equality uses the common quarter of $j$ leaves. Thus the direct transition also has a nontrivial effect, as tested in [the conditional maps](conditional-maps-on-the-original-marks.md#3-three-descriptions-on-sixteen-letters).

For the signed test in the literal $i,k$ frame, $i^-=k-D$ and $k^-=i-D$ in that split. The pairings with $U_0$ are both $r-s=-1/2$. In contrast the positives have pairing $r$. The [splitting defect](balanced-tests-and-all-physical-flags.md#5-the-split-bit-overlap-and-the-signed-quarter) at zero is consequently
$$
       \frac{\arcsin(1/(2\sqrt s))-\arcsin(r/\sqrt s)}{2\pi}
                    \simeq 0.03750246 .
$$
It is the same at every positive depth after division by depth. This uses the literal complementary grid in the $i,k$ frame and the primitive pair intersections with the quarter. At arbitrary finite levels the strict defect follows by integrating the positive bivariate Gaussian density in the covariance variable between $-1/2$ and $-r$.

## 5. A joint index and refinement

Take the actual zero cuts $A,B,E$ of $P,Q,U_0$. Conditional on the scalar coordinates these are on three distinct generic directions, of masses $a,b,c$. Put $u=\min(1,a+b)$ and $v=\min(1,a+b+c)$ in this paragraph. The rank of $A+B$ is $\mathbb E u$ and that of $A+B+E$ is $\mathbb E v$ by (2). The weighted row $A+B+2E$ has exact depth-$n$ length
$$
          n\,\mathbb E u+(n-v_p(2))_+\,\mathbb E(v-u).               \tag{6}
$$
Indeed the unweighted columns in (2) give primitive sums. Equivalently minimize (2) on $W=p^dR$ for $0\le d\le n$. The expression is $n-d+(a+b)d+c(d-v_p(2))_+$, giving (6). The summed primitive image charge is $(\log2)\mathbb E(v-u)>0$. Both $a,b$ can be made small by the independent response coordinates, and $c$ is strictly positive at every finite scalar sample. This is the scalar row on the new marks. The original four-quotient relation on the fixed H42 coefficient diagram has additional labelled insertions, which must be tested separately.

All rational mass refinements of the generic flags preserve (2) and the higher witness formulas. The scalar coordinates can also be refined. For instance replace each response leaf of variance $q$ by the sum of independent scalar leaves of variances summing to $q$. Use the same relative subdivision on leaves which are permuted into one another. The old joint Gaussian law, conditional directions and every equation weight on the old variables are unchanged. Repeating subdivision composes, and the same finite group acts on each subleaf index. On the regular enlargement this gives literal compatibility with the chosen group arrows, by expanding each formula as a block formula before comparing. Limits of countable orthogonal subdivisions follow by the $L^2$ convergence of the scalar sums and convergence in rank distance at continuous cut levels. Degenerate zero scores are kept identically zero. This argument identifies the old arithmetic indices by the primitive-lift construction on the common table, without interchanging an unbounded price sum and a limit.

## 6. Where the presentation must change

There is a specific obstruction to extending this model by keeping the same scalar response decomposition on every new mark. The flag of $j$ is scalar at each conditional sample. For any new mark $Z$ still decomposed over that sample space one would have
$$
                         c(Z,(i,j))=c(Z,i)+c(Z,j).
$$
Indeed condition on the sample and use that adding a scalar translates the entire $i$ flag. The equality uses only the unchanged product $i*j$ in the old split. On the quarter $Z=\mathbf1_{\{i=j=1\}}$ the left hand side has to be $s$ by refinement and both terms on the right have to be at most $r$ by the information bound. Since $2r<s$, this is impossible. The same issue arises for every response quarter of this kind. In particular a controlled physical exchange carrying $U_0$ to that quarter cannot act inside this presentation while retaining its scalar fibers.

Thus the construction retains the actual first mixed observations, the common bit split, the stated overlaps, products, restrictions and arithmetic prices. It reorganizes the incomparable auxiliary readings, including the old frozen quarter rule. The transformations in (5) are chosen realizations of the displayed sorting identities. This result leaves open a common action of all physical relabelings, normalized independent powers of general nonsplit lists and the full 643 product marks. An extension must allow new subobjects which mix the formerly scalar response components.

# A sharp four-letter obstruction to sums of tree metrics

**AP-006.11a.** On four letters the singleton entropy in bits is
$$
                 s=2-\tfrac34\log_2 3=0.811278\ldots.
$$
The rank-flag distances on just **sixteen points** would force $s\le 4/5$ if their squares were sums, integrals or limits of squares of tree distances. The bound is sharp for the distance requirements used below. In particular a prime-independent assembly out of independent two-dimensional flag spaces cannot solve the full problem, regardless of how its angles, scalar parts or weights are chosen.

This tests the attempted extension of the [mixed quarter construction](generic-flags-on-the-original-readings.md) to all singleton and three-class readings of its control pair. It uses no value for the pairing of a singleton with a bit or with another singleton. No joint Hilbert model is assumed.

## 1. The distance requirements

Label the four equiprobable letters by
$$
                 S=\{t\in\{1,-1\}^3:t_1t_2t_3=1\}.
$$
Write $O$ for the trivial reading, $D$ for the full reading, $X_i$ for the three coordinate bits, $C_{i,\sigma}$ for the reading of $X_i$ which also separates the two letters on side $t_i=\sigma$, and $U_t$ for the singleton indicator of $t$. Include the flag $N=D/2$ with its **score** halved. Grid levels and flags live on the same object. We use bits as units of squared distance. Write $c(A,B)=(|A|^2+|B|^2-d(A,B)^2)/2$ where $|A|=d(O,A)$.

Require the following distances.

* The squared norms of $D,X_i,C_{i,\sigma},U_t$ are $2,1,3/2,s$, respectively. For any nested pair the pairing equals the smaller squared norm. $N$ is the midpoint of $O,D$ and for every positive reading $A$ here
$$
 d(A,N)^2=\tfrac12\big(d(A,O)^2+d(A,D)^2\big)-\tfrac14 d(O,D)^2 .
$$
* Distinct $X_i$ have pairing zero. The two $C_{i,\pm}$ for fixed $i$ have pairing one.

These hold in the [physical flag system](balanced-tests-and-all-physical-flags.md). The midpoint distances use just the two-flag law with the full reading, and $X_i,X_j$ are independent for $i\ne j$. The second pairing follows by [conditioning on the common bit](information-and-the-quarter-pairing.md), since on each side one of the refinements is constant. Equivalently a conditional reblocking realizes the two extra half-bit increments on disjoint factors. Each $U_t$ is coarser than $C_{i,t_i}$ for all three $i$. The same diagram is required on a two-bit factor of the original sixteen letters.

**Theorem.** Suppose $d^2$ on the displayed points is a positive mixture of squared distances on real trees. Then $s\le4/5$. The same holds in the closure, including approximations where the listed equalities hold only in the limit.

A real tree has unique geodesics and every geodesic triangle is a tripod. Weighted finite trees suffice on any fixed finite list. In fact the cone of mixtures is closed. Normalize one nonzero tree matrix by the sum of its squared distances. Contract unlabelled vertices of degree two in the spanned tree. There are finitely many combinatorial types with bounded edge lengths after normalization, and limits with zero edges contract. The convex hull of these normalized matrices is compact in finite dimension. This proves closedness, covers integrals, and permits a finite sum in the proof. If only some matrix entries are specified, the squared distances to $O$ bound the remaining entries by the triangle inequality, so take a subsequential completion first.

## 2. A local inequality

At a point $o$ of a tree, record each point by its distance from $o$ and its initial direction, the component of the complement of $o$ containing it. These records lie in a star, a union of rays meeting only at the origin. In a star write $[u,v]$ for the product of lengths on a common ray and its negative on different rays. The origin pairs to zero. This pairing bounds the actual pairing at $o$ from above, because passing to the star only shortens distances.

Let $x_1,x_2,x_3$ lie on distinct rays of a star at common distance $a$ from the origin, allowing $a=0$. Let $y_{i,+},y_{i,-}$ have midpoint $x_i/2$. Write $b_i$ for half their distance. For each $t\in S$ put
$$
             F_t=\max\left(0,\sup_{|u|=1}
                                  \sum_{i=1}^3[u,y_{i,t_i}]\right).
$$
We can adjoin unused rays. Then
$$
                         \boxed{\quad\sum_{t\in S} F_t^2
                                       \le 4\sum_i b_i^2.\quad}      \tag{1}
$$

**Opposite pairs.** First suppose $a=0$. Each nonzero pair has length $b_i$ on two different rays. Regard these as an edge between the rays. If the graph is bipartite give the rays scalar signs by a two-coloring. At each $t$, $F_t$ is at most the absolute value of the signed sum, since the total on a single ray cannot exceed the total on its color. The four signed sums have squares summing to $4\sum b_i^2$ by orthogonality of the sign columns on $S$.

The only other graph is a triangle. Of the four choices in $S$, one picks three distinct vertices, and each of the other three picks one specific pair of edges at their common vertex. Indeed the two choices of all distinct endpoints have opposite parity, and requiring a given coincidence fixes two signs. In the first case use $F_t\le b_1+b_2+b_3$. In the coincidence cases use $F_t\le |b_i+b_j-b_k|$ with the coincident pair $i,j$. Again the sum of the four squared bounds is $4\sum b_i^2$.

**Pairs inside the three segments.** Take $a>0$, first with $b_i\le a/2$. Both members are on the ray of $x_i$ or zero, of lengths $a/2\pm z_i$ with $|z_i|=b_i$. Pointing along ray $i$ gives
$$
             -a/2+\langle v,z\rangle,\qquad
             v_i=t_i,\quad v_j=-t_j\quad(j\ne i).
$$
Thus the three possible $v$ are exactly $S\setminus\{t\}$. At most one $v_*\in S$ gives a positive expression, since two distinct signs sum to a vector with a single entry $\pm 2$. If it exists set $M=\langle v_*,z\rangle$. Then
$$
 \sum F_t^2=3(M-a/2)^2\le\tfrac43 M^2\le4\sum b_i^2
$$
using $M\le3a/2$. Moreover a positive maximizing ray can only be the unique agreement of $t$ with $v_*$. These three rays occur once each, and each positive value is at most $a$.

**Longer pairs.** Shorten to $b_i'=\min(b_i,a/2)$ about the same midpoint. The excess $e_i=b_i-b_i'$ contributes a pair of lengths $e_i$ on opposite rays, one the ray of $x_i$ and the other the continuation through the origin. The contribution on each tested ray is additive, including for the endpoint shortened to zero.

For each $t$ choose the maximizing ray for the original problem, or choose zero when $F_t=0$. Let $A_t,B_t$ be the positive parts of the short and excess contributions on this same test. Then $F_t\le A_t+B_t$. Their squared sums are bounded by the previous two cases. Also
$$
                       \sum_t A_t B_t\le 2a\sum_i e_i .
$$
Indeed $A_t>0$ only on the three distinct rays just identified, with $A_t\le a$. Each excess pair can contribute positively on at most two of them. The cross term is therefore at most $4a\sum e_i=8\sum b_i'e_i$, proving (1).

## 3. Apply the inequality at the original points

Work coordinate by coordinate in the sum of trees, absorbing the weights by scaling. A square with the stated Euclidean side and diagonal distances has coincident diagonal midpoints in this product. Indeed, for the midpoint $m$ of one diagonal $P,Q$, apply the squared midpoint inequality
$$
          d(R,m)^2\le\tfrac12(d(R,P)^2+d(R,Q)^2)-d(P,Q)^2/4
$$
to both other corners. The sum of the bounds is half the other squared diagonal, the minimum attained uniquely at its midpoint. All these inequalities are equalities in each factor. In a tree equality in the midpoint inequality for a nondegenerate segment forces the third point to be collinear with the segment. This follows by writing the distances using the branch point. A branch of positive length attached in the open segment gives strict inequality.

Apply this to $O,X_i,D,X_j$ for each $i\ne j$ and to $X_i,C_{i,+},D,C_{i,-}$. In each coordinate the three $X_i$ therefore have pairwise midpoint $N$, and the midpoint of the two $C_{i,\pm}$ is the midpoint of $X_i,D$. Also every named reading is collinear with the segment $O,D$ when this segment is nondegenerate, by the distance to $N$.

In coordinates where $d=d(O,D)>0$, orient that segment from $0$ to $d$. Record each reading by its signed position along this segment or an extension. These real coordinates can only shorten distances between different readings, and preserve the distances to $O,D$. The three $X_i$ all have position $d/2$ by their common pairwise midpoint. The $C_{i,\pm}$ have positions $3d/4\pm z_i$. In coordinates with $d=0$ take the star at $O$. Then the $X_i$ have common length $a$ on distinct rays when $a>0$, and the $C_{i,\pm}$ retain their midpoint $X_i/2$. Indeed their segment contains $[O,X_i]$ if it goes beyond $O$, and otherwise both have the same initial direction when nonzero and $a>0$. If $a=0$ the two are opposite.

Write $x_i,y_{i,\pm},u_t$ for the records after subtracting respectively $d/2,3d/4,sd/2$ in the real coordinates, leaving the other stars untouched. Thus (1) applies in **every** coordinate, including on the real lines where $a=0$. Use the summed squared norms and summed star pairings. Projection on the vector of full scores is exact since distances to both endpoints were preserved. The nested distances now give
$$
\begin{aligned}
 \|x_i\|^2&=1/2,&
 \|y_{i,\pm}\|^2&=3/8,&
 \|u_t\|^2&=s-s^2/2,\\
                [u_t,y_{i,t_i}]&\ge s-3s/4=s/4 .
\end{aligned}
$$
In each coordinate the mean of the squared lengths of $y_{i,\pm}$ is $a^2/4+b_i^2$, even if the pair crosses the origin. Hence the sum over coordinates of $b_i^2$ is $3/8-(1/2)/4=1/4$ for each $i$.

Sum over the four letters and apply Cauchy–Schwarz to the list of lengths and the bounds (1) over all letters and coordinates. This gives
$$
 3s \le \sum_{t,i}[u_t,y_{i,t_i}]
      \le \sqrt{4(s-s^2/2)}\,\sqrt{4\cdot3/4}.
$$
Thus $15s^2\le12s$. But $s>4/5$ since $3^5<2^8$. This proves the obstruction.

## 4. Sharpness and scope

For the displayed distance requirements considered with a variable $s$, take $s=4/5$. Use one real coordinate with $D=\sqrt2$, $X_i=D/2$, $C_{i,\pm}=3D/4$, $U_t=sD/2$, and $N=D/2$. On three more real coordinates indexed by $i$, give $C_{i,\pm}$ the values $\pm1/\sqrt8$ at $i$ and zero elsewhere. Give $U_t$ the values $st_i/\sqrt8$. All other readings vanish there.

Average four additional star coordinates indexed by $v\in S$, each with weight $1/4$. Put $O,D,N$ at zero and the three $X_i$ on three rays of length $1/\sqrt2$. Set $C_{i,\sigma}=X_i$ if $v_i=\sigma$ and zero otherwise. For $t=v$ put $U_t=0$. For $t\ne v$ put $U_t=s X_j$ at the unique agreement $j$ of $t,v$. The real and star parts beyond the full coordinate each contribute $3s^2/8$ to the squared norm of $U_t$, and each contributes $s/8$ to its pairing with $C_{i,t_i}$. This gives the prescribed norms and nested values. For distinct bits the star pairing is $-1/2$, and for complementary three-class readings the private real pairing is $-1/8$ with zero star pairing. Adding the first coordinate gives the remaining assertions.

For an ordinary flag on a two-dimensional space the two scores are a common scalar plus and minus a nonnegative difference. Two flags have the same ordering on their common high line, or opposite ordering if the high lines differ. Thus the metric is the product of a real line and a star labelled by the high line. Scalar pieces, direct sums with common decompositions, and independent products of centered scores with additive squared distances stay in the excluded class, even under limits. This also covers arbitrary mixtures with a jointly scalar Gaussian part and independent rank-two directions. It does not exclude higher-dimensional irreducible configurations, or flag operations mixing the summands so that the specified distances no longer add. The result requires only the indicated finite distances and applies before any real degree or prime comparison is imposed.

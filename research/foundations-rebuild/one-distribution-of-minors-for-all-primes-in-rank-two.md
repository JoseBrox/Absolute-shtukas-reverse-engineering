# One distribution of minors for all primes in rank two

AP-007.23b · Persistent · Paper proof

## 1. Statement

Use [the signed two-sided table](two-sided-prime-volumes-and-the-ordered-estimate.md), with the original joint laws. Write $J$ for geometric volume, $\phi_p$ for the individual local volume at scalar price $-v_p$, and $f_p$ for its mean. Take **any** rational $2$ by $4$ matrix $M$ with all maximal minors $\Delta_{ij}$ nonzero. We use these inputs, in order:
$$
                           A,\quad B,\quad C,\quad O.                \tag{1}
$$
The first three are arbitrary signed elementary scores including prescribed real translations. The fourth is a constant set to zero by common translation. Additional shifts $\beta_i$ are the four variables in the conjugates. Assume no mass at zero in the first three marginals. Let $U_A,U_B,U_C$ be their geometric upper zero cuts.

Suppose
$$
                  U_A\oplus U_C=\mathbf 1,\qquad
                  r(U_A)=a,\quad r(U_B)=b.                           \tag{2}
$$
Here $\mathbf 1$ is the unit row. It is enough that the two corresponding masses sum to one and their intersection have rank zero. No condition on the joint incidence of $B$ with the other two is imposed. Put
$$
 d=(a,b,1-a,1-b),\qquad D_p=\phi_p^\star(d)-J^\star(d).
$$
The conjugates use $\sup_\beta(d\cdot\beta-V(\beta))$. Define
$$
 \theta_H=1-r(U_H+U_B)\qquad(H=A,C).
$$

**Theorem.** There is a probability distribution $w$ on the four pairs
$$
                             12,\ 14,\ 23,\ 34
$$
with marginals $d$ and $w_{34}\ge\theta_A,\ w_{14}\ge\theta_C$. Every such distribution satisfies
$$
 \boxed{\quad D_p\le\sum_{ij}w_{ij}v_p(\Delta_{ij})
                         \quad\text{simultaneously at all primes.}\quad}       \tag{3}
$$
The bound holds almost surely before the expectation. In particular with natural logarithms and Shannon entropy $H_{\rm Sh}$,
$$
 2\sum_p\log p\ \mathbf E D_p+H_{\rm Sh}(w)
   \ \le\ \inf_{z_i>0}\left\{\log\det(M\operatorname{diag}(z)M^t)
                                               -d\cdot\log z\right\}.          \tag{4}
$$
One may use any finite prime set containing the denominator primes of $M$. The same comparison holds with $D_p$ replaced by $J(\beta)-f_p(\beta)$ whenever $d\in\partial J(\beta)$. In particular this holds at zero additional shifts. The geometric value there is differentiable with gradient $d$.

The calculation below gives **exact** individual conjugates at these multiplicities in terms of just two pair laws. No central symmetry or Gaussian density of the pair laws is needed. A single law on $A,B,C$ need not exist.

## 2. Two elementary preliminaries

Write $V(H)$ for the lattice point of a score, usually suppressed in notation. Use the same letters for points and for scalar representatives in a specified pair chart. We use only $A,C$ together, or $H,B$ together with $H=A$ or $C$, including the unit $O$ and arbitrary shifts. Each of these has a scalar computation of all joins and meets, by maximum and minimum with volume equal to expectation. For two-ended inputs use [11l](separation-on-one-word-before-raising.md) and [11e](scalar-disintegration-from-residue-ranks.md) first on one side and then on the other, with just the corresponding two inputs and zero at each step. The argument for joint samples is [23a §2](a-mixed-determinant-with-four-vector-columns.md#2-which-scalar-computations-are-legitimate). In the $A,C$ chart exactly one variable is positive almost surely by (2). In the $H,B$ chart,
$$
                       \theta_H=\Pr(H<0,B<0).                       \tag{5}
$$
These are statements in different charts.

First, the two lower bounds imposed on $w$ are compatible. Indeed
$$
 \theta_A+\theta_C=1-2b+r(U_A\cap U_B)+r(U_C\cap U_B)\le 1-b.
$$
The two intersections sum directly inside $U_B$. Also $\theta_A\le 1-a$, $\theta_C\le a$. Split $1-b$ into $w_{14}\in[\theta_C,a]$ and $w_{34}\in[\theta_A,1-a]$. Use the remaining masses of columns 1 and 3 with column 2. This gives the desired distribution.

Second, an invertible rational row change $P$ and rational nonzero column multipliers $s_i$ change both sides of (3) by
$$
                  v_p(\det P)+\sum_i d_i v_p(s_i).
$$
This follows by the row and shift rules or [22b §2](a-uniform-radius-for-the-sharp-mixed-determinant.md#2-a-comparison-with-one-moving-cut). The geometric volume is unchanged. Send the first two columns to the coordinate vectors and rescale rows and columns to normalize the third to $(1,1)^t$ and the fourth to $(1,t)^t$. This works by the hypothesis on the six minors. Hence it suffices to treat
$$
                  N_t=\begin{pmatrix}1&0&1&1\\0&1&1&t\end{pmatrix},
                      \qquad t\in\mathbb Q\setminus\{0,1\}.            \tag{6}
$$
In (3) the only costs now are $v_p(t)$ on 14 and $v_p(t-1)$ on 34.

## 3. Evaluation by a two-variable minimum

Write $g(Z)=\mathbf E Z_+$ and
$$
                         G=g(A)+g(C)+g(B).
$$
We will prove $J(0)=G,\ \nabla J(0)=d$. The exact values of $D_p$ for (6) are as follows.

1. If $v_p(t)=v_p(t-1)=0$, then $D_p=0$.
2. If $v_p(t)=v_p(t-1)=-k<0$, then $D_p=-(1-b)k$.
3. If $k=v_p(t-1)>0$ take $H=A$, and if $k=v_p(t)>0$ take $H=C$. Set $a_H=r(U_H)$ and use the law of $(X,Y)=(H,B)$. Then
$$
 \boxed{\quad
 D_p=g(H)+g(B)-
    \min_{-k\le h,z\le0}
       \left(
       \mathbf E\max\{-k,X+h,Y+z,X+Y+h+z\}
                                  -a_H h-b z\right).
       \quad}                                                        \tag{7}
$$
In particular
$$
           \mathbf E\min\{k,(-X)_+,(-Y)_+\}\ \le D_p\le k\theta_H .   \tag{8}
$$

To see (8), test zero in the minimum for the first bound. For the other bound, select in the maximum the term using $X+h$ exactly when $X>0$ and $Y+z$ exactly when $Y>0$. This pays $k$ only when both are negative. The shifts cancel on taking expectation. Thus (8) gives the best possible upper bound at fixed sign probabilities under common scaling of the first three scores, including their initial translations. Indeed the lower bound approaches $k\theta_H$ by bounded convergence as the scale tends to infinity. Formula (7) specializes to [23a (2)](a-mixed-determinant-with-four-vector-columns.md#1-the-array-and-the-answers) under its symmetry assumptions.

### Proof of the evaluation

Let $U=A[\beta_1]$, $V=C[\beta_3]$, $D=O[\delta]$ with $\delta=\beta_4$ and $z=\beta_2$. By projection in [23a §3](a-mixed-determinant-with-four-vector-columns.md#3-projection-and-clipping) the full value is
$$
 v(U\vee V\vee D)+v(B[z]\vee K),\qquad
       K=(U\wedge V)\vee t(U\wedge D)\vee (t-1)(V\wedge D).         \tag{9}
$$
A scalar in front of a meet subtracts its valuation from the scalar score of that meet, also for rational scalars. Formula (9) applies by distributivity in the $A,C$ chart. No change of basis using $B$ has been made.

First take the trivial valuation or case 1. At zero shifts the maximum of $A,C,0$ is $A_++C_+$, and $K$ reads their median, zero. For perturbations of size at most $\epsilon$ about zero, the first point and $K$ are represented, respectively, to within $o(\epsilon)$ in valuation distance by
$$
 \delta+(A+\beta_1-\delta)_++(C+\beta_3-\delta)_+,\qquad \delta .
$$
Indeed there is equality unless $|A|\le2\epsilon$ or $|C|\le2\epsilon$, an event of probability $o(1)$, and the error there is $O(\epsilon)$ by Lipschitz continuity. Errors in $K$ cost at most the same after the join with $B[z]$ by modularity. The first volume therefore has differential $a\,d\beta_1+(1-a)\,d\beta_3$, and the second $b\,dz+(1-b)\,d\delta$, by absence of atoms. This proves the claimed geometric statement and case 1 by convexity.

In case 2 the last two terms of $K$ both rise by $k$. Their maximum dominates the unshifted meet at the base point. The same calculation, with center $z=k$ and the other shifts zero, gives $K$ represented by $\delta+k$ to within $o(\epsilon)$. Indeed outside the same exceptional event one input strictly exceeds $\delta$ and the other lies below $\delta$. Hence the full value is $G+k$ at this center with gradient $d$, proving case 2.

For case 3 write $L$ for the other of $A,C$ and $h,\gamma$ for the shifts of $H,L$ respectively. Take a center $-k\le h_0\le0$, $z=z_0$ arbitrary, $\delta=\gamma=0$. For shifts within $\epsilon$ of that center, the maximum and $K$ in (9) are represented up to $o(\epsilon)$ in distance by
$$
       \delta+(H+h-\delta)_++(L+\gamma-\delta)_+,\qquad
                       [H+h]_{\delta-k}^{\delta}.                   \tag{10}
$$
Here $[x]_r^s=\max(r,\min(x,s))$. They agree exactly at the center. For the estimate, if $H>2\epsilon$ and $L<-2\epsilon$, then $H+h\ge\delta-k$, $L+\gamma\le\delta$, and the meet of $H+h$ with $\delta$ gives the maximum in $K$. In the reverse signs $H+h\le\delta$, $L+\gamma\ge\delta$, so the other meet with $\delta$ gives the floor $\delta-k$. These cases also give the first formula. On the exceptional set use the same Lipschitz estimate. In particular (10) holds **to first order in all four variables at either edge** of the interval for $h_0$. An exact formula only on that interval would not by itself prove global optimality.

Inserting (10) into (9) now requires just $H,B$ in the second volume. Put
$$
       Q(h,z)=\mathbf E\max\{-k,X+h,Y+z,X+Y+h+z\}-a_H h-bz .
$$
Use $s_++\max\{w,[s]_{-k}^0\}=\max\{-k,s,w,s+w\}$. Subtracting $d\cdot\beta$ gives the first-order formula
$$
 v(U\vee V\vee D)+v(B[z]\vee K)-d\cdot\beta
                    =g(L)+Q(h-\delta,z-\delta)+o(\epsilon).          \tag{11}
$$
In detail the $L$ term is $g(L+\gamma-\delta)-(1-a_H)(\gamma-\delta)=g(L)+o(\epsilon)$. The two common translations cancel because the multiplicities sum to two.

$Q$ has a global minimum in the displayed box in (7). For fixed $Y+z$, the difference between the maximum using $X+h$ and that omitting it is $X+h$ plus a number in $[0,k]$. Hence for $h>0$ the derivative in $h$ before the linear subtraction is at least $\Pr(X>0)$, and for $h<-k$ it is at most that probability. The same one-sided bounds hold in $z$ by symmetry of the maximum. Clipping both coordinates into the box cannot increase $Q$. This argument allows ties.

Choose such a minimizer $(h_0,z_0)$. At its center (11) gives a nonnegative directional derivative in every direction after subtraction of $d\cdot\beta$. Convexity of the **original** volume in all shifts gives a global minimum there. This proves (7) also when the optimizing pair law has ties.

## 4. Paying once at the real place

For (6), case 2 gives equality in (3) because the total mass meeting column 4 is $1-b$. In case 3 the bound (8) fits under the appropriate allocated mass from §2. Case 1 is immediate. Undoing the rational changes proves (3). Only finitely many primes have nonzero $D_p$ by the formulas and the transformation rule.

Multiply (3) by $2\log p$ and sum. The product formula gives the upper bound $2\sum w_{ij}\log|\Delta_{ij}|$. The ordinary log-sum inequality applied to the terms $\Delta_{ij}^2z_i z_j$ in Cauchy–Binet proves (4), including the entropy term. One uses all nonzero terms of $w$ in **one** application of that inequality. Nonnegativity of the omitted losses at integral primes follows from integral domination, as in [22b §2](a-uniform-radius-for-the-sharp-mixed-determinant.md#2-a-comparison-with-one-moving-cut). The subgradient assertion follows by testing the specified shifts in the local conjugates.

For a concrete family beyond the opposite equal-amplitude case, put $A,C$ on opposite directions in the same pair of frames on both ends with respective positive amplitudes in any fixed ratio. Translate the two so they cross zero at the same chosen quantile in the opposite order. Use any third signed elementary score $B$ with arbitrary translation and continuous marginal. This realizes any $0<a,b<1$, with the restriction $d_1+d_3=d_2+d_4=1$. The proof uses only complementarity of the two indicated cuts and the two-input computations. It does not impose a common frame on the three.

**Boundary.** The argument treats the indicated multiplicities, or any shifts supporting them, without a shape-dependent correction. At general multiplicities the kernel need not reduce, even to first order, to a clipped function of one input. At a fourth varying input it also takes an argument to justify the three-input identity (9). Neither of these extensions is assumed here.

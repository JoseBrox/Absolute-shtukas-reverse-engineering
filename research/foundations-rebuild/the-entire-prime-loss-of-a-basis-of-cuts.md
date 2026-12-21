# The entire prime loss of a basis of cuts

AP-007.23c · Persistent · Paper proof

## 1. Statement

Use the signed two-ended physical comparison of [11d](two-sided-prime-volumes-and-the-ordered-estimate.md), with arbitrary recodings. The argument applies also on one side. Take a rational $m$ by $l$ full-row-rank matrix $B$, including **all** its column coefficients. Give column $i$ a score $Z_i$ including its prescribed real translation. Assume no mass at zero. Write $U_i$ for its upper zero cut, $d_i=r(U_i)$, and
$$
                         G=\sum_i\mathbf E(Z_i)_+ .
$$
Marginal expectations here refer to the scalar laws in the individual frames. We impose just one incidence condition. On the actual generic object, the map
$$
                   B:\bigoplus_i U_i\longrightarrow M^m             \tag{1}
$$
is an isomorphism in rank, with $M$ the unit row. Equivalently $\sum d_i=m$ and the sum of the images has rank $m$. No simultaneous scalar law, choice of complement, or splitting of the other cuts on a word is required.

For integral $B$ put
$$
 \delta_{p,n}=mn-w_{p,n}\left(\sum_i B_i(\Lambda_p U_i)_n\right),
                  \qquad \delta_p=\sup_{n\ge1}\delta_{p,n}.           \tag{2}
$$
Here $B_i$ is column $i$, and the image at each depth is taken **without saturation**. Thus $\delta_p$ is the index length of (1) on its primitive integral models. For rational $B$ use $\delta_p(B)=\delta_p(cB)-m v_p(c)$ after clearing denominators by a positive integer $c$. The scalar index rule gives independence of $c$.

Give the inputs scores $T Z_i+\beta_i$ for $T>0$. Write $J_T,\phi_{p,T}, f_{p,T}$ for total geometric volume, individual prime volume with scalar price $-v_p$, and its expectation, as functions of the additional shifts $\beta$. Take conjugates in $\beta$ with sign $\sup(d\cdot\beta-V(\beta))$.

**Theorem.** $J_T(0)=TG$, $\nabla J_T(0)=d$. For integral $B$ the following two nonnegative quantities are nondecreasing in $T$, with the same limit:
$$
 \boxed{\quad
     TG-f_{p,T}(0)
       \ \le\ \mathbf E\phi_{p,T}^\star(d)-J_T^\star(d)
       \ \le\ \delta_p,\qquad
     \lim_{T\to\infty}\big(TG-f_{p,T}(0)\big)=\delta_p .
 \quad}                                                               \tag{3}
$$
All assertions except nonnegativity hold for rational $B$. In particular, even allowing **independent optimization inside each local expectation**, at the given multiplicities the exact simultaneous price over all dilations is
$$
 \sup_{T>0}2\sum_p\log p\
             \big(\mathbf E\phi_{p,T}^\star(d)-J_T^\star(d)\big)
                        =2\sum_p\log p\ \delta_p .                   \tag{4}
$$
Both sides are finite. The equality also holds with both sums restricted to any finite prime set containing the denominator primes. In (4) one can use the unshifted losses of (3) instead.

Consequently, on the configurations (1), the sharp simultaneous determinant comparison at $d$ for all dilations is **equivalent** to
$$
     2\sum_p\log p\ \delta_p
      \ \le\ C_B(d):=\inf_{z_i>0}
           \left(\log\det(B\operatorname{diag}(z)B^t)-d\cdot\log z\right).
                                                                        \tag{5}
$$
The argument for (3)–(4) needs only a finite uniform upper bound, available from [22i (2)](a-bound-independent-of-the-number-of-columns.md#1-statement). It does not use (5). In particular (5) remains a separate arithmetic problem.

## 2. Geometry and conventions on lengths

By the integrated rank formula, at positive thresholds the input cuts are subobjects of the $U_i$ and their column images sum directly. At negative thresholds they contain the $U_i$ and fill all rows. This gives $J_T(0)=TG$. At any shifts
$$
                   J_T(\beta)\le \sum_i\mathbf E(T Z_i+\beta_i)_+
$$
by bounding the positive ranks separately and the negative ranks by $m$. The differentiable majorant agrees at zero, so convexity gives the gradient $d$. In particular $J_T^\star(d)=-TG$. One can also see $d$ in the basis polytope directly, since $\sum_{i\in I}d_i\le\operatorname{rank} B_I$ for every column subset by (1).

Work first with integral $B$ and a fixed prime. In §§3–4 take volumes $v$ and lengths at the **mean** local table. Use the unit lattice $O$ and put $O[j]=p^{-j}O$ for integral $j$. For clarity we write quotients, kernels and images with lengths given by volume differences in the presentation calculus of [AP-006.14c §3](../intrinsic-comparison/volumes-of-linear-systems.md#3-equations-and-witnesses). Every comparison is by lattice operations or universal inclusions, and zero distance is identified. Write $L_i(T)$ for the lattice of $T Z_i$.

We use two facts of that calculus.

1. For each single label all shifts, dilations, intersections and sums with the unit are computed on its scalar line, with volume given by integration. This is [11d §5](two-sided-prime-volumes-and-the-ordered-estimate.md#5-the-two-geometries-on-a-word) and [11e](scalar-disintegration-from-residue-ranks.md). Thus $P_i(T)=L_i(T)\vee O$ increases with $T$ and $N_i(T)=L_i(T)\wedge O$ decreases. Each is a statement about one lattice in the original comparison.
2. On any fixed band $O[j]/O[-n]$ with $j,n\ge0$, the reductions of $L_i(T)\wedge O[j]$ give in the limit the actual names at depth $j+n$, including for the image length under $B$. Indeed multiply by $p^j$ and use [AP-006.14d §§3–4](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#3-reading-a-window) with the two-ended justification in 11d. The fixed extra shift $-j$ disappears. In a window of length $s$ the difference made by a fixed shift of magnitude $c$ is bounded, for a single input, by $s\Pr(|T Z_i|\le s+c)$ by clipping. The sum of the input distances controls the image distance by rank-nullity. This is where the no-atom condition matters.

## 3. Increasing images above the unit

Put $S_T=\sum_i B_i L_i(T)$, $R_T=S_T\wedge O^m$. Modularity gives the exact decomposition
$$
 \begin{split}
 TG-f_{p,T}(0)&=\kappa(T)+\lambda(T),\\
 \kappa(T)&=\sum_i v(P_i(T))-v(S_T\vee O^m),\\
 \lambda(T)&=-v(R_T).
 \end{split}                                                         \tag{6}
$$
Indeed $v(P_i(T))=T\mathbf E(Z_i)_+$ and $v(O^m)=0$. Both terms are nonnegative. The first is a kernel length on the part above the unit. The second measures the part still missing below the unit.

For $j\ge1$ restrict the first calculation to $P_i(T)\wedge O[j]$. Write $\kappa_j(T)$ for the kernel length of the map induced by $B$ on these groups modulo $O$, with output taken modulo $O^m$. Integrality ensures that the map is well defined. By rank-nullity the length is the sum of input volumes minus the volume of their image joined with $O^m$. It increases both in $T$ and in $j$, by inclusion of the kernels. For fixed $T$ it increases to $\kappa(T)$ because the sum of the discarded lengths is $\sum_i\mathbf E(TZ_i-j)_+\to0$. For fixed $j$,
$$
                       \lim_{T\to\infty}\kappa_j(T)=\delta_{p,j}.
$$
Indeed $P_i(T)\wedge O[j]=O\vee(L_i(T)\wedge O[j])$, so §2 applies and the sum of input lengths tends to $j\sum_i d_i=mj$. Therefore
$$
          \lim_{T\to\infty}\kappa(T)
             =\sup_{j,T}\kappa_j(T)=\sup_j\delta_{p,j}=\delta_p.    \tag{7}
$$
This proves monotonicity of the defects in (2) as well. Finiteness of $\sum_p\log p\ \delta_p$ follows now from (6), (7) and the uniform bound of 22i at $d$ with $z_i=1$, first on finite prime sets. Any of the earlier uniform bounds with finite error would suffice.

We record a finite-scale inequality. In enlarging a domain the kernel length can increase by at most the length added to the domain. Apply this at fixed $j$ from $T$ to $T'\to\infty$ to obtain
$$
 TG-f_{p,T}(0)\ge\kappa_j(T)
 \ge \delta_{p,j}-\sum_i\mathbf E\big[\mathbf 1_{Z_i>0}(j-TZ_i)_+\big].
                                                                        \tag{7a}
$$
In particular, for centered normal marginals of standard deviations $\sigma_i>0$ the last sum is at most $j^2\sum_i\sigma_i^{-1}/(2T\sqrt{2\pi})$.

## 4. No escaping length below the unit

For $R\le O^m$ put
$$
      c_n(R)=-v(R\vee O[-n]^m),\qquad c_\infty(R)=-v(R).
$$
All the lattices used here have $c_n\uparrow c_\infty$ at fixed $R$. For example, each $R_T$ has a lower bound obtained by intersecting the unit with the image of a nonsingular column pivot. The negative tails of the finitely many inputs and the fixed inverse pivot tend to zero in this truncation, as in [AP-006.14c §4](../intrinsic-comparison/volumes-of-linear-systems.md#4-convexity-for-moving-inputs). For $s\ge n$,
$$
 c_s(R)-c_n(R)
   =\ell\left(O[-n]^m\Big/\big((R\wedge O[-n]^m)\vee O[-s]^m\big)\right).
$$
Thus the difference is **decreasing** in $R$.

For $T'\ge T$, $R_T$ contains $\sum B_i N_i(T')$. Use this smaller lattice in the last difference and let $T'\to\infty$ at fixed $n,s$. By §2 this gives
$$
          0\le c_s(R_T)-c_n(R_T)\le\delta_{p,s}-\delta_{p,n}.
$$
Consequently
$$
         \lambda(T)-c_n(R_T)\le\delta_p-\delta_{p,n}                \tag{8}
$$
uniformly in $T$. This comparison of **tails** would not follow by subtracting separate upper bounds on the two defects.

It remains to show that $c_n(R_T)\to0$ for fixed $n$. Choose any $j\ge1$ and put
$$
                     V_T=\sum_i B_i(L_i(T)\wedge O[j]).
$$
In $O[j]^m/O[-n]^m$ its image has limiting length $(j+n)m-\delta_{p,j+n}$. Projecting to $O[j]^m/O^m$ gives limiting length $jm-\delta_{p,j}$. The kernel is the image in $O^m/O[-n]^m$ of $V_T\wedge O^m$, which is contained in $R_T$. Hence
$$
          0\le\limsup_{T\to\infty} c_n(R_T)
                                \le\delta_{p,j+n}-\delta_{p,j}.
$$
Let $j$ tend to infinity. The right side vanishes by (7). Now send $n$ to infinity in (8). This proves $\lambda(T)\to0$ and the ordinary unshifted limit in (3).

## 5. Optimization at each sample

Retain a joint sample over the dilations and shifts used here as in [5c §3](primitive-products-at-every-depth.md#3-conditional-distributions-in-a-bounded-window) and [22b §2](a-uniform-radius-for-the-sharp-mixed-determinant.md#2-a-comparison-with-one-moving-cut). It suffices to start with rational parameters and pass by continuity. The one-frame identities needed for affine paths hold almost surely. For example all switches in a single frame have mean equal to the geometric upper bound and are dominated by that bound sample by sample. This gives the scalar distances of those paths, including shifts. The convexity rule of [AP-006.14c §4](../intrinsic-comparison/volumes-of-linear-systems.md#4-convexity-for-moving-inputs) therefore applies to each fixed list, with no common frame across the list.

For each $\beta$, the function
$$
                 L_T(\beta)=\phi_{p,T}(\beta)-TG
$$
is convex in $T$ and bounded above for $T\ge1$ by $J_T(\beta)-TG$. The latter tends to $d\cdot\beta$ by homogeneity and the geometric derivative in §2. Hence $L_T(\beta)$ decreases with $T$. At zero its negative increases from nonnegative values to a random variable $D$ with $\mathbf E D=\delta_p$, by monotone convergence and §§3–4. This limit is finite almost surely.

On such a sample, uniform shift Lipschitz bounds give a finite limit $L_\infty(\beta)$ for every $\beta$. It is convex in $\beta$ as the limit of convex functions. The function $L_\infty(\beta)-d\cdot\beta$ is bounded above by zero on the whole shift space, so is constant. Thus
$$
                         L_\infty(\beta)=d\cdot\beta-D .
$$
In particular
$$
    -L_T(0)\ \le\ \sup_\beta\big(d\cdot\beta-L_T(\beta)\big)
                                      \ \le\ D .
$$
The middle expression increases with $T$ and is precisely $\phi_{p,T}^\star(d)-J_T^\star(d)$. This proves (3) and (4), with no choice of optimizing shifts and no interchange of an expectation with an optimization. A rational matrix follows by the row scaling rule on both sides. The unrestricted shifts in the statement refer to testing these conjugates, with the indicated $d$.

## 6. Consequences and limits of the reduction

* At any $\beta$ with $d\in\partial J_T(\beta)$ the ordinary prime loss is bounded by the corresponding expected conjugate difference. Thus (5) suffices for the sharp determinant bound there, and the unshifted dilations alone test necessity.
* At a fixed prime the entire comparison at these multiplicities is controlled by one integral index. For instance, if the cut images fill the target already at depth one, the lift is surjective in length at every depth by successive multiplication by $p$. Hence all losses in (3) vanish at that prime for integral $B$.
* Formula (1) is essential in this proof. Dependence above a threshold or a row left over below it can already change the leading geometric term. No conclusion that ordinary scalar minors suffice to bound (2) is made. The determinant test left by (5) is on the original generated cuts, with their actual prime modifications.

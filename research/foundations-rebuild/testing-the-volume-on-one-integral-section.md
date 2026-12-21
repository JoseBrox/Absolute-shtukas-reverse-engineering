# Testing the volume on one integral section

Persistent. [Original proof and provenance](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d1f9cb5bdb8e1acfa259e49e59f4bbe5da6861a3/research/foundations-rebuild/testing-the-volume-on-one-integral-section.md).

**AP-007.24j.** We can test a whole matrix of scores on **any** one subobject of its input that maps isomorphically to the output at the generic point. At each prime the price paid is at most the single index on this section. No sum of indices along the flag is required. If the section splits by columns we get an affine minorant at **all shifts** with the same local error. The chosen subobjects need not be upper cuts of the scores.

## 1. Statement

Use the signed two-ended comparison of [11d §5](two-sided-prime-volumes-and-the-ordered-estimate.md#5-the-two-geometries-on-a-word) on the original words. Write $M$ for the unit generic row, $r$ for rank, $O$ for the unit lattice at a prime and $\Lambda_p$ for the primitive lift. Use scalar value $-v_p$. Take an integer matrix $B$ of size $m$ by $l$, of full row rank, and elementary scores $X_i$ including shifts. Put
$$
          F_X(t)=\bigoplus_i\{X_i\ge t\}\subseteq M^l .
$$
Suppose $E\subseteq M^l$ is a subobject of rank $m$ with $BE=M^m$. Define
$$
 \begin{split}
       a(E,X)&=\int_{\mathbf R}
          \big[r(E\cap F_X(t))-m\,\mathbf 1_{t<0}\big]\,dt,\\
       d_{p,n}(B,E)&=nm-w_{p,n}\big(B(\Lambda_p E)_n\big),\qquad
       d_p(B,E)=\lim_{n\to\infty}d_{p,n}(B,E).
 \end{split}\tag{1}
$$
This uses the raw reduced image. The integral is finite by the two input tail bounds, using codimensions at the negative end. Finite systems of rational equations and cut conditions with witnesses suffice throughout. One can use the rank completion with the primitive towers of [5c](primitive-products-at-every-depth.md), allowing infinite index. The limit in (1) is the saturation index, finite with summable log weights for the finite systems.

**Section inequality.** For the total geometric volume $J$, individual local volumes $\phi_p$ and their means $f_p$ there are nonnegative random variables $d_p^\omega(B,E)$ of means $d_p(B,E)$ such that
$$
 \boxed{\quad
       J(B;X)\ge a(E,X),\qquad
       \phi_p^\omega(B;X)\ge a(E,X)-d_p^\omega(B,E).
 \quad}\tag{2}
$$
The second bound holds almost surely, simultaneously for arbitrary shifts of all columns, using the **same** random variable. With a section in the completion this is an extended-valued bound, vacuous at a sample where its index is infinite. In this assertion the joint sample may include the auxiliary measurements defining the index. In particular $f_p(B;X)\ge a(E,X)-d_p(B,E)$. The bound also holds simultaneously on any given countable family of score lists for this section.

If $E=\bigoplus_i E_i$, put $d_i=r(E_i)$. Then $a(E,X+\beta)=a(E,X)+d\cdot\beta$. The profile $d$ is in the column basis polytope, since the rank in any subset of columns cannot exceed the dimension of their span. Taking conjugates in $\beta$ at fixed $X$ gives
$$
           \mathbf E\phi_p^\star(d)\le d_p(B,E)-a(E,X).\tag{3}
$$
If the geometric volume agrees with this affine function at even one shift then $J^\star(d)=-a(E,X)$, so
$$
         \mathbf E\phi_p^\star(d)-J^\star(d)\le d_p(B,E).
\tag{4}
$$
For such a section, a bound on $2\sum_p\log p\,d_p(B,E)$ by the determinant price at $d$ proves the mixed comparison there, including the optimization inside the expectation. For a section that does not split, equality $J(B;X)=a(E,X)$ still gives the ordinary bound at the specified scores.

The geometric inequality in (2) follows by mapping the intersection into $BF_X(t)$ and integrating. Section equality in it just says that the images have equal rank at almost every threshold. We prove the arithmetic inequality next.

## 2. One kernel for all levels

Work over one prime. First suppose the columns generate $\mathbf Z^m$. Use the individual measurements of [5c §§2–4](primitive-products-at-every-depth.md#2-at-a-single-local-functional) with the two-ended rules of 11d. We keep a single countable joint record of the scalar score volumes for the fixed list (and any specified countable family of lists), all rational shifts, its clipped scores and ramps, and the length measurements at the required finite depths for the section and all the renamed powers. Enlarge the window record in [5c §3](primitive-products-at-every-depth.md#3-conditional-distributions-in-a-bounded-window) with those coordinates before the common raising and passage to the joint limit; the original scalar measurements keep their joint marginal. Use the componentwise product identities of [5c §§2–3](primitive-products-at-every-depth.md#2-at-a-single-local-functional) at that stage and close the length identities on this record. The signed grids and continuity in [23h §6](isometry-on-the-geodesic-hull-of-the-scores.md) permit a countable approximation by clips and ramps with summable errors. No identification of separate samples with merely equal expected values is used.

The following facts hold on this record.

* A finite length is the mean of its component lengths. Inclusions, sums and kernel length identities on a countable list hold simultaneously up to length zero. This applies also to the completed finite sorts by choosing approximations with summable distance errors and using the component distance bounds. In particular a length-zero error in the mean has length zero on almost every component.
* A primitive generic object $V$ has length $n r(V)$ at depth $n$ on almost every component, also for intersections taken **before** lifting. This is the deterministic assertion of 5c §4, using a second disjoint copy. We need no such determinism for the image of the section.
* The elementary scores use the ordinary scalar calculation in their own frame. For a single score and constants the join and meet calculations can be used componentwise. Indeed the integral two-input upper bound by the geometric value on a pair with unit coefficients is an equality in expectation by 11d §5, hence an equality almost surely. Include all shifts needed for each pair. The resulting two-point metrics in that frame are the scalar ones. For the one-variable operations below one can also use the mean one-frame identities directly, since every required inclusion then has zero mean error.

Write $w^\omega_n$ for component length. Put
$$
     d^\omega_{p,n}=nm-w^\omega_n\big(B(\Lambda_p E)_n\big).
$$
This is the kernel length of the map on $(\Lambda_p E)_n$. It is increasing in $n$ by embedding a window in the next by multiplication by $p$ and using compatibility of the primitive lifts. Its limit gives $d_p^\omega$ by monotone convergence.

Fix an integer $h>0$, set $n=2h$, and for $-h<j\le h$ integral use
$$
               V_j=E\cap F_X(j),\qquad
               R_n=\sum_{j=-h+1}^h p^{h-j}(\Lambda_p V_j)_n
                          \ \subseteq\ (\Lambda_p E)_n .
$$
We have
$$
           w^\omega_n(R_n)=\sum_{j=-h+1}^h r(V_j),\qquad
           w^\omega_n(B R_n)\ge\sum_{j=-h+1}^h r(V_j)-d^\omega_{p,n}.
\tag{5}
$$
For the first equality add the terms in increasing $j$. All earlier terms are contained in $p^{h-j+1}(O/p^n O)^l$, and their sum contains $p^{h-j+1}(\Lambda_p V_j)_n$ by nesting, with zero used at the first step. Its intersection with the current term is just that deeper multiple, by purity and the exponents on the earlier terms. This gives the stated increments. The second assertion follows by taking a subobject of the **one** kernel defining $d^\omega_{p,n}$. It avoids charging any direction twice.

## 3. From windows to the scored image

The floor $O[-h]=p^h O$ and ceiling $O[h]=p^{-h}O$ give a window identified with depth $n$ by multiplication by $p^h$. For each input use the lattice of the score clipped to $[-h,h]$. Its reduction in this window contains
$$
                p^{h-j}\big(\Lambda_p\{X_i\ge j\}\big)_n
                            \quad(-h<j\le h).
$$
Indeed the ramp
$$
              \max(-h,\min(j,D(X_i-j)+j)),\qquad D\ge1 ,
$$
is bounded above by the clipped score. In the limit $D\to\infty$ it gives exactly this multiple of the primitive upper cut, by the [window calculation](the-prime-loss-of-a-whole-flag.md#2-a-finite-list-with-integer-gaps). At a constant on the threshold the upper event is included. This calculation needs only the one-variable comparison. The subobject $E$ may have arbitrary incidences with the inputs.

The reduction of the input tuple therefore contains $R_n$ by (5) and monotonicity of primitive lift. Its image contains $B R_n$. Since the output on the clipped inputs contains the full floor by integral surjectivity, its volume is at least
$$
                    -hm+\sum_{j=-h+1}^h r(E\cap F_X(j))
                                                -d^\omega_{p,n}.\tag{6}
$$
Now $h\to\infty$. Clipping converges in volume by the one-row distance estimate of [AP-006.14c §3](../intrinsic-comparison/volumes-of-linear-systems.md#3-equations-and-witnesses), with the sum of input tail errors tending to zero. This also follows on a common subsequence by summable mean errors. The result is a lower bound with the integral in (1) replaced by its lower integer sum.

In particular
$$
          \phi_p^\omega(B;X)\ge a(E,X)-d_p^\omega-m .\tag{7}
$$
Indeed on every interval $(j-1,j]$ the integrand's rank term is nonincreasing, so the loss in using the right endpoint is at most the rank drop on that interval. These losses telescope to at most $m$. The step term has the same integral as the subtraction in (6).

## 4. Removing the rounding error

Use $k$ disjoint copies of the entire system. Put
$$
        B_k=B^{\otimes k},\qquad E_k=E^{\boxtimes k},\qquad
        X^{(k)}_{\mathbf i}=X_{i_1}\oplus\cdots\oplus X_{i_k}.
$$
The section remains an isomorphism by primitive products on the generic fibre. We need
$$
 \begin{split}
        a(E_k,X^{(k)}) &\ge k m^{k-1}a(E,X),\\
        d_p^\omega(B_k,E_k)&\le k m^{k-1} d_p^\omega(B,E).
 \end{split}\tag{8}
$$

For the first line put $A(t)=E\cap F_X(t)$. The product of $A(t_j)$ on the separate factors is contained in $E_k\cap F_{X^{(k)}}(\sum_j t_j)$, by the one-frame sum rule on each tuple of columns. Take joins at each threshold. For finite chains the product flag has rank distribution equal to the convolution of the rank distributions of $A$. This is the rectangle rule, taking successive differences in each coordinate of a downward closed collection of index tuples. In more detail, for two chains take horizontal strips one at a time in decreasing subspace size of the second factor and increasing size of the first. The intersection with the earlier sum is the preceding first subspace times the present second subspace, by nesting and the rectangle intersection rule. This gives the claimed differences and one can iterate with the resulting sum flag. For the unbounded flag use lower rounding on finite intervals, omitting the lower tail and capping the upper tail. The omissions have mass tending to zero. At each continuity threshold the rank lower bound follows by passage to the limit. The laws have finite first moment by the input bounds in §1. Integrate the resulting tail inequality between laws of the same mass $m^k$ to get the first line.

For the second line, work first at fixed depth $n$. Apply $B$ one factor at a time. At each step the image so far lies in the product of the full processed rows and the primitive unprocessed factors. The kernel on that larger source has component length $m^{k-1}d^\omega_{p,n}(B,E)$ by the primitive-factor rule of [5c §§3–5](primitive-products-at-every-depth.md#4-why-a-primitive-lift-has-deterministic-depth-law). Indeed tensoring the one-factor kernel by each remaining primitive object multiplies its length by the deterministic rank of that object. The rule holds on the components by the two coincident bounds on the depth measures there. Equivalently, compute the image on the larger source using that same rule and subtract its length from $nm^k$. Summing these $k$ upper bounds on successive losses and taking the limit in $n$ proves (8).

The individual product law gives
$$
       \phi_p^\omega(B_k;X^{(k)})=k m^{k-1}\phi_p^\omega(B;X)
$$
on the single joint record above, by the componentwise products of [5c §§2–3](primitive-products-at-every-depth.md#2-at-a-single-local-functional); [24b §3](one-cut-formula-for-the-full-mixed-determinant.md#3-a-one-sided-inclusion-at-the-primes) uses the corresponding averaged identity. Apply (7) to the power, divide by $k m^{k-1}$ and let $k\to\infty$. The rounding loss is at most $m/k$. This proves (2) for the surjective case.

In general write $B=P B_0$ with $P$ integral nonsingular and $B_0$ generating the full lattice. The section has full generic image for $B_0$ as well. Left multiplication adds $v_p(\det P)$ to the index and subtracts it from local volume. For the limiting index use the intermediate lattice $P O^m$ and Smith reduction. This correction is not an identity at a fixed finite depth. On the components one can use the variable for $B_0$ plus this fixed correction. This proves (2) for general $B$. Use countably many rational shifts simultaneously and pass to all shifts by continuity. A change of at most $\epsilon$ in each individual shift is bounded by the two common shifts $\pm\epsilon$. Monotonicity and the common-shift identity give an error at most $m\epsilon$ for both the sample volume and the intersection integral. Thus the same almost-sure bound extends to all shifts of the fixed score list, but no universal exceptional set across uncountably many lists is claimed.

## 5. A basis of products of cuts

Here is a useful application in which the chosen basis need not be visible at a single level of any of the original scores. Start with an integer matrix $C$ of rank $m$ and scores $Y_i$ for which the upper zero cuts $U_i$ form a basis as in [23c (1)](the-entire-prime-loss-of-a-basis-of-cuts.md#1-statement). Assume they have the same positive rank $a$ and each conditional mean on its upper cut is $\mu$, so $J(C;Y)=m\mu$. The last condition holds for equal nonconstant centered Gaussian marginals.

In $N$ disjoint copies use the matrix $C^{\otimes N}$ and the sum scores $Y^{(N)}$. After any integral projection $P$ to $r$ rows, suppose there is a subset $\mathcal I$ of column tuples for which the section
$$
     E_{\mathbf i}=
       \begin{cases}
          U_{i_1}\boxtimes\cdots\boxtimes U_{i_N},&
                               \mathbf i\in\mathcal I,\\
          0,&\mathbf i\notin\mathcal I
       \end{cases}
$$
maps isomorphically to the $r$ rows generically. Write $E=\bigoplus E_{\mathbf i}$ and $B=P C^{\otimes N}$. Then for all $T\ge0$
$$
           f_p(B;T Y^{(N)})\ge rNT\mu-d_p(B,E).\tag{9}
$$
Indeed $a^N |\mathcal I|=r$, and within each selected tuple the rank pairing in (1) is the integral of the sum of the $N$ scores over their product of upper cuts. This uses just the one-frame joint rule for that tuple, with no simultaneous splitting across tuples. The conditional mean is $N\mu$. Formula (3) gives the affine version with weight $a^N$ on every selected tuple. Even if the projected output has geometric volume larger than $rNT\mu$, (9) remains valid at this reference value.

**Boundary.** The proof does not give a section of controlled index in general. Even the existence of a section attaining the geometric expression is an additional condition here. The result isolates a sufficient comparison on a single integral image and allows bases adapted to the coefficient map rather than to one common threshold. Paper proof.

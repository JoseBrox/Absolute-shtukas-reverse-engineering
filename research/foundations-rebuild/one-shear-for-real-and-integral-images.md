# One shear for real and integral images

**AP-007.22x.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/707f500048043397db6b1a6c49272e295324c56b/research/foundations-rebuild/one-shear-for-real-and-integral-images.md)); independently reviewed and clarified by Euler’s team. A single construction on a linear map reads all its unsaturated prime-power image lengths, its real Jacobian and its determinant on the image after saturation. Named image membership is recovered by the marked augmented-column tests below, not by comparing spectra alone. We use the same two-gap determinant as for [monodromy](monodromy-from-the-real-determinant.md). This time the sizes of the individual arrows matter. At infinity they first enter below the coefficient of [22v](a-second-filtration-at-real-nonattainment.md).

We give exact formulas at every finite separation. They also allow integral equations with witnesses, including constraints in both factors of a tensor product.

## 1. The marked map

Let $B:U\to W$ be a matrix of rank $r$ in finite dimension, with $D=\dim U+\dim W>0$. Use coordinate maximum norms at finite places and Hilbert norms at infinity. Arbitrary given Hilbert norms are allowed by working in orthonormal coordinates. Put on $W\oplus U$
$$
           N_B=\begin{pmatrix}0&B\\0&0\end{pmatrix},
                          \qquad N_B^2=0.
$$
Use two gaps of length $\rho$ and the middle symbols $I,I+N_B,I-N_B$. The first and last sites are identity operators, from the left physical input and to the right physical output, as in [22v §7](a-second-filtration-at-real-nonattainment.md#7-a-shear-with-a-further-logarithm). Write $P_\rho(B)$ for the value, using the line laws of [22q](an-intrinsic-price-on-the-whole-line.md) at a finite place and the real problem of [22s](the-real-product-and-the-canonical-hilbert-norms.md) at infinity.

Let $s_j$ be the logs of the nonzero singular values of $B$, i.e. log Smith sizes at a finite place. The geometric price at unit gaps is $2\log D$, forced by the identity slice and the two full wires. At a finite place $B[t]$ means multiply $B$ by a scalar of log size $t$. One can use the Gauss extension, so arbitrary real $t$ are allowed. At infinity write $B[t]=e^tB$.

**Theorem.** At a finite place set $x_j=(s_j+t)_+$. Then
$$
     P_\rho(B[t])=2\rho\log\left(D-2r+
                     2\sum_{j=1}^r\cosh\frac{x_j}{2\rho}\right).
                                                                    \tag{1}
$$
At infinity let $x_j$ be the positive solution of
$$
                    2 e^{x_j}\sinh\frac{x_j}{2\rho}=e^{s_j+t}.
$$
Then
$$
      P_\rho(B[t])=2\rho\log\left(D-2r+
           2\sum_{j=1}^r \exp\left(\frac{x_j}{4\rho^2}\right)
                             \cosh\frac{x_j}{2\rho}\right).          \tag{2}
$$
Zero rank uses empty sums. In particular at fixed $t$ all first-order corrections vanish. We next show how the finer terms recover the arithmetic data.

## 2. Solving the two-gap problem

Use singular or Smith bases on $U,W$ and their corresponding bases in the physical input and output. The outer two gap norms are standard by optimality. Indeed any admissible incoming norm on the first gap is at most the standard norm by the first identity. Increasing to the standard norm decreases the cost, strictly unless the norm was already standard by singular value monotonicity and the determinant. The dual argument applies at the other end.

The two remaining norms are diagonal in the paired bases. To justify this even though the middle symbols are shared, use the uniqueness of the normalized optimizer in [22s §4](the-real-product-and-the-canonical-hilbert-norms.md#4-uniqueness-and-product) and [22t](canonical-and-stable-norms-on-every-cut.md). At infinity independently change sign on each whole pair and on each unused coordinate, and change sign on the entire output summand $W$ to exchange the two shear symbols. These symmetries imply orthogonality of different pairs, of the two axes inside each pair, and of the unused coordinates.

At a finite place the middle condition is precisely contraction for $I,N_B$ separately by the ultrametric inequality. This equivalence uses the identity slice and **no division by two**. First use independent unit scalings on each whole pair and each unused axis, which commutes with the maps. This gives a maximum sum over the pairs and unused axes. Then scaling the whole $W$ by a unit multiplies $N_B$ by one unit and gives the maximum splitting within each pair. The projection property used here follows by subtracting the identity from a symmetry scaling just a summand by a unit $z$ with $|z-1|=1$. If necessary extend the residue field first by a variable of value zero. Field compatibility and uniqueness from 22t apply. This proves the asserted splitting also over the original field.

Reversing the chain, dualizing the norms and interchanging the two members of each pair preserves the problem in diagonal coordinates. At infinity take the positive singular values in those coordinates. Thus for a pair let $g,h$ be the incoming factors for the middle operator on the $W,U$ axes respectively. Its output factors are $1/h,1/g$. On an unused coordinate the two factors are reciprocal and the identity inequality is optimized by one. The two gap costs are equal. We minimize the sum of the contributions $g^{1/\rho}+h^{1/\rho}$ independently in all pairs.

Put $x=\log(h/g)$ and $s=s_j+t$. At a finite place the constraints are exactly
$$
                   \log(gh)\ge\max(0,s-x).
$$
For fixed $x$ use equality. The contribution then equals $2\exp((s-x)_+/(2\rho))\cosh(x/(2\rho))$. On $x\le s$ this is decreasing, and on $x\ge s$ minimize the hyperbolic cosine. This gives (1).

At infinity the constraints instead read
$$
                    \log(gh)\ge\operatorname{arsinh}(e^{s-x}/2)
$$
by the largest singular value of the two by two shear. After using equality the strictly convex log contribution is minimized where
$$
            \tanh(x/(2\rho))=
              \frac{e^{s-x}/2}{\sqrt{1+(e^{s-x}/2)^2}} .
$$
Thus $\log(gh)=x/(2\rho)$ there. This gives (2).

## 3. Response and the individual levels

Use the following two responses, with $P$ at the indicated place,
$$
 \begin{split}
   E_v(t)&=\lim_{\rho\to\infty}
       D\rho\big(P_\rho(B[t])-2\rho\log D\big)
                                           &&(v\text{ finite}),\\
   E_\infty(t)&=\lim_{\rho\to\infty}
       D\rho\big(P_\rho(B[t-\log\rho])-2\rho\log D\big).
 \end{split}                                                       \tag{3}
$$
The second input scaling removes the real shear growth. Write $W_0$ for the positive inverse of $x\mapsto x e^x$ on $x>0$. Then
$$
 \begin{array}{ll}
 E_v(t)=\tfrac12\sum_j(t+s_j)_+^2,
    & E_v'(t)=\sum_j(t+s_j)_+,\\[2mm]
 E_\infty(t)=\sum_j(w_j+\tfrac12 w_j^2),
    & E_\infty'(t)=\sum_j w_j,\qquad w_j=W_0(e^{t+s_j}).
 \end{array}                                                       \tag{4}
$$
Indeed expand (1) at fixed $x_j$. In (2) with the shifted input, $x_j$ tends to $w_j$ since $2\rho\sinh(x/(2\rho))$ tends to $x$ on bounded intervals and is at least $x$ for $x\ge0$. Taylor expansion gives the second line, using $w_j'=w_j/(1+w_j)$.

Each response recovers the full list of singular sizes. At a finite place use the jumps of the right derivative of $E_v'$. At infinity expand $E_\infty'$ as a function of $e^t$ near zero. The coefficient of order $k\ge1$ is
$$
                        \frac{(-k)^{k-1}}{k!}\sum_j e^{k s_j}
$$
by Lagrange inversion. Thus all power sums are known, or equivalently the rational generating function for those sums. This recovers the nonzero sizes and their multiplicities.

For integral $B$ at a prime over $p$, write $g_v=-\log|\pi_v|$ for the positive value of a uniformizer, and $\ell_v$ for module length. At every integer $h\ge1$,
$$
     \boxed{\quad
       \ell_v(\operatorname{im}(B\bmod\pi_v^h))
                         = E_v'(h g_v)/g_v .\quad}                  \tag{5}
$$
This follows immediately from Smith form. It counts the original image, including entries of positive valuation. Thresholds at exact multiples of the valuation step cause no ambiguity in the first derivative.

There is also a common high-threshold formula for the log product of singular sizes,
$$
 \begin{split}
       J_v(B)&=\lim_{t\to\infty}\big(E_v'(t)-rt\big)
                                                     &&(v\text{ finite}),\\
       J_\infty(B)&=\lim_{t\to\infty}
                      \big(E_\infty'(t+\log t)-rt\big).
 \end{split}                                                       \tag{6}
$$
Both equal $\sum_j s_j$. For the second, $w_j+\log(w_j/t)=t+s_j$ at this argument, which gives $w_j=t+s_j+o(1)$.

Alternatively one may keep the **original unscaled real tensor**. With $l=\log\rho$,
$$
    \boxed{\quad
           J_\infty(B)=\lim_{\rho\to\infty}
      \frac{D\rho(P_\rho(B)-2\rho\log D)
                    -r(l^2/2-l\log l+l)}{l} .\quad}                \tag{7}
$$
For each nonzero direction $x_j=l-\log l+s_j+o(1)$ as in 22v §7. The expression $D\rho(P_\rho(B)-2\rho\log D)$ equals $\sum_j(x_j^2/2+x_j)+o(1)$ by (2). The $(\log l)^2$ terms are $o(l)$, proving (7). Thus the first two diverging terms in the numerator before subtraction see only rank. The coefficient at the next order sees the determinant.

## 4. Equations and witnesses

Consider the image of $C$ on solutions of $Ax=0$. At each finite depth with integral maps apply (5) twice. With $E_{v,B}$ denoting the response of the displayed matrix $B$,
$$
     \ell_v\big((C\bmod\pi_v^h)(\ker(A\bmod\pi_v^h))\big)
        = \frac{E_{v,\binom A C}'(h g_v)-E_{v,A}'(h g_v)}{g_v}.
                                                                    \tag{8}
$$
In this formula the kernel is taken **after reducing the equations**. The stacked image projects onto the image of $A$ with kernel the indicated visible values. This proves (8) even with redundant equations or nonprimitive lifts. A test of an additional column in the quotient by an image likewise subtracts (5) before its insertion from (5) after insertion. Keeping arbitrary additional test columns determines membership in the image. For constraints on both legs, use the actual stacked equations, for instance $A_1\otimes I$ and $I\otimes A_2$, before applying (8).

For a different measurement take the kernel over the field with the induced norm, and put $k=\operatorname{rank}(C|_{\ker A})$. At every place one has
$$
   J_v(C|_{\ker A})=
       \lim_{t\to\infty}
        \left[J_v\left(\begin{pmatrix}A\\ C[-t]\end{pmatrix}\right)
                                  -J_v(A)+kt\right] .              \tag{9}
$$
The output uses the orthogonal or maximum direct sum. Indeed the largest nonzero exterior power of the displayed map has degree $\operatorname{rank}A+k$. At least $k$ factors must use $C[-t]$. The leading part uses exactly $k$, and has norm after removing the scale equal to the product of the top nonzero exterior norms of $A$ and $C|_{\ker A}$. Split off the kernel orthogonally to see this directly. At a finite place use a splitting basis adapted to the kernel and one on the quotient. Higher terms decay after removing the factor $\exp(-kt)$. This proves (9). It computes the restricted Jacobian on the field kernel, which need not give the finite kernel in (8).

## 5. Visible height and the product

For clarity take rational data over $\mathbf Q$, standard Euclidean metric on the witness space and any fixed Hilbert metric on the visible space. At finite places use the coordinate lattices. Let $S=C(\ker A)$ over the field. Define
$$
        H_0(A)=\sum_v J_v(A^{\rm ind})
$$
where $A^{\rm ind}$ is any basis of the row space, with standard output metrics. Use zero for an empty basis. The formula is independent of basis by the product formula. It gives the log Euclidean covolume of the primitive lattice of $\ker A$ in the witness space. Indeed the maximal minors give the Plücker vector of the row space. At infinity take its Euclidean norm and at finite places take maximum norms, which remove the common rational factor. The complementary primitive Plücker vectors differ by signed complementation of coordinates.

Write $f(S)$ for the log covolume of the primitive lattice in the visible metric. Then
$$
  \boxed{\quad f(S)=H_0(A)-H_0\left(\binom A C\right)
                                  +\sum_v J_v(C|_{\ker A}).\quad}  \tag{10}
$$
In fact the image of the primitive kernel lattice under $C$ has log covolume equal to the first two terms plus the infinite-place Jacobian. This follows by the determinant sequence of a lattice, its kernel and its image, with the quotient metric on the witness side. For integral $C$ the index of this image inside the primitive lattice has log equal to $-\sum_{v\text{ finite}}J_v(C|_{\ker A})$, by the top minors on the saturated kernel at each prime. This proves (10), and the rational case follows by clearing a denominator, which adds a principal scalar correction of total zero. All sums use finitely many nonzero finite terms. Every term in (10) can be computed by the same shear procedure, using (9) for the witnesses.

Thus (10) survives changes of presentation defining the same rational visible space. The separate tests (8) retain the original integral relations. To measure a specified full-rank sublattice in $S$, add its log index to (10). For two independent visible spaces with product metrics,
$$
            f(S\otimes T)=\dim(T) f(S)+\dim(S) f(T).
$$
Indeed their primitive lattices are direct summands as abelian groups in their respective ambient lattices, so their tensor is primitive in the product. Apply the Gram determinant identity. At the level of field maps $J_v(B\otimes C)=\operatorname{rank}(C)J_v(B)+\operatorname{rank}(B)J_v(C)$ at every place by addition of log singular sizes in pairs. This product on maps is distinct from multiplying the two entire shear tensors.

**Scope.** These are paper proofs. The exact responses are on ordinary finite matrices and their integral presentations. They can be used before taking normalized word limits. A finite-depth kernel and the reduction of a saturated characteristic-zero kernel are different operations throughout.

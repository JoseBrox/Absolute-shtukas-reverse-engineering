# The cost of sending a column vector

**AP-007.22j.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/06e0726abe6f9250fd61516de31297644122a98f/research/foundations-rebuild/the-cost-of-sending-a-column-vector.md)); independently reviewed and clarified by Euler’s team. Suppose two sites know a common index $i$. One wants to attach at a third site a vector $v_i$ of dimension $m$. The usual copying inequality handles a basis symbol. We determine the sharp universal cost of **arbitrary vectors** in terms of just one tensor of zeros and ones. It records a grid point, which coordinate to increase by one, and the resulting grid point. A box of side $n$ determines the answer to within $(m-1)\log(1+1/n)$ times the distance between the first two sites, uniformly in the position of the third.

For the determinant problem we obtain a test for eliminating the error of [22i](a-bound-independent-of-the-number-of-columns.md) that only involves these three sites, without flags, recodings, word frequencies or arithmetic prices. The remaining question is one asymptotic geometric value per row rank and direction.

## 1. Universal vector cost

Use a homogeneous geometric price $H$ on the plane as in [8g](the-full-copying-gain-in-the-height-bound.md). All the arguments here about vectors are geometric, so we may use the price over the algebraic closure. Write $a,b,z$ for sites, $d=|a-b|$ and
$$
          \tau=W(\{a,b,z\})-d=\tfrac12(|z-a|+|z-b|-d).
$$
Allow an arbitrary tensor $T$ with an exposed common basis index $i$ at $a,b$. Thus
$$
        T=\sum_i e_i^a\otimes e_i^b\otimes T_i .
$$
The $T_i$ are arbitrary on the remaining registers, which can include further registers at these sites or at $z$. Keeping the index, attach a vector at $z$ to get
$$
        T[v]=\sum_i e_i^a\otimes e_i^b\otimes T_i\otimes v_i^z,
                               \qquad v_i\in\overline{\mathbf Q}^m.
$$
Write $c_m(a,b;z)$ for the supremum of $H(T[v])-H(T)$ over all such data with $T[v]\ne0$. Taking $T$ a shared index of size $m$ and the $v_i$ its basis symbols gives the lower bound in
$$
    \tau\log m\le c_m(a,b;z)\le
             \operatorname{dist}(z,[a,b])\log m.                    \tag{1}
$$
Indeed copy $i$ for free onto the segment and send the vector from a nearest point by a wire. The lower bound is exact if one only allows the transfer of a basis symbol readable at both sites by the [ordinary copying inequality](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L38-L117). The [Euclidean flat law](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L161-L166) identifies this shared-label increment with $\tau$. Coincident sites are allowed.

Put $k=m-1$ and let $u_0=0$ and $u_1,\ldots,u_k$ be the coordinate steps in $\mathbf Z^k$. For $n\ge1$ put
$$
   S_{m,n}=\sum_{\substack{\alpha\in\{0,\ldots,n-1\}^k\\0\le j\le k}}
               e_\alpha^a\otimes e_{\alpha+u_j}^b\otimes e_j^z .
$$
Use $R_{m,n}$ for the same expression with addition modulo $n$.

**Theorem.** For all $m,n\ge1$,
$$
 \boxed{\quad
 H(R_{m,n})-kd\log n\le c_m(a,b;z)
    \le H(S_{m,n})-kd\log n
    \le H(R_{m,n+1})-kd\log n .
 \quad}                                                               \tag{2}
$$
Consequently one can take the supremum in the definition of $c_m$ using only **three sites**, no other data, and vectors with roots of unity as coordinates. Equivalently
$$
 c_m=\sup_{n\ge1}\big(H(R_{m,n})-kd\log n\big)
     =\inf_{n\ge1}\big(H(S_{m,n})-kd\log n\big).
$$
For the box this gives error at most $kd\log(1+1/n)$. For the cyclic grid at $n\ge2$ the error is at most $kd\log(n/(n-1))$. No monotonicity of the sequences is needed.

## 2. A filtration at each input

Delete any zero $v_i$ by restricting $T$ at $a$, which can only decrease the price of $T$. After a common change of basis at $z$ and multiplication by nonzero scalars at $a$, take
$$
                          v_i=(1,t_{i1},\ldots,t_{ik}).
$$
Indeed choose an invertible local change $F$ at $z$ whose first row is nonzero on all remaining vectors. If $\lambda_i=(Fv_i)_0$, replace $T_i$ by $\lambda_i T_i$ and $v_i$ by $Fv_i/\lambda_i$. The exposed index controls this nonzero rescaling at $a$; the resulting enlarged tensor is exactly $(1\otimes F)T[v]$. Local invertibility preserves both prices.

Interpret $S_{m,n}$ as simultaneous multiplication by
$$
                           f=X_0+\sum_{j=1}^k X_j x_j
$$
on the polynomial space of degree at most $n-1$ **in each variable** $x_j$, with target of degree at most $n$ in each variable. The $X_j$ are the coordinates tested at $z$. Now tensor with $T$. Use the dual of the translated monomial basis on the domain leg at $a$ and the ordinary translated monomial basis on the codomain leg at $b$, **chosen separately for every $i$**. At both sites the unchanged index controls the invertible block change. This procedure leaves the $X_j$ untouched. In these bases the multiplication has constant part
$$
                       \left(X_0+\sum_j X_j t_{ij}\right) I
$$
with the natural inclusion as identity, and all remaining entries increase total degree by one. Weight the input and output basis indices by $-|\alpha|$ and $|\beta|$ in a degeneration, with total degrees written in absolute value bars. All entries now have weight zero or one. The weight-zero part is exactly
$$
                           T[v]\otimes D_{\{a,b\}}(n^k),
$$
where $D$ is the shared basis label. In particular every one of the $n^k$ input indices is recovered independently of the desired output. The triangular argument is related to the [determinant filtration for polynomial multiplication](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/build/paper.tex#L435-L498).

The price of the weight-zero part cannot exceed that of the source. In power $p$ interpolate the constant term at $p+1$ nonzero points. Each evaluation is an invertible rescaling of the original power after the basis changes. The sum costs at most the width of all sites times $\log(p+1)$, which vanishes after division by $p$. This proves the middle inequality in (2). Restricting the first input in the cyclic version with period $n+1$ gives the last inequality, since none of the retained steps wraps.

For the first inequality use a Fourier change on the two grid spaces, inverse to one another in the operator description. The cyclic shifts are diagonal with eigenvalues characters of their steps. Thus
$$
       R_{m,n}\ \simeq\
           \sum_{\chi}e_\chi^a\otimes e_\chi^b\otimes
              (1,\chi(u_1),\ldots,\chi(u_k))^z .
$$
This is itself a vector transfer with initial price $kd\log n$. The same observation works for **any** finite abelian group and any $m$ shifts, with $d$ times the log group size subtracted. These other shifts cannot increase the supremum. The bounds on the approximation errors follow at once from (2).

The proof gives a further description. One may take all vectors in a tensor power to be independent, or allow the new vector to be an arbitrary function of the whole shared word. The upper bound for a single transfer only uses its output dimension. Conversely, testing two independent transfers together shows
$$
                           c_{m r}\ge c_m+c_r .                       \tag{3}
$$
This direction matters when using the grid test. In particular, if the lower bound in (1) is strict at one rank, the excess at its powers is at least linear in the exponent.

## 3. The test at a distant site

Let $\nu$ be the unit direction of the hub and let $q$ join the two extreme contacts of the copying shape, from left to right as in 22i. Define
$$
 \sigma_m(q,\nu)=
   \lim_{t\to\infty}
     \left(c_m(-q/2,q/2;t\nu)-
                         (t-|q|/2)\log m\right).                    \tag{4}
$$
This limit is an infimum over $t>0$. Indeed the first term grows by at most $\log m$ per unit of motion. Also (1) gives
$$
         0\le \sigma_m(q,\nu)\le
                      \tfrac12(|q|-|q\cdot\nu|)\log m .              \tag{5}
$$
In (4) we may replace $c_m$ by $H(S_{m,n})-kd\log n$ or $H(R_{m,n})-kd\log n$ at **any** $n=n(t)\to\infty$, with $d=|q|$. The approximation in (2) is independent of $t$. Alternatively at fixed box size $n\ge2$ first take the distant-site limit of the box price minus $kd\log n+(t-d/2)\log m$, then take the box limit. The limit at fixed $n$ exists by transport, the uniform approximation and (5).

Return to the notation of [22i §1](a-bound-independent-of-the-number-of-columns.md#1-statement) for the matrix $B$, including $\ell=|q|$ and the length $s$ along the lower boundary. In particular $a$ now denotes the multiplicity vector. Set $I=H_{\rm Sh}(a/m)$, $R=\log m$.

**Theorem.** In [22i (2)](a-bound-independent-of-the-number-of-columns.md#1-statement) one can replace its correction **per row** $E_K(I,R)$ by
$$
                   \boxed{\quad \sigma_m(q,\nu)
                                    -\tfrac12(I-R)(s-\ell).\quad}    \tag{6}
$$
One can use the minimum of the two bounds, and also the complementary test. Thus for this rank and orientation a sufficient condition for the sharp simultaneous determinant comparison is
$$
 \lim_{t\to\infty}
   \left(
      H(R_{m,n(t)};-q/2,q/2,t\nu)
          -(m-1)|q|\log n(t)-(t-|q|/2)\log m
   \right)=0.                                                       \tag{7}
$$
Only a fixed geometric price occurs. In fact (7) for a multiple of the rank suffices by (3) and (5).

**Proof.** Work in the one-class setup of [22h §5](conditional-entropy-and-a-single-word-class.md#5-reduction-to-a-copying-inequality). In [22i §2](a-bound-independent-of-the-number-of-columns.md#2-paying-for-the-row-at-the-hub) use **only the segment** $V=[0,-q]$ for the bottom tags. Still use any fixed velocity $z$ for the row. At displacement, start with the column sequence shared at $0,-q$. It has price per slot $I_N\ell$, where $I_N$ is the log number per slot of the column sequences. Attach at $z$ the column vector of the current coefficient matrix, for each slot in turn. Its entry in row $j$ is the corresponding coefficient $B_{ji}$, using any row change called for in 22h. Each attachment costs at most $c_m(0,-q;z)$ by §1, even in the presence of all the previously attached vectors. Apply the row count projection there. The conditional word vectors can be inserted at $-q$ and zero as before, and the column tags at the specified positions recovered. In the case $q=0$ one may simply send the row vector by wire.

Thus the upper bound on the right of 22i (9) is replaced by $I_N\ell+c_m(0,-q;z)$. The estimate for the bottom tags in 22i (8) uses the lower integral of this segment, $(\ell-\Delta)/2$, where $\Delta=-q\cdot\nu$. The tag gain in 22i (6) still uses $A=(s+\Delta)/2$. After the limits of 22h this gives the following correction per row:
$$
           I(\ell+\Delta)/2 + c_m(0,-q;z)
                              -R z\cdot\nu-(I-R)(s+\Delta)/2 .
$$
Take $z=-q/2+t\nu$, use translation invariance and then take $t$ to infinity. This is (6). The estimate is independent of all rational row changes, as required in the reduction to the determinant.

**Scope.** These are paper proofs. The grid has $m$ choices of step, including the zero step. Replacing these choices by an additive subgroup would make the projection-order formula for subgroup codes applicable, but would change the question. We prove neither that (7) is necessary for the arithmetic comparison nor that it always holds.

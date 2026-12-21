# Selecting a column by an alternating form

AP-007.24e · Persistent · Paper proof · Independently reviewed

[Original proof and attribution](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/dcc55bed719c11ad521af0a87a76c3b6e8e959b8/research/foundations-rebuild/selecting-a-column-by-an-alternating-form.md).

Two sites that know the column can both restrict an exterior algebra to the kernel of that column. The third site then receives the column itself. All complementary exterior degrees at the first two sites survive together, giving a wire of dimension $2^{m-1}$ for an arbitrary vector of length $m$.

This gives a new uniform estimate for the actual mixed determinant problem. The saving over the universal $\tfrac12\log m$ correction grows at least as a positive constant times $\sqrt{\log m}$. We also determine the asymptotic optimum of the particular three-point calculation in the perpendicular direction. It does not by itself give the desired sublogarithmic error.

## 1. A transfer for arbitrary alternating products

Use the geometric plane price $H$ and vector transfer of [22j §1](the-cost-of-sending-a-column-vector.md#1-universal-vector-cost). Set the first two points at $a,b$, put $d=|b-a|$, and write $z$ for the third point. Assume $d>0$. Use the isotropic random vector $Z$ in the plane with standard logistic one-dimensional projections. In particular
$$
      \Pr(Z\cdot u>r)=1/(1+e^r)\qquad (|u|=1).
$$
All expectations here concern this real random vector. It is independent of any arithmetic choices in the sense that it specifies the same numerical bound for every system.

Let $T$ expose the same basis label $i$ at $a,b$, with arbitrary further registers. Append a vector $v_i$ at $z$ and keep the original label, writing $T[v]$ for the result. For $1\le k\le n$, suppose that each $v_i$ is the image of a decomposable $k$-form on an $n$-dimensional vector space under a **common** linear map. There is no extra hypothesis on the vectors for $k=1$ and $n$ equal to the output dimension.

**Theorem.** When $T[v]\ne0$, for every real $\lambda$,
$$
\boxed{\quad
 H(T[v])-H(T)\ \le\
 k d\log 2 + k\lambda
     + n\,\mathbf E\big(z\cdot Z-\max(a\cdot Z,b\cdot Z)-\lambda\big)_+ .
 \quad}                                                               \tag{1}
$$
In particular this bounds the universal cost $c_m$ of 22j with $k=1,n=m$. The best right side of (1) is $k d\log 2$ plus $k$ times the upper mean of the random difference on its top fraction $k/n$, splitting a tie if necessary. Indeed minimizing over $\lambda$ uses a quantile at that fraction, allowing the infimum as $\lambda\to-\infty$ when $k=n$.

**Proof.** Omit zero branches by projection. Write $V$ for the $n$-space. Use the tensor of the determinant pairing at $a,b,z$ with inputs
$$
                 \bigwedge V,\qquad \bigwedge V,\qquad
                 \bigwedge^k V .
$$
Here the first two exterior algebras include **all** degrees. The pairing takes the coefficient of a fixed top form in the exterior product, so the first two degrees have to sum to $n-k$. Call the tensor $D$.

Before taking the common output map, write the desired nonzero form in branch $i$ as the exterior product of $k$ independent linear forms. Their common kernel $U_i$ has dimension $n-k$. In that branch, restrict each of the first two exterior algebras to $\bigwedge U_i$, choosing a basis separately in each branch. The determinant now pairs complementary degrees in $U_i$ perfectly. The factor on the third input is the desired $k$-form up to a nonzero scalar, absorbable at $a$. Indeed a top product in $U_i$ evaluates on the remaining $k$ arguments through $V/U_i$ and induces a nonzero volume form there. The two restrictions and the conversion of the perfect pairing to the identity use only the shared label. The common output map can be applied last. Thus
$$
                  H(T[v])+(n-k)d\log 2\ \le\ H(T)+H(D).              \tag{2}
$$

We use the [scored exterior power theorem and finite length bound of OpenAI](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7399-L7484), on three copies of the rank-one column $1$, with scores $0,0,-\lambda$. In that statement both of the first two degrees would be fixed. To avoid a sum penalty for the varying degrees, take $D^{\otimes p}$ and fix just the **total** first degree across the $p$ blocks. There are at most $np+1$ choices. This fixes the total second degree as well. This piece is a restriction of one sector with $np$ colors. At the third input require exactly $k$ colors per block. At the other two inputs group the subset labels by block, allowing all choices with the specified totals. Nonzero determinants now use exactly $n$ colors in each block. The sign of the permutation regrouping columns into blocks is determined by the list of first degrees, since the second degrees are obtained by subtracting each first degree from $n-k$. Thus this sign can be corrected locally at the first input.

The cited bound on each sector, the ordinary sum inequality and $p\to\infty$ give
$$
          H(D)-k\lambda
                 \le n\,\mathbf E\max(a\cdot Z,b\cdot Z,z\cdot Z-\lambda).
$$
The sum penalty was at most $W(\{a,b,z\})\log(np+1)$ before division by $p$. Finally $\mathbf E\max(a\cdot Z,b\cdot Z)=d\log 2$ by the logistic tail. Apply (2).

## 2. A uniform saving in the mixed comparison

Use the notation of [22i](a-bound-independent-of-the-number-of-columns.md) for a width-one shape. Thus $q$ is the oriented chord of the two lower contacts, $\ell=|q|$ and $s$ is the length of the lower boundary between them. The hub direction is $\nu$. For rank $m$ put
$$
          R=\log m,\qquad
          I=H_{\rm Sh}(a/m),\qquad
          c_0=\frac{\sqrt{2\pi}}{4e^2}>0.0848 .
$$
Here $a$ again denotes a vector of column multiplicities. In [22i (2)](a-bound-independent-of-the-number-of-columns.md#1-statement) one may use the correction **per row**, for $R>2$,
$$
  \boxed{\quad
       \ell\left(\frac R2+\log 2-c_0\sqrt{R-2}\right)
                             -\frac{s-\ell}{2}(I-R).
  \quad}                                                               \tag{3}
$$
This takes the original two-ended readings with any recodings, any number of columns and every price, including the individual optimizations inside the expectation. One can take the minimum with the earlier estimates or make the complementary test. In particular, the improvement in the coefficient of $\ell$ over the universal $\tfrac12\log m$ per row grows without bound, uniformly over chord orientations. This is not a uniform positive absolute saving for shapes with arbitrarily small $\ell$. The explicit expression does not improve the old constant at small ranks.

**Proof.** By [22j (6)](the-cost-of-sending-a-column-vector.md#3-the-test-at-a-distant-site) it suffices to bound the limiting cost of transfer to the high hub. Take $\ell>0$, since $\ell=0$ already has the sharp estimate and the correction in (3) follows from 22j. By homogeneity work in units of $\ell$. Put the first two sites at $\pm u/2$ with $u=q/\ell$, and put the third at $t\nu$. Write $X=u\cdot Z,\ Y=\nu\cdot Z$. Use (1) with $n=m,k=1,\lambda=tr$. Transport from $t\nu$ to a higher site costs at most the additional height times $R$. Hence
$$
   \frac{\sigma_m(q,\nu)}\ell
      \le \frac R2+\log 2+t(r-R)
                       + m\,\mathbf E(t(Y-r)-|X|/2)_+               \tag{4}
$$
for every $t>0$ and real $r$, with $\sigma_m$ defined in [22j (4)](the-cost-of-sending-a-column-vector.md#3-the-test-at-a-distant-site).

For $r>0$ the expectation is largest for $u\perp\nu$. Indeed use the identity
$$
    \mathbf E(t(Y-r)-|X|/2)_+
        = t\int_0^\infty \Pr(Y>r+h,\ |X|<2th)\,dh .
$$
Condition on the radius and identify antipodal directions. The positive cap in the first test projects to an arc of the projective circle with one of each antipodal pair allowed. The second test gives an arc centered at the perpendicular to $u$, possibly the whole circle. The intersection has maximal length when the centers agree.

In perpendicular coordinates write $f(y)=e^{-y}/(1+e^{-y})^2$ for the marginal density. The radial density with respect to plane area is
$$
          g(\rho)=\frac1\pi\int_\rho^\infty
                      \frac{-f'(v)}{\sqrt{v^2-\rho^2}}\,dv
            \ \le\ \frac{e^{-\rho}}{\sqrt{2\pi\rho}}\qquad(\rho>0).   \tag{5}
$$
Indeed $-f'(v)\ge0$ on $v\ge0$. Project this formula to a line at abscissa $y>0$ by integrating $2\rho/\sqrt{\rho^2-y^2}$ against $g(\rho)\,d\rho$ from $y$ to infinity. After interchange the inner integral from $y$ to $v$ is $\pi$ by the substitution $(\rho^2-y^2)/(v^2-y^2)$. This gives $f(y)$, identifying the probability law by rotation and the one-dimensional projections. The bound follows from $-f'(v)\le e^{-v}$ and $v+\rho\ge2\rho$.

On $y=r+h$, $h>0$, use (5) with $\rho\ge r+h$. Integration in $x$ of $(th-|x|/2)_+$ gives $2t^2 h^2$. Therefore
$$
          m\,\mathbf E(t(Y-r)-|X|/2)_+
                  \le \frac{4m e^{-r} t^2}{\sqrt{2\pi r}}.
$$
Take $r=R-2$ and $t=c_0\sqrt{R-2}$ in (4). The last term costs at most $t$, and $t(r-R)=-2t$. This proves (3).

## 3. Limit of this estimate

Here is the size of the best bound in (4) when the chord is perpendicular to the hub. This calculation concerns the **upper bound**, leaving open the actual geometric cost and the sharp determinant inequality.

For a real standard normal variable $G$ define
$$
          \kappa(v)=\mathbf E e^{-|G|/(2v)},\qquad
          c_*=-\min_{v>0}v(1+\log\kappa(v)).
$$
The minimum exists, with $c_*\ge c_0$. The infimum of the right side of (4) over the two free parameters is
$$
                  \frac R2+\log 2-(c_*+o(1))\sqrt R
                      \qquad(m\to\infty).                          \tag{6}
$$
Thus the square-root saving in this particular calculation has the right order even if its parameters are chosen anew in every rank.

**Proof.** Write $t=v\sqrt R$ and $t(r-R)=b\sqrt R$. The part after $R/2+\log 2$, divided by $\sqrt R$, is the convex function
$$
         F_R(v,b)=b+m\mathbf E(v(Y-R)-b-|X|/(2\sqrt R))_+ .
$$
For each $v>0,b\in\mathbf R$ we have
$$
              F_R(v,b)\longrightarrow
              F(v,b)=b+v e^{-b/v}\kappa(v).                          \tag{7}
$$
In fact the ratio of the two sides of the bound in (5) tends to one as $\rho\to\infty$. Substitute $v=\rho+w$ in that integral and use dominated convergence after removing $e^{-\rho}/\sqrt{2\pi\rho}$. In the expectation set $y=R+h,\ x=\sqrt R\,u$. The density including the factor $m$ and the Jacobian tends to
$$
                      e^{-h}\frac{e^{-u^2/2}}{\sqrt{2\pi}}
$$
since the radius is $R+h+u^2/2+o(1)$ for fixed $h,u$. On the needed region $h>b/v,\ |u|\le2(vh-b)$ this density is bounded by a constant times $e^{-h}$ for large $R$, by (5). Integration of the positive part is therefore justified by dominated convergence. Integrate first in $h$ to obtain (7).

For fixed $v$ the minimum in $b$ is at $b=v\log\kappa(v)$ and gives $v(1+\log\kappa(v))$. This tends to zero as $v\downarrow0$, since $\kappa(v)$ is asymptotic to $4v/\sqrt{2\pi}$, and tends to infinity as $v\to\infty$. Its minimum is strictly negative. To pass to the infima in (7), surround the minimizers of $F$ by a compact rectangle inside the open half-plane with all boundary values strictly larger than its minimum. This is possible by the two endpoint limits and divergence in $b$ uniformly on compact positive $v$-intervals. Convergence of finite convex functions to a finite limit on the open half-plane is uniform on the rectangle. For large $R$ convexity then rules out a lower infimum outside it, by taking a segment from a fixed minimizer of $F$ to such a point. This proves (6), and the explicit test of §2 gives $c_*\ge c_0$.

The alternating restriction (2) is exact and holds with arbitrary side information, provided the same column label is available at both ends. The scalar adjustment in that construction is geometric; it need not be a unit of an integral coefficient lattice. The arithmetic part of the proof retains the unchanged local coefficients through 22j rather than reading raw finite images from the auxiliary contraction. The remaining loss in this argument lies in the price used for its source. In particular (6) does not give a lower bound for the cost of sending a column, or a counterexample to the [uniform criterion of 24b](one-cut-formula-for-the-full-mixed-determinant.md#1-statement).

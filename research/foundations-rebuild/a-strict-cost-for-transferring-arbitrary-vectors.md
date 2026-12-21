# Arbitrary vectors cost strictly more than basis symbols

Persistent. [Original proof and provenance](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/199a08c4ee79ac60e7188e2653fa1d2b5ab2b611/research/foundations-rebuild/a-strict-cost-for-transferring-arbitrary-vectors.md).

**AP-007.24f.** The grid test [22j (7)](the-cost-of-sending-a-column-vector.md#3-the-test-at-a-distant-site) fails. For a horizontal segment and a distant vertical site, there is an extra cost of order $\log m$ in row dimension $m$. The result holds on an interval of directions, for every ordinary geometric spectral system on the plane over $\overline{\mathbf Q}$. It rules out a sufficient condition for the sharp mixed determinant comparison. The arithmetic comparison itself remains open.

The proof compares two independent evaluations of the same exterior tensors. One uses the exact scored exterior formula. For the other, we realize products in a Clifford algebra by matrix multiplication and transmit the resulting vectors. The key to the comparison is to carry an extra shared label in the unused dimensions of the transmissions. Its size must depend on the **total degree** at the third site.

## 1. Statement

Use natural logarithms and the geometric price $H$ of [22j](the-cost-of-sending-a-column-vector.md). Fix unit vectors $u,\nu$ and let
$$
     a=-u/2,\qquad b=u/2,\qquad z=t\nu,\qquad
     \delta=|u\cdot\nu|,\qquad
     W=1+\tau=\tfrac12(1+|z-a|+|z-b|).
$$
A shared index of size $L$ costs $\log L$ at $a,b$ and $W\log L$ at all three sites. Write $c_m(t)$ for the supremal increase in price on attaching a vector of dimension $m$ at $z$ depending on the index exposed at $a,b$, keeping the index. The starting tensor can carry further arbitrary registers. By 22j,
$$
 \sigma_m=\lim_{t\to\infty}
       \big(c_m(t)-(t-1/2)\log m\big),\qquad
         0\le \sigma_m\le\tfrac12(1-\delta)\log m .
$$
Here $\tau=t-1/2+O(1/t)$.

Let $Z$ be isotropic in the plane with standard logistic one-dimensional projections. Write $X=u\cdot Z,\ Y=\nu\cdot Z$, and
$$
   D_\delta(c)=\tfrac12\mathbf E\big[|X|\,\mathbf 1_{Y>c}\big],\qquad
   h(p)=-p\log p-(1-p)\log(1-p).
$$

**Theorem.** With $c=\log 4$ and $p=1/5$ one has
$$
 \boxed{\quad
   \lim_{m\to\infty}\frac{\sigma_m}{\log m}
       =\sup_{m\ge2}\frac{\sigma_m}{\log m}
       \ \ge\ \frac{h(p)/2-D_\delta(c)-(\log 2)/8}{\log 5}.
 \quad}                                                               \tag{1}
$$
In particular the limit is greater than $9/10000$ for $\delta\le1/5$. For a chord of any positive length multiply the excess by that length. The lower bound also holds for the limiting excess in the cyclic grid in 22j, with the grid limit there taken at each fixed $m$.

We use two external paper results. They are the [scored exterior theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7399-L7484) and the upper bound $9/4$ on the [exact tensor rank exponent](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/build/paper.tex#L173-L182) of matrix multiplication, [proved here](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/build/paper.tex#L652-L669). With any other upper bound $\omega$ on that exponent the same argument gives (1) with $(\omega/2-1)\log 2$ in place of $(\log 2)/8$.

## 2. A product description of the vectors at the third site

For $n$ colors take the signed tensor of ordered partitions $A,B,C$ of $[n]$. Its entries are zero off partitions, and on a partition the sign is that of the list $A,B,C$, each set in increasing order. Write $D_n(j,l,r)$ for the restriction to cardinalities $j,l,r$ with $j+l+r=n$. These are exactly the degree sectors in the scored exterior theorem for three identical columns $1$.

Fix an even positive integer $k$ and put $n=Nk$. Group the colors into $N$ consecutive blocks of size $k$. We claim that every $D_n(j,l,r)$ can be written as
$$
      (1\otimes1\otimes P_r)
              \sum_{i=1}^{(2L_k)^N} A_i\otimes B_i\otimes
                         \bigotimes_{b'=1}^N v_{i,b'},
  \qquad
     \limsup_{k\to\infty,\ k\ {\rm even}}\frac{\log L_k}{k}
                                  \le\frac98\log 2 .                 \tag{2}
$$
Each $v_{i,b'}$ has coordinates indexed by subsets of one block. The map $P_r$ keeps total cardinality $r$. The first two vectors can already incorporate their total cardinality projections.

Indeed take $k$ anticommuting generators $E_s$ with $E_s^2=1$, and denote their ordered products by $E_U$. Use the algebra of matrices of size $2^{k/2}$. To see this directly take
$$
   P=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
   Q=\begin{pmatrix}0&-\mathrm i\\ \mathrm i&0\end{pmatrix},\qquad
   R=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$
For each position put $R$ in all preceding factors, $P$ or $Q$ in that position and identities afterwards. These generators anticommute. Their paired products give single-site $R$ up to scalar, hence they generate every single-site matrix. The $2^k$ ordered products span by the relations, and are a basis by dimension.

Take the coefficient of $E_{[k]}$ in $E_U E_V E_T$. This is a fixed linear functional of a triple product, hence a restriction of the trace form $\operatorname{tr}(ABC)$ by the nondegenerate trace pairing. Let $L_k$ be the exact tensor rank of this matrix multiplication. The exponent bound gives (2) by powering any fixed algorithm arbitrarily close to the exponent and padding to the next power of its size. A complex rank decomposition of a tensor over $\overline{\mathbf Q}$ also exists with that many terms over $\overline{\mathbf Q}$ by the Nullstellensatz applied to its coefficient equations.

A nonzero top coefficient requires every generator an odd number of times. Thus the total degree in a block is at least $k$, with equality exactly for partitions, when the coefficient has the required sign. In the product of $N$ such forms the three total projections force equality in **every** block. No projection to individual block sizes is required.

Finally the sign for passing from the global list to block order has exponent modulo two
$$
  \sum_{d<e}\big((|B_d|+|C_d|)|A_e|+|C_d||B_e|\big),
$$
where subscripts denote intersections with blocks. On the surviving terms the parity of $|C_d|$ is determined by the two other parities. Split the first factor according to the $2^N$ possible parity strings of $A$ and correct the sign on the second factor for each string. This proves (2), preserving the product form before $P_r$.

## 3. Transmitting an additional shared index

For any fixed $t,k,N,j,l,r$ as above,
$$
  H(D_{Nk}(j,l,r))-\tau c r
           \ \le\ N\big(\log(2L_k)+c_{5^k}(t)-\tau c k\big).          \tag{3}
$$
To prove it, share the label $i$ of (2) and an independent label $s=0,\ldots,M-1$ with $M=4^{Nk-r}$ at the first two sites. The initial price is $N\log(2L_k)+\log M$. For each block $d$ attach just **one** vector at the third site. For the subset $U$ allocate coordinates
$$
     (U,w),\qquad 0\le w<4^{k-|U|},
     \qquad \text{of value}\quad
          v_{i,d}(U)\,2^{s w (4^k)^{d-1}} .
$$
The dimension is $\sum_U4^{k-|U|}=5^k$. Each attachment thus costs at most $c_{5^k}(t)$, even with the earlier attachments present.

At the third site keep just the tuples of subsets of total cardinality $r$. For each such tuple there are exactly $M$ tuples of the auxiliary coordinates $w_d$. The corresponding integers $E=\sum_d w_d (4^k)^{d-1}$ are distinct by base expansion. The matrix with entries $(2^E)^s$ is invertible by Vandermonde. Apply its inverse in the appropriate orientation to recover the basis label $s$, retaining the tuple of subsets. This is a **single local map**, depending on that tuple but independent of $i,s$.

Use the $A_i,B_i$ of (2) on the first two sites, keeping $s$ at both. The result is the sector in (3) tensored with a shared $M$-label at all three sites. Its latter factor has price $W\log M$. Subtracting the initial cost of the $M$-label gives the gain $\tau(Nk-r)c$, proving (3).

## 4. Comparing the two evaluations

At fixed $k,t$ take the maximum on the left of (3) and divide by $Nk$. Let $N$ tend to infinity. The scored exterior theorem with scores $0,0,-\tau c$ gives
$$
 \frac{c_{5^k}(t)}k
     \ \ge\ F(t)+\tau c-\frac{\log(2L_k)}k,\qquad
 F(t)=\mathbf E\max\big(|X|/2,tY-\tau c\big).                        \tag{4}
$$
The score is fixed during this limit. Next send $t$ to infinity with $k$ fixed. After subtracting $t(Y-c)_+$ the maximum in (4) tends almost surely to $|X|/2$ on $Y<c$ and $c/2$ on $Y>c$. The difference is bounded in absolute value by $|X|/2+c|t-\tau|$, with $t-\tau$ bounded. Therefore
$$
 F(t)=t\log(1+e^{-c})+\log 2-D_\delta(c)+cp/2+o(1).
$$
Here $p=\Pr(Y>c)=1/5$. We used the logistic tail for both marginals. As $c+\log(1+e^{-c})=\log 5$ and $\log(1+e^{-c})+cp=h(p)$, this gives
$$
 \frac{\sigma_{5^k}}k\ \ge\
        \frac{h(p)}2-D_\delta(c)+\log 2-\frac{\log(2L_k)}k .
$$
Only now send even $k$ to infinity and apply (2).

## 5. All dimensions

For a partition $m=\sum_j m_j$ into positive integers we have, whenever $\tau>0$,
$$
  c_m(t)\ \ge\ \tau\log\sum_j \exp\big(c_{m_j}(t)/\tau\big).          \tag{5}
$$
In fact, by 22j (2) we can approximate each supremum with just a bare shared index at the first two sites and its vector at the third. Multiplying by another independent shared index at the first two sites, with the same vector on every repeat, allows their initial sizes to have proportions arbitrarily close to any chosen positive $\alpha_j$ summing to one. The additional index shifts both prices by the same amount.

Take the union of the initial labels, using disjoint output subspaces at the third site. The output is a direct sum at all three sites, where $\exp(H/W)$ is additive. Subtracting the log of the initial total size and passing to the approximations gives
$$
      c_m(t)\ge W\log\sum_j \alpha_j^{1/W}\exp(c_{m_j}(t)/W).
$$
Choose $\alpha_j$ proportional to $\exp(c_{m_j}(t)/\tau)$ to get (5). Subtract $\tau\log m$ and let $t\to\infty$ in (5), using $\tau=t-1/2+o(1)$. This gives
$$
       \sigma_m\ge\sum_j(m_j/m)\sigma_{m_j}.
$$
By [22j (3)](the-cost-of-sending-a-column-vector.md#2-a-filtration-at-each-input), $\sigma_{ab}\ge\sigma_a+\sigma_b$ for positive integers $a,b$. Fix an integer $d\ge2$ and partition large $m$ into parts of size $d^j$ with one possible smaller remainder, taking $j=\lfloor\log_d m-\sqrt{\log_d m}\rfloor$. The remainder has negligible proportion and nonnegative excess. Thus $\liminf_m\sigma_m/\log m\ge\sigma_d/\log d$. This proves the equality in (1), and §4 proves its inequality.

## 6. A positive margin without quadrature

Use the area density $g(\rho)$ of $Z$ at radius $\rho$ and the marginal density $f(v)=e^{-v}/(1+e^{-v})^2$. By [24e (5)](selecting-a-column-by-an-alternating-form.md),
$$
       g(\rho)=\frac1\pi\int_\rho^\infty
                      \frac{-f'(v)}{\sqrt{v^2-\rho^2}}\,dv .
$$
For $\delta=0$, angular integration gives
$$
 D_0(c)=\int_c^\infty \rho(\rho-c)g(\rho)\,d\rho
       =\frac1\pi\int_c^\infty v f(v)\arccos(c/v)\,dv .
$$
For the second equality, integrate the formula for $g$ to get
$$
 \int_c^\infty\rho g(\rho)\,d\rho
  =\frac1\pi\int_c^\infty -f'(v)\sqrt{v^2-c^2}\,dv
  =\frac1\pi\int_c^\infty \frac{v f(v)}{\sqrt{v^2-c^2}}\,dv .
$$
Integrate again from $c$ to infinity. These interchanges use nonnegative integrands. Since $\int_c^\infty v f(v)\,dv=h(p)$, convexity of $\arcsin$ gives
$$
 \frac{h(p)}2-D_0(c)
    =\frac1\pi\int_c^\infty v f(v)\arcsin(c/v)\,dv
    \ \ge\ \frac{h(p)}\pi\arcsin\!\big(cp/h(p)\big).
$$
Even the linear bound $cp/\pi$ exceeds $(\log 2)/8$.

For $\sin\varphi=\delta$, $0\le\varphi\le\pi/2$ and $\alpha=\arccos(c/\rho)$, the angular factor at radius $\rho>c$ is
$$
 \frac12\int_{-\alpha}^\alpha |\sin(\theta+\varphi)|\,d\theta
    \ \le\ 1-\cos\varphi\cos\alpha .
$$
There is equality for $\varphi\le\alpha$. Otherwise the left side is $\sin\varphi\sin\alpha$, giving the inequality by $\cos(\varphi-\alpha)\le1$. Consequently
$$
 D_\delta(c)-D_0(c)
   \le c(1-\sqrt{1-\delta^2})\int_c^\infty \rho g(\rho)\,d\rho
   \le \frac{c}{2\pi}(1-\sqrt{1-\delta^2}).
$$
For $\delta\le1/5$, use $cp/h(p)>0.55$ and $\arcsin x\ge x+x^3/6$. The numerator of (1) is at least
$$
 \log 2\left[
   \frac{(2/5)(1+0.55^2/6)-(1-\sqrt{24/25})}{\pi}
         -\frac18\right]>\frac9{10000}\log 5 .
$$
For instance $0.6931<\log 2<0.6932$, $1.6094<\log 5<1.6095$ and $\pi<22/7$ suffice.

**Scope.** This is a paper proof over the algebraic closure using the two cited inputs. The auxiliary Vandermonde maps are geometric and no arithmetic height bound for those maps is used. The result concerns the universal vector step, with no assertion of a positive arithmetic determinant excess.

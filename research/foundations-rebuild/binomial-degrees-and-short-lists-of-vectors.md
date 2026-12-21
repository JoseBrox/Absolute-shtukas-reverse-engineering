# Binomial degrees and short lists of vectors

Persistent. [Original proof and provenance](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/aef69de9a009a41d32d1999b470ba538594e25fc/research/foundations-rebuild/binomial-degrees-and-short-lists-of-vectors.md).

**AP-007.24l.** A list of at most $m^{1.56}$ integer vectors in dimension $m$ can already have an extra geometric cost greater than $0.02\log m$ on a horizontal unit segment. This holds along a sequence of unbounded dimensions. The same strict inequality holds at exactly uniform column counts with at most $m^{2.56}$ columns. The construction also gives a stronger bound on the universal transfer problem in **every** large dimension.

The main calculation separates the exterior algebra into ordinary degrees before taking the distant-site limit. We can sum over the degree patterns because the entropy charged for that sum at leading order is exactly part of the dimension of the output. This avoids the large auxiliary alphabets of [24f](a-strict-cost-for-transferring-arbitrary-vectors.md) and [24g](the-full-vector-cost-at-prescribed-counts.md).

## 1. Statement

Use the geometric price $H$, $a=-u/2$, $b=u/2$, $z=t\nu$, $|u|=|\nu|=1$, and $W=(1+|z-a|+|z-b|)/2$. Put $\delta=|u\cdot\nu|$. For a matrix $B$ of size $m$ by $l$ and rank $m$ over $\overline{\mathbf Q}$ put
$$
 \begin{split}
 Q(B)&=\sum_{i=1}^l e_i^a\otimes e_i^b\otimes B_i^z,\\
 F(B)&=\lim_{t\to\infty}\big(H(Q(B))-t\log m\big),\\
 E(B)&=F(B)-\log l+\tfrac12\log m .
 \end{split}\tag{1}
$$
The limit exists by transport. Keeping a basis gives $H(Q(B))\ge W\log m$ and sending the vector from the midpoint gives $H(Q(B))\le\log l+t\log m$. In particular
$$
           \log m-\log l\le E(B)\le \sigma_m
                     \le \tfrac12(1-\delta)\log m,
$$
where $\sigma_m$ is the limiting vector excess of [22j (4)](the-cost-of-sending-a-column-vector.md#3-the-test-at-a-distant-site).

For real $c$ put $p=1/(1+e^c)$, $h=-p\log p-(1-p)\log(1-p)$ and
$$
        D_\delta(c)=\tfrac12\mathbf E\big[|u\cdot Z|
                                             \mathbf 1_{\nu\cdot Z>c}\big],
       \qquad A=\tfrac12 h-D_\delta(c)-\tfrac18\log 2 ,
$$
with $Z$ isotropic in the plane and standard logistic on every unit projection.

**Theorem.** For each fixed $c$ there are integer matrices $B$ of unbounded row counts $m$, with
$$
   \boxed{\quad \log l\le \left(\frac{9\log 2}{8h}+o(1)\right)\log m,
      \qquad E(B)\ge (A/h-o(1))\log m .\quad}\tag{2}
$$
Consequently
$$
           \lim_{m\to\infty}\frac{\sigma_m}{\log m}\ \ge\ A/h.\tag{3}
$$
The existence and supremum description of the limit in (3) are proved in [24f §5](a-strict-cost-for-transferring-arbitrary-vectors.md#5-all-dimensions).

Replace $H(Q(B))$ in (1) by the limiting price per slot in powers of $Q(B)$ restricted to equal counts of each column, with the power limit **first**. The second bound in (2) still holds with $1$ added to the coefficient of $\log m$ in the first. In this version the equal multiplicities $m/l$ are in the relative interior of the column basis polytope. Repetitions are allowed. There is no full-spark claim.

Taking $c=\log 4$ gives $9\log 2/(8h)<1.56$ and $A/h>0.02$ for $\delta=0$, with $A/h>0.011$ throughout $\delta\le1/5$. The denominator $h$ in (3) replaces $\log 5$ in [24f (1)](a-strict-cost-for-transferring-arbitrary-vectors.md#1-statement) at this choice.

## 2. A finite list for each exterior degree

The two external inputs are the [scored exterior theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7399-L7484) and the [matrix multiplication exponent bound](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/build/paper.tex#L652-L669) used in 24f. We keep the signed exterior tensors.

Fix an even $k$. Use a rank decomposition with $L_k$ terms of the top coefficient of a triple Clifford product on $k$ generators as in [24f §2](a-strict-cost-for-transferring-arbitrary-vectors.md#2-a-product-description-of-the-vectors-at-the-third-site), so that
$$
           \log L_k\le (9/8) k\log 2+o(k).
$$
We allow the indicated decomposition of matrix multiplication followed by the linear maps there, retaining zero terms if necessary. Write the three vectors in term $i$ as $A_i,B_i',V_i$ in subset coordinates. Let $B_d$ have the $L_k$ columns $V_i$ restricted to subsets of cardinality $d$. It has full row rank $m_d=\binom kd$. In fact, for each such subset $U$, take the first two arguments to be the basis monomials on $U^c$ and the empty set. Among third arguments of degree $d$ this isolates $U$ up to sign.

Let $D_n(j,l',r)$ be the signed partition tensor of 24f, for $n=Nk$ and $j+l'+r=n$. Split its third input by the pattern of cardinalities $d_1,\ldots,d_N$ in the $N$ blocks. The summand for this pattern is a restriction of
$$
             D_{\{a,b\}}(2^N)\otimes
                         \bigotimes_{\alpha=1}^N Q(B_{d_\alpha}),\tag{4}
$$
where the first factor is an ordinary shared label.

Indeed at the first two sites insert the product of the $A_i$ and of the $B_i'$ respectively using their common indices. Project to the two total degrees $j,l'$. Every nonzero local Clifford coefficient, after summing the rank-one decomposition, uses at least $k$ generators counted with multiplicity. Since the total degree is $Nk$, equality holds in every block. The third subsets are therefore the complements of the two others together. To restore global signs, use the additional label to guess the first subset parity in each block. Enforce those parities at the first site. At the second site the first and second parities determine the third in every block, so the sign of regrouping into blocks is known there. This is the sign computed in 24f §2. Erase the parity label after applying these maps. Every surviving term used exactly one guess.

Write $H_d(t)=H(Q(B_d))$. Apply the ordinary sum inequality at width $W$ over the degree patterns of fixed sum $r$. Indeed the sum is a restriction of the direct sum with a common pattern label at the three sites, giving the logarithmic sum at width $W$. For that sum the weight $-tcr$ splits exactly across the factors in (4). Dropping the sum constraint **after** inserting the weights gives
$$
 H(D_n(j,l',r))-tc r
     \le N\log 2+NW\log\sum_{d=0}^k
                            \exp\big((H_d(t)-tc d)/W\big).
$$
Take the maximum on the left and divide by $Nk$. Send $N$ to infinity at fixed $k,t$. The scored exterior theorem on the three equal columns $1$ with scores $0,0,-tc$ now gives
$$
 k\,\mathbf E\max\big(|u\cdot Z|/2,t(\nu\cdot Z-c)\big)
     \le \log 2+W\log\sum_{d=0}^k\exp\big((H_d(t)-tc d)/W\big).\tag{5}
$$
The only term outside the width calculation on the right is $\log 2$. The parity is available at the two sites a unit apart.

## 3. Taking the limit at the hub

Set $r_d=\log m_d$ and
$$
 \lambda_d=\frac{\exp(r_d-cd)}{(1+e^{-c})^k}
           =\binom kd p^d(1-p)^{k-d}.
$$
As $t\to\infty$ the left side of (5) is
$$
     kt\log(1+e^{-c})+k(\log 2-D_\delta(c))+o(1).
$$
Subtract $t(\nu\cdot Z-c)_+$ inside the expectation and dominate the remainder by $|u\cdot Z|/2$. For the right side, $W=t+1/2+o(1)$ and $H_d(t)=t r_d+F(B_d)+o(1)$. The expansion of the finite log sum, **including** the factor $W$, is
$$
 W\log\sum_{d=0}^k\exp\big((H_d(t)-tc d)/W\big)
    = kt\log(1+e^{-c})+\sum_d\lambda_d F(B_d)
                      +\tfrac12 H_{\rm Sh}(\lambda)+o(1).
$$
For example, the constant term from changing the width is half of
$k\log(1+e^{-c})-\sum_d\lambda_d(r_d-cd)$. This is precisely the Shannon entropy $H_{\rm Sh}(\lambda)$.

Since $\sum_d\lambda_d r_d=kh-H_{\rm Sh}(\lambda)$, we obtain the finite estimate
$$
 \boxed{\quad
   \sum_d\lambda_d E(B_d)\ge
       k\big(\log2-D_\delta(c)+h/2\big)
                         -\log(2L_k)-H_{\rm Sh}(\lambda).
 \quad}\tag{6}
$$
In particular its right side is at least $k A-o(k)$. The entropy costs at most $\log(k+1)$. By binomial concentration the terms with $|d-kp|>k^{3/4}$ have total weight $o(1)$, and each excess is at most $k(\log 2)/2$. Thus we may choose $d$ within this window with $E(B_d)\ge k A-o(k)$. There $\log m_d=kh+o(k)$ by the binomial coefficient estimate. This proves (2) over the algebraic closure, and proves (3).

To obtain integers, for each such finite matrix take powers of order $b'$ over a fixed number field of degree $D$ containing its entries. Split each column of $B_d^{\otimes b'}$ into its $D$ rational coordinate vectors in a field basis. This gives at most $D L_k^{b'}$ columns and rank $m_d^{b'}$. Indeed, in the tensor (1) on the split list, one can send both labels back to the original column index and multiply at one site by the corresponding field basis element. The third vector becomes the original column. This proves the rank assertion and gives a lower bound $b' E(B_d)-\log D$ on the new excess. Clearing denominators and deleting zero columns can only improve this bound. Take $b'$ large enough at each $k$ so $\log D/b'=o(k)$. No uniform bound on the degrees of the number fields is required.

## 4. Enforcing equal counts at polynomial cost

Here is a general conversion. Consider any full rank $B$ as in (1), with $l$ nonzero columns. For a rational probability vector $\rho$ write $F_t(\rho)$ for the limiting price per slot in powers of $Q(B)$ of counts $N\rho$, at position $t\nu$. As in [24g §2](the-full-vector-cost-at-prescribed-counts.md#2-at-a-fixed-distance), it is concave, extends continuously to the probability simplex, and
$$
                 \max_\rho F_t(\rho)=H(Q(B)).
$$
The proof there uses just two shared labels, nonzero column vectors and the polynomial number of count vectors.

The functions $F_t(\rho)-t\log m$ decrease weakly in $t$ by transport. Write $G(\rho)$ for their limit, possibly $-\infty$. Compactness gives a point $\rho$ with $G(\rho)=F(B)$. Indeed the closed sets where the functions at positive integer $t$ are at least $F(B)$ are nested and nonempty. The limit is concave.

We have $m\rho$ in the column basis polytope. To check a rank inequality, take a subset of columns of rank $j<m$ and make their span the first $j$ coordinates. If its mass were greater than $j/m$, the row words used would have at least that fraction of their letters among the first $j$ coordinates. Their log count per slot would be at most $\log m$ minus a positive gap, also for rational laws in a neighborhood. Moving the row from the midpoint to $t\nu$ now gives $G(\rho)=-\infty$, a contradiction. This proves all rank inequalities. The basis description follows also by sorting any linear objective and choosing a greedy column basis, which saturates the successive prefix inequalities.

Express $m\rho$ as a convex combination of at most $l+1$ basis indicators. Multiply that expression by a positive integer $s$ and round **each coefficient** up to an integer. Include in addition at most $l+1$ basis indicators affinely spanning the basis polytope. The result is a nonnegative integer vector $q$ of sum $l'=m(s+r)$, where $1\le r\le 2(l+1)$. Then
$$
     \rho'=q/l'=\frac{s}{s+r}\rho+\frac r{s+r}\rho_0 ,
                   \qquad m\rho_0\ \text{in the basis polytope}.
$$
Every $q_i$ is positive since each nonzero column belongs to a basis. The law $m\rho'$ lies in the relative interior because the added basis indicators have positive weights. At each normalized basis law the price in the limit defining $G$ is $(\log m)/2$, by a common basis change at the row and Stirling's formula. Hence $G(\rho_0)\ge(\log m)/2$.

Replace column $i$ by $q_i$ identical copies. The equal multiplicities for this list are in the relative interior as well. For clarity, $m\rho'$ is an average giving positive weight to every original basis, since it is in the relative interior. Choose among parallel copies uniformly and independently for every column in the selected basis. This gives a positive weight to each new basis and the stated equal mean.

On powers of this new list restricted to equal counts, the limiting price per slot after subtracting $t\log m$ and sending $t$ to infinity is exactly
$$
                     G(\rho')+\sum_i\rho_i'\log q_i .
$$
For each underlying sequence the two label sites can identically enumerate the refinements of the word. Their number is a product of multinomial coefficients independent of the order of the letters. This extracts an independent shared label, giving the displayed rate. Subtracting $\log l'$ and adding $(\log m)/2$, the new excess is
$$
 G(\rho')-H_{\rm Sh}(\rho')+\tfrac12\log m
      \ \ge\ E(B)-\frac r{s+r}\big(F(B)-\tfrac12\log m\big) .
$$
Take $s=\lceil (l+1)\log(m+1)\rceil$ on the integer sequence of §3. Since $F(B)\le\log l=O(\log m)$, the loss is $o(\log m)$ and $\log l'\le\log l+\log m+o(\log m)$. This proves the asserted equal-count bounds.

## 5. Numerical constants

Put $L=\log 2$, $c=2L$ and $f(v)=e^{-v}/(1+e^{-v})^2$. By [24f §6](a-strict-cost-for-transferring-arbitrary-vectors.md#6-a-positive-margin-without-quadrature),
$$
 \tfrac12 h-D_0(c)=\frac1\pi\int_c^\infty v f(v)\arcsin(c/v)\,dv ,
 \qquad
 D_\delta(c)-D_0(c)\le\frac L\pi(1-\sqrt{1-\delta^2}).
$$
Apply Jensen's inequality separately between $2L,3L,4L,5L,\infty$. Write $p_j=(1+2^j)^{-1}$ and $h_j=\log(1+2^{-j})+jL p_j$, both zero at infinity. On the interval with endpoints $jL,kL$ the mass and the mean of $c/v$ for the measure $v f(v)\,dv$ are $h_j-h_k$ and $c(p_j-p_k)/(h_j-h_k)$. Lower bounds suffice.

| $j$ | Mass | Arcsine of the mean |
|---|---:|---:|
| 2 | 0.15157 | 0.949 |
| 3 | 0.12511 | 0.617 |
| 4 | 0.08792 | 0.466 |
| 5 | 0.13579 | 0.314 |

For instance use $\log x=2\sum_{d\ge0} y^{2d+1}/(2d+1)$ for $y=(x-1)/(x+1)$, $1\le x\le2$. Keeping $d<12$ and bounding the tail by $2y^{25}/(25(1-y^2))$ suffices. For the last column bound the sine of the claimed value above by its Taylor polynomial through degree nine. The sum of products divided by $\pi$ exceeds $0.09693$ using $\pi<22/7$. Now $0.50040<h<0.50041$, $L<0.69315$ and $\pi>3.14$ give the stated constants.

**Scope.** These are paper estimates on a geometric transfer. In particular (2) concerns the price used to bound the displacement in [24d (4)](paying-for-the-information-at-each-end.md#2-two-descriptions-of-a-column). It does not assert a violation of the arithmetic inequality. The integer matrices are obtained by existence arguments, with no bound here on the size of their entries.

# CP110-A. Simultaneous arithmetic applications and the remaining transfer

Main/D · F0.7a / F0.7b · [Earlier targets](artin-and-periods.md) · [CP-110](../../checkpoints/CP-110-planar-and-replication.md)

We give three tests with explicit improvements. The first is a joint bound for finite prime losses and transverse orders on a polynomial chart. The second uses the unrestricted comparison for integral arrays of evaluations with full positional response. The third improves the numerical tolerance in a conditional Artin test. We state their different inputs individually.

## 1. One budget for orbit indices and transverse degeneracy

Let $A(z)\in\mathbb Z[z]^{q\times m}$ have generic rank $q>0$. Use the actual columns as generators. Let $\kappa_p$ be the minimum $p$-order of any coefficient of any full minor, omitting zero minors. This is the generic image length for the Gauss valuation, even when the minimizing minor changes with $p$. At $\beta\in\mathbb C$ put $h_\beta=\min_I\operatorname{ord}_\beta\det A_I(z)$. This equals the sum of the local elementary-divisor orders. Equivalently it is the sum over $j\ge1$ of the dimensions of the subspaces of row covectors at $\beta$ that **admit a lift depending on $z$** killing the image modulo $(z-\beta)^j$. Diagonalize over the power series ring to see the assertion. Constant covectors vanishing to each order give a subfiltration and their index sum is bounded by $h_\beta$.

For a probability distribution $\pi$ on nonzero full minors put $m_i=\Pr_\pi(i\in I)$, $s_i=m_i/q$ and $H(s)=-\sum_i s_i\log s_i$. Write $A_i(z)=\sum_j a_{ij}z^j$ for column $i$, and $N_i(R)^2=\sum_j\|a_{ij}\|_2^2 R^{2j}$. Then for every $R\ge1$ and all real $\rho_i$,
$$
\begin{aligned}
 \sum_p\kappa_p\log p+\sum_{\beta}h_\beta\log\max(R,|\beta|)
 &\le \sum_i m_i\log N_i(R)\\
 &\le \frac q2\log\left(\sum_i e^{2\rho_i}N_i(R)^2\right)
       -\sum_i m_i\rho_i-\frac q2 H(s).                         \tag{1}
\end{aligned}
$$
Omit zero columns and ignore zero weights. For $R<1$ the first inequality requires a correction for unlisted roots if one works with a single minor. More precisely in this range subtract
$\mathbb E_\pi(\deg\det A_I-\sum h_\beta)\log R$
on the **right** of both bounds. For $R\ge1$ either use (1) or retain the signed correction to improve it.

**Proof.** Each full nonzero determinant polynomial is divisible by the common coefficient content $\prod p^{\kappa_p}$ and has the prescribed roots with at least the indicated multiplicities. Apply the log mean formula on the circle, obtained by factoring and using the mean of $\log|Re^{it}-\beta|$ equal to $\log\max(R,|\beta|)$. Its leading coefficient has absolute value at least the content. Count additional roots at $\log R$ to obtain the signed correction. Hadamard on the circle followed by Jensen on squared column lengths and orthogonality of powers bounds the log mean by $\sum_{i\in I}\log N_i(R)$. Average and apply the entropy estimate of [CP109-F (5)](filtered-bodies.md). This proves the claimed bound directly without the general planar construction. In particular with $\rho=0$ the saving is at least $(q/2)\log q$ since $s_i\le1/q$. Large unused columns can be discarded. The Gauss length is a generic index. Specialization to an integer can raise it and needs its own minor calculation.

**Transverse jets.** Let $f_1,\ldots,f_q\in\mathbb Z[z]$ be independent polynomials of degree at most $D$. Take the square matrix with rows $f_i$ and columns their divided derivatives of orders $0,\ldots,q-1$. Write $a_1(\beta)<\cdots<a_q(\beta)$ for the vanishing sequence of the span, by echelon reduction at $\beta$. Then
$$
 h_\beta=\sum_i a_i(\beta)-q(q-1)/2.
$$
Indeed the lowest candidate coefficient of the Wronskian is a product of nonzero leading coefficients times the determinant of $\binom{a_i}{j}$. This determinant is Vandermonde divided by $\prod_{j=0}^{q-1} j!$, hence nonzero. Echelon reduction by descending degrees gives total degree at most $q(D-q+1)$. For any distinct finite packet $\mathcal B$ of size $b>0$, any truncation $n$ and $R>1$ there is some point of the packet with
$$
 \frac1q\sum_i\min(n,a_i(\beta))
 \le\frac{q-1}{2}+\frac1b\min\left(D-q+1,\,
   \frac{\sum_i\log N_i(R)-\sum_p\kappa_p\log p}{q\log R}\right).
 \tag{2}
$$
This is simultaneous in truncation at a point chosen by the **untruncated** sum. If all points have the same indices it holds at each. One can use the stronger weighted log term in (1) for points outside the circle. In particular the elementary divisors in the generic integral jet map reduce the allowable excess. This applies to polynomial realizations of the transverse evaluation problem of [OpenAI, Monodromy, P34](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2974-L3058). The reduction of a general period sheet to such a chart with controlled height and degree is not provided.

**An actual family.** For $f=(1,2^m z^2,3^l z^5)$, the divided Wronskian is $15\cdot 2^m3^l z^4$. The whole log coefficient cost is charged at finite primes. The excess at zero is four and elsewhere zero. The first inequality of (1) also permits independent row rescalings of the square matrix of determinant one, since they change no full minor. Replacing the jet columns by unimodular integral combinations is allowed. Neither operation changes the indices.

## 2. Simultaneous losses for an array of marked evaluations

Let $T$ be an integral array, e.g. a finite list of orbit evaluations with several independent registers. At leg $i$ suppose the primitive local image of a matrix $M_{i,p}$ contains the tensor in that leg, simultaneously, in the sense that at place $p$ one has a displayed factorization
$$
             T=(\bigotimes_i M_{i,p})U_p
$$
with integral $U_p$. To charge *each* distinct index one must know a maximal positional response, not just full ranks of the flattenings. Here is a precise test for a single leg which does not need such a simultaneous factorization.

Fix $i$ of size $d_i$ and rank $d_i$ on its flattening. Let $u$ be a geometric slope as in [CP110-P](planar-selection.md) with $|u_i|=\log d_i$. For the flattening let $X_{p,i}$ be its saturation index exponent, i.e. the sum of the $p$-orders of the pivots. Then for rational integral data
$$
 \sum_p\max_{i:\,|u_i|=\log d_i}\frac{X_{p,i}}{d_i}\log p
 \le h_\infty(T)-\frac12\sup_{\rm bases}\mathcal D(q,u).
 \tag{3}
$$
For each prime choose a maximizing leg and place that leg alone at distance $t$ in its slope direction, all others at zero. The local value is the two-site Smith formula. Subtract it from $t\log d_i$ and let $t\to\infty$ to obtain the corresponding lower bound on $c_v(u)$. A trivial leg is allowed, with zero direction and the ordinary content cost. Apply CP110-P (3). A square full-rank $M_{i,p}$ in the displayed factorization contributes at least its determinant order to $X_{p,i}$ by the minor formula. Formula (3) permits changing the register at each prime. It does **not** sum overlapping defects at a prime.

In particular, at one distinguished register the entropy condition forces uniform empirical distribution. In any orthonormal basis the log norm minus half the marginal divergence is the average log row norm plus $\frac12\log d_i$. The joint test can improve this simultaneously in multiple directions. For a common-label array of pairwise distinct coordinates $T=\sum_{a=1}^d b_a\bigotimes_j e_{ja}$ with nonzero integers $b_a$, the width support has a slope of norm $\log d$ at a chosen endpoint by separating that endpoint. The standard basis already saves
$\frac12\log(\sum b_a^2/d)-d^{-1}\sum\log|b_a|$.
For $(1,M,\ldots,M)$ and fixed $d$ the saving tends to infinity as $(\log M)/d$. In this diagonal case taking the exact matrix determinant additionally removes the constant $\frac12\log d$. In general (3) is a simultaneous comparison, not a claim of optimality on a single flattening.

For a period orbit with integral rational spanning generators of a rank $q$ evaluation space, no geometric slope hypothesis is needed for the single matrix test. Choose **any** independent $q$ orbit rows $w_j$. The all-prime log index of the generated module is at most $\sum\log\|w_j\|$ by the actual minor. In particular the dyadic orbit index is $k^{o(1)}$ whenever this sum is $o(\log k)$. A moving dyadic orbit need not admit small integral rational representatives. The hypothesis on rows is substantive.

## 3. Better normalized test directions for Artin orders

The following is conditional on precisely the analytic inputs in [CP104-A §3a](artin-and-periods.md), including ERH for the top field. Keep its nonnegative packets, group order $d$, unit-mass smooth envelope, frequency $\gamma$, centering and four phases. Let $\rho$ be a nontrivial unitary irreducible of degree $r$, character $\chi$. Replace $\chi(\tau)/r$ by any coefficient function $\psi$ in the complex linear span of the matrix entries of $\rho$, with $\|\psi\|_\infty\le1$. Put $m=d^{-1}\sum_\tau |\psi(\tau)|^2$.

**Claim.** The centered expression becomes
$$
                 E_T=-\frac{dm}{4r} n_\chi T^2+O(T).
 \tag{4}
$$
One may choose a fixed $\psi$ with
$$
 m\ge \max\left(\frac1r,\
       \frac1{r^2(1-(2d)^{-1/(r^2-1)})}\right)\quad(r>1).
 \tag{5}
$$
For $r=1$ use $m=1$. Thus the sufficient strict upper tolerance for $\liminf E_T/T^2$ improves by a factor at least $r$ from $d/(4r^3)$, while every packet remains nonnegative. At one frequency a single such direction suffices.

Indeed the class average of left translation by $c$ on the coefficient space acts by $\chi(c)/r$ with the argument convention $\tau\mapsto c\tau$ (take the inverse class for the opposite convention). This follows by averaging $\rho(c)$ over conjugation and taking traces. Hence
$d^{-1}\sum_\tau\mathbb E_c\psi(c\tau)\overline{\psi(\tau)}
=m\chi(c)/r$ on that class. Use the actual class at $c^j$ in the prime-power term. The phase average kills unwanted terms, so the proof of CP104-A §3a changes only by replacing $1/r^2$ by $m$. In particular the prime-square correction there is multiplied by the same ratio. The integrality of $n_\chi$ gives the tolerance.

One matrix entry has sup norm at most one and $m=1/r$ by Schur orthogonality. For the other choice equip the coefficient space of dimension $D=r^2$ with the uniform probability norm. Each point evaluation has squared norm $D$ by translation invariance and trace. On the complex unit sphere pick a uniform vector $f$. At a fixed group element,
$\Pr(|f|^2>D t)=(1-t)^{D-1}$ for $0\le t\le1$, by normalizing independent complex Gaussians and integrating the first squared exponential coordinate against the others. A union bound at $t=1-(2d)^{-1/(D-1)}$ leaves probability at least $1/2$ that the whole sup norm is at most $\sqrt{Dt}$. Scale down by that bound. The improvement in the tolerance is independent of the analytic comparison. It does not bound the centered expression for those profiles. A proof of the required numerical upper estimate is still missing.

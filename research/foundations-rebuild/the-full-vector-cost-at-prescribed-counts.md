# The full vector cost at prescribed counts

Persistent. [Original proof and provenance](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d49b66fda957c5b42c21422b89524c1c02d4aa96/research/foundations-rebuild/the-full-vector-cost-at-prescribed-counts.md).

**AP-007.24g.** The obstruction in [24f](a-strict-cost-for-transferring-arbitrary-vectors.md) persists on individual integral matrices with every maximal minor nonzero. All columns can be used equally often, and one can retain a single projection onto balanced row counts after an arbitrary invertible row operation. Even optimizing the displacement of the row in the entire plane leaves the same worst cost. We determine that cost at **every** fixed row rank.

This identifies the loss in using the price of the displaced tensor as the upper bound in [24d (7)](paying-for-the-information-at-each-end.md#4-paying-for-the-row). It makes no claim that the supporting linear form there attains that upper bound.

## 1. Statement

Use the geometric plane, unit vectors $u,\nu$, endpoints $a=-u/2,b=u/2$, and the excess $\sigma_m=\sigma_m(u,\nu)$ of [22j (4)](the-cost-of-sending-a-column-vector.md#3-the-test-at-a-distant-site). Fix $m\ge2$ and put $R=\log m$. For any $L>m$ set $k=m-1$ and take the integer matrix with columns
$$
      v_i=\big(1,(i^{L^j})_{0\le j<k}\big)^t,
                      \qquad 1\le i\le L .                             \tag{1}
$$
There are $k$ powers after the leading one. All maximal minors are nonzero. For $N$ divisible by $L$ put
$$
      Q_N=\sum_{\mathbf i\ {\rm of\ counts}\ (N/L,\ldots,N/L)}
            e_{\mathbf i}^a\otimes e_{\mathbf i}^b
                         \otimes (v_{i_1}\otimes\cdots\otimes v_{i_N})^z .
$$
We also allow a fixed invertible row operation on (1). After it, optionally project the last leg to **one** row count vector whose proportions tend to $(1/m,\ldots,1/m)$ as $N\to\infty$. Write $\widetilde Q_N$ for either choice and set
$$
   E_L(z)=\liminf_N\frac1N H(\widetilde Q_N;a,b,z)
                             -R z\cdot\nu-\log L+R/2 .
$$
The tensors are eventually nonzero. All tensor liminf and limsup statements for these prescribed uniform column counts use $N$ divisible by $L$.

**Theorem.** Uniformly in the row operation and choice above,
$$
  \boxed{\quad
     \sigma_m-O_m\big(L^{-1/(4k)}\log L\big)
           \ \le\ \inf_{z\in\mathbf R^2} E_L(z)\ \le\ \sigma_m .
  \quad}                                                               \tag{2}
$$
The same holds with a limsup. Thus the supremum of this optimized excess over $L$ is exactly $\sigma_m$. The upper bound applies to any list of $L$ nonzero vectors.

For (2) we need only interpolation, the covering by the grid in 22j, and ordinary price rules. In particular it does not depend on the matrix multiplication bound. Combining it with [24f (1)](a-strict-cost-for-transferring-arbitrary-vectors.md#1-statement) gives a positive excess of order $\log m$ when $|u\cdot\nu|\le1/5$, for all sufficiently large $m$ and then sufficiently large $L$.

**Arithmetic boundary.** Nonvanishing of every maximal minor over $\mathbf Q$ does not give a primitive matrix at every prime. Already for $m=3,L=10$ in (1), the first and third rows coincide modulo $11$, since $i^{10}\equiv1\pmod{11}$ for $1\le i\le10$. Thus the maximal minors are all divisible by $11$ in this example. This does not evaluate the joint prime loss.

## 2. At a fixed distance

Fix $t>0$ and use $z=t\nu$. First omit row projections. For a rational probability vector $\rho$ on $[L]$ let $F_t(\rho)$ be the limit of $N^{-1}H$ for counts $N\rho$, along multiples clearing the denominators. This limit exists by superadditivity. Projecting the first label to words with prescribed counts on two blocks gives the product of those count tensors. The same argument gives concavity. Writing $H_{\rm Sh}$ for entropy,
$$
                   F_t(\rho)\le H_{\rm Sh}(\rho)+c_m(t).              \tag{3}
$$
Indeed, begin with a shared word of the given counts and send one vector per slot. This proves the upper bound in (2) by letting $t\to\infty$ and also gives the finite-length upper bound with the log number of words in place of $NH_{\rm Sh}$.

For clarity, $F_t$ extends continuously to the closed simplex. For two rational laws of total variation distance $\eta$, keep their common subcounts at length $N$. The price for either list is at least that of these common counts, by appending fixed extra letters. It is at most that price plus
$$
                  W\log\left(\binom N{\eta N} L^{\eta N}\right),
      \qquad W=\tfrac12(1+|t\nu-a|+|t\nu-b|).
$$
To use the ordinary sum inequality without multiplicity, for each word choose one deletion pattern giving the common counts, for example the first in lexicographic order. In each pattern with fixed deleted letters, the assigned words are a restriction on the first leg of the common tensor with those letters inserted. Their inserted factors are simple. This proves the modulus $W(h(\eta)+\eta\log L)$ after division by $N$, with $h$ binary entropy.

For any nonempty subset $S\subset [L]$ put
$$
               Q(S)=\sum_{i\in S} e_i^a\otimes e_i^b\otimes v_i^z .
$$
Then
$$
         \max_{\operatorname{supp}\rho\subset S} F_t(\rho)
                              =H(Q(S);a,b,t\nu).                     \tag{4}
$$
One direction is restriction on powers. In the other direction split a power by counts. There are polynomially many terms and their rates are each bounded by the limit at their own rational proportions, by superadditivity. Here $t,L$ are fixed.

## 3. Interpolation on every large subset

Let $s=|S|$, $n=\lfloor s^{1/k}\rfloor-1$. When $n\ge1$ the tensor $Q(S)$ restricts to the box $S_{m,n}$ of [22j §1](the-cost-of-sending-a-column-vector.md#1-universal-vector-cost). In fact evaluate polynomials in $k$ variables at the points $(i,i^L,\ldots,i^{L^{k-1}})$ for $i\in S$. The monomials of multidegree at most $n$ in each variable have distinct exponents on this curve by base $L$ expansion. Their evaluation vectors are independent because $(n+1)^k\le s$. A real polynomial with $d$ nonzero monomials has at most $d-1$ distinct positive roots, by dividing out the lowest power and using Rolle's theorem inductively. This proves independence over the reals and hence over the algebraic closure for these rational matrices. It also proves the minor assertion for (1).

In the multiplication description of 22j, evaluate the input polynomial of multidegree at most $n-1$, multiply its values by the linear form read on each $v_i$, then interpolate the result of multidegree at most $n$. These are local maps at the two ends of $Q(S)$.

By 22j (2), (3) and (4), for some $\rho$ supported on $S$,
$$
 \begin{split}
        F_t(\rho)&\ge k\log n+c_m(t)
                  =\log s+c_m(t)-\epsilon_s,\\
        \log s-H_{\rm Sh}(\rho)&\le\epsilon_s,\qquad
        \epsilon_s=\log(s/n^k)=O_m(s^{-1/k}).
 \end{split}                                                         \tag{5}
$$
In particular $\rho$ is within $\sqrt{2\epsilon_s}$ in $\ell^1$ of the uniform law on $S$ by Pinsker's inequality. Both estimates are independent of $t$.

## 4. Exact uniform counts

Let $\pi$ be uniform on $[L]$. We prove
$$
     F_t(\pi)\ \ge\ \log L+c_m(t)-O_m\big(L^{-1/(4k)}\log L\big)
                    \quad\text{for all }t>0 .                       \tag{6}
$$
Choose a supporting affine upper bound of the concave function $F_t$ at the interior point $\pi$. With a sign choice and centering this reads
$$
                F_t(\pi)\ge F_t(\rho)+x\cdot\rho,\qquad
                  \sum_i x_i=0
$$
for all $\rho$.

The average of $x$ on any $m$ indices is at most $\log L$. In fact, for the uniform law on those indices, the columns are independent and the type tensor is a shared basis label at all three sites in suitable bases. Thus $F_t=WR$ there. Use (3) at $\pi$, $c_m(t)\le tR$ and $W\ge t$. In particular
$$
       \max x_i\le \frac{m(L-1)}{L-m}\log L .
$$
Indeed include a largest index and average over the other $m-1$ indices.

Delete the $\lfloor L^{1-1/(4k)}\rfloor$ smallest entries of $x$, leaving $S$ of size $s$. The average on $S$ is nonnegative, and, for large $L$,
$$
                     \max_{i\in S}|x_i|
                         =O_m\big(L^{1/(4k)}\log L\big).
$$
For the lower bound on $x_i$ use the zero sum and the fact that every deleted entry is at most $x_i$. Apply (5) on **this** subset. Its near-uniform law satisfies
$$
        x\cdot\rho\ge-\sqrt{2\epsilon_s}\,\max_{i\in S}|x_i|.
$$
Together with $\log(L/s)=O_m(L^{-1/(4k)})$ this proves (6) for large $L$. For bounded $L>m$ enlarge the constant, using the lower bound $WR$ at $\pi$ by concavity and averaging the uniform laws on $m$ indices.

To pass to an arbitrary fixed $z$ move the third leg from $z$ to $t\nu$ at cost at most $NR|z-t\nu|$. As $t-|z-t\nu|\to z\cdot\nu$, (6) proves the lower bound of (2) without row projection.

## 5. Keeping the row counts

Fix the row basis including any invertible row operation. First we verify a padding property in this basis. Every row law sufficiently close to uniform is attainable by a word of nonzero entries with uniform column counts, whenever all counts are integral. For $j$ rows with $1\le j<m$, at most $m-j$ columns vanish on the entire set of those rows, by independence of any $m$ columns. Their neighborhood therefore has column mass at least
$$
                         1-(m-j)/L>j/m .
$$
For the full set the mass is one. Apply Hall's matching theorem after repeating rows and columns according to counts. There is a fixed neighborhood of the uniform law valid for all row bases.

At large $t$ and a sufficiently large multiple $b'$ of $L$, choose a maximizing projection on row counts in the uniform column tensor of length $b'$ at $t\nu$. Its rate is at least $F_t(\pi)-1/t$ by the polynomial sum bound and convergence at fixed $t$. Write $\lambda$ for its row law. Its rate is at most
$$
                         \log L+tH_{\rm Sh}(\lambda).
$$
At zero the third site is on the segment, so the shared column label suffices to add its vector there for free, then one can project. Moving the projected third site costs at most $t$ times the log number of row words. Consequently $\lambda$ tends to uniform as $t\to\infty$ by (6) and $c_m(t)\ge(W-1)R$.

Move this projected tensor back to $z$. Its rate is at least
$$
                        F_t(\pi)-1/t-R|z-t\nu| .                     \tag{7}
$$
Fix $0<\gamma<1$. Choose $t$ so large that a deviation of $\lambda$ from uniform, even divided by $\gamma$, lies strictly inside the neighborhood just proved. In a long target word of length $N$ allot $\lfloor (1-\gamma)N/b'\rfloor$ blocks of length $b'$ to copies of this tensor. The remaining length is a multiple of $L$. Its required row proportions are in the padding neighborhood for large $N$ since the target proportions tend to uniform. Use a fixed nonzero word on the remainder.

This product is a restriction of the target projection. On the first site require uniform column counts in each block and the fixed suffix. At the third site require the chosen row counts in each block and the matching fixed suffix. The suffix has price zero. Thus the liminf rate at $z$ is at least $1-\gamma$ times (7). Send $t$ to infinity with $z,\gamma$ fixed, then $\gamma$ to zero. This proves (2) with the projection.

The same argument is uniform as target proportions approach uniform through successive limits. The block threshold in $t$ and the eventual neighborhood of target proportions may be chosen using only $m,L,\gamma$ and the unprojected rates.

## 6. The displacement estimate

In [24d (4)](paying-for-the-information-at-each-end.md#2-two-descriptions-of-a-column) take the segment calculation $q=u$, $s=\ell=1$, and both names equal to the column itself. For (1) the equal multiplicities $m/L$ are in the relative interior of the column basis polytope, since they are the average of all basis indicators. Here $C=\log L$, $A=(1+\Delta)/2$ and $\Delta=-u\cdot\nu$. With displacement $z-u/2$, translation to the midpoint changes the right side of that formula to exactly $E_L(z)$ in the liminf version without row projection.

One can equally retain the actual row projection of [24d §§3–4](paying-for-the-information-at-each-end.md#3-the-common-part-of-two-translations) on the displaced tensor. Its proportions tend to uniform in the indicated successive limits by the row entropy estimate there. Each conditional word factor at displacement is a nonzero vector at a site exposing its entire column sequence, so can be inserted or removed by a local map controlled by that sequence. These are geometric operations. Thus projecting the row before taking the displaced price gives the same conclusion (2).

**Scope.** This is a paper result on the value used to majorize a supporting linear form. The segment is a test of the estimate as a function of shape. We do not assert that a particular joint prime system forces that segment as the shape of [8g (2)](the-full-copying-gain-in-the-height-bound.md). A stronger estimate on the supporting form itself, or a gain elsewhere in the comparison, remains possible.

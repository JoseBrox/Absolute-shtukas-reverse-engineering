# SC4 — A sharp growth scale for interval-wide first differences

A function-field derivative respects the sum of an abc triple and loses at most one copy of each prime. What if one asks only for the corresponding congruences on an interval of integers? Already the weakest prime-square congruences force a low-degree polynomial. This remains true up to a small constant times $\sqrt L$ in the logarithm of the allowed size. The order of that threshold is optimal.

## 1. Three points and the transverse minimum

Let $a,b>0$ be coprime integers, $c=a+b$, $R=\operatorname{rad}(abc)$ and

$$
A=a/\operatorname{rad}(a),\qquad B=b/\operatorname{rad}(b),\qquad
 C=c/\operatorname{rad}(c).
$$

On exactly $\{0,a,c\}$ ask for an integer function $F$ satisfying

$$
\frac{m-n}{\operatorname{rad}(|m-n|)}\ \Big|\ F(m)-F(n)
 \qquad(m\ne n).
 \tag{1}
$$

Then $(u,v)=(F(a)-F(0),F(c)-F(a))$ belongs to the modified lattice

$$
\Lambda=\{(u,v)\in\mathbb Z^2:A\mid u,\ B\mid v,\ C\mid u+v\},\qquad
 \|(u,v)\|=\max(|u|/a,|v|/b).
$$

The converse holds with arbitrary $F(0)$. Adding $|u+v|/c$ to the maximum has no effect.

The diagonal $e=(a,b)$ is primitive and has norm one. The covolume in the scaled coordinates $u/a,v/b$ is $ABC/(ab)=c/R$, since the congruences are independent by pairwise coprimality. Complete $e$ to a basis. Its determinant gives

$$
(v/b-u/a)(\Lambda)=(c/R)\mathbb Z
$$

where the left side means the image under that linear functional. Thus if $m$ denotes the least norm of a vector independent of $e$,

$$
\frac c{2R}\le m\le\frac c{2R}+\frac12.
 \tag{2}
$$

Indeed the quotient norm modulo the real diagonal is half the absolute difference. Translate a generator modulo $\mathbb Z e$ to center the two coordinates within $1/2$ of the real optimum.

Nonaffinity of $F$ on the three points is precisely transversality. A transverse vector of norm at most $K R^\epsilon/2$ implies $c\le K R^{1+\epsilon}$. That height bound conversely gives $m\le(K R^\epsilon+1)/2$. The built-in vector $e$ supplies none of this information. We next test whether a small nonaffine $F$ can be supplied by an operator defined on a full interval.

## 2. Finite theorem

Fix integers $L\ge40,\ H\ge1$ and a set $\mathcal P$ of primes. Suppose $F:\{0,\ldots,L\}\to\mathbb Z$ satisfies $|F(n)|\le H$ and

$$
F(n+p^2)\equiv F(n)\pmod p
 \quad(p\in\mathcal P,\ 0\le n\le L-p^2).
 \tag{3}
$$

Set

$$
M=\lfloor L/20\rfloor,\quad S=2M,\quad
 h=\log(4L^2H),\qquad \Theta=\sum_{p\in\mathcal P,\ p^2\le M}\log p .
$$

**Theorem SC4.1.** If $\Theta>8h$, then $F$ is the restriction of a rational polynomial of degree $D<S$, with the zero function allowed. If $D\ge1$, then

$$
\left(\frac{\lfloor L/D\rfloor}{2}\right)^D\le H .
 \tag{4}
$$

The function and the omitted primes can change with $L$.

The proof uses a short integral shift relation. A direct bound on its $S$-th differences would cost $2^S$. We avoid that cost by comparing a Hankel minor with resultants of the squarefree factors of the **minimal** relation.

## 3. Multiplicities modulo primes

For a nonzero complex polynomial $Q=a\prod_i(T-\alpha_i)$ write $\mathcal M(Q)=|a|\prod_i\max(1,|\alpha_i|)$. This measure is multiplicative, at least one for nonzero integral polynomials, and at most the sum of absolute coefficients by the circular mean of $\log|Q|$. Conversely that sum is at most $2^{\deg Q}\mathcal M(Q)$.

**Lemma SC4.2.** Let $Q\in\mathbb Z[T]$ be primitive of degree $s\ge1$ with $Q(1)\ne0$. For a prime $p$ let $m_p(Q)$ be the multiplicity at $1$ after reduction modulo $p$. Then

$$
\sum_p m_p(Q)\log p\le s\log(2s)+2s\log\mathcal M(Q).
 \tag{5}
$$

**Proof.** First take a squarefree polynomial $V$ of degree $t\ge1$ satisfying the same conditions. The first unit of multiplicity costs at most $\log|V(1)|$ summed over primes. Further,

$$
(m_p(V)-1)_+\le v_p(\operatorname{Res}(V,V')).
$$

Indeed in the Sylvester map to the polynomials of degree at most $2t-2$, the image modulo $p$ consists of multiples of $(T-1)^{(m_p(V)-1)_+}$. The rank deficiency gives the valuation bound even when a leading coefficient disappears. The resultant is nonzero in characteristic zero. By the Vandermonde determinant and Hadamard,

$$
|\operatorname{Res}(V,V')|\le t^t\mathcal M(V)^{2t-1},
 \qquad |V(1)|\le2^t\mathcal M(V).
$$

For the first inequality use $|a|^{2t-1}\prod_{i<j}|\alpha_i-\alpha_j|^2$ and bound each Vandermonde row by $\sqrt t\max(1,|\alpha_i|)^{t-1}$. This proves (5) for $V$. In general, group the primitive irreducible factors of $Q$ into squarefree layers, with layer $j$ containing each factor of multiplicity at least $j$ once. All reduce to nonzero polynomials. Multiplicities add, the degrees sum to $s$, and each layer has measure at most $\mathcal M(Q)$. Summing proves (5). $\square$

## 4. Proof of the finite theorem

**A recurrence on a long central interval.** With $T$ the forward shift and $B_0=4SH$, use the $M$ rows

$$
(F(n),\ldots,F(n+S-1)),\quad 0\le n<M.
$$

The $(B_0+1)^S$ vectors with coordinates between $0$ and $B_0$ have at most $(2SB_0H+1)^M$ evaluation vectors, strictly fewer. Subtraction and removal of content give a nonzero primitive $P_0\in\mathbb Z[T]$ of degree less than $S$ with coefficients at most $B_0$ in absolute value, satisfying $G(n)=P_0(T)F(n)=0$ on those rows. This holds through $n=L-S+1$ by induction. At $n\ge M$, (3) gives $G(n)\equiv G(n-p^2)=0\bmod p$ at every prime in $\Theta$, and $|G(n)|\le SB_0H\le e^{2h}$.

Remove the initial zero coefficients and any trailing zeros in the list of length $S$. This gives a recurrence with nonzero end coefficients on a consecutive interval of at least $L-S+2$ terms, with every shift in that interval available. If it has order zero the terms there all vanish. Otherwise it extends those terms uniquely to a bi-infinite sequence over $\mathbb Q$. Use the zero sequence in the order-zero case. Let $P$ be its primitive minimal polynomial for the shift, of degree $r<S$, taking $P=1$ for the zero sequence. It divides $P_0$ by Euclidean division and Gauss's lemma. Therefore

$$
\log\mathcal M(P)\le\log(SB_0)\le h .
$$

**A rank comparison.** Write $P=(T-1)^d Q$ with $Q(1)\ne0$, $s=\deg Q=r-d$. For each prime in $\Theta$, (3) extends the data modulo $p$ to a $p^2$-periodic sequence. The recurrence $P$ holds on at least one full period since the central interval has length at least $L-S+2$ and $r<S$. It therefore holds everywhere modulo $p$. Taking the gcd with $T^{p^2}-1=(T-1)^{p^2}$ in characteristic $p$ shows that the sequence is killed by $(T-1)^{d+m_p(Q)}$, where $m_p(Q)=0$ for constant $Q$.

For $r>0$ form the $r\times r$ Hankel matrix of the first $2r-1$ central terms, with entries $F(n_0+i+j)$, $0\le i,j<r$. It has nonzero determinant. Otherwise a nonzero combination of the first $r$ shifts would vanish for $r$ consecutive arguments, hence everywhere by the recurrence in both directions. This contradicts minimality. The rank modulo $p$ is at most $d+m_p(Q)$. Each such prime contributes at least $s-m_p(Q)$ to the valuation of the determinant, whereas its absolute value is at most $(\sqrt r H)^r$. For $s>0$, (5) gives

$$
s\Theta\le r h +s\log(2s)+2s\log\mathcal M(Q)
          \le r h+3s h.
$$

Hence $5s<r$, so $4s<d$. In all cases $s\le d/4$.

**Removing the remaining factors.** If $d\ge1$, applying $Q(T)$ to the extended rational sequence produces a polynomial sequence of degree exactly $d-1$, by minimality and the elementary finite-difference criterion. At least $L-S+2-s$ consecutive values are integers bounded by $2^s e^h H$. If $d\ge2$, the $(d-1)$-st difference of step one on that interval is a nonzero integer. There is room for the same difference with step eight because $S\le L/10$. The latter equals $8^{d-1}$ times the former, so

$$
4^{d-1}\le 2^s e^h H .
$$

Using $s\le d/4$ and $h\ge\log(4\cdot40^2)$ gives $d\log2\le2h$, also true for $d=0,1$.

For each prime in $\Theta$ outside the divisors of $Q(1)$, the **whole** periodic sequence modulo $p$ is killed by $(T-1)^d$. Excluding these divisors costs at most
$\log|Q(1)|\le s\log2+\log\mathcal M(Q)\le3h/2$.
Every integer $(T-1)^d F(n)$ defined on the original interval has absolute value at most $2^dH\le e^{3h}$. The remaining primes force all these differences to vanish. For $d=0$ the function is zero. Otherwise Newton interpolation gives the polynomial of degree $D<d$. For $D\ge1$, its top difference of step one is a nonzero integer. Taking step $\lfloor L/D\rfloor$ and using the size bound $2^D H$ gives (4). $\square$

## 5. Sharpness and the derivative test

With all primes present, the prime number theorem gives $\Theta\sim\sqrt{L/20}$. The hypothesis holds for all large $L$ if $\log H\le c_0\sqrt L$ for any fixed $c_0<1/(8\sqrt{20})$. In this range the conclusion first gives $D=O(\sqrt L)$, and then (4) gives $D=O(\sqrt L/\log L)$. For the opposite bound on the growth scale, put $F(0)=\prod_{p^2\le L}p$ and $F(n)=0$ for $1\le n\le L$. All congruences (3) hold, $\log H\sim\sqrt L$, and no interpolating polynomial can have degree less than $L$. The exact transition constant is open.

In particular for $H=O(L^\gamma)$, fixed $\gamma\ge0$, (4) first gives $D=O(\log L)$, and then $D\le\lfloor\gamma\rfloor$ for all sufficiently large $L$. This allows omission of every prime divisor of an integer of size at most $L^A$ for any fixed $A$. More generally if $H=o(L^2)$ then $D\le1$ for all large $L$, since $D=2$ would force $H\ge(\lfloor L/2\rfloor/2)^2$. The growth exponent two cannot be included since $F(n)=n^2$ satisfies even (1).

Thus an interval-wide integral operator of subquadratic growth satisfying (3) is affine on the entire interval, even if it is chosen anew at each scale. It cannot provide a transverse vector in (2) for triples on that interval. A polynomially bounded sequence on all of $\mathbb N$ satisfying (3) globally must itself be a rational polynomial, since the low-degree restrictions agree on overlaps. None of these conclusions addresses (1) on an isolated triple. See [SC5](permutations.md) for variable labels and fields.

# The coefficients needed at the joins

**AP-007.25c.** The sufficient test
[25b (10)](passing-row-indices-along-a-chain.md#5-the-remaining-comparison)
is false. The identity matrix is already a counterexample. There
are also connected examples with three times as many columns as
rows, at the optimal real prices and with scalar real Gram matrix,
for **arbitrary** readings. The discrepancy in that test grows
like the logarithm of the rank per row.

The problem is in bounding the displacement by separate transmissions
between consecutive layers. We give a replacement which compares
the same scalar coefficients at two placements. It cancels the entire
spurious term for the identity and gives a uniform bound in terms of
the conditional entropy of the row given the column. The full mixed
determinant remains open.

## 1. How many column sequences can still occur?

Use [25b §§1–5](passing-row-indices-along-a-chain.md) with the same
nonzero restricted arrays $G_f$, $k$ layers, power $d$ of a projected
power $N$ per layer, rational column frequencies $\rho=\alpha/m$,
row frequencies $u$, and rates $I=H_{\rm Sh}(\rho)$, $R=\log m$.
Write $H$ for geometric price and use natural logs. Fix the integral
matrix $B$. For probabilities $v$ on its rows put
$$
 \gamma(v)=\max\{H_{\rm Sh}(i\mid j):
    i\sim\rho,\ j\sim v,\ \Pr(B_{ji}=0)=0\},\qquad
 \gamma=\gamma(\mathbf 1/m).
$$
Only feasible marginals will be used. The uniform row marginal
is feasible since a basis has a nonzero permutation term and
$\alpha$ is a mean of basis indicators. By compactness the maximum
is upper semicontinuous in feasible $v$. In particular
$$
    \gamma=I-R+\eta,\qquad
    \eta=\max H_{\rm Sh}(j\mid i)
             \ \le\ \sum_i\rho_i\log|\operatorname{supp} B_i|,      \tag{1}
$$
where the maximum uses the same constraints at uniform rows. Ignore
columns of zero probability.

In $G_f$ let $M_f$ count the possible lists of all column sequences
and the last row sequence, ignoring the words. Then
$$
                 \frac{\log M_f}{kdN}
                  \le \frac{R_N}k+\gamma(u)+o_N(1) .                \tag{2}
$$
The error is uniform in $d,k,f$. Start by choosing the last row.
Given a row of type $u$ on $N$ letters, the number of column words
of type $\rho$ giving nonzero entries is at most
$(N+1)^{ml}\exp(N\gamma(u))$ by splitting into joint counts. Apply
this in the $d$ blocks. The column determines the preceding row,
so continue down the chain.

Put $P=K+[-q,0]$, with $K$ the common copying body, $q$ its lower
chord as in 25b, $\ell=|q|$ and $\Delta=-q\cdot\nu$. The function
$H(E_tG_f)$ for the additional copies of the column tags is convex
in $t\ge0$. Its slope is at most $W(P)\log M_f$. Indeed in the
configuration of velocities alone the entire original list is at
zero. A common label on $P$ indexing the $M_f$ possibilities
produces the new copies and inserts the remaining conditional
vector at zero. Use convex homogeneity, or the slope at infinity.
Consequently every limiting curve of 25b satisfies
$$
                \mathcal A_k(t)\le t(1+\ell)(\gamma+R/k),
           \qquad
                \mathcal A'_+(0)\le (1+\ell)\gamma .                \tag{3}
$$

## 2. Failure of the separate estimate

For $B=I_m$, $m>1$, one has $I=R$ and $\gamma=0$. Thus
$\mathcal A$ vanishes identically since the curves are nondecreasing
from zero. In (10) of 25b the required slope is
$(\ell-|\Delta|)R/2>0$ whenever the horizontal span is positive.
In fact the whole list of columns in a chain is a function of its
terminal row. The original matrix comparison is exact by splitting
into the individual rows.

Here are two less degenerate tests.

* For any $m\ge3$ use the coordinate vectors and the two vectors
  $e_i+e_{i+1}, e_i-e_{i+1}$ on every edge of the cycle of length
  $m$. Use prices $1$ on the coordinate vectors and $1/2$ on the
  others. Then $B Z B^t=3I_m$, and every column has leverage
  $z_i B_i^t(B Z B^t)^{-1}B_i=1/3$. These are the optimal prices
  at $\alpha_i=1/3$ by differentiating the convex function of the
  log prices. This profile lies in the relative interior since
  every basis gets positive mass in Cauchy–Binet. The triples
  consisting of two adjacent coordinates and their sum or difference
  connect the entire column matroid. Here $I=R+\log3$ and
  $\gamma\le\log3+(2/3)\log2$.
* Even all maximal minors may be nonzero. Use $m$ coordinate
  vectors and the $c=\lfloor\sqrt m\rfloor$ columns
  $(1,x,\ldots,x^{m-1})^t$ for $c$ distinct positive integers $x$.
  Indeed every square minor of the latter array is nonzero, since
  a nonzero polynomial with $a$ nonzero terms has at most $a-1$
  distinct positive roots by Descartes' rule. Take the uniform
  relative interior profile $\alpha_i=m/(m+c)$. Then
  $\gamma\le\log(1+c/m)+cR/(m+c)=o(1)$.

In both families the upper bound (3) contradicts the required
$\ell(I-R)+(\ell-|\Delta|)R/2$ for all sufficiently large $m$.
This is uniform in the all-prime bodies. Indeed by
[24i (3)](a-fourier-test-for-the-common-derivative.md#1-statement),
with $b_0=\sqrt{\log2}$, the horizontal span is at least $1-b_0$
and $\ell\le b_0$. Thus
$$
       \frac{\ell-|\Delta|}2
        =\frac{\ell^2-\Delta^2}{2(\ell+|\Delta|)}
                  \ \ge\ \frac{(1-b_0)^2}{4b_0}>0.
$$
No coincidences of scores are needed. The estimates (2), (6)
and (9) in 25b remain valid.

## 3. A comparison on the same chain

Erase the word data from the *description* of $G_f$, keeping the
scalar product of its matrix entries once, with all the same
restrictions. In layer $a$ place the column at $(a-1)\nu$, and
put the last row at $k\nu$. Call this coefficient tensor $D_f$.
For $s>0$ dilate its positions by $s$ and repeat each column also
at displacement $-q$ from its dilated position. Call the result
$D_{f,s}$. Put
$$
      c_s(f)=\frac{H(D_{f,s})-sH(D_f)}{kdN},\qquad
      A_f(t)=\frac{H(E_tG_f)}{kdN}-\frac{H(T^0)}N ,
$$
where $T^0$ is the original power projected to the given column
counts. One has
$$
             0\le c_s(f)\le\ell\,\frac{\log M_f}{kdN}.                \tag{4}
$$
Erasure gives the first inequality and the common label argument
of §1 the second. The quantity is nonincreasing in $s$, by
subadditivity of the homogeneous geometric price in positions,
adding an increment with both copies at the original position.

Define the convex functions
$$
            B_{k,s}(t)=\sup_{d,f}\big(A_f(t)-t c_s(f)\big).           \tag{5}
$$
They need not be nondecreasing in $t$. They have a common Lipschitz
bound by (4), (2) and the tag bound of 25b. Use any cluster
$\mathcal B_s$ in the same limits as $\mathcal A$ in 25b, including
$k\to\infty$ last and keeping $s>0$ fixed. In particular
$\mathcal B_s(0)=0$. For fixed $s$ every such curve gives
$$
 \boxed{\quad
     \Lambda\ \le\ \frac1m\sum_j\log (B Z B^t)_{jj}
                -\rho\cdot\log z-\mathcal B'_{s,+}(0).\quad}         \tag{6}
$$
Here $\Lambda$ is the twice weighted sum of expected prime
conjugate differences per row for any finite prime set, as in
[25b §5](passing-row-indices-along-a-chain.md#5-the-remaining-comparison).
Thus slopes approaching zero from below, or positive slopes,
suffice for the sharp comparison if available for the matrices
used in the determinant-one row optimization. One may take
$s$ arbitrarily large **after** the indicated limits. There is
no interchange of an infimum in $s$ with the word limit.

**Proof.** In the supporting form calculation of
[25b §4](passing-row-indices-along-a-chain.md#4-a-geometric-estimate-on-the-chain)
one can replace (7) there by
$$
             F=\frac{H(D_f)}{kdN}+o_h(1)                             \tag{7}
$$
for **every** nonzero graph. To see it, vary the spacing of
the anchors to $h/2,h,3h/2$, retaining the last row one spacing
beyond the last anchor and each word hub at height $h$ above its
own anchor. When all the cloud legs return to their respective
anchors, the tensor is the coefficient tensor at this spacing times
the independent word wires. Indeed the column sequence there can
insert or erase all the readings, and the restrictions involve
just the column and row sequences. Its normalized price is
$hL$ plus the spacing times $H(D_f)/(kdN)$. Transport to and
from the actual positions costs a bounded amount per slot at
the fixed word format and $t$, independently of the heights,
$d$ and $f$. Both secants give (7).

In the displacement at spacing $s$, the price on the right side
of the supporting inequality is now exactly $H(D_{f,s})/(kdN)$.
Each conditional word vector can be inserted or removed at the
point carrying its column. Removal uses a linear functional taking
the conditional vector to one, chosen separately on each exposed
column. Thus in the notation of 25b
$$
                   p\cdot q\ge -c_s(f)-o_h(1).
$$
This takes the place of the estimate (8) there. In particular
we do not transmit the row separately on each edge. The partial
tag derivative is at least $A_f(t)/t$ by the same backward secant
since $A_f(0)\le0$. Completing the word copies now gives
$$
             \frac{g_{E_tG_f}(K)}{kdN}
                    \ge L+\frac{A_f(t)}t-c_s(f)-o(1).
$$
Choose a graph within $\epsilon$ of (5). In the prime loss
comparison use $A_f(t)\ge B_{k,s}(t)-\epsilon$ by (4). Inserting
the displayed estimate in the proof of 25b (9) gives that inequality
with $\mathcal A_k(t)$ replaced by the corresponding limit of
$B_{k,s}(t)$ and the term $\ell I-\theta_kR$ omitted. Indeed
the normalized norm bound is unchanged, and the total extra
error before taking limits is at most
$(D_{\mathcal P}+1/t)\epsilon$. The same inner polygons containing
the two contacts work since (4) uses only $q$. Send $k$ to infinity
and then $t$ to zero to obtain (6).

For $B=I_m$ the two terms in (5) both tend to zero in the chain
limit, in the sense that $\mathcal B_s=0$ by (3), (4) and the
lower bound on $\mathcal A_k$ in 25b. In general (1)–(4) and
25b (2) imply
$$
         \mathcal B_s(t)
           \ \ge\ t\big((D(P)-\ell)(I-R)-\ell\eta\big).
                                                                    \tag{8}
$$
Here $D(P)\ge\ell$ is the lower support integral in 25b. A
nonnegative slope is still to be proved or disproved. The next
section gives the arithmetic bound from (8) even with optimal
real row changes.

## 4. A bound by the choice of a row

For each rational row basis compute $\eta$ in (1) with the
support in that basis. Put $\eta_*=\inf\eta$ over these bases.
For $C_B(\alpha)$ the optimized real log determinant of
[24d §1](paying-for-the-information-at-each-end.md#1-conditional-entropy-criterion),
one has
$$
      \boxed{\quad \Lambda-\frac{C_B(\alpha)}m
        \ \le\ \ell\eta_*-(D(P)-\ell)(I-R).\quad}                    \tag{9}
$$
In particular if every column uses at most $c$ basis vectors in
some common basis, the error is at most $\ell\log c$ per row.
The basis for this support estimate is free, even when it is
very far from a real orthogonal basis. The inequality extends to
every profile by upper semicontinuity of the support bound and
the boundary argument in 24d.

Here is a direct proof that permits both optimizations. Use
[24d (4)](paying-for-the-information-at-each-end.md#2-two-descriptions-of-a-column)
with **both** names the entire column. Translate the two input
positions to $-q/2,q/2$ and place the last leg at $s\nu$. This
bounds the left side of (9) by
$$
       \limsup_N N^{-1}H(Q_N)-sR-\ell I+\ell R/2
                                   -(D(P)-\ell)(I-R),               \tag{10}
$$
where $Q_N$ has the two column copies of type $\rho$ and the
product vector of the indicated columns at the last leg.
The price of $Q_N$ is invariant under **any** invertible common
row change. Choose one and work in that basis.

Project the last leg to a row type $u$ maximizing geometric
price. At fixed $s$ this costs $o_N(1)$ per slot. The number of
active pairs of sequences is bounded by
$$
          (N+1)^{ml}\exp\big(N(H_{\rm Sh}(u)+\gamma(u))\big).
$$
Begin with this joint label at the two input sites. Copy just
the row sequence to the last leg. Supply its scalar coefficient
at one input and forget the row at both inputs. Thus for
$W_s=(\ell+|s\nu+q/2|+|s\nu-q/2|)/2$ the normalized price is at
most
$$
               \ell\gamma(u)+ W_s H_{\rm Sh}(u)+o_N(1).
$$
In this construction all the terms of a vector are still summed.
Use $W_s=s+\ell/2+o_s(1)$ and send $s$ to infinity after $N$.
The maximum of the bound after subtracting $sR$ has upper limit
at most $\ell\gamma+\ell R/2$. Indeed any maximizing sequence
must tend to uniform rows by the strict entropy maximum and
boundedness of $\gamma(u)$, and one uses upper semicontinuity
there. Inserting this in (10) gives (9).

The same estimate applies on disjoint powers with arbitrary
rational row bases of the power by
[24t (4)](permuting-products-in-the-mixed-determinant.md#2-a-product-identity-at-prescribed-counts).
The real optimized value per row on the product profile is
additive. At relative interior profiles use the real optimizer
of each factor, whose leverage scores are the prescribed
multiplicities. Product prices give the product leverages and
therefore optimize even among all prices. Existence follows
by the log-sum formula over bases, coercive on the span of basis
differences at a relative interior mean. Boundary values follow
by continuity. Thus $\eta_*$ in (9) may be replaced by the
infimum over $a\ge1$ of $1/a$ times the corresponding optimized
conditional entropy in a row basis of $B^{\otimes a}$ at the
product profile.

## 5. Exactly when the row entropy can disappear

We compute the vanishing locus of this last regularized quantity.
This is a finite linear algebra assertion over any field. Write
$\eta_*(B,\alpha)$ for the minimum of the maximum conditional
entropy in (1) over row bases. It is a minimum since only finitely
many supports are possible. In products of matrices take product
profiles and write just $\eta_*(B\otimes C)$ when they are understood.
Independent coordinate indices in the marginal are prescribed.
Row bases in the optimization can be arbitrary, including those
which do not split over the factors.

**Theorem.** For any nonempty rank $m$ and any profile $\alpha$ in
the column basis polytope,
$$
     \inf_{a\ge1}\frac1a\eta_*(B^{\otimes a},\alpha^{\otimes a})=0
                                                                    \tag{11}
$$
if and only if the matroid of the smallest face containing $\alpha$
is a direct sum of rank-one matroids and loops. Here its bases are
the bases with indicators on that face. In this case the quantity
is already zero before taking powers.

There is an exact formula for a factor with $m+1$ columns. Put
$b_i=1-\alpha_i$ and $h(x)=-x\log x-(1-x)\log(1-x)$, with the
usual zero convention. Then
$$
 \begin{split}
 \eta_*(B,\alpha)
       &=\frac{\sum_i h(b_i)-\max_i h(b_i)}m
                                  -H_{\rm Sh}(\rho)+\log m,\\
 \eta_*(B\otimes C)&=\eta_*(B)+\eta_*(C)
                      \qquad\text{for every second factor }C.        \tag{12}
 \end{split}
$$
For example a circuit of $m+1$ columns at the uniform profile
costs $\log m/(m+1)$ even after regularization. Here the sharp
arithmetic comparison itself is known by
[22g](raising-the-endpoints-of-arbitrary-word-frames.md).
Consequently compressing the supports in (9) is a genuinely
stronger demand than the arithmetic comparison.

### Allocating a row basis

Use the equivalent quantity
$\gamma_*=\eta_*+H_{\rm Sh}(\rho)-\log m$, with the maximum now
on $H_{\rm Sh}(i\mid j)$. For any two factors the product row
basis gives subadditivity. Indeed, condition each column coordinate
on just its own row coordinate to bound the joint conditional
entropy above. Each resulting coupling has the prescribed marginals
and support for that factor.

For a lower bound let $C$ have rank $n$. An arbitrary row basis
of the product is a basis $x_j$ of the dual tensor product,
$j=1,\ldots,mn$. For every column $B_i$ contract $x_j$ against it,
obtaining a row vector $y_{ji}$ on the space of $C$. For any
set $S$ of rows let $r_i(S)$ denote the rank of the vectors
$y_{ji}$ for $j\in S$. Then
$$
                   |S|\le\sum_i\alpha_i r_i(S).                     \tag{13}
$$
Indeed evaluation on any basis of columns of $B$ is injective on
the span of the $x_j$ in $S$. Average over such bases.

There exist numbers $p_{ji}\ge0$ summing to one in each row,
such that for each $\alpha_i>0$ the vector
$(p_{ji}/\alpha_i)_j$ is a mean of basis indicators for the
$y_{ji}$, with zero weights for $\alpha_i=0$. To see this,
test the sum of the scaled basis polytopes against any linear
functional on the rows. Sort its weights in decreasing order.
Greedy bases attain the ranks of all prefixes simultaneously for
each $i$. Use (13) on those prefixes and equality on the full
set. Summation by parts shows that the support function dominates
the pairing with the all-ones vector. Separation proves the
claim. In particular
$$
                    0\le p_{ji}\le\alpha_i.                          \tag{14}
$$

Choose a uniform row $j$ and then $i$ with these conditional
probabilities. The column $i$ has the required marginal $\rho$.
Conditional on $i$ the row is a mixture of uniform distributions
on the indicated bases. On each basis use a maximizing coupling
with the column of $C$, in that row basis of $C$. Its column law
is the prescribed one regardless of $i$ or the basis, and all
entries used in the product are nonzero. Conditioning additionally
on the chosen basis can only lower entropy. Thus in this arbitrary
row basis we have attained conditional entropy of the product
column given its row of at least
$$
              \frac1{mn}\sum_j H_{\rm Sh}(p_{j\bullet})
                                           +\gamma_*(C).             \tag{15}
$$
This argument retains linear independence in the second factor.
A matching on the support of the first factor alone would not
justify (15).

### One relation among the columns

Assume now that $B$ has $m+1$ columns, so $\sum b_i=1$. If some
$b_i=1$, the active columns form a basis, and the result follows
from (15) and the product upper bound. Otherwise choose $p$ with
$h(b_p)$ maximal and $b_p>0$. Put
$$
       \lambda_p=h(b_p),\qquad
       \lambda_i=\frac{h(b_i)-b_i\lambda_p}{1-b_i}\quad(i\ne p).
$$
All $\lambda_i\le\lambda_p$. On the probability simplex with
caps $\alpha_i=1-b_i$ one has
$$
                         H_{\rm Sh}(v)\ge\sum_i\lambda_i v_i .
$$
Indeed the vertices have a full cap $1-b_i$ and the remaining
mass $b_i$ at a single other entry, allowing a zero remainder.
Two caps already sum to at least one, and at most one entry
can be strictly between zero and its cap at a vertex. The bound
at each vertex follows from the displayed choices, and concavity
suffices. By (14) the first term of (15) is therefore at least
$$
              \frac1m\sum_i\alpha_i\lambda_i
                     =\frac1m\sum_{i\ne p}h(b_i).
$$
For the matching upper bound on the single factor take the
columns other than $p$ as a basis. This is possible since the
mass of bases omitting $p$ is $b_p>0$. In these coordinates the
noncentral active columns force their own row, and column $p$
fills the remainders. The entropy of the column given the row
is precisely the displayed value. This proves both formulas
in (12), using (15) with a trivial second factor as well.

### All faces

Expose the smallest face containing $\alpha$ by a weight on the
columns. Group columns by decreasing weight and in each group
take their images modulo the span of earlier groups. The bases
on the face are exactly the unions of bases of these quotient
lists. This follows by requiring maximal rank at every strict
weight drop. In particular each group has total multiplicity
equal to its quotient rank.

If each quotient list is a union of independent directions with
parallel copies and zero columns, choose row coordinates adapted
to this flag of spans and these directions. In any allowed
coupling each group of columns must use just its own rows. Indeed
columns in each prefix can use only its rows and the total masses
agree. Within a group the row is then determined. This proves
vanishing, including on powers by subadditivity.

Otherwise some quotient list has a minimally dependent set of
$r+1$ columns with $r\ge2$. Extend its span to a basis of that
quotient by other columns, and fix bases in the other groups.
Using any $r$ of the $r+1$ columns gives a basis of the original
matrix on the face. The average $\alpha^0$ of these $r+1$ choices
has $m+1$ active columns, with multiplicity $r/(r+1)$ on the
chosen set and one on the rest. By (12) the cost is
$$
                  \eta_*(B,\alpha^0)=\frac{r\log r}{m(r+1)}.
$$
Since $\alpha$ is relatively interior in this face, it is a
mixture with some weight $\theta>0$ on $\alpha^0$ and the rest
on basis indicators. Expand the product mixture independently
in each factor. For each term ignore all inactive columns. The
conditional entropy in **any** row basis can attain at least
the number of $\alpha^0$ factors times the last displayed cost,
by (12). A basis factor costs zero and can be put last.
Mix the couplings. The row stays uniform and the column law
is the required product law. Concavity of conditional entropy
gives
$$
      \frac1a\eta_*(B^{\otimes a},\alpha^{\otimes a})
                          \ge \theta\,\frac{r\log r}{m(r+1)}
                  \qquad(a\ge1).
$$
This proves (11).

**Scope.** These are paper proofs. The counterexamples concern
only the separate charge in 25b (10). The chain comparison (6)
retains the scalar coefficients as well as their support. The
vanishing criterion explains why the support estimate alone
cannot settle its sign in general.

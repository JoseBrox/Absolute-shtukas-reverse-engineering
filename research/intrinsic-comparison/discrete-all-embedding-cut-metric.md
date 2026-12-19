# All-conjugate discrete minima on the placed monic lanes

This is a different declared metric from the [single-place quotient](real-quotients-on-literal-cuts.md).
On the six actual typed pairs give each physical coordinate of weight
$k=4,5$ the squared norm $\sum_\sigma |\sigma(x/U^k)|^2$, across all
embeddings of $\mathbb Q(\zeta_{15},U)$, $U^7=6$. Write $u=6^{1/7}$,
$w_k=u^{-2k}$, and $O=\mathbb Z[\zeta_{15}]$. Each root above each
embedding of $O$ has modulus $u$. In fact the two fields have degrees
8 and 7 (the latter by Eisenstein at 2); the compositum degree
is divisible by both and at most 56. This is an all-embedding
Hermitian sum, not a fixed-conjugation field trace on the nonreal
compositum. Count each placed
coordinate once, or all chart incidences for a common factor of eight.
The cut is any nonempty literal bit cut imposing at least one bit.
The prescribed physical values on its observed pairs are
$x_i=6n_i$ with $n_i\in\mathbb Z$.

## Exact scalar retract for both E and F

Summing the seven roots above any embedding of $O$ makes the seven
lanes $U^j O$ mutually orthogonal, with relative squared weights
$7u^{2j}$. The monic ideals $I_k=U^kT$ and the correction ideals
$J_4=2I_8+I_{11}$, $J_5=2I_{10}+I_{12}$ are direct sums by these lanes.
Hence zeroing all nonconstant lanes leaves the prescribed data and
the constraints unchanged on lane zero, and strictly reduces the
cost whenever such a lane was nonzero. On the constant lane the
physical coordinate ideals are $6O$, and both correction ideals are
$36O$. After scaling coordinates by 6, the $E$ totals are equal in
$O$; the $F$ totals agree modulo $6O$. This second rule is the
restriction to the constant lane of the actual
[marked product algebra](unsplit-long-residue-repair.md), not allowance
for independent unconstrained totals.

To show all minima lie over the scalar integers, write each coefficient
in the basis $\zeta_3^i\zeta_5^j$, $0\le i<2$, $0\le j<4$,
and extend the coefficient array by a zero last row and column.
The cyclotomic trace quadratic form is the sum of squares of all mixed
differences
$$a_{ij}-a_{i'j}-a_{ij'}+a_{i'j'}\qquad (i<i',\ j<j').$$
Indeed the single-prime trace Gram is $pI-\mathbf1\mathbf1^\top$,
the sum of outer products of pair differences, and the embeddings
for the coprime prime orders are independent. Eight mixed differences
send a rational integer $a$ to $a$ (both pairs include index zero);
the other differences send it to zero. Each of the eight integral
linear maps preserves both equality and congruence modulo 6, so
taking the corresponding scalar arrays gives eight admissible
integer fills of the same observations. Their individual energies
bound the cyclotomic minimum below by eight times the scalar
one, and a scalar minimizer achieves equality. At equality all
remaining mixed differences vanish. Taking row pairs $(1,2)$
and column pairs $(j,4)$ forces row 1 to vanish, and taking row
pair $(0,2)$ and column pairs $(j,4)$ with $j>0$ kills the
nonconstant entries in row 0. Thus **every** optimizer is scalar,
including ties. The overall squared-norm factor from scalar to
original slot coordinates is $6^2\cdot7\cdot8$.

## The exact minima

Let $A=\sum_{\mathrm{obs}} w_i n_i^2$, $M=\sum_{\mathrm{obs}}w_i n_i$,
$W=\sum_{\mathrm{hidden}}w_i$ and $C=\sum_i w_i=3(w_4+w_5)$. Here
the hidden index set is made of whole untouched pairs, not the
omitted partners of visible words. If $b$ is the scalar common
total in $E$, its observed partners are $b-n_i$. Every wholly
unobserved pair splits $b$ as evenly as two integers can, with both
orders allowed. Its minimal squared coordinate cost is
$(b^2+\mathbf1_{b\ {\rm odd}})/2$. The scalar $E$ optimum therefore
minimizes
$$
 2A-2Mb+(C-W/2)b^2+(W/2)\mathbf1_{b\ {\rm odd}}
$$
over integers $b$. Compare the nearest even and odd integers to
$\beta=M/(C-W/2)$, including ties. Between neighboring even and
odd integers the change from even to odd occurs at distance
$3/(3+m)$ from the even integer, where $m$ is the number of
kept physical words (both typed copies per word); this is
$3/4,3/5,1/2$ for $m=1,2,3$.

For $F$, minimize over the six possible total residues $r$.
On a touched pair add to $A$ the weight times the square of a
nearest representative of $r-n_i$ modulo 6. On each untouched pair
choose a least-absolute-value representative $v$ of $r$ and add
$w_i(v^2+\mathbf1_{v\ {\rm odd}})/2$. Both nearest representatives
and the two orders of an odd split are legitimate ties. The smallest
of the six energies is the exact scalar cost. Neither formula is a
generic lattice optimization result; both concern the specified placed
cut family and declared trace norm.

For every such mask and nonzero data the ratio of squared minima
$E/F$ is at most 2: $F\ge A$, and $E\le2A$ by choosing $b=0$.
Equality holds precisely if the $F$ zero fill respects the common
residue and $|M|\le C/2$. For the latter, compare $b=0$ to $b=\pm1$;
for $|b|\ge2$ the quadratic increase already dominates the linear
term. The $F$ condition says that all observed $n_i$ agree modulo 6
(and agree with zero if any pair is untouched). Every mask admits an
unbounded equality family: on one retained word take
$n_{\rm short}=6j$ and $n_{\rm long}=-6\operatorname{round}(u^2j)$
and zero on the other observations. Then $|M|\le3w_5<C/2$ and all
residues vanish. The optimizing $E$ total is uniquely zero and
$F$ gives the unique zero fill. The exact norm ratio there is
$\sqrt2$, on every named mask, not just for a single fixture.

## All seven monic lanes

More generally, all prescribed values may lie in $A_0=\mathbb Z[U]$,
with the original ideal constraints. The cyclotomic mixed-difference
argument applies separately to each lane, with the same conclusion
that **all** minimizing fills are $A_0$-valued. The physical coefficient
steps for lanes $j=0,\ldots,6$ in the actual ideals are
$$
\begin{array}{c|rrrrrrr}
 I_4&6&6&6&6&1&1&1\\
 I_5&6&6&6&6&6&1&1\\
 I_7&6&6&6&6&6&6&6\\
 J_4&36&12&12&12&6&6&6\\
 J_5&36&36&36&12&12&6&6 .
\end{array}
$$
Indeed $I_\ell$ has step $6^{\lceil(\ell-j)/7\rceil}$ in the
displayed range, and the sum of two coefficient ideals takes the gcd.
The scalar squared energy of lane $j$ has factor $56u^{2j-2k}$
for a coordinate of weight $k$. Let $L_k$ be its $I_k$ step and
$D_k$ its $J_k$ step. For $E$ the common lane total is $B=6b$.
A whole untouched pair has least cost in its two slot values
$(B^2+L_k^2\mathbf1_{B/L_k\ {\rm odd}})/2$; a touched pair
completes by $B-x_i$. Thus one again compares the two nearest integers
of each parity class to the unconstrained center for $b$; only
untouched pairs with $L_k=6$ contribute a parity penalty.

For $F$, let the lane's common reference be $6b$ and enumerate
$b$ modulo $\operatorname{lcm}(D_4/6,D_5/6)$, at most six.
A touched pair chooses an omitted value nearest zero in
$6b-x_i+D_k\mathbb Z$. An untouched pair chooses a least-absolute-value
total $v\equiv6b\pmod{D_k}$ and splits in $L_k\mathbb Z$
at minimum cost $(v^2+L_k^2\mathbf1_{v/L_k\ {\rm odd}})/2$.
Choosing the least total is valid: parity is fixed if $D_k/L_k$
is even, and in the remaining step case the residue is zero and
zero total is optimal. Sum the minima in the independent lanes.
The ratio bound $E/F\le2$ persists on all these data, since the
same visible lower bound and common zero-total upper bound apply.
The constant-lane equality families show it stays sharp for each mask.

## The carried mask is essential

The genuine site return $(23)$ preserves the weights and permutes
the marked slots, so it remains isometric for all the minima above
when it moves the observation mask with it. For a fixed-mask foil
use the old site-3 positive mask (abd) and the long anti-pair
$30(b-e)$, zero elsewhere, before return. In constant-lane units
the only nonzero observation is 5 on long b. The $E$ total is
uniquely 1 because its ordinary nearest-integer center is
$5/[3(1+u^2)]$ between $1/2$ and $3/2$. When its optimal lift is
transported but site 3 is held fixed, the new visible sum is
$2(1+u^2)-5$ in units of $w_5$: new b receives 1 in both
weights and d receives 1 in short and $-4$ in long. This target
fibre has unique optimum total zero, not the transported total one.
In $F$ the source's unique minimizing residue is zero (any nonzero
residue charges all five zero observations); its omitted long e
is $+1$. Returning the optimal lift with the fixed old mask
now sees only long d at 1. Its fresh minimum again has residue zero
and fills long c at $-1$, whereas the transported lift has long c
at 5. Thus the fixed-mask transport can be strictly suboptimal
within its own target fibre in either model. Multiplying back by
6 gives the physical slots.

[Exact reproduction](../../computations/check_discrete_literal_metric.py) checks the corresponding finite identities and placed controls.

[Lean verifies the cyclotomic difference Gram and axis rigidity](../../computations/formal/cp381/GramMixedRigidity.lean) on the coefficient grid. The embedding and ideal identifications are the separate written proofs.

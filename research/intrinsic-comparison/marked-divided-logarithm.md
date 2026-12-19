# The nonlinear divided logarithm and its marked receiver width

On the seven neutral rows of the [fixed divided read](native-divided-w-read-and-ordinary-repair.md),
with the [explicit degree transfers](neutral-divided-degree-operation.md),
we ask for a varying-input logarithm through degree six. The
positive result preserves a fixed word cue. Natural transport
through all old additive word arrows is a separate, negative result.

## Integral polynomial and scalar-only circuit

Let $w=\sum_{j=1}^6d_j s^{[j]}$, write $L=\log(1+w)$, and
work in the truncated divided algebra over $A=\mathbb Z[\eta,1/5]$.
For a monomial $\prod_i d_i^{a_i}$ of weight $n=\sum i a_i$ and
size $k=\sum a_i>0$, the coefficient of $L_n$ is
$$
 (-1)^{k-1}(k-1)!\frac{n!}{\prod_i(i!)^{a_i}a_i!}.
$$
The last ratio counts set partitions, so this is integral. Analogous
unsigned counts give the integral exponential; the universal
characteristic-zero inverse identities then hold after every
base change. Independently
$$
 L_n=d_n-\sum_{j=1}^{n-1}\binom{n-1}{j}d_jL_{n-j}
$$
by $(1+w)L'=w'$. A unit row successor and old scalar arithmetic
give this triangular circuit on the same marked rows.

Now allow only same-row scalar additions, multiplication and
constants, selectors, and canonical upward transfers $i\to n$
with scalar $\binom ni$. No lowering or new mixed transports.
For each monomial its available coefficient ideal on row $n$
is the gcd of its unit input when present, all earlier ideals
multiplied by their transfer coefficient, and products of ideals
for proper monomial splits on row $n$. An allowed extra unit link
replaces its binomial by 1. Induction on circuits proves the lower
bound; construction and Bezout combinations give the gcd.
The [full small enumeration](../../computations/check_marked_divided_logarithm.py)
finds exactly five deficient terms over $A$:
$$
 -d_1^2\ (L_2),\quad 2d_1^3\ (L_3),\quad
 -6d_1^4,\ -3d_2^2\ (L_4),\quad -10d_3^2\ (L_6).
$$
The second is a triadic defect; the other four are dyadic.
For order at least two the global minimum is the unique unit link
$3\to4$, and no extra link is needed at 3. For the full pointed
input there are exactly two minimum sets of three:
$\{1\to2,3\to4,1\to3\}$ or
$\{1\to2,3\to4,2\to3\}$. This minimum concerns only the stated
scalar circuit, not arbitrary marked Witt curves.

## Marked single-letter reads repair all five gaps

Use the old [big-Witt curve law](../../manuscript/65-witt-frobenius.md)
on the marked curve $H_x=(1-xt)^{-1}$ for the varying scalar $x$.
An already allowed weighted transfer $b=\binom ni$ sends this
actual curve to $H_x^b$, whose $k$th scalar observation is
$h_k=\binom{b+k-1}{k}x^k$. For the four direct gaps the following
integer identities hold on that marked curve:
$$
 \begin{array}{c|c|c}
 b&\text{read}&\text{target}\\
 2&h_2-h_1^2&-x^2\\
 3&6h_1^3-16h_3&2x^3\\
 6&-3h_1^2+5h_2&-3x^2\\
 20&-10h_1^2+19h_2&-10x^2
 \end{array}
$$
For $-6d_1^4$, square the first result locally at row 2 and
use the existing scalar transfer $2\to4$ with factor 6 and
a minus sign. Thus weight three suffices through formal degree
six, with no new unweighted cross-row link in the marked Witt
receiver. These are higher Witt-series coefficients read as
scalars on the genuine received curve; they neither identify
series weight with degree nor hold for an arbitrary unmarked lift.

At 3, every incoming canonical transfer to row 3 is a cube.
In characteristic 3 its image through Witt weight two is
constant 1 for every integral input curve. With intrinsic row-3
input zero, varying $d_1$ cannot yield $2d_1^3$ through that
width. This shows weight three is sharp in the literal cutoff
model, which does not allow fetching an excluded higher
coefficient. At 2, the scalar failure already forces weight
two, and the dyadic identities use only that width. For order
at least two weight two suffices globally and weight one at 3.
The benchmark does not derive the nonlinear Schanuel pivot
from geometry.

## Why old additive word transport cannot be used unchanged

For a degree-independent linear word matrix $T$, commute
$T$ with the pointwise logarithm on all order-at-least-two
inputs. The mixed terms $-10d_2d_3$ and $-15d_2d_4$ force
both 10 and 15 times $T(ab)-T(a)T(b)$ to vanish (subtract
the pure $d_2$ cubic in the second comparison). Since 5 is
a unit, $T$ must be multiplicative, and the integral formula
shows this suffices. For a finite word matrix this says its
entries in each output row are pairwise orthogonal idempotents.
Over a local coefficient ring these are partial coordinate rows.

Actual CP-274 pure word selectors have this property. CP-360
merging and the signed CP-291 middle map do not. Place one
degree-2 mark on one word and a degree-4 (respectively
degree-3) mark on the other: the missing mixed term is
a unit in degree 6 modulo 2 (respectively degree 5 modulo 3).
These are the first failure degrees for order-at-least-two
inputs. The unique changed input map that keeps a given
linear $T$ on logarithmic reads is
$$
 \widehat w=\exp(T\log(1+w))-1,qquad
 (1+\widehat w)_i=\prod_j(1+w_j)^{T_{ij}}
$$
for the old integer word matrices. Integral divided log and
exp prove uniqueness and composition, with negative exponents
permitted by nilpotence. This is a new multiplicative endpoint
arrow, not the inherited additive merge, even though a
zero-one port agrees on one active word cue.

The [exact checker](../../computations/check_marked_divided_logarithm.py)
tests scalar circuit ideals, marked powers, recurrence and
the finite word failures.

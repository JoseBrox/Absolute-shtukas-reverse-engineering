# Slot multiplication does not commute with marked pasting

On the [placed setwise arithmetic atlas](all-setwise-marked-compression.md)
we test coordinatewise scalar multiplication on the physical middle-word
slots. This is the ordinary product of slot functions in the old
coefficient ring. It is not assumed to be a previously transported
weighted tensor product or a product of the fractional reciprocal
covectors. Even this declared operation distinguishes generating
the smallest algebra locally from generating it after global
pasting. The exact difference persists in the physical images
at 2 and 3.

## The exact product envelopes

Use the old monic order $T=\mathbb Z[\zeta_{15}][U]/(U^7-6)$,
a $T$-algebra $R$, and image ideals $I_k=U^kR$. Use stationary
physical order separately on every marked pair and weight. A chart
section consists of two pairs $(x,B-x)$ at weights 4 and 5,
with independent $x\in I_k$ and a shared $B\in I_7$.
The global literal equalizer has six such marked pairs and one
common $B$. Consider nonunital $R$-subalgebras of the physical
slot-function rings, and put
$$
 J_k=2I_{2k}+I_{k+7},\quad k=4,5.
$$
Here $J_5\subset J_4\subset I_7$. On a pair the product of
$(x,B-x)$ and $(y,C-y)$ has first coordinate $xy$ and total
$$
 2xy-By-Cx+BC\in J_k.
$$
Both generators of the correction ideal occur independently.
The signed pair $s=U^k(1,-1)$ supported on this pair (and zero
on the other marked pairs) belongs to the old space.
Then $s^2-U^ks=2U^{2k}(0,1)$, while multiplying by the old
overflow $U^7$ on the second slots gives
$-U^{k+7}(0,1)$ on this pair only. These constructions work in
one chart or on the global sections. The two generated
directions stay within the stated ideals under further
multiplication by the product-total formula. Hence linear
and quadratic terms already generate the full envelopes.

At one chart the resulting totals $B_4,B_5\in I_7$ are exactly
those with $B_4-B_5\in J_4$. If we paste these enlarged local
algebras on the old physical overlaps, all six totals must be
congruent modulo $J_4$: the short–long incidence graph is
$K_{3,3}$ minus the pair-name matching, and is connected.
Call this algebra $G_R$. By contrast, the algebra $F_R$ generated
by the original global sections requires one $B\in I_7$ with
each total $B_k$ congruent to it modulo its own $J_k$.
The first coordinates remain independent $I_k$ in both.
Thus $F_R\subseteq G_R$ and
$$
 G_R/F_R\simeq(J_4/J_5)^2
$$
as an $R$-module, by comparing the other two long totals to
one long reference. This describes the quotient as modules,
not an assertion that $F_R$ is an ideal of $G_R$.

The order of operations does commute **at each single homogeneous
degree**. For $n\ge2$, the $R$-span of products of exactly $n$
old sections has, independently on each marked pair, image
$$
 I_{nk}(1,(-1)^n)+I_{(n-1)k+7}(0,1).
$$
The products of only signed pair generators and the products
with $n-1$ signed factors and one overflow give the two
generators; all other terms lie in those smaller-support
directions. The same description holds for products in a
single chart, and those descriptions glue to the same module.
It is the mixing of the linear source with higher degrees
that permits different long totals under local generation.

## Exact finite boundary and the old reciprocal witness

In the actual monic order at $p=2$, $3$ is a unit and
$(J_4,J_5)=(I_{11},I_{12})$; at $p=3$, $2$ is a unit and
$(J_4,J_5)=(I_8,I_{10})$. At good primes $U$ is a unit and
the two algebras coincide. At integer depth one at both bad
primes, all four of these powers vanish. At every higher
depth the one-copy quotient has length one coefficient layer
at 2, two at 3. This follows directly by shifting the seven
monic Apéry slots with wrap $U^7=6$, not by making a
normalization or cancelling $U$ in a finite ring.

A sharply differing global assignment puts just the long $cd$
total on its old second word $d$, all other totals and first
coordinates zero. Use $U^{11}$ at 2 or $2U^8$ at 3. This
assignment is in $G_R$ but not $F_R$ when that class is
nonzero. On the existing long $cd$ charts `0132` and `0231`
the marked word $d$ is in old slot $11$ with the
$(Q_1,A_1)$ reciprocal at $U^{-5}$. Its integral signed
read up to the old choice of orientation is $U^6$ or $2U^3$.
At finite depth use its typed class modulo $\operatorname{Ann}(U^5)$
and the image of the globally generated correction ideal;
scaling the old reciprocal back by $U^5$ detects the stated
physical quotient class. This comparison does not transport
an unmarked number in place of the old reciprocal row.

## The effect on fixed bit pasting

For the [fixed bit masks](literal-bit-pasting-on-setwise-cover.md),
each individual mask sees at most one word of every pair.
The drop images are unchanged. Let $c_0$ count the
complementary pairs completed by the union of such compatible
patches. After requiring local lifts into the **generated**
chart algebras, the exposed totals lie in $I_7$ and are
congruent modulo $J_4$ along the old graph
$K_{c_0,c_0}$ minus the diagonal matching.
Thus the obstruction to matching $G_R$ is $I_7/J_4$
for $c_0=1,2$ and zero otherwise.

The obstruction to matching $F_R$ instead is:
$$
\begin{array}{c|c}
 c_0 & \text{exact module of missing conditions}\\
 \hline
 0&0\\
 1&I_7/J_4\\
 2&I_7/J_5\\
 3&(J_4/J_5)^2 .
\end{array}
$$
In the two-pair case, each short total is already tied to the
other pair's long total modulo $J_4$. Imposing congruence of the
two long totals modulo $J_5$ then enforces all the remaining
conditions, and their difference takes every value of $I_7$.
In fact the exact sequence through $I_7/J_4$ is not split
over the bad-prime monic image for $h\ge2$. If
$J_4=I_{7+a}$ and $J_5=I_{7+b}$ for $0<a<b$, the class of
$U^7$ in $I_7/J_4$ is killed by $U^a$. Every lift to
$I_7/J_5$ has its $U^a$-multiple equal to $U^{7+a}$ modulo
$I_{7+a+1}$, which remains nonzero. Abstractly tensoring the
integral quotient at bad-prime depth one can retain classes;
both physical ideals are already zero there. This is a
physical-image calculation, not exactness of tensor on the
quotient. All unexposed pair totals can be chosen to be the
reference once the relevant conditions hold.
For the named joint singleton $d$, strict support now gives
$J_4\oplus J_4$ in $G_R$ but $J_4\oplus J_5$ in $F_R$;
its direct drop still gives $I_4\oplus I_5$ in either.
So this actual strict cut can see the one-copy long gap even
though the drop cannot.

## Two additional boundary checks

Adjoining a unit **explicitly** to both algebra constructions changes
the answer. The local unit coefficient $r$ must agree with the
long first coordinate modulo $I_5$, with the short first
coordinate modulo $I_4$, and leave the long total in $2r+I_7$.
Thus after gluing all first coordinates agree modulo $I_4$,
all totals agree modulo $J_4$, and each long pair satisfies
$B_5-2x_5\in I_7+2I_5$. One *global* unit coefficient instead
requires that long first coordinates agree modulo $I_5$ and
long totals modulo $J_5$. Their extra difference class is
$$
 D_u=(I_4\cap ((I_7+2I_5):2))/I_5=3(I_4/I_5).
$$
Indeed, after subtracting a suitable $y\in I_5$ use
$x-y=3(x-y)-2(x-y)$ and $2(x-y)\in I_7$; conversely
$6I_4\subset I_7$. Relative to one long reference, the unital
quotient is $D_u^2\oplus(J_4/J_5)^2$: the two types of differences
have independent representatives in $3I_4$ and $J_4$.
A single long anti-pair with first coordinate $3U^4$ gives a
new dyadic class already at depth one (choose local scalar
$3U^4$ in each incident chart). Its old long reciprocal is
the fractional $3U^{-1}$ over the localized integral order,
not an intrinsic finite long-mark value. This witness is not
a class in the original nonunital calculation.

The old [supported mixed read](three-matching-labelled-triangle.md)
$Q_{N,0}$ is an ambient coordinate copy on the selected row:
it carries $U^4(c-d)$ to $g=-U^4(d+f)$ and its typed square to
$g^2=U^8(d+f)$. It is not an endomorphism even of the
minimal nonunital chart envelope, since $f$ is long and
$-U^4$ need not lie in $I_5$. The old $(Q_{N,0},A_1)$
short reciprocal read on $d$ sends $g$ to $-1$ and $g^2$ to
$U^4$, not to $1$. More generally the induced product on an
unsigned normalized class in $R/\operatorname{Ann}(U^k)$
is $a\star b=U^kab$, not ordinary scalar multiplication.
The old sign is kept on signed rows. Thus ambient word copies
and literal drops respect the declared slot operation, while
the ordinary normalized reciprocals do not.

The [exact checker](../../computations/check_slot_product_pasting.py)
tests the product generators, finite masks, and named marked
witnesses. The result is a scoped operation-and-pasting test
on the named arithmetic atlas, not a reconstruction of an
external tensor multiplication law.

**Lean verification.** The [companion files](../../computations/formal/cp373)
check the local product-ideal identity and fixed-factor realization,
the additive long-total quotient, the unital colon and two-bit
congruence, and the first finite mask profiles. See the [replay
instructions](../../computations/formal/README.md) for precise
scope. The identification with the physical chart and the rest of
the finite controls retain the written proof and exact checker above.

**Additional Lean check.** The [Lean nonsplitting certificate](../../computations/formal/cp373/MarkedPastingNonsplit.lean) verifies the generic module obstruction and the two corresponding truncated-polynomial examples. The identification with the actual physical marked quotients remains the argument above.

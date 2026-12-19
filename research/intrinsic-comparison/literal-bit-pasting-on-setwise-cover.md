# Which literal bit cuts paste on the setwise cover?

On the [24-state setwise atlas](all-setwise-marked-compression.md),
every individual fixed bit drop has enough information to make its
own compatible sections. Two such cuts can agree on their
intersection, and each chart can admit a local lift of their
union, without a common global lift. The exact obstruction is one
copy of the old $U^7$ image, and its presence is determined by
how many complementary word pairs the union completes.

## The fixed literal mask theorem

Write the six middle words in lexicographic order $a,b,c,d,e,f$.
The complementary pairs are $af,be,cd$. Work in any
$T$-algebra $R$ for the old monic order
$T=\mathbb Z[\zeta_{15}][U]/(U^7-6)$ and use physical images
$I_k=U^kR$. At each chart there are two different complementary
pairs, one short ($k=4$) and one long ($k=5$), with physical
values $(x,B-x)$ at either port and one common $B\in I_7$.
All $(\text{short pair},\text{long pair})$ of different pair
names occur. Each pair and weight has its own marked $K_{4,4}$
overlap component.

A fixed literal bit prescription is a coordinate drop on the
word rail, not a fold of distinct words. A nontrivial prescription
keeps at most one word of every complementary pair, hence its
drop image has an independent value in $I_k$ for each of the
words it keeps on a component. Compatible patch data for a
collection of these prescriptions are simply independent
retained values on the union of their words, agreeing whenever
they refer to the same word **and** marked component.
Assume first that all those data lift locally to the **uncut**
source on each chart. A completed pair's total on either weight
must then lie in $I_7$, and the totals for two completed pairs
must agree whenever they occur together in a chart. These conditions
are also sufficient locally: choose the chart total and fill
the other word of an incomplete pair by $B-x$, or choose any
first coordinate if the pair is unobserved.

Let $c_0$ count the complementary pairs completed by the union.
The graph of local constraints on the completed totals has
$c_0$ short and $c_0$ long vertices, edges precisely between
different pair names. It is $K_{c_0,c_0}$ with the diagonal
matching removed. If $c_0=0$ there is no condition on $B$;
if $c_0=3$ this graph is connected. In either case all locally
liftable data paste. For $c_0=1$ the two vertices are isolated,
and for $c_0=2$ there are two separate edges. In either case
the exact additional obstruction is $I_7$, the difference of the
two component totals. Each value is independently realizable
by putting the total on just one exposed word per pair and
weight. Once all exposed totals agree, fill every missing
complement by $B-x$ and take arbitrary first coordinates on the
unobserved pairs. These constructions use no division, and
give the same local-to-global classification for arbitrary
fixed coordinate masks **on locally union-liftable patches**.
For an actual one-pair witness, take site-0 plus and site-3 minus,
so only `cd` is completed. Different totals on its short and long
versions force different totals on the two sides of the central
chart `0312`; its opposite neighbors `0213` and `0132` prescribe
those two distinct values. If a constituent mask already retains both words of a pair,
it can impose its own pair-sum conditions before that local test.

Without imposing any local union-lift test, for nontrivial bit
prescriptions the full patch quotient when $c_0\ge1$ is
$(I_4^{c_0}\oplus I_5^{c_0})/\operatorname{diag} I_7$:
the exposed sums are arbitrary, and all other coordinates
can be lifted as soon as these sums are compatible. With no
completed pair this quotient vanishes.

## Two actual positives, and the missing reciprocal word

For the fixed plus flags at sites 0 and 3, the masks are
$def$ and $abd$, with joint word $d$. Each single drop equalizer
is $I_4^3\oplus I_5^3$, while the joint is $I_4\oplus I_5$.
The full equalizer maps split onto each of these. The two
compatible patches together have space $I_4^5\oplus I_5^5$,
and the full equalizer embeds, with cokernel
$I_4^2\oplus I_5\oplus(I_5/I_7)$. Indeed the only missing word
is $c$; the four exposed sums on $af,be$ must agree in $I_7$.
Choosing one long total as the reference splits the three
differences from its class modulo $I_7$.

For a sharp locally liftable patch, take the total $B_0=U^7$
on short $af$ and long $be$, and $B_1=0$ on long $af$ and short
$be$. Put the nonzero readings on $a,b$ respectively and keep
$d=0$ on both components. The short $cd$ pointwise arrow
`0123 -> 0213` therefore forces different local lifts at the
missing $c$, in old slot $01$ on both ends. The old
$(Q_1,A_0)$ reciprocal read gives the difference $U^3$
over the integral order. On the long arrow `0132 -> 0231`
the missing $c$ lies in slot $00$; the old $(Q_0,A_0)$
read gives $-U^2$. Over a finite quotient use the per-exponent
class modulo $\operatorname{Ann}(U^k)$, or scale its own mark
back by $U^k$ to compare the physical difference $\pm U^7$.
The witness first appears at integer depth two at both 2 and
3, and depth one at good primes. It uses old matching
receiver tags on pointwise arrows, not a comparison of
anonymous surviving words.

Strict support is a different operation. A strict single-bit
section has both retained values equal to the old $B\in I_7$;
a strict joint section is zero. For these two flags, glue the
strict single-bit sections first and then drop the second bit
to obtain diagonal $I_7$ in the two marked copies of $d$.
If instead one first performs both local operations, strict
then drop, and only then glues, the image is $I_7^2$.
Drop then strict inside the projected chart gives $I_4\oplus I_5$.
Thus the two successive discrepancies are $I_7$ and
$(I_4/I_7)\oplus(I_5/I_7)$; the latter has three short and
two long slots per coefficient lane at the bad primes.
This does not change the literal commutation of two pure
coordinate drops, nor that of two true support intersections.

## Transported masks are a separately typed test

Transporting the two marked bits with the site permutation
keeps the old slots $10,11$ and $00,10$, respectively.
Against the site arrows rather than stationary physical words,
their joint sees only short slot $10$. The union completes all
three **long** slot pairs and none of the short ones. The
locally liftable exposed totals can consequently vary
independently in $I_7$, and enforcing one global total gives
obstruction $I_7^2$. On the reversing arrow `0123 -> 1302`
the joint surviving $d$ is carried to $c$; it is not the same
literal $d$ on the stationary cut. If instead comparing fixed
literal coordinates after zero filling the transported drops,
a reversing edge has disjoint single-word supports; its
stationary equality test is a different diagram.
No new physical identification or weight-one anchor is used.

The [exact checker](../../computations/check_literal_bit_pasting.py)
builds the actual oriented states, old reciprocal slots, and all
unions of retained physical words; it tests both witnessed
obstructions in the original finite monic orders.

**Additional Lean check.** The [Lean finite mask certificate](../../computations/formal/cp372/MaskUnion.lean) checks the chart incidences and all 64 union component counts. It does not formalize the arithmetic lifts or reciprocal marks.

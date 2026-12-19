# The long-residue repair of the marked slot algebra

The [marked atlas](all-setwise-marked-compression.md) has two different
[nonunital product envelopes](slot-product-and-marked-pasting.md).
Generating within the charts and then gluing gives more than
generating from the global sections. The exact missing information
is the old long total modulo its own correction ideal. It can be
carried on the actual short overlaps without splitting the coarse
arithmetic quotient. A smaller relative label is available **when
the entire short pair is still read**, but not from a single
visible word.

## The repair on the actual arrows

Work over the original monic order
$T=\mathbb Z[\zeta_{15}][U]/(U^7-6)$ and its coefficient images.
Use the physical ideals $I_k=U^kR$ and
$J_4=2I_8+I_{11}$, $J_5=2I_{10}+I_{12}$. Put
$$
 C=I_7/J_5,qquad D=I_7/J_4,qquad K=J_4/J_5,
 qquad \pi:C\longrightarrow D.
$$
Write $G$ for the locally generated then glued algebra and $F$
for the nonunital algebra generated from the original global sections.
At a chart, write its marked short pair as $v$ and its long
total as $B_5$. Keep the literal short pair and add the read
$\ell=[B_5]_{J_5}$ on its short incidence. Its coarse value
$\pi\ell=[\sum v]_{J_4}$ is already ensured by the local closure.
The long arrows already compare the entire long pair and thus
its $\ell$; no extra comparison is needed there.

After contracting the unchanged long overlaps, the short
arrows compare all three unordered pairs of the long labels
$af,be,cd$. For example:
- `0123 -> 0213` shares short $cd$ and compares long $be,af$.
- `0312 -> 0132` shares short $be$ and compares long $af,cd$.
- `0231 -> 0321` shares short $af$ and compares long $cd,be$.

Two of these comparisons forming a spanning tree suffice.
For any selected short comparisons with $c_0$ connected
components on those three long labels, the remaining defect over
$F$ is exactly $K^{c_0-1}$. On an element of $G$ the three
absolute tags already have one common $D$ class. Choose a long
reference in each component and subtract; arbitrary independent
$K$-differences are realized by long totals in $J_4$ with the
short totals zero. When $K\ne0$, one comparison is not enough.
The three pair classes are permuted transitively by the
physical site changes, so an invariant selection **of those
pair classes** needs all three. More finely, the actual **undirected**
short comparisons split under physical site permutations into two
pointwise orbits of size 12 and one reversing orbit of size 24.
Each orbit contains all three long-pair classes, so 12 is the
minimum size of a nonempty invariant actual arrow subset in this
undirected policy. This is not a claim about a fixed directed
orientation or about nonuniform endpoint alphabets. On a
setwise reversal the physical words and the raw row slots
can switch, but the long total and the weight type are unchanged. Every resulting intermediate equality\ncondition cuts out a nonunital subalgebra: the product of any\ntwo sections of $G$ is already in $F$, since every product\npair total lies in its own $J_k$.

The read is on the incident long pair, not the sum of two
unmatched short receivers. To use the old long reciprocals,
take their two matched marks at weight 5 with both physical
signs restored, scale by $U^5$, and add. Equivalently compare
their correctly normalized classes modulo $\operatorname{Ann}(U^5)$
and the image of $J_5$. There is no division in a finite
coefficient ring and no identification of different literal
words. Under coefficient restriction send the physical ideals
and their quotients to the corresponding physical images.
Abstract tensor reduction can retain a ghost at bad-prime
integer depth one, where $I_7$ itself is already zero.

## Absolute and relative reads have different minima

In the actual monic bad-prime integer depths $h\ge2$, multiplication
by $U^7$ identifies $C$ with
$(O/pO)[U]/U^b$ as a module, and $D$ with its quotient of length
$a$, where $(a,b)=(4,5)$ at 2 and $(1,3)$ at 3. Here
$O=\mathbb Z[\zeta_{15}]$; its mod-$p$ coefficient ring is
not assumed to be a field. In particular the tail $K$ is
essential as an $R$-submodule of $C$: take the lowest nonzero
slot of any nonzero vector, and multiply by the power of $U$
that puts that coefficient in the last slot. It remains
nonzero even with coefficient nilpotents. Thus a standalone
$R$-linear label of the long value, factoring through $C$ and
separating every coarse fibre, must be injective on the
**whole** $C$. Its image size is at least $|C|$. The full
absolute read above attains that bound. The smaller arbitrary
conditional alphabet on a fixed coarse fibre has size $|K|$,
but identifying each such fibre with $K$ requires choices of
origins and does not give a linear splitting of $\pi$.

There is a canonical smaller relative read when the actual
short pair is retained:
$$
 \delta=\ell-[\sum v]_{J_5}\ in K.
$$
Comparison on an old short arrow already makes the two
physical short totals equal, so comparison of $\delta$
is equivalent to comparison of $\ell$. This attains $|K|$
labels without choosing an origin in $C\to D$: the full
short total provides that origin on the pullback.
In particular the marked short receiver has a natural
linear section $v\mapsto(v,[\sum v]_{J_5})$ over the full
short pair. It does not split $C\to D$.

For the declared nonunital product, the receiver is closed:
$(v,\ell)(v',\ell')=(vv',0)$ on the absolute tag, since
every long product total lies in $J_5$. In the relative
coordinate the output is $-[\sum(vv')]_{J_5}\in K$.
The additive section just described does **not** make this
an ordinary independent product of the short pair and a tail.

In fact no $R$-linear multiplicative section of projection to
the full short pair exists at bad-prime integer depth $h\ge2$.
Write its putative tag as $\alpha(x)+\beta(B)$ for
$v=(x,B-x)$; then $\alpha$ lands in $K$ and $\beta$ lifts
the coarse class of $B$. Put $s=(U^4,-U^4)$ and $o=(0,U^7)$.
At 2, $so=-U^4o$ forces $-U^4\beta(U^7)=0$, which is
impossible since its leading slot is $-U^{11}$ modulo $J_5$.
At 3, $s^2=U^4s+2Uo$ forces
$U^4\alpha(U^4)+2U\beta(U^7)=0$. The first term vanishes
because $K$ is killed by $U^2$, and the second has nonzero
leading slot $2U^8$ modulo $I_9$, hence modulo $J_5$.
These are the named scalar-slot products, not a purported
obstruction for every native tensor operation. At bad-prime
depth one and at good primes, $C,D,K$ vanish.

## What the two fixed masks can and cannot retain

For the fixed cuts `def` and `abd` of the
[bit-pasting example](literal-bit-pasting-on-setwise-cover.md),
their union recovers both long totals $af,be$, but not the
long $cd$ total (it sees only $d$ on that pair).
In a selection of short comparisons, the exposed totals are
required to agree modulo $J_5$ exactly when $af$ and $be$
are connected by that selection; a path through the hidden
$cd$ counts. The remaining hidden long lifting freedom is
$J_4$ if $cd$ is isolated, and $J_5$ if it is connected to
an exposed label. The hidden short direction is \(J_4\) in
both cases. One visible comparison can therefore remove the
exposed discrepancy without removing the hidden one. If cuts
explicitly retain the absolute tag on **all inherited**
interfaces (including a tag-only edge when word rows are dropped),
a family with a common tag and local union lifts pastes: prescribe
one lift of that tag in $I_7$, keep the exposed words, and fill
their complements to the stipulated long residue and short coarse
residue. This is a declared retention policy, not the ordinary
literal cut which forgets the invisible edges. Put a sharp
element of $J_4\setminus J_5$ on
$c$ in the long $cd$ component, with $d$ and all the other
readings zero, to see it. This statement concerns the
existing fixed masks; it does not pretend a literal drop
recovers a deliberately omitted word.

Nor does a single kept short word supply the reference for
$\delta$. On `0312 -> 0132`, the site-0 plus mask keeps
only $e$ on short $be$. Set $e=0$ at both ends, and let
the source short and long totals both be zero and the target
short and long totals both be an element of $J_4\setminus J_5$.
The relative tags are equal, and the surviving short words
match, but the absolute long residues differ. The full short
pair would have exposed the loss of reference.
The same issue appears on locally liftable two-cut patches, not
just on chosen endpoint lifts. Take \(j=U^{11}+2U^8\), set the
long \(af\) total to \(j\) on \(f\) and short \(be\) to \(j\)
on \(b\), keep the other exposed sums and \(d\) zero.
Every local old chart can set short total equal to its incident
long total (fill the missing \(c\)); all relative labels and
coarse \(D\) classes agree after the missing coordinate is
dropped. The exposed long \(af,be\) totals nevertheless differ
in \(C\) at either bad prime from depth two onward. No universal
linear splitter or transport of private weighted or real
metrics is assumed.

The [exact checker](../../computations/check_unsplit_long_residue_repair.py)
tests the actual short arrows, their graph and the finite
monic, masked and multiplicative witnesses.

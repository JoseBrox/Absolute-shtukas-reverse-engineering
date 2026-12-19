# Real quotient norms on the placed literal cuts

The [placed equalizer](stationary-slot-operator-algebra.md) has six typed pairs
(cd, af, be at weights $k=4,5$). A full pair has values $(x,B-x)$ in
$I_k=U^kA$ and shares $B\in I_7=6A$, where $A=\mathbb Z[U]/(U^7-6)$.
The arithmetic tests also hold for $T=\mathbb Z[\zeta_{15}][U]/(U^7-6)$.

## Exact quotient and correct transport

Use $u=6^{1/7}>0$, $d_i=u^{-k_i}$, and the declared squared norm
$\sum_i d_i^2(|x_i|^2+|B-x_i|^2)$, Euclidean in the signed normalized
reciprocal coordinates. Counting all 24 chart incidences instead multiplies
this squared norm by eight. This is a chosen single-place metric, not an
inherited adelic metric. For cyclotomic coefficients use a fixed complex
embedding and the Hermitian form with $U$ still at the positive root; the
cyclotomic order itself has no real embedding.

For sites 0, 1, 2, 3 the positive masks are def, bcf, ace, abd. A nonempty
bit prescription imposing at least one bit keeps at most one word per
complementary pair, in both types or neither. Let $S$ be the observed typed
pairs, $y_i=d_i x_i$, $C=\sum_i d_i^2$ and
$C_S=(C+\sum_{i\in S}d_i^2)/2$. At fixed $B$, untouched pairs
optimally split as $(B/2,B/2)$. Completing the square gives the unique
optimal total and the squared quotient norm:
$$
 B_S=\frac{\langle d_S,y\rangle}{C_S},\qquad
 q_S(y)^2=2\|y\|^2-\frac{|\langle d_S,y\rangle|^2}{C_S}.
$$
The remaining norm excess at a prescribed $B$, after balancing untouched
pairs, is $C_S|B-B_S|^2$. If the mask keeps $m=1,2,3$ physical words,
the sharp squared ratios to the visible Euclidean norm are $6/(3+m)$ and
$2$, on the line $d_S$ and its orthogonal complement. Nested quotients
compose exactly: for a further cut $P\subset S$ the optimal newly hidden
coordinates in the $S$-quotient are $d_iB_P/2$ for $i\in S\setminus P$,
since $2C_S-\|d_{S\setminus P}\|^2=2C_P$. The optimal full lift of
those completed data is the direct lift of the smaller cut.

Compression is not zero fill. If a pair is untouched, zero fill forces
$B=0$ and each visible value to vanish. If all pairs are touched, zero
fill exists exactly when all visible physical values equal one another.
In the real scalar extension of the generated $F$, unlike $E$, the
correction ideals span the scalar field and zero fill is optimal. It need
not lift in $F$: one long visible value 6 with other visible values zero
would demand a difference of long totals $6\notin J_5$; the same test
with $U^{12}$ instead does lift in $F$.

The [ordered return](two-views-on-the-marked-return.md) $(23)$ permutes
pairs within weights and carries the site-3 positive mask to the site-2
positive mask. It is an isometry of the carried quotient. If one holds
site 3 fixed, take only $x_b=6$ on long be with $B=0$ and partner
$x_e=-6$. The optimizer has total $2/(1+u^2)$. Reapplying that same
fixed mask after the return sees $x_d=-6$ on long cd, giving the opposite
optimal total. Transporting the original lift instead preserves its total.
There is also no simultaneous conjugate interpretation: for one long
visible value $U^5$, the conjugate of $U^5/[3(1+U^2)]$ has denominator
$3(1+\sigma(U)^2)$, whereas the separate Hermitian optimizer at that
conjugate has denominator $3(1+u^2)$.

## Exact integral attainment

Let $C_0=U\sum_{k_i=4}a_i+\sum_{k_i=5}a_i$ on observed indices, where
$x_i=U^{k_i}a_i$. The optimum wants
$$B_S=\frac{2U^5 C_0}{(3+m)(1+U^2)}.$$
It is integral precisely when $B_S\in I_7$ and, for $m<3$, the
unobserved half belongs to $I_5\subset I_4$. Each observed pair then
completes by subtraction. For $m=3$ this is
$C_0\in 3U^2(1+U^2)A$. For $m<3$ it is
$C_0\in (3+m)(1+U^2)(3,U^2)A$, because the half must lie in
$I_5\cap3A=U^5(3,U^2)A$. The colon follows from the annihilator of
$U^5$ in the monic quotient modulo 3; it applies over the cyclotomic
coefficients as well, without any reducedness assumption.

At 2 the required $U$-ideal exponents for $m=1,2,3$ are $14,0,2$;
at 3 they are $2,2,9$. At 5 the extra test is divisibility by 5 only
for $m=2$. At 37 every nonempty mask requires $C_0(-6)\equiv0$
modulo 37: indeed $A/(1+U^2)\simeq\mathbb Z/37$ by $U^7=-U$
in that quotient. There are no other local tests. Replacing the visible 6 by 18 in the preceding return example gives total
$6/(1+u^2)$, which isolates 37. The least positive integer uniformly scaling
each mask's observations to make the optimal lift integral is,
respectively, **444, 555, 666**. To see sharpness, $C_0$ ranges over
$A$ using one long visible coordinate; the local tests on an integer
then impose exactly these multiples by the monic basis
($U^j$-ideal membership of an integer requires the corresponding
$\lceil j/7\rceil$ depth at 2 or 3).

The admissible integral optimizers do not form a presheaf of cut data.
On site-0 positive (def) put $U^5$ on long e and $-U^5$ on long d,
zero elsewhere among the observations. Then $C_0=0$ and the optimum
is integral. Intersect with site-3 negative (ef): now $C_0=1$, the
size-two cut fails at 3, 5 and 37. The larger optimizer restricts to
an ordinary fill, but need not minimize on the smaller fibre.

Every integral cut has an integral fill, e.g. choose $B=0$. The real
quotient is the infimum over these fills even when not attained: $A$ and
its nonzero principal ideals are dense in the chosen real place, since
$\mathbb Z+u\mathbb Z$ is dense. Approximate the real total in $I_7$,
and one member of each untouched pair in its own ideal; the other is
their difference from the chosen total. This does not claim
nonattainment for the full Minkowski norm on its discrete lattice.

## Finite compatibility is not a finite minimum

In the physical image ideals $I_{k,h}$ of $A/p^hA$, use the primitive
stationary equation. For $m=3$ it is
$3(1+U^2)B=U^5C_0$ with $B\in I_{7,h}$. For $m<3$ it is
$(3+m)(1+U^2)t=U^5C_0$ with $t\in I_{5,h}\cap3(A/p^hA)$,
and $B=2t$. Do not obtain the second equation by finite cancellation
of 2. They give the exact reduction of the integral optimizer graph,
when the cut data also may lift: lift the admissible physical $B$ or $t$
and the observations, and correct one long visible value by the
difference between the sides in $I_5\cap p^hA$. This leaves the
observations unchanged modulo $p^h$. The finite intersection for $t$
is the image of the integral one: at 3 it is $I_{7,h}$, and otherwise
it is $I_{5,h}$.

For a concrete depth effect, the joint positive mask at sites 0 and 3
keeps only d in both weights. Use $a_4=1+2U^3,\ a_5=-U+2U^2$.
The real total is $B=6$. The primitive equation asks for
$4(1+U^2)t=12(1+U^2)$. At 2, depths one and two permit $t=0$,
although the physical visible entries already survive at depth one.
At depth three the right side has $U$-order 14 below the cutoff 21,
but $4t$ with $t\in I_{5,h}$ has order at least 19. Thus the
primitive reduction first fails at depth three. A prescribed lift
or a normalized equation before reduction could give a different test.
Every odd prime admits the real integral half for this datum. For
fixed integral observations, solving the primitive equation at
every depth of a prime is equivalent to attainment over the corresponding
completed order: finite compatible solutions exist by compactness, the
image ideals are closed and the scalar equation is regular in
characteristic zero. Solving this at every prime is equivalent to
integral attainment in the original order, a finite free
$\mathbb Z$-lattice. This uses a fixed rational input to all tests.

[Exact reproduction](../../computations/check_real_literal_cut_metric.py)
checks the masks and transport, fractional polynomial identities, and
the local obstruction arithmetic. The derivations above give the
general proof, not an extrapolation from finite checks.

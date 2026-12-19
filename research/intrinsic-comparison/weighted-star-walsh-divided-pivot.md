# A varying divided pivot through the selected star–Walsh weight

Place the [CP-366 divided pivot](varying-divided-pivot.md) on the declared
[CP-354 tensor](selected-star-walsh-effective-depth-product.md). The old
linear fold acts on the log read. The corrected forcing is new: on an
actual crossing its retained outputs form a nonlinear graph instead of
the old antidiagonal. No physical identification of the two factors, or
of their old marked rows, is used.

## The weighted comparison

Take the old star with degree seven, shifts $(3,0,3,0)$ and
$(M,L)=(2,3)$. Its phase-six leaf `+−+−` has the edge of weight one
to the phase-zero bottom, after deleting the phase-three to phase-six
gap. Keep the old reciprocal reference. In the Apéry copy containing
the unit, use the coefficient order
$B=\mathbb Z[\zeta_{30},1/5][U]/(U^7-12)$ and the inherited relative
coefficient ideal $UB$. Acting by the old weight on $1$ and $U^6$
gives amplitudes $\lambda=U$ and $\lambda=12$ respectively. All products
below are on these *relative scalar coefficients*, not on absolute
reciprocal-dual vectors.

Put $e_j=s^{[j]}$. On the CP-366 chart $X=0$, take the supplied forcing
$Q$ of divided order at least two through degree six. Solving
$6W-\log(1+W)=Q$ gives the pointed triangular forward and inverse reads
$$
 \Phi(Q)=\log(1+W)=Q/5-3Q^2/125+13Q^3/3125,qquad
 \Phi^{-1}(z)=5z+3z^2+z^3.
$$
Insert the log coordinates on the existing Walsh components, apply the
actual $1\otimes f_*$, and read the output in the corrected forcing
coordinates $C_T=\Phi^{-1}T\Phi$, where $T$ is the old incidence matrix.
The coefficient ideal $UB$ is stable under both pointed polynomials.
This uses a genuine physical fold on its declared tensor factor, while
making **no claim** that the new divided decoration or the nonlinear
forcing was inherited from the old chart.

Weighting the input and weighting the re-evaluated output need not agree.
Define $\Phi_\lambda(q)=q/5-3\lambda q^2/125+13\lambda^2 q^3/3125$,
with inverse $5z+3\lambda z^2+\lambda^2 z^3$. Substitution gives
$C_T(\lambda q)=\lambda(\Phi_\lambda^{-1}T\Phi_\lambda)(q)$
without division by $\lambda$. Thus the genuinely weighted test on the
normalized coordinate uses the **scaled polynomial**, not $C_T$ applied
before re-embedding. Using $\lambda W$ in place of solving the new
weighted forcing is a third operation and is not assumed here.

## The crossing and its sharp first layers

The actual Walsh graph with edges $02,13$ has inputs $(a,b,a,b)$.
The fold $01\mid2\mid3$ keeps the singleton outputs 2 and 3;
the old retained-then-discarded tuple is $(a,b,a+b)$. Fold-then-restrict
has old retained image $(a,-a)$. Under the displayed re-evaluation its
retained image is instead $(a,\iota(a))$, where
$$
 \iota(a)=\Phi^{-1}(-\Phi(a))=-a+6a^2/25-36a^3/625 .
$$
For the old pair $(a,-a)$ the new discarded coordinate is $-6a^2/25$.
Restrict-then-fold is still zero, since both components meet the
removed doubleton. The old $f^*$ duplicates the doubleton reading into
slots 0 and 1; it is not an inverse to the fold and does not reverse
the new retained graph.

For $q=q_2e_2+q_3e_3+q_4e_4+\cdots$, the degree 4, 5 and 6
coefficients of $q^2$ are $6q_2^2,20q_2q_3,30q_2q_4+20q_3^2$;
$q^3$ has only $90q_2^3$ in degree 6. Thus all quadratic/cubic
correction entries have coefficient divisibility at least $2^2$ or
$3$ before weighting. Multiplying the normalized graph by 12 shows
its first difference from the antidiagonal at ambient depths $5,3$
at $2,3$ respectively, whereas evaluating the **weighted input**
$12q$ has first depths $7,4$. The same $q=e_2+e_3$ is sharp for both:
the first degree is 4 at 2 and 5 at 3. At the latter first depth,
degree 6 is also nonzero in the graph difference. Sharp nonadditivity
occurs at those same layers: polarize $\iota(a)+a$ on $(e_2,e_4)$
at 2 and $(e_2,e_3)$ at 3. Before weighting the respective degree
six and degree five marks are $36/5$ and $24/5$; the two weighted
recipes multiply them by $12$ and by $12^2$ respectively. These
are coefficient divisibilities in the old rational-prime ambient,
not claims about normalized uniformizer depth.

For the unwrapped test on a single parked $U$ slot, $a=Uq,b=Ur$.
The $U$ coefficient of $\Phi(a)+\Phi(b)=0$ forces $r=-q$; its
$U^2$ coefficient then gives exactly $6q^2=0$. There is no condition
from $U^3$ once $r=-q$. For $q=e_2+e_3$ that criterion first fails at
depth 3 at 2 and depth 2 at 3. Allowing the **existing** $U^2,U^3$
slots in the second coordinate realizes the full graph, and both
are needed as literal slots in characteristic zero for that same input.
This is migration within one relative edge, not relabeling between
the star and Walsh factors.

## Control: unchanged repeated-component kernels

For the actual triangle $012\mid3$ with the same fold retaining only
2, the outside repeated component has multiplicity $r=2$. For the
connected graph with the triple/singleton fold retaining the singleton,
$r=3$. The single retained copy is unchanged and the outside condition
is $r\Phi(a)=0$ if and only if $ra=0$: both pointed polynomials preserve
annihilators in either direction, term by term. The old embedded
last-layer classes consequently remain unchanged at every depth in
these controls. Nevertheless the unrestricted discarded coordinate
changes from $ra$ by
$$
 (6\tbinom r2/25)a^2+
    6(5\tbinom r3-\tbinom r2)a^3/625 .
$$
For $a=12(e_2+e_3)$, the first differences are dyadic depth 7,
degree 4, for both multiplicities, and triadic depth 4 ($r=2$) or
5 ($r=3$), degree 5. These are divided tests; $e_2+e_3$ is not an
ordinary integral input at either prime.

Run the [exact checker](../../computations/check_weighted_pivot_star_walsh.py)
for the recurrence, crossed restriction, finite depth residues,
polarizations and the two contrasts. The result is a finite weighted
placement and an obstruction to the old additive rule, not a native
global Schanuel reproduction.

**Additional Lean check.** The [Lean certificate](../../computations/formal/cp369/DividedPivot.lean) checks the nilpotent inverse, antipodal and scaling identities over a commutative ring with 5 invertible. The finite divided-slot placement is checked by the separate exact computation above.

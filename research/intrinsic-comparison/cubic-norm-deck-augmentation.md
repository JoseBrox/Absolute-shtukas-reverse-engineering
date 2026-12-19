# Optimal independent augmentation of the marked cubic norm

On the [full common sign chart](physical-sign-swap-and-coefficient-norm.md),
the coefficient norm alone loses genuine physical information. One can
complete the test using two independent reads on each sign: a pure
coefficient-deck cocycle and a small closed-residue label. Equality of
the augmented reads recovers exact linkage, not just its specialization
to the residue field.

## Exact recovery and a minimal residue mark

Use the old $S_0$, the old named first jet $N$, and the actual cubic
$\xi^3=\zeta$ (where $\zeta$ is the marked primitive cube root).
Set $R=S_0[N]/N^2$, $Q=R[\xi]/(\xi^3-\zeta)$, and
$\tau(\xi)=\zeta\xi$, with $R$ fixed. The pure deck read is
$\kappa(u)=\tau(u)/u$ on units. This fixes $N$, unlike the physical
chart's internal relative return $A_4$, which sends $N$ to $4N$.
Given the two independent signs, restrict their readings to $Q$ after
any prescribed sign transport. With bars denoting reduction to the
closed coefficient field $\mathbb F_{64}$, the exact condition is
$$
  \operatorname{Nm}(u_+)=\operatorname{Nm}(u_-),\qquad
  \kappa(u_+)=\kappa(u_-),\qquad
  \bar u_+^{\,7}=\bar u_-^{\,7}.
$$
Indeed equality of cocycles makes the ratio $u_+/u_-$ fixed by $\tau$.
Both $\zeta-1$ and $\zeta^2-1$ are units, so its nonconstant
coefficients in the monic cubic vanish. Equality of norms now makes
this ratio a cube root of one in $R$. The three marked roots are
the only ones in this local ring: their pairwise differences are units
and the polynomial splits as the product of those three linear
factors. The last condition selects the root 1, since seventh power
is injective on the three roots. Conversely linked readings agree in
all three tests. Norm and cocycle fibres consist exactly of the three
multiples by these roots. The proof also applies to the bare finite
coefficient reductions of the cubic; for the two sign charts, equality
is checked on the actual **common** quotient, not on independent
lifts in the mod-4 signs.

Each field residue has a unique expression
$\bar u^7=\bar\xi^{d+3j}$, $0\le d,j<3$, in the order-nine subgroup.
The existing residue norm is $\bar u^{21}=\bar\zeta^d$. Thus $j$ alone
is a sufficient three-valued extra label with the norm fixed; this is
minimal by the three-point fibre. It is not a group homomorphism
nor a deck-invariant label: under $\tau$ it transforms by
$j\mapsto j+d\pmod3$. In fact $\xi$ and $\tau\xi$ have the same norm
and the same cocycle, so any invariant label fails. If the residue
mark must be multiplicative, its image has order at least nine. A
homomorphism from the cyclic group of order 63 detecting its
order-three subgroup has kernel with order prime to 3, hence image
order divisible by nine. The seventh-power label attains this bound.
Only the **residual** seventh power is taken.

## Sharp output sizes on the actual minimal common ring

Here $S_0$ has order $4^{36}$ and the cubic constant algebra order
$4^{108}$, with closed fields of orders 4 and 64. Consequently the
base dual unit group has $3\cdot4^{71}$ units and the cubic dual
unit group has $63\cdot4^{213}$ units. The norm is surjective:
the closed field norm is onto, and base principal units are cubes
because their group is a finite 2-group. Thus each norm fibre has
$K=21\cdot4^{142}$ elements.

An arbitrary set-valued independent augmentation separating norm
fibres must take at least $K$ values. This bound is attained as a
set map: choose a section $s$ of the norm and record
$u/s(\operatorname{Nm}u)$. For instance on a base unit $\zeta^j p$
with $p$ principal, choose $s(\zeta^j p)=\xi^j p^{1/3}$,
with $0\le j<3$ and the unique principal cube root. No assertion
of a multiplicative or deck-invariant set section is needed.

For a **multiplicative** augmentation into any group, its kernel must
inject via the norm into $R^\times$. Its odd-order subgroup is
trivial: in the order-63 residue factor every nontrivial subgroup
contains order 3 or 7, and the residue norm (exponent 21) kills those
subgroups. The finite Teichmüller factors give these same odd-order
elements in the units, so the kernel has at most $4^{71}$ elements.
Hence its image has at least $3K$ elements. The pair $(\kappa,\bar u^7)$
attains that bound, since the kernel of this pair is precisely the
base principal units. This is optimal even without imposing transport
equivariance as a hypothesis on the competing multiplicative
augmentations. All numeric counts are for the specified minimal
monic common chart.

## Physical controls and the distinction from linear moments

Each test is necessary. Relative to the unit 1, $1+N$ needs the
norm, $1+\xi N$ needs the cocycle, and $\zeta$ needs the residue label.
Replacing $N$ by the scalar $Y^2$ in the first two examples gives
square-zero witnesses that persist on the literal $G$ deletion of
the jet. The two previously linked CP-368 controls, with $t_s\xi N$
and $t_sY_s^2\xi$, become distinct after one-sided sign transport.
They keep equal norms and closed labels but their pure deck cocycles
differ. The deck read commutes with the genuine sign pullback:
it changes only $\xi$, while the sign pullback changes the geometry
and induces identity on the closed field. It also commutes with $G$
deleting $N$. The $F$ receiver retains the jet. The constant control
survives $A_4$, but a comparison *after* that map cannot detect
an erased tangent.

Two fixed raw linear coefficient moments are not a substitute.
For instance $a=\xi+Y^2$ and $b=\xi$ have the same norm, closed label,
and weighted moments $\operatorname{Tr}(\xi^{-1}a)$ and
$\operatorname{Tr}(\xi^{-2}a)$, but are distinct. Their ratio
$1+Y^2\xi^{-1}$ has norm one by the trace-zero, square-zero
linearization. More generally, for any two fixed $S_0$-linear
scalar moments on the cubic constant part, choose a nonzero direction
$d$ in the joint kernel of their reductions over $\mathbb F_4$.
Lift $d$ to a unit and take the nonzero socle scalar
$\epsilon=(i-1)(t-1)Y^2Z^2$ on the actual common ring. Its square is
zero and it kills the maximal ideal by the monic relations.
The constants $a=d\xi^{-1}$ and $a+\epsilon d$ have the same two
linear reads, equal closed residue and equal norm: the ratio is
$1+\epsilon\xi$ and the trace of $\xi$ vanishes. This lower bound
is for raw fixed moments, not for normalized nonlinear reads. After
normalizing a constant by its *full* closed Teichmüller lift, the base
coefficient of the remaining principal unit is uniquely determined
by its norm and its two nonconstant coefficients: the difference of
the corresponding two norm polynomials factors by the difference
of the base coefficients with quotient reducing to $3$, a unit.

Run the [exact checker](../../computations/check_cubic_norm_augmentation.py)
for the actual sign charts, both physical probes, the residue fibres
and all 4,096 pairs of reduced raw scalar-linear moments. This
recovers a linked residue in one marked cubic, not an absolute
Frobenius or a global sign construction.

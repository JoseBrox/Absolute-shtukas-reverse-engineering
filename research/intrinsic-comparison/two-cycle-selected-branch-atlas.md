# The two-cycle atlas on the selected paired branch

**Scope.** This is about the actual selected four-word module replayed in
[CP-297](two-q-ports-native-ray-router.md) and its typed comparisons.
It extends the [labelled one-axis transport](true-a-cycle-receiver-transport.md)
to two independent signed cycles in the stated linear diagram. The new
true-only and mixed reads below are arithmetic, not additional
[CP-357 phase](overlap-six-section-paired-carry.md) detector comparisons.

## The actual module and its nine charts

Write $T=\mathcal O[U]/(U^7-6)$ and order the four words as
$00,01,10,11$. The original selected module $H$ has coefficient vector
$$
 (-U^5\gamma,\ U^4\alpha,\ -U^4\alpha+U^7\beta,\ U^7\beta+U^5\gamma),
 \qquad \alpha,\beta,\gamma\in T .
$$
Let $C$ send $e_0\mapsto e_1$, $e_1\mapsto-e_0-e_1$ and use the two
maps $C_A=C\otimes 1$ and $C_B=1\otimes C$ on this lattice and its
named rows. The nine charts are $H_{ij}=C_A^i C_B^j H$ for $0\le i,j<3$.
They are distinct generically: the original normal is the tensor
of $(1,-1)$ with itself, and each orbit of a normal line consists of
$(1,-1),(0,1),(-1,0)$. Their stationary intersection is zero, since
four of the transported normals are the four coordinate normals.

The smallest full invariant input hull is explicit. Put
$a=E_{01}-E_{10}$, $a'=C_Aa$, $g=E_{11}-E_{00}$, and $e=E_{00}$.
They are a unimodular basis. In this basis both cycles preserve
$Ta+Ta'$, and the orbit of $g$ spans $Ta+Ta'+Tg+3Te$ after adjoining
$a,a'$: for example $C_Ag=-a-2a'+g+3e$, and the other cycle also
acts by $a\mapsto-a-a',a'\mapsto a,g\mapsto C_Ag,C_Ag\mapsto-g-C_Ag$, so it preserves the displayed submodule. The orbit of $E_{10}+E_{11}$
generates all four coordinate lines (the $B$ orbit of $e_0+e_1$
contains $-e_0,-e_1$ and the $A$ orbit of $e_1$ spans its plane).
Thus the hull is
$$
 U^4 Ta\oplus U^4 Ta'\oplus U^5 Tg\oplus U^5(U^2,3)Te .
$$
No rank-four evaluation dual of the original rank-three $H$ is
inferred from this hull.

For one arm the actual moved true lines have generators
$q^{(k)}=C^k(1,1)=(1,1),(-1,0),(0,-1)$ in order. The two ordered
projected rows at stage $k$ are $e_0^\vee C^{-k},e_1^\vee C^{-k}$:
$$
 ((1,0),(0,1)),\quad ((-1,1),(-1,0)),\quad ((0,-1),(1,-1)).
$$
Each evaluates to 1 on $q^{(k)}$, with complement $C^ke_{1-r}$ for
row $r$. These are word retractions, not the two coordinate phase
projectors. The same description holds for the other arm. The two
signed cycle maps commute on the transported diagram; on each
three-step loop $C^3=1$ returns both the original rows and their
contragredient reciprocal arrows, with signs.

## Mixed orders and the reciprocal price

On the original chart, projecting in one arm and taking the true
section in the other commute for each named projected row, with
mixed scalar image $U^5T$. Indeed the hyperplane equation forces the
two equal coordinates in one projected column or row to be equal
in the other; substitution into the displayed $H$ gives $U^5T$.
The same hyperplane argument works on any submodule of that chart.
Projecting in both arms gives the ordered coefficient ideals
$((U^5,U^4),(U^4,U^5))$. Taking both true sections instead gives
one scalar ideal
$$
 D=U^5(U^2,3)T.
$$
For the latter calculation the common value $s$ lies in $U^5T$ and
satisfies $2s\in U^7T$. Conversely these conditions give a vector
of $H$. This equality of embedded ideals survives arbitrary
base change: $s=3s-2s$ proves the inclusion in $U^5(U^2,3)$, and
$U^7=6$ proves the converse, without cancelling nilpotents. All
transported charts have the same tables with their transported labels.

Over the original branch order the scalar reciprocal of $D$ is
$D^\sharp=U^{-7}(U^2,2)T$, since
$(U^2,3)(U^2,2)=(U^2)$. Matching route and reciprocal tags evaluate
onto $T$. Pairing the true/true reciprocal with a mixed or diagonal
projected read instead requires precisely $U^{-2}(U^2,2)T$ as
evaluation target; with an off-diagonal projected read it requires
$U^{-3}(U^2,2)T$. These are least fractional modules for those
cross-route products, not a change to the matching tagged pairing.
Use normalized images for finite-depth reciprocal controls, not
cancellation of a nilpotent branch parameter.

## Two precise ways to freeze the wrong data

Move one arm but retain its old true line. For $C_AH$ and old $q_A$,
taking the true section first imposes $U^5\gamma=U^4\alpha=0$.
Both named $B$ rows then have image $U^7$. Taking $P_{B0}$ first
only imposes $U^5\gamma=0$, leaving image $U^4$; taking $P_{B1}$
first only imposes $U^4\alpha=0$, leaving image $U^5$. Applying
$C_B$ and freezing $q_B$ gives the same respective images on the
two $A$ rows (the true equations become $U^5\gamma=0$ and
$U^7\beta=U^4\alpha$). Thus the wrong-order defects are the ideals
$U^4/U^7$ and $U^5/U^7$ on the unramified coefficient base, of
three and two branch layers at each bad prime. The equations
remain equations of actual images on truncated bases. Cross
evaluation with the narrow reciprocal costs $U^{-3}T$ or $U^{-2}T$,
respectively, not the correctly transported cross-route ideal above.

The old CP-357 phase on the $A$ coordinate pair does not support a
new true $q_A$ detector. On its original $U^5q_A\otimes(b_0-b_1)$
mark with the actual private $A$ phase, it changes the two coordinates
from equal to $1,\omega$, with unit difference. Rechoosing $(e_0,q_A)$
does not preserve both old projected $B$ profiles: the corresponding
second projector $(x,y)\mapsto(y,y)$ gives a nonzero unit times
$U^4$ in the forbidden $U^5$ coordinate in profile $(5,4)$; the
exchanged pair similarly fails profile $(4,5)$. Positive co-transport
here therefore concerns the old supported detector, not those
new arithmetic reads.

For both private arms transport the actual split complement as well
as the visible line. On the moved $A$ plane the full first lift is
$C(1,\omega)^t=(-\omega,1-\omega)^t$; the corresponding $B$ pair
has the published nonzero factor $\mu$. A retraction $(s,1)$ to the
new coordinate with first-lift value 1 forces $s=-1$, since $\omega$
is a unit; the analogous equation on $B$ divides by the equally
unit $\mu$. Thus the moved complement is forced. Restricting with
the old complement fails by a unit even though the included read
line has the right image. With both complements transported the
published rows and columns, helper, and old supported labels are
carried by their assigned arrows. No new stationary phase or
global metric comparison is asserted.

**Checks.** Run the [exact route checker](../../computations/check_two_cycle_routes.py)
for nine signed layouts, 252 finite controls and 112 reciprocal
scalar positions.

# Corrected pivot transport: literal folds and a separate averaging control

Use the [varying divided pivot](varying-divided-pivot.md) on the
given local chart. In degree at most six set
$$
 \Psi(Q)=\log(1+F^{-1}(Q)),\qquad
 \Psi^{-1}(z)=6(\exp z-1)-z .
$$
For an old additive word matrix $T$ the new corrected forcing
is $\widehat Q_T=\Psi^{-1}T\Psi(Q)$. These maps compose because
$\Psi$ is invertible on pointed divided jets. In a rational
averaging control we first work rationally. The formula does
not turn a rational average into an integral map at a bad
prime, nor identify the new forcing with the old additive one.

## Literal cuts and the actual crossed fold

The [literal CP-360 port](literal-marked-interface-and-common-anchor.md)
on the sheet with $S=\{z_1,z_3\}$ and observation $12$ retains a
forgotten row after dropping empty rows. The zero-extended read
from the full sheet is different: its forgotten fibre contains
$z_4$, which has been omitted. Zero-extending *inputs* is
compatible with the pointed unit at an omitted endpoint;
zero-extending an inherited read is not the drop construction.
Conjugation by $\Psi$ preserves literal square compatibility and
does not remove an existing failure: the linear term $1/5$
already detects the old difference.

For the anchored $12$ then $13$ control retain $z_1,z_3,u$ and put
nonzero forcing only at $z_3,z_4$. The $z_4$ contribution lands
at the ordinary untagged anchor if the composition is done
before the cut. After removing each route's own old additive
output, the difference of corrections at the anchor is exactly
$6W_3W_4$. In order at least two this is first visible at
degree six modulo 4 with inputs $Q_3=s^{[2]},Q_4=s^{[4]}$
(value $18/5$), or degree five modulo 9 with
$Q_4=s^{[3]}$ (value $12/5$). This measures the new correction
on the actual routes, not a repair of their old deletion order.

Use the actual [CP-350 four-word fold and duplicate co-map](local-k4-286-paired-folds.md).
Here $L=f_*$ adds a fibre and $V=f^*$ duplicates on the specified
dual labels. The common coefficient base embeds via
$\eta=1+\zeta_5+\zeta_5^{-1}$ in the cyclotomic order with 5
inverted. On named coefficient arrays $V$ requires no correction
because each output is a single coordinate. The crossed
doubleton of $L$ requires a product endpoint, and the corrected
forcing differs from its old sum by $6W_1W_2$. With duplication
before folding, the crossed component of $LV$ becomes
$2Q+6W^2$ in the new marking. For an $m$-fold duplicate the drift
through degree six, on order at least two, is
$$
 6\binom m2 W^2+6\binom m3 W^3 .
$$
Thus the doubleton round trip is compatible modulo 4, since
a divided square is even on positive degrees. Its first
possible dyadic defect is degree four at depth three. Its
first triadic defect is degree five at depth two and degree
four at higher depth. The unrestricted crossed fold differs:
it has the degree-six dyadic witness already at depth two.
The source/target cut square commutes exactly when the source
cut is the whole preimage of the target cut, as the literal
incidence matrices show. The crossed old supported cutoffs
still collide; duplication is not a new section or weighted
adjoint. The fixed CP-357 phase selectors live on a different
support from these ordinary cues and their untagged anchor.
No nonzero supported co-placement through those fixed selectors
is supplied here.

## The CP-360 explicit Euclidean averaging example

Keep the three word cues $(z_1,z_2,u)$ of the published
counterexample, with the packet tags outside the projection.
Here only, use the rational averages $P_1,P_2,P_\varnothing$
of that example. Take $X=0$, $Q=(q,-q,0)$ of order at least
two, and set $\ell_\pm=\Psi(\pm q)$. In the order $P_1P_2$
the logarithm entries are
$(\ell_+/2,\ell_-/2+\ell_+/4,\ell_-/2+\ell_+/4)$;
the empty port has the common entry
$m=(\ell_++\ell_-)/3=-2q^2/125$ through degree six.
Obtain the last polynomial before reducing modulo a prime;
no division by 3 in a residue ring is needed.

Let $J$ add the three output coordinates. The old linear
difference has zero $J$; the corrected difference has
$$
 J(\widehat Q_{P_1P_2}-\widehat Q_{P_\varnothing})
       ={9q^2\over200}+{87q^3\over20000}.
$$
The full nonlinear vector, after removing its own linear
difference $(q/2,-q/4,-q/4)$, is $(D_1,D_2,D_2)$, where
$$
 D_1=q^2/20+21q^3/5000,\qquad
 D_2=-q^2/400+3q^3/40000 .
$$
Since $q^2\in2D$ and $q^3\in6D$ on the positive divided
ideal $D$, the sharp common dyadic clearers on this antipodal
order-at-least-two family are 16 for $J$ and 32 for the full
nonlinear vector; $q=s^{[2]}+s^{[3]}$ attains both. This is
not a uniform assertion for arbitrary triples of inputs.

A genuinely integral instance of this *rational control* is
obtained by scaling the input to $q=4(s^{[2]}+s^{[3]})$,
not by pulling a factor across the nonlinear map. Both
sequential and direct logarithm inputs are then integral at
the two bad primes, including the intermediate $P_2$. In this signed family both
dyadic ordered words have integral intermediate and final log inputs exactly
when $q\in4D$: the two matrix divisibility tests together require the three
log inputs to agree modulo 4, and the triangular log read is invertible.
Thus the factor 4 is minimal for this input, independently of the factors
16 and 32 needed to clear raw differences.
The divided coordinates of $J$ in degrees 4, 5, 6 are
$(108/25,72/5,4932/125)$. In particular the first witnesses
modulo 8 and 27 are degrees 4 and 5, respectively. Reversing
the two ordered averages replaces $q$ by $-q$ in the $J$
formula. The two corrected ordered $J$ reads differ by
$87q^3/10000$, degree-six value $6264/125$ on this scaled
probe, first visible at depth four at both primes. This is
an explicit nonlinear control, not an actual placed phase
receiver.

The [exact checker](../../computations/check_corrected_pivot_fold.py)
tests both arithmetic maps, mask incidence, the crossed round
trip and the rational/integral comparison probes.

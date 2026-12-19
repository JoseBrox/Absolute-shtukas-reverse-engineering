# The capped height comparison on a single four-term fold fibre

We derive the height and annihilator terms on the actual
[CP-361 two-pair zero-sum family](many-term-clipped-radical-baseline.md).
For positive-density subfamilies the logarithmic cap is
$3h+O(1)$ without using a source height inequality. On the same fibre
and in the same finite observation classes, the missing overflow can
be arbitrarily large. These are restricted calculations for the actual
inputs of condition 255, not a proof of that condition or of many-term abc.

## Primitive coordinates and both height gates

Fix an integer $Q>1$, let $a=u\ge1$, and put
$$
 g=\gcd(u+1,Q-1),\quad b=(u+1)/g,\quad c=(Qu+1)/g,\quad D=abc.
$$
The primitive signed tuple is $(c,-Qab,ac,-b)$. It sums to zero,
has no vanishing proper subsum as in CP-361, and $a,b,c$ are pairwise
coprime with $(c,Q)=1$. Its two ordered products are $(-QD,-D)$.
Thus the complete projective output is fixed at $(Q:1)$ and the
omitted baseline at every prime is exactly $v_p(D)$. The largest
absolute coordinate is $H=Qab$. Delete $x_0=c$ throughout, leaving
$y=(-Qab,ac,-b)$. This tail is primitive since $(c,b)=1$ and
$(a,b)=1$ together with $(Q,c)=1$ give
$\gcd(Qab,ac,b)=1$. Hence its absolute projective height and that
of the full tuple both equal $h=\log H$, with no deletion loss.

The minimum sup norm of an integral nonzero annihilator of $y$ is
$a$ if $g=Q-1$ and $Q\ge3$, and $a+1$ otherwise. To see this,
write the components $(A,B,C)$. Reducing the relation modulo $b$
and $a$ shows $B=bt$, $C=ak$, then $ct=QA+k$. In a box of radius
$a$, $|t|<g$, $|k|\le1$ and $t\equiv gk\pmod Q$. For $k=0$ only
the zero relation is possible, so no relation has norm below $a$.
For $k=\pm1$ this box can work only if $Q-g<g$, equivalently
$g=Q-1$ and $Q\ge3$ since $g$ divides $Q-1$. In that case
$(-b,-b,a)$ is a relation of norm $a$; in every case $(a,a+1,a)$
is a relation of norm $a+1$. The exhibited minimum is primitive
(or may be taken primitive by division, which cannot reduce below
the lower bound). Thus the minimum annihilator height is the log
of the stated integer.

In the [pinned condition 255](https://raw.githubusercontent.com/AndrewVSutherland/alpoge-anon-claude/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/EffectiveHeightBounds/FormHeights/ComputableComputableCondition.lean),
the three coordinate forms and their sum are unimodular in every
three rows; they have list height zero. Over $\mathbb Q$ the
discriminant factor is 1. Its two strict tests on this very same
tail are $h(y)>A$ and $\rho(y)>A$, both true for $u>\exp(A)$ for
any supplied cutoff $A$. At $t=1$ the desired inequality on these
forms is $\tfrac12 h(y)\le R_{\rm clip}$. The next calculation
proves it for all sufficiently large $u$ on the specified
subfamilies, by an exact identity rather than an appeal to 255.

## The exact cap and positive-density subfamilies

The product of the absolute coordinates is $QD^2$, so
$$
 C=\exp R_{\rm clip}
   =\prod_\ell \ell^{\min(3,\,v_\ell(Q)+2v_\ell(D))}
   =D^2 E_Q/W,qquad
 W=\prod_{v_\ell(D)\ge2}\ell^{2v_\ell(D)-3}.
$$
Here $E_Q$ has factor $\ell$ if $v_\ell(D)=1$ and $\ell\mid Q$,
factor $\ell^{\min(3,v_\ell(Q))}$ if $v_\ell(D)=0$, and factor
1 otherwise. On the factor triple $(a,b,c)$ there is no overlap
between prime supports. Thus the located maximum in the
[CP-282 packet grading](alpoge-powerful-part-envelope-and-max-anchors.md)
is exactly $v_\ell(D)$, and its powerful part
$P_2(D)=\prod_{v_\ell(D)\ge2}\ell^{v_\ell(D)}$ gives
$W=P_2(D)^2/\operatorname{rad}(P_2(D))^3$. This is a use of the
marked valuation identity, not of CP-282's separate bound for a
consecutive product.

For any chosen prime $p$, take $Q=1+p$ at odd $p$ and $Q=5$ at 2.
There are three explicit progressions on which the omitted order
$k=v_p(D)$ equals 0, 1 or 2. For $k=0$ use $u\equiv1\pmod p$
at odd $p$ ($g=1$), or $u\equiv1\pmod4$ at 2 ($g=2$).
For $k=1,2$ let $e=v_p(Q-1)$ and impose
$u\equiv-1+p^{e+k}\pmod{p^{e+k+1}}$. Here $g=p^e$, $b$
has order $k$, and $a,c$ are units. In all three cases the marked
input cap at $p$ is respectively $0,2,3$ with the identical
complete projective output.

Also impose $u\equiv1\pmod{\ell^2}$ for every $\ell\mid Q$.
Then $E_Q$ is constant, equal to
$2^{1_{2\mid Q}}\prod_{\ell\mid Q,\ \ell\ {
m odd}}
\ell^{\min(3,v_\ell(Q))}$; at an even divisor of $Q$ the only
factor of $D$ divisible by 2 is $b$ with order 1.
The combined modulus $M$ is the product of the specified $p$-power
and these $\ell^2$. Require $D$ squarefree away from $p$.
For every prime $\ell\nmid pQ$ there are three distinct
excluded roots modulo $\ell^2$ of the three linear factors;
$Q-1$ is a power of $p$. Finite Chinese remaindering gives the
product of local densities, and the large-prime tail is bounded
relative to the progression by
$3\sum_{\ell>L}\ell^{-2}+O_{Q,M}(X^{-1/2})$ up to $X$:
a square divisor is at most the size of one of the linear forms.
It follows that the absolute density is
$M^{-1}\prod_{\ell\nmid pQ}(1-3/\ell^2)>0$.
On each such subfamily
$$
 \frac{C}{H^3}=
 \frac{E_Q}{p^{\max(0,2k-3)}Qg}
 \frac{(1+1/(Qu))^2}{1+1/u}.
$$
This gives an exact positive limit, with both source gates holding
eventually. In fact $C>H$ throughout this admitted subclass:
$C/H=abc^2 E_Q/(Q p^{{\max(0,2k-3)}})$,
$c/(Qb)>1/2$, and $b$ is divisible by $p^k$. Thus $Q\ge4$
makes the resulting lower bound greater than one. This proves
$R_{\rm clip}\ge h(y)$ on the named subclass, irrespective of a cutoff.
The projective fold by itself supplies neither the limit nor the
height identity.

## What finite observation cannot supply

In any finite observation cylinder about one admitted point, match
$u$ to that point modulo sufficiently high powers of the observed
primes, after extending the observed set to the progression
conditions. Since $g$ is fixed, the integral coordinates, exact
finite valuations and any specified number of normalized unit
digits match; keeping further compatible residue restrictions
preserves positive density of the good subfamily by the same
squarefree sieve. Choose a new prime $r\nmid pQ$ outside the
observation, and impose $u\equiv r^J\pmod{r^{J+1}}$ by Chinese
remaindering. Then $r$ occurs only in $a$, with order $J$, and
$W\ge r^{2J-3}$ for $J\ge2$. The old $E_Q$ and $D^2/H^3$
remain bounded. Thus within the **same finite observation**,
$3h-R_{\rm clip}$ is unbounded, even with both strict source
gates holding. These witnesses vary the unobserved prime marks;
they do not falsify the lower coefficient of the source condition.

Even the truth of the two strict gates is not determined by finite
observations in general. For example take $Q=2,u=1$, where $h=\log4$
and $\rho=\log2$. A fixed $A\ge\log4$ fails both strict tests there.
The progression agreeing with its exact observed p-adic marks
contains arbitrarily large $u$ passing both, with identical full
projective fold. This is a statement about supplied cutoffs (one may
enlarge a source cutoff); no value of an unspecified cutoff is
assumed.

The [exact checker](../../computations/check_many_term_same_fibre_height.py)
uses integer arithmetic for the height and relation boxes,
local root counts, cap and limiting ratio, and the finite
congruence adversaries. Density and unboundedness follow from
the proofs above, not from the finite checks.

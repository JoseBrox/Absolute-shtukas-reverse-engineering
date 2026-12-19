# All-frame proximity on the Gaussian four-term fibre

On the [placed Gaussian fibre](gaussian-same-fibre-capped-height.md), set
$u=m+ni$ ($m,n\ge1$), $b=u+1$, $c=2u+1$, $D=ubc$ and
$x=(c,-2ub,uc,-b)$. Put $H=2|ub|$, $h=\log H$ and
$$
 \omega_{\mathfrak p}=\tfrac12\log N\mathfrak p,\quad
 s_{\mathfrak p}=v_{\mathfrak p}(2)+2v_{\mathfrak p}(D),\quad
 R_{\rm clip}=\sum_{\mathfrak p}\min(3,s_{\mathfrak p})\omega_{\mathfrak p}.
$$
The sum of the four coordinates is zero, no proper nonempty subsum
vanishes, and both the full vector and its last three entries are
primitive at every finite place. Their complex maximum is $H$.
These are the actual primitive data of CP372, including folded output
$(2:1)$; no source inequality is used here.

## Exact transfer of the observable

Use [Alpöge–Anonymous–Claude condition 260](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/EffectiveHeightBounds/FormHeights/ComputableComputableCondition.lean#L55-L69),
not condition 255. Its simplex forms are the three coordinate forms and
their sum, whose evaluations on the tail are the three tail entries and
$-x_0$. Every three distinct forms are independent (determinant
$\pm1$), and a frame chooses such a triple independently at each
infinite place and each finite place in $T$
([norm and frame definitions](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/EffectiveHeightBounds/FormHeights/InfiniteNorm.lean#L11-L38)).
The list height is zero and the Gaussian discriminant has absolute
value 4. Thus the source gate is $h>A(3,2,t)(1+\log4)$; there is
no short-annihilator hypothesis or exceptional subspace in its
quantifier over this simplex. Here $T$ is the finite set of included
places, not a set of excluded points.

Write $\Lambda(T,F)$ for source proximity. At a selected finite place,
omitting a local maximum (a unit is present by primitivity) gives
maximum $s_{\mathfrak p}\omega_{\mathfrak p}$; omitting a different
label loses its valuation times $\omega_{\mathfrak p}$. At the
complex place the multiplicity two cancels the field degree two.
The maximum is $4h-\log(2|D|^2)$, omitting a coordinate of modulus $H$;
omitting a different label loses $\log(H/|x_{\rm omitted}|)$.
The product formula gives $\sum s_{\mathfrak p}\omega_{\mathfrak p}
=\log(2|D|^2)$, and therefore
$$ \max_F\Lambda(T,F)
  =4h-\sum_{\mathfrak p\notin T}s_{\mathfrak p}\omega_{\mathfrak p}.$$
Condition 260's right-hand side is
$(3+\epsilon)h+3\sum_{\mathfrak p\in T}\omega_{\mathfrak p}$,
$\epsilon=1/(t+1)$. Subtracting the set cost and maximizing over
all finite $T$ gives the exact identity
$$
 \max_{T,F}\left(\Lambda(T,F)-3\sum_{\mathfrak p\in T}\omega_{\mathfrak p}\right)
   =4h-R_{\rm clip}.
$$
A maximizing $T$ contains every $s_{\mathfrak p}>3$, excludes every
$s_{\mathfrak p}<3$, and can choose freely at equality. Every
$s_{\mathfrak p}$ here is even, so the set is unique, although maximal
labels may tie. The loss of any other choice is the sum of
$|s_{\mathfrak p}-3|\omega_{\mathfrak p}$ on its symmetric difference with
the optimal set and the indicated local omission losses.
Consequently, above the source height gate, the all-set/all-frame
condition at this point is equivalent to $R_{\rm clip}\ge(1-\epsilon)h$.
The cap emerges from optimizing the *actual* source quantifier; this
is not an implication between the general statements 255 and 260.
The capped term likewise is not the ordinary radical, which counts
each supporting prime ideal once with weight $\omega_{\mathfrak p}$.

## An unconditional larger class

Keep the CP372 parity $u\equiv i\pmod{(1+i)^2}$ and optionally its fixed
conditions at $\pi=2+i$ and $\bar\pi=2-i$. Require that **one** of
$u,b,c$ be squarefree off $w=(1+i)$, not all of them. Then
$$ R_{\rm clip}\ge h+\log(25/\sqrt 2). $$
Indeed $m$ is positive even and $n$ positive odd. Only $b$ has a
$w$-factor, exactly once. Each of the three pairwise coprime legs has
an off-$w$ factor (their norms are respectively at least $5,10,29$,
and only the second has a single factor of norm 2). Any one such
factor supplies at least $\log5$ after clipping, because its order
in the coordinate product is at least two. The squarefree leg
supplies all of its own $2\log|\cdot|$, including its own
$w$-contribution if present.

More explicitly, $|b|/|u|\le\sqrt2$ by $m^2+n^2\ge 2m+1$.
For squarefree $u$ the height deficit of $2\log|u|$ is at
most $\tfrac32\log2$, covered by the full $w$ support and leaving
two other off-$w$ primes. For squarefree $b$ the deficit is less
than $\log2$, and the surplus at $w$ is $\tfrac12\log2$, again
leaving two other primes. For squarefree $c$, the identity
$c^2=4ub+1$ gives $|c|^2\ge 2H-1>H$, and the full $w$ support
and the two other primes are surplus. This proves the claimed common
margin without the source theorem, and thus proves its numerical
conclusion on this class for every $t$ (also below the source gate).

The same proof bounds the loss if no leg is squarefree: if
$O_f=\sum_{\mathfrak p\ne w\mid f}(2v_{\mathfrak p}(f)-3)_+
\omega_{\mathfrak p}$ is the off-$w$ overflow of leg $f$, then
$R_{\rm clip}-h\ge\log(25/\sqrt2)-\min_{f\in\{u,b,c\}}O_f$.

In a finite observation cylinder through any admitted CP372 point,
choose a leg already squarefree off $w$. At two distinct unobserved
prime ideals away from $w$, independently force arbitrarily prescribed
orders on the other two legs. The slopes are units there and the
three linear roots $0,-1,-1/2$ are distinct; impose the desired
exact orders by congruences modulo the next powers, which leave the
controlled leg a unit. Refine the original cylinder at least to the
marked square levels. The CRT produces one class of modulus $M$,
and at every remaining prime ideal only one class modulo its square
is forbidden for the controlled leg. The same two-dimensional sieve
as in CP372 applies: in a fixed homothetic Gaussian region of size
$X$, the square-ideal grid of a prime of norm $q$ has spacing $q$.
The union past norm $Y$ is bounded by the sum of
$O(X^2/q^2+X/q+1)$ for $Y<q\ll X$, hence by
$O(X^2/Y+X\log X+X)$. Finite-prime CRT density then gives the
positive relative density
$(NM)^{-1}\prod_{\mathfrak p\nmid M}(1-(N\mathfrak p)^{-2})$.
Thus both specified new orders can be large in the very same marked
fibre while the genuine 260 bound holds. This is not a claim that
other uncontrolled orders remain fixed. An explicit example in the
original split masks with $k=2$ is $u=13508+4469i$: its first two legs
have squares at the distinct ideals generated by $2+i$ and $2-3i$,
respectively, while $c$ is squarefree. The factorization used to verify
this witness is included in the checker.

## Sharp coefficient on the original jointly controlled branches

On the original CP372 branches with all the stated squarefree controls,
write $Q=3h-R_{\rm clip}$ and $A(u)=|1+1/(4ub)|$. Then
$\exp(2Q)=2\cdot 5^{(2k-3)_+}/A(u)^2$. The largest possible $Q$ occurs
uniquely at $u_*=28+79i$, on $k=2$, and the least constant $C$ for
$\Lambda(T,F)\le Ch+3\sum_{\mathfrak p\in T}\omega_{\mathfrak p}$ on
these whole branches is
$$
 C=1+\frac{\log(7960168000/795973369)}{\log(199004200)} .
$$
These are unrestricted-branch statements, before additionally imposing
any positive cutoff in the source gate.

Here is an exact finite verification with a proved cutoff. For $k\le1$,
$A\ge1-1/(2\sqrt{40})>9/10$, so $\exp(2Q)<5/2$. For $k=2$,
minimize $A^2$; a competitive point must have
$A^2\le A(18+149i)^2=8131169929/8131344800<1$. The inequality
$1-A^2\le1/(2N(u))$ then forces $N(u)\le4065672400/174871$.
The $k=2$ congruences in this radius are $m$ even, $n$ odd,
$m+2n\equiv1\pmod5$, and $m+68n\equiv25\pmod{125}$. The eight
candidates are $(18,149),(28,79),(38,9),(58,119),(68,49),(98,89),
(108,19),(138,59)$. Direct rational comparison of
$N(c)^2/(16N(u)N(b))$ gives the unique minimum
$795973369/796016800$ at $u_*$. The winner is admitted: the three
factors decompose as $\pi^2(16+5i)$, $w(54+25i)$,
and $(8+5i)(14+11i)$ respectively, with other norms the distinct
rational primes $281,3541,89,317$.

For the sharp coefficient, the same point minimizes $H^2$ on the
admitted $k=2$ branch. To compete requires $N(u)\le7082$ since
$N(b)>N(u)$; among the eight residues this leaves $(38,9),(28,79)$
and $(68,49)$. The first is not admitted since $c=(3-2i)^2(1+6i)$;
the last has the same $N(u)$ as the winner but larger $N(b)$.
Thus $Q/h$ is maximized at the winner on $k=2$. On $k=0,1$ the
modulo-10 residues of $(m,n)$ are $(6,5),(8,9)$ respectively,
so $H^2\ge18056>(5/2)^{10}$ and $Q/h<1/10$.
The winner has $Q/h>1/10$ since $\exp(2Q)>10$ but $H^2<10^{10}$.
This proves the coefficient including its attained equality for
optimal place and frame choices.

## Stable finite observations do not recover the sharp slack

Fix a cylinder as above through an admitted point and refine it to one
class modulo $I$, preserving the original $w,\pi,\bar\pi$ data. Choose a
new split prime ideal $\lambda=(\varpi)$ with rational residue
characteristic $\ell>3$ not dividing $N(I)$. Take a fixed positive
integer $\Delta\in I$ with $\Delta\equiv2\pmod\ell$ (a positive
multiple of $N(I)$ suffices). For any $j\ge2$ add the class
$u_{\rm b}=u_{\rm g}+\Delta\equiv\varpi^j\pmod{\lambda^{j+1}}$.
The good parameter is congruent to $-2$ at $\lambda$ and hence all
its three legs are units there; the bad one has $s_\lambda=2j$.
The CP372 squarefree sieve still supplies arbitrarily large good
parameters in this refined class in the lower wedge. Both parameters
remain in the original marked cylinder, have the same folded output,
and eventually clear any fixed height gate. The archimedean logarithms
change by at most $2\log(1+\Delta/|u_{\rm g}|)$ since translating a
positive real amount increases each leg's modulus by at most that
relative factor before forming products.

For the single actual set $T=\{\lambda\}$ the maximal source
proximity difference is $j\log N\lambda+o(1)$ as the good parameters
grow. For the optimized set, write
$W=\log|1+1/(4ub)|$ and let $O=\sum(s_{\mathfrak p}-3)_+
\omega_{\mathfrak p}$. Then the optimized proximity less the set cost
and one height is $3h-R_{\rm clip}=O-W$. The bad point has all the
good point's overflow at the original marked places, and adds at least
$(j-3/2)\log N\lambda$; $W$ tends to zero on both sequences.
Hence the optimized value also has a gap at least
$(j-3/2)\log N\lambda-o(1)$. The unique worst set changes membership
of the unobserved place. This obstructs uniformly accurate recovery
from fixed finite marks and arbitrarily close real approximations.
It does not compare equal *exact* archimedean coordinates, and it
does not show failure of the Boolean condition 260.

[Exact reproduction](../../computations/check_gaussian_all_frame_proximity.py)
checks actual finite frame choices, the set-cost optimization, one-leg
margins and the sharp finite enumeration and a translated CRT fixture. The result is a scoped
rederivation, not the general source theorem or a many-term abc proof.

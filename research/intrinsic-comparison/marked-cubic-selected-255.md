# The selected cubic height gate with prescribed local and real marks

This extends the explicit [CP402 proof-selected cubic witness](native-proof-selected-255-witnesses.md), not Alpöge's general height theorem. Work in the same actual cyclic cubic field $K=\mathbb Q(\theta)$, $\theta^3+\theta^2-2\theta-1=0$, with integral basis $(1,\theta,\theta^2)$ and discriminant 49. Fix a positive integer $t$, and use the exact symbolic source threshold $A_3$ pinned in CP402. Fix one compatible nonempty integral ideal coset $u_*+J_0$, of modulus norm $D=N J_0$. It can retain the original $u\equiv2\pmod{(4)}$ as well as finitely many exact local evaluations or valuations (specify an appropriate residue modulo the next ideal power). Incompatible requirements are not covered.

Choose two named short embeddings and rational open intervals $I_1,I_2\subset(1/4,2/3)$ in them. The real marks may vary with the eventual large rational prime $p$: a specified effective rational interval rule is allowed, provided its width product $W(p)$ is at least $c p^{-1/t}$ for a fixed positive rational $c$ at that prime. This inequality can be tested exactly as $pW(p)^t\ge c^t$. One can also use rational inner intervals to certify a prescription with real endpoints. The result below gives a finite exact selector retaining the whole compatible local cylinder and both short intervals.

## Covering every specified ideal coset

The covering input alone has since been strengthened: the [two-combination proof](cp409-open-box-covering.md) guarantees a point in every translated open box at volume $453.803N(J)$, or at the smaller exact coefficient $(999/130)^3$. The selector below retains its original constants and certified arithmetic.

For a nonzero integral ideal $J$ with $Q=NJ$, the real embedding lattice has covolume $7Q$. Each nonzero vector has product of absolute coordinates at least $Q$, since its principal ideal lies in $J$. Rescale an open rectangular box of volume $V$ by a positive diagonal map of determinant one to a cube: both these properties persist.

Normalize the successive sup-norm minima of the rescaled lattice by $Q^{1/3}$ and write them $a\le b\le d$. Each is at least one, and Minkowski's second theorem on the cube gives $abd\le7$. In fact $b\ge 2^{1/3}$. Otherwise two independent lattice vectors would each have all three absolute coordinates between $1/2^{2/3}$ and $2^{1/3}$ in this normalization. Choose their sum or difference to cancel the signs in at least two coordinates. The product of its absolute coordinates would be less than
$$
 2s(s-s^{-2})^2=1,\qquad s=2^{1/3},
$$
contradicting the norm lower bound.

With $r=1259/1000<2^{1/3}$, we have $a+d\le 1+ad$, so $a+b+d\le1+b+7/b\le1+r+7/r$ since $b\le\sqrt 7$. The cube of this last bound is strictly less than 480. Centered parallelepipeds on three independent vectors at the successive radii cover every translate of the vector space, with sup radius at most half the sum of those radii. Thus **every** ideal coset meets every open embedding box of volume greater than $480Q$. The parallelepiped can be that of a proper sublattice; this does not weaken the assertion about the full coset.

## A bounded selector at the endpoint width

Put $C_*=7\cdot481$ and $K_0=C_*D/c$. Choose a split rational prime $q$ exceeding $D$, $C_*$ and every marked residue characteristic, with $q^{2/t}>80K_0^2$. Choose a second split rational prime $p>\max(q,2^{24A_3})$. Both choices have a finite specification: for either integer bound $M\ge7$, take the least prime divisor of $f(M!)$ for $f=X^3+X^2-2X-1$. Every prime up to $M$ is excluded by $f(M!)\equiv-1$ modulo it, and the degree-one unramified prime $(p,\theta-M!)$ over the resulting rational prime implies complete splitting in this cyclic field. Take that prime ideal as the chosen mark $\lambda_p$ and similarly $\lambda_q$ using the first bound.

Impose $u\equiv0\pmod{\lambda_p\lambda_q}$ together with the original coset. By coprimality this is one coset of $J=J_0\lambda_p\lambda_q$ of norm $Q=Dpq$. At the chosen $p$, set $L=C_*Dq/W(p)$. Use the long interval $(Lp,2Lp)$ and the two prescribed short intervals. Divide the long interval into seven disjoint open intervals of equal length. Each resulting embedding box has volume $481Q$, so each contains a point of the coset.

For either rational prime, the three undesired conditions are divisibility by the square of its selected ideal or by either of its other two prime ideals. Each undesired condition describes another ideal coset inside the original one, of modulus norm $pQ$ or $qQ$ respectively. It meets the full combined box in **at most one point**. Indeed two distinct points would differ by a nonzero vector with coordinate product in absolute value less than the combined box volume $C_*Q$, contradicting the ideal norm lower bound. Thus the six undesired conditions cannot exclude all seven points. The resulting $u$ has exact order one at each selected prime and neither other prime over either rational prime divides $u$. This last assertion is about $u$, not the other two factors $u+1,2u+1$ at the unselected primes.

A finite algorithm enumerates the coefficient triples of $u$ in the integral basis, checks congruences, algebraic inequalities, and the six exclusions, and takes the first successful triple in a fixed order. The interval $[-\lceil28Lp\rceil,\lceil28Lp\rceil]^3$ suffices for the enumeration: the embedding matrix has determinant of absolute value seven, its entries are bounded by four, its inverse entries by $32/7$, and the embedding coordinates are all less than $2Lp$ in absolute value. No density statement or evaluated large cutoff is required.

## The exact two height gates and the clipped comparison

Apply the [exact primitive-tail formulas](same-fibre-255-260-gates.md) to $y=(-2ub,uc',-b)$ with $b=u+1$, $c'=2u+1$. If $v$ is the long embedding of $u$, each of the two terms defining the minimum annihilator height is greater than $(\log v)/3$. This exceeds $A_3(1+\log49)$ because $v>p$ and $\log p>24A_3\log 2$. The full tail height $h_y$ is the sum of those two terms, so passes the gate as well. This does not substitute a height on just one embedding for the shortest field-linear annihilator height.

On each of the short embeddings the exact tail maximum $(1+x)\max(1,2x)$ is at most $20/9$. At the long embedding it is $2v(v+1)<4v^2$. Consequently $\exp(3h_y)<20v^2$. The selected places contribute at least $(2/3)(\log q+\log p)$ to the clipped radical since $u$ has order one and both $u+1,2u+1$ are units there. All marked local contributions are retained. The width assumption gives $v<2K_0 q p^{1+1/t}$, and the choice of $q$ gives
$$
 \exp(3h_y)<80K_0^2q^2p^{2+2/t}<(q^2p^2)^{1+1/t}.
$$
Hence $R_{\rm clip}>[t/(t+1)]h_y$ on these actual witnesses, independently of using the source conclusion. The tail bound is not asserted for the unreduced four-coordinate height.

For fixed intervals a single fresh $p$ suffices: take $L=481D/W$, take $p>\max(2L,(16L)^t,2^{24A_3})$ and outside the marked residue characteristics, and use one long interval $(Lp,2Lp)$. The norm of the resulting $u$ is less than $(8/9)Lp<p^2$, which guarantees the selected order one directly. The second fixed prime above is what buys the endpoint moving intervals without relying on that norm bound. The result includes short intervals shrinking at combined exponent $1/t$. In this specific construction, if $W(p)$ is comparable to $p^{-\eta}$ with fixed $q$, then $h_y=(2/3)(1+\eta)\log p+O(1)$. The contribution from just the two designated primes is $(2/3)\log p+O(1)$, which does not certify the desired comparison for $\eta>1/t$. This is a limit of this two-prime lower bound, not a general obstruction. Independently, two points of the same refined ideal coset in those short intervals have long-coordinate spacing greater than $Q/W(p)$ by the same norm argument.

For a small exact structural control, the checker uses $u=30471190+85378376\theta+37996952\theta^2$. Its two short embeddings lie in $(0.411,0.412)$ and $(0.611,0.612)$, while the long one lies in $(196019952,196019954)$. It retains $u\equiv2\pmod4$ and exact order one of $u+1$ at the ramified prime over 7. The selected degree-one ideals over 13 and 29 each divide $u$ exactly once, and no other primes above them divide $u$. Its exact norms and clipped product are tested with rational interval arithmetic. This toy control does not claim to evaluate or exceed the actual $A_3$ cutoff.

[Exact controls](../../computations/check_marked_cubic_selected_255.py).

[Lean covering arithmetic](../../computations/formal/cp409/CubicCoveringArithmetic.lean) and [endpoint height budget](../../computations/formal/cp409/EndpointHeightBudget.lean) verify the numerical and logarithmic steps under the displayed assumptions. They do not prove the lattice or CRT construction.

For a different ordering of the selected primes, see the [simultaneous 255/260 selector at arbitrary short widths](marked-cubic-selected-255-260-arbitrary-width.md). It chooses the auxiliary prime after the widths are supplied, without a height bound in the first prime alone.

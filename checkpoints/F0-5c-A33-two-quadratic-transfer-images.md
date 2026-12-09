# The exact raw obstruction image for both quadratic Kummer lines

For the second field $K_3=\mathbb Q(U)$, $U^2=1290$, put $r=4U/215$. On the squareclasses of all $S$-units, the actual co-restricted triple
$$
 E_3(t)=\operatorname{cor}\big((-r,t),(1-r,t),(1-\lambda,t)\big)
$$
in the last three coordinates $d_2,d_3,d_4$ has rank eight. Its two-dimensional kernel has exactly the four norm squareclasses $1,15,-714,-1190$. Representatives with zero raw obstruction include $10(10+U)$ of norm class $-1190$ and $6(24+U)$ of norm class $-714$. The two independent first-field representatives are given in the companion calculation.

More precisely, the two full obstruction images intersect in a space of dimension two supported on the common coordinate $d_2$. A basis has local bits supported on $\{2,3\}$ and $\{7,\infty\}$, respectively. Their sum map on the 20-dimensional pair of squareclass groups has rank $8+8-2=14$ and kernel dimension six. The residual norms of pairs with total raw obstruction zero form exactly the four-dimensional product
$$
 \{1,15,-714,-1190\}\times\{1,15,-714,-1190\}.
$$
Thus the extra two cancellation directions allow additional choices of the specified mod-eight lift, with no additional residual norm pairs. These assertions concern the raw corestricted Brauer obstruction. The larger global residual lifting image in the separate Poitou–Tate calculation allows changes of the mod-eight cohomology class.

For the proof use the Steinberg transfer identity from the companion note. For $t=x+yU$ and $n=x^2-1290y^2$, put $B=215y$. Then the three components are
$$
 (-1290,x)+(Bx,n),\quad
 (25585,4x+B)+(B(4x+B),n),\quad(25585,n).
$$
For vanishing arguments the checker uses $(a,ba)=(a,-b)$ and the projection formula. The two real embeddings, four ramified primes $2,3,5,43$, and the split primes $7,17$ give $S$-unit squareclass dimension ten. An independently certified basis is
$$
 -1,2,3,5,7,17,U,10+U,24+U,36+U .
$$
The script verifies their independence using Legendre characters at split primes. The discriminant is $5160$, so the Minkowski bound is below 36. The split rational primes below that bound outside $S$ are $11,13,19,23,31$. For these respectively, $x+yU$ with $(x,y)=(27,1),(4,1),(25,1),(18,1),(40,1)$ has norm exactly divisible by the named prime and otherwise supported in $S$. As for the first field this gives trivial $S$-class group, hence every unramified-outside-$S$ $\mu_8$ class comes from an $S$-unit. Evaluation of the full seven-place corestrictions on the ten generators and binary linear algebra give the claimed ranks, intersection and residual norm images. The standard-library program `check_second_norm_space.py` reproduces these statements with the two companion norm programs in the same directory.

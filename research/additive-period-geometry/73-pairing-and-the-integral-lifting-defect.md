# AP131. Cancellation in the integral lifting defect

Let $K(N)$ and $K_2$ be as in the fine-torsion notes, with $N=T,L$. Let $A=\partial_T(K(T)[2])\subseteq K_2[2]$, and use $u,u_D$ for the primal and dual rational fine dimensions. Then
$$
 \dim A/(A\cap 2K_2)=1,\qquad
 \dim A/(A\cap 4K_2)=2 .
$$
An explicit nonzero pairing of order-two classes is
$$
 x=(m_2+m_4)\chi_{-15},\qquad y=(e_1+e_3)\chi_{17},
 \qquad \langle\partial_T x,y\rangle=\tfrac12\ \in\mathbb Q_2/\mathbb Z_2 .
$$
Thus one primitive order-two factor splits off on each side under the boundary pairing, and the second detected residual boundary has exact height one in $K_2$. These assertions measure divisibility **inside the local-global kernel**, where AP124's global cohomology filtration alone does not determine it.

* If $u_D=1$, then $K_2/A\simeq(\mathbb Z/2)^2$. In particular the entire CB64 defect $K_2/\partial_T K(T)$ is elementary abelian. Twice any full integral tuple in the rational dual localization image comes from global integral cohomology, allowing the local torsion changes in CB64.
* If $u_D=0$ and the long factor of $K_2$ has order $2^t$ with $t\ge3$, then
$$
 K_2/A\simeq(\mathbb Z/2)^2\oplus\mathbb Z/2^{t-\epsilon}
\quad\text{for an }\epsilon\in\{0,1\}.
$$
* The minimal number of generators of the full defect is at least $1+u-u_D$. In particular it is nontrivial if $u_D=0$ or if $u>0$.

## The finite duality calculation

Write $S_n(N)$ for the kernel of localization at $S=\{2,3,5,7,17,43,\infty\}$ on $H^1(G,N/2^n)$. Under coefficient inclusion these groups embed into $K(N)$: a global invariant boundary has nonzero reduction modulo two somewhere locally unless the boundary is zero. Indeed the five global invariant boundaries have independent nonzero residual classes by CB72 and AP124, and total localization on the global $S$-unit squareclasses is injective. This also handles the global dual invariant that vanishes at the dyadic place alone.

Poitou–Tate gives the perfect pairing between the full compact kernel on $H^2(G,T)$ and $K(L)$, and the corresponding pairing with the two coefficients exchanged. On finite elements the two coefficient boundaries are adjoint up to sign:
$$
  \langle \partial_T x,y\rangle=\pm\langle x,\partial_L y\rangle .
$$
For a finite-level description, embed $x,y$ into the strict groups at a common sufficiently high level $n$. Such a level exists by taking denominators of the finitely many local coboundaries. Reduction of $\partial_T x$ modulo $2^n$ is the connecting map of $0\to T/2^n\to T/2^{2n}\to T/2^n\to0$ on this representative. The finite Tate dual sequence is the same coefficient sequence for $L$ with its arrows reversed. The connecting homomorphisms are adjoint under finite Poitou–Tate duality: in the compact-support cup-pairing complex this is the Leibniz identity for the two differentials after choosing lifts of the two cocycles, including their local primitive cochains. Changing either lift adds a coboundary. Passage to the finite strict subgroups, or equivalently their pairs with the locally trivial $H^2$ kernels, gives the displayed identity. For order-two values its sign is immaterial.

More particularly, for $z\in K(T)$, its boundary annihilates $S_n(L)$ exactly when $\partial_T z\in 2^n H^2(G,T)$. The reduction of the boundary is locally zero and finite Poitou–Tate identifies the locally zero part of $H^2(G,T/2^n)$ perfectly with $S_n(L)^\vee$. The coefficient exact sequence identifies the kernel of reduction with $2^nH^2(G,T)$. Use the same criterion after exchanging $T,L$. For residual $z$, the condition is precisely that its residual representative lies in $J_{n+1}$ (respectively $I_{n+1}$); invariant boundaries are contained in every lifting image. Thus this test does not require the evaluation of a particular local trivialization of the full cohomological pairing.

For completeness the dual strict groups at the small levels used here can be computed by the same denominator test as in the preceding note. Use the four normalized classes
$$
 e_1\chi_{-15},\quad e_3\chi_{-15},\quad
 (e_1+e_3)\chi_{17},\quad e_1\chi_{17}+e_3\chi_{-903}
$$
as a basis of $K(L)[2]$. In binary masks ordered in this manner the residual space $S_2(L)[2]$ has basis $1,2,12$; $S_3(L)[2]$ is all four dimensions. The space $2S_3(L)[4]$ has basis $1,14$. A strict $S_n$ class cannot have order $2^n$, since its unscaled residual is locally trivial at every place in $S$ and the $S$-unit localization is injective. Hence $S_2(L)$ has order $2^3$, and $S_3(L)$ has order $2^{4+2}$ and exponent four. The four-torsion theorem shows that $S_3(L)=K(L)[4]$.

The full residual primal fine space lies in $J_3$, by AP124. Therefore $\partial_T(K(T)[2])$ annihilates $S_2(L)$, a codimension-one subspace of $K(L)[2]$. In the opposite direction $y=(e_1+e_3)\chi_{17}$ fails the global mod-eight lifting equation in CB73 and is fine. Thus $\partial_L y$ has nonzero reduction modulo four and is detected on the two-dimensional $S_2(T)$. The strict table at level four gives masks $7,8$ in the primal residual basis. Mask 7 is doubled in $K(T)$, so pairs to zero with the order-two boundary $\partial_L y$. Detection therefore occurs on mask 8, giving the explicit pairing above. This establishes rank one on $K(L)[2]$.

Similarly, on $K(L)[4]=S_3(L)$ the pairing rank of the primal residuals is the codimension of $J_4$ in their residual fine space, which is exactly two by AP124. The torsion in the compact kernel is $K_2$, the Pontryagin dual of $K(L)/K(L)_{\rm div}$. For every $s$, $K(L)[2^s]$ maps onto $(K(L)/K(L)_{\rm div})[2^s]$ by divisibility. Consequently its annihilator in $K_2$ is $2^sK_2$. This proves the two height statements. There is an independent rank-one check which avoids the adjoint-boundary identification for the numerical heights. If $A$ annihilated all of $K(L)[2]$, it would lie in $2K_2$. The image of $K_2[2]\cap 2K_2$ modulo $4K_2$ has dimension only one, because the eight-torsion calculation gives exactly one cyclic factor of order four. This contradicts the already proved rank two on $K(L)[4]$. Together with the codimension-one upper bound from $S_2(L)$, this proves the primitive rank directly. The adjointness of the two coefficient boundaries additionally identifies the explicit pair. 

Finally $K_2$ has two factors of order two, a single order-four factor and $1-u_D$ further factors of order at least eight. In its order-two subgroup the height filtration is in standard cyclic coordinates: height zero sees the order-two summands, height one sees the order-four summand, and height at least two sees the possible long summand. A subgroup of the socle with the displayed successive dimensions has the stated quotient, by triangular changes of cyclic generators; a lower-height generator can be changed by adding a higher-height socle element. After removing $A$, the quotient has $3-u_D$ generators. Only $2-u$ generators of the finite part of $K(T)$ can have order larger than two by the primal eight-torsion theorem. Its divisible subgroup maps to zero. The remaining boundary therefore removes at most $2-u$ generators, giving the full-defect lower bound. Its exact order, and any further cancellation from higher fine torsion, remain unresolved.

The exact finite calculation is in **check_c27_fine_pairing.py**, beside **check_c27_fine_eight.py**. The duality used here is the natural finite local and global pairing of [Milne, Arithmetic Duality Theorems, chapters I.2 and I.4](https://www.jmilne.org/math/Books/ADTnot.pdf), with the compact/discrete passage and index interpretation of [CB64](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f9d3f3bba1fc0000b550c33fa067bb01a4386497/research/grh-comparison/38-selmer-ranks-integral-defect.md).

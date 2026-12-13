# AKS18–21 — Global pre-dlog Kummer root-stack base, independent degree and exact comparison obstructions

F0.7a / F0.5c-D, CP-074. Base CP-073 b57c608305040fe2c1dbb6f6c6b813cad05e537b. We construct a genuine global arithmetic **test** stack with a canonical independent finite-real cotangent determinant, together with actual Kummer extensions before dlog. This is the classical root-stack/1-motive geometry, not an identification with Scholze's hypothetical Weil-type space. The crucial nonzero rational marked comparison to an independently bounded base line remains open. See [AKS22–23](87-three-channel-kummer-compression.md) for the actual FL19 coefficient interface.

Use the primitive positive triple a+b=c and h=log c, S={p:p|abc}, R=prod_(p∈S)p. Exclude (1,1,2) only where two independent marked logarithmic directions are needed. Write U_S=Spec Z[1/R]. Coefficient prime ell and residue prime p are distinguished throughout.

## AKS18. An actual global pre-dlog base and its independent canonical determinant

### Compatible global Kummer root stacks

For every integer N>=1 form the usual simultaneous root stack X_(S,N) along the reduced Cartier divisors [p] of Spec Z, p∈S. An object over a test scheme is an N-th root of each divisor line with its section and specified N-th power isomorphism; morphisms preserve these data. Since the divisors on Spec Z have their canonical positive prime equations, this has the explicit presentation

    B_(S,N)=Z[z_p : p∈S]/(z_p^N-p : p∈S),
    Y_(S,N)=Spec B_(S,N),
    X_(S,N)=[Y_(S,N)/(mu_N)^S].

The group acts by scaling the roots individually. The monomial basis, with exponents between 0 and N-1, proves B is finite free over Z. This is the fppf quotient by a diagonalizable finite flat group scheme, also when a residue characteristic divides N. It is not replaced by a normalized constant finite action groupoid. Equivalently use the line-and-section definition, independent of coordinates. The maps for N|M, z_p->z_p^(M/N) in ring direction and the corresponding power maps on the stabilizers, compose exactly; forgetting primes gives the maps between different supports. On U_S the cover is a torsor and the quotient is U_S. Over a completion at p∈S the other root stacks are trivial since their divisor sections are units. The resulting local stack is [Spec Z_p[z]/(z^N-p)/mu_N]. These are the standard root stacks; for the general quotient presentation and coherence see Talpo–Vistoli, *Infinite root stacks and quasi-coherent sheaves on logarithmic schemes*, [arXiv:1410.1164v2](https://arxiv.org/abs/1410.1164v2), Lemma 3.12 and Corollary 3.13 (pp. 15–16 of the PDF, inspected). We do not need an assertion about cohomology of the infinite limit stack to prove the finite statements below.

Let L_S=⊕_(p∈S) Z e_p, with u(v)=prod p^(v_p) in U_S^× (positive rational S-units). The toric 1-motive [L_S -> G_m] over U_S has finite realizations H_(S,N) with exact sequence

    0 -> mu_N -> H_(S,N) -> L_S/N -> 0.

On U_S the sheaf consists of pairs (v,w) with w^N=u(v), modulo the pairs (Nv',u(v')). This is the usual smooth 1-motive of Deligne, *Théorie de Hodge III*, §10.1, in particular (10.1.5) and (10.1.10) ([original PDF](https://www.numdam.org/item/10.1007/BF02685881.pdf), pp. 56–59; definition and smooth realization inspected). Over the root stack the **same finite sheaf extends**: on its chart Y use the split finite flat group scheme (L_S/N)×mu_N, with descent action on (bar v,ζ) by

    (g_p)_p : (bar v,ζ) -> (bar v, ζ prod g_p^(-v_p)).

This fixes the corresponding w=ζ prod z_p^(v_p) over U_S. It is well defined modulo N and respects multiplication, so fppf descent gives a finite flat group scheme over the stack. The maps from M to N on these sheaves are reduction of the lattice and the power M/N on the roots of unity, compatible with the chart maps; hence all orders are coherent. This direct construction works without dividing by N at wild primes. The fiber over a marked exponent vector is its actual Kummer root torsor. Negative exponents make sense in the torsor description even on a boundary where root sections are not units. If a sign is needed, tensor with the ordinary Kummer torsor of -1; the free positive lattice used here does not identify that torsion sign with a free direction.

Over Q this system gives the actual global Kummer extensions, with top L_S⊗Z_ell and bottom Z_ell(1). Restriction to local fields retains both the valuation and unit phase at coefficient prime p=ell. Over the real place positive roots have a canonical real choice and the Betti logarithmic period of e_p is log p with common period 2πi in the bottom (the usual Betti realization of the toric 1-motive). None of this is an ordinary derivation of a rational constant. It gives a global family of root-choice groupoids and Kummer classes before taking dlog, but not a construction of the full nonabelian Steinberg tower, its supported elliptic coefficients, or a new Weil geometry.

### Exact intrinsic ordinary and logarithmic cotangent determinants

At p∈S put A=Z_p, B=A[z]/(z^N-p), uniformizer z, Y=Spec B and X=[Y/mu_N]. The atlas Y->X is a finite flat group-scheme torsor. Ordinary cotangent transitivity on algebraic stacks and flat base change along this torsor give

    L_(Y/A)=[B --N z^(N-1)--> B],
    L_(Y/X)=[B --N--> B].

Both have degrees -1,0. For the second, pull back the cotangent of mu_N at the identity. The actual map from the first complex to the second has degree -1 multiplication by p, degree 0 multiplication by z: use z' = z w, w^N=1, on the action torsor. The relation z'^N-p maps to p(w^N-1), and dz' maps to z dw at w=1. Hence

    L_(X/A)|_Y ≃ [B/p --N--> B/z][-1].

Here the displayed unshifted complex has degrees -1,0. Both chain-map coordinates are injective, so the cone is represented by their termwise quotients; transitivity shifts it by [-1]. At tame N (p∤N) its only cohomology is degree zero of length N-1; at p|N it has degree-zero length N and degree-one length one. Its signed length is N-1 **at every prime and every root order**, even though the ordinary different of B/A has length N-1+Nv_p(N). The different of the wild torsor was not dropped; the second cotangent complex cancels its growing part by an actual transitivity map.

The stack is generically Spec Q_p, so the ordinary cotangent determinant has a canonical generic acyclic trivialization. For a two-term complex [B --f--> B] in degrees -1,0 the determinant lattice in its canonical generic trivialization is f^(-1)B. Transitivity therefore gives for det L_(X/A) the lattice z^(-(N-1))B on the atlas. This also follows from the signed length above.

For the logarithmic version give X the root divisor log structure and use an ordinary smooth atlas instead of making any assumption about a nonsmooth atlas in log cotangent theory. Write

    Z=Spec A[t,u^±1]/(t^N u-p),   X=[Z/G_m],
    λ acts by (t,u)->(λt,λ^(-N)u).

This is the same root stack: the choice of a frame of the root line with its N-th power trivialization gives precisely the displayed equation. The atlas is strict for the log chart t. We use the logarithmic cotangent of a log stack defined by its map to the stack Log of log structures on the base, and strict smooth transitivity (ordinary cotangent transitivity for that map); see Olsson, *Logarithmic geometry and algebraic stacks*, Theorem 1.1 and the definition of Log ([PDF](https://math.colorado.edu/~casa/seminars/reading/logG/papers/olsonnLogStacks.pdf)). Here the regular log-polynomial presentation computes the log complex explicitly. Over trivially logged A the log cotangent of Z is [O_Z -> O_Z²] with arrow p(N,1) in log coordinates dlog t,dlog u. The arrow to the ordinary smooth relative cotangent of the atlas is the row (1,-N) in degree zero, by the displayed action, and is zero on the relation in degree -1. It is surjective in degree zero, with kernel generated by (N,1). Consequently the pulled-back logarithmic cotangent of X is

    [O_Z --p--> O_Z].

The actual map from the pulled-back log cotangent of (A,p) over A is a quasi-isomorphism: the base chart generator maps to t^N u, its differential to (N,1), and its regular relation to t^N u-p. Thus this is the canonical base log cotangent, not merely an agreement of ranks. Equivalently the relative log cotangent over (A,p) is zero in this chart. This argument uses a strict smooth atlas and the actual relation, including when p|N; it does not assert an equivalence of arbitrary wild log-prismatic coefficients on a root stack. The corresponding relative scalar cancellation after Frobenius-twisted reduction is a necessary pointed FW test using AKS6's theorem on the actual scheme charts, not a new general theorem defining FW/Nygaard for stacks.

These calculations glue on X_(S,N) (away from S the morphism is an isomorphism). Define the degree of its determinant line with unit norm in the canonical rational acyclic trivialization at the real place and finite contributions pulled back to a local root atlas and divided by its ramification index N. This is an independently specified normed line; the normalized valuation is unchanged by a further extension or change of divisor frame. The root-line description also makes the construction intrinsic. We obtain the exact degrees

    deg(det L_(X_(S,N)/Z)) = (1-1/N) log R,
    deg(det L^log_(X_(S,N)/Z)) = log R.

Thus a global Kummer base has an independently bounded canonical determinant, with exact tame/wild cancellation. The logarithmic determinant is the pullback of the degree line of AKS13. The ordinary determinant approaches it as N grows; their relative index on the local root atlas is one uniformizer layer, or (log p)/N after normalization. The ordinary and log cotangent maps themselves are generically zero on these stacks: the generic fiber is still Spec Q. In particular pulling the actual marked section into the root stack gives only a torsion log differential, not a nonzero rational map into its determinant. A determinant of a rationally acyclic cotangent is not a rational differential operation. The independent degree calculation therefore does **not** solve AKS5 or evade AKS17 for a comparison factoring through its specified residue maps. The positive result is a concrete independent global base determinant and pre-dlog Kummer object on the same classical stack; the missing rational relative KS operation remains essential.

## AKS19. Exact tensor-nerve comparison and bounded graded coarse descent

Let A be any complete DVR with uniformizer pi, B=A[z]/(z^N-pi) and G=mu_N acting by scaling z; this is also available over an actual FL24 good field. Compare the true underlying flat tensor nerve of B/A with the action nerve of [Spec B/G]. At cochain degree q (q+1 factors) there is the actual ring map

    B^{⊗_A(q+1)} -> B[w_1,...,w_q]/(w_i^N-1),
    z_0 -> z,  z_i -> z w_i.

We use the first B factor on both sides. The target is finite free B, including when mu_N is nonreduced. On the monomial bases with each exponent 0<=a_i<N the map is diagonal multiplication by z^(sum a_i). Therefore it is injective, with exact cokernel a direct sum of B/(z^(sum a_i)). Its maximal exponent is q(N-1), and its determinant length is

    q N^q (N-1)/2.

Per rank and normalized by N this is q(1-1/N)/2 in units of log norm(pi). This explicitly measures the difference between the two nerves, even before a coefficient comparison. It is not an assertion that the normalized action nerve is the original tensor nerve, or that simplicial degree can be ignored. The maps are the actual maps of nerves induced by Y->X->Spec A.

There is nevertheless a useful exact uniform result for a **genuinely diagonalizable-equivariant** coefficient. An equivariant B-module is a Z/N-graded B-module M with z of degree one; this follows by expanding the coaction in the basis 1,w,...,w^(N-1) of A[G], so it holds also in residue characteristic dividing N. Taking invariants M_0 is exact. Define the actual comparison

    beta: B⊗_A M_0 -> M,   b⊗x -> bx.

For a homogeneous x_i of degree i, using 0<=i<N, define

    alpha(x_i)=z^i⊗z^(N-i)x_i.

The right factor has degree zero; for i=0 use z^N=pi. Extend additively. Then beta alpha=pi id and alpha beta=pi id, as is checked on the actual homogeneous monomials. Alpha is B-linear: multiplication by z shifts i by one, and at the wrap i=N-1 the relation z^N=pi gives the same formula; multiplication by A is immediate. The formulas commute with all equivariant B-linear maps and are natural in complexes and diagrams. On the cone of beta the map pi id is nullhomotopic by the off-diagonal map alpha in the usual cone convention. This is an exact uniform **one-prime** bound, independent of N and of cochain degree or length of the coefficient tower. For finite free graded B-modules choose a homogeneous basis by graded Nakayama at (z), with degrees a_j. The invariant lattice has basis z^((-a_j) mod N)m_j over A, and the exact comparison exponents are (-a_j) mod N, in [0,N-1]. In particular the normalized determinant index is strictly less than rank times log norm(pi). For an arbitrary shifted line nonzero index can occur; one cannot assert unscaled coarse descent.

For N|M the chart z_N->z_M^(M/N) and group map mu_M->mu_N transport a degree i to degree (M/N)i mod M. The displayed alpha, including i=0, commutes with those actual semilinear transitions after scalar base change in its domain. Thus the nullhomotopies on such a coherent diagram are compatible; any derived limit of the resulting A-linear comparison cones retains the same annihilator pi. This is not an interchange of an infinite tensor product with a limit.

On the simultaneous global chart in AKS18, for grade a=(a_p) use the monomial b_a=prod z_p^(a_p) and complement prod z_p^(N-a_p) in the formula. Their product is R. The identical wrap calculation gives a natural R-inverse of the comparison from invariants. Locally at p discard the other root torsors (or use their unit inverses), giving the preceding p bound. In particular a genuine descended graded coefficient on this base has a reduced-support coarse comparison bound, independently of the increasing root order. The underlying Hopf algebras of the finite Kummer coefficient in AKS18 are actual graded finite free modules to which the comparison applies, and the underlying maps are natural. The inverse is **linear**, not a multiplicative inverse; invariants do not automatically commute with tensor products or supply the required cup maps on a new descended coefficient.

This is a new bounded wild **interface** for C-030: on an actual good-field B_0-linear evaluated coefficient diagram already pulled back from B_0 the radical-root refinement carries the canonical grading and has exact comparison. For a genuinely modified coefficient on the root stack the preceding uniform inverse is available once its actual grading and endpoint/marked maps are established. It does not construct that equivariance for the original supported log-prismatic gauge, identify theta support with the literal original ramified nerve, or descend the wild good field itself. FL24's different and the intrinsic original-model test remain binding. The ordinary and log determinant calculations of AKS18 show cancellation on this stack, not on all wild arithmetic coefficients.

## AKS20. The actual addition relation before dlog and its finite-real quotient price

In the global toric 1-motive let v(x),v(y) be the valuation vectors of x=a/c,y=b/c. Set

    r=a v(x)+b v(y) = a v(a)+b v(b)-c v(c).

Its associated positive unit is x^a y^b, strictly between zero and one. For each nontrivial entry n of the triple put d_n=gcd_(p|n) v_p(n). The content g=gcd coordinates of r divides d_i d_j for any two nontrivial channels i,j: at a prime q at least one of those two integers is prime to q, and that channel bounds v_q(g) by v_q(d_n). Thus g<= (h/log 2)^2. The primitive relation r/g is nonzero and its corresponding S-unit is not an ell-th power in Q for any prime ell (at least one valuation is prime to ell).

In the actual global Kummer extension the connecting class along r is kappa_ell(x^a y^b). By Kummer theory on U_(S∪{ell}) (Picard group zero), the global positive S-unit lattice injects into H^1 of Z_ell(1) with these independent valuation coordinates. It follows that the finite class at modulus ell^m has order ell^(max(m-v_ell(g),0)); the primitive relation has a nonzero class of order ell^m at every level. The root-choice torsor over this relation is the actual fiber of H_(S,N)->L_S/N; it is not canonically trivialized. Kummer exactness for arbitrary N in the fppf topology is [Stacks Project, Tag 03PK, Lemma 59.28.3](https://stacks.math.columbia.edu/tag/03PK), inspected.

Consequently an ordinary extension on the top quotient L_S⊗Z_ell / Z_ell(r/g), with the original bottom Z_ell(1) and pullback the actual Kummer extension, **cannot exist**, even rationally: its pullback to the relation line would have to split, contrary to its nonzero connecting class. This is a pre-dlog obstruction to forming the addition diagonal by simply quotienting the top lattice. The actual relative nullhomotopy problem is the above nontrivial torsor. A derived or nonabelian relation must keep its connecting class. No Steinberg nullhomotopy of the relevant *cup* is inferred from this statement about a degree-one linear combination.

Here is an independent metric test that explains why an inexpensive additive arrow by itself does not solve the problem. In the rational top space with basis e_p set

    D_S=⊕_(p∈S) p^(-1) Z e_p,
    ||v||² = sum_p (v_p log p)² + (sum_p v_p log p)².

The notation v_p here is the coordinate of v. This is the Euclidean metric on the logarithmic absolute-value vector at all finite places in S and infinity; it is positive definite, independently of the triple. The finite lattice is the direct sum of the prime divisor lines; this is a carrying enlargement of the actual top lattice, not that original 1-motive lattice. For s=|S| the Gram determinant in the indicated lattice basis gives

    deg(D_S)=log R - sum_p log log p - (1/2)log(s+1)=log R+o(h)

uniformly, with the upper bound log R+O(1). Indeed only p=2 can contribute a negative log log, and log log p/log p tends to zero; use sum log p<=3h and separate finitely many small primes. Thus this is an independent graded finite-real target retaining prime labels, not the scalar residue line of AKS13.

But the same-bottom integral Kummer extension does not extend to this enlargement at coefficient ell=p∈S: dividing the top generator e_p by p would require dividing its Kummer class by p, impossible by valuation one. The least bottom enlargement at that coefficient is p^(-1)Z_p(1), since pushing out to it multiplies the normalized Kummer class by p and permits exactly that division. Globally, if the top inclusion L_S->D_S is realized by a morphism of toric 1-motives with integer power [m] on the bottom G_m and target on U_S, m must be divisible by every p∈S (the putative image of e_p/p must have p-th power p^m). Conversely m=R works, by assigning e_p/p -> p^(R/p). This gives an actual isogeny comparison with the full bottom multiplier R, not an uncharged enlargement. Its bottom index has total log cost log R when inverted at all finite places.

Also, any global rational marked cotangent map E=x^*Omega(log{0,1,infty}) -> D_S with a nonzero specified p-coordinate has positive norm budget at least

    deg(E) - log p - O(1).

Indeed projection to the line p^(-1)Z with real norm absolute value is integral and has real operator norm <=1/log p. The signed norm identity for a nonzero rational map of lines (product formula) gives the result by subadditivity of positive operator-norm budgets, even with arbitrary auxiliary denominators. In particular on an infinite family with a nonzero specified coordinate at a fixed small prime it has linear cost. More generally the same applies to any proposed target with a cheap projection to such a line on which the prescribed mark is nonzero. A direct sum of prime directions alone is not the needed coupled finite-real realization.

One can in fact construct a **cheap actual additive lattice arrow** after quotienting by the relation, but must retain its determinant and extension obstruction. Define g'=gcd of the coordinates of r in D_S's integral basis, i.e. gcd of the integers p r_p. By the same argument using the other channel (no q among its prime factors), g' divides d_i d_j for any two nontrivial channels, so g'<= (h/log 2)^2. Let Q_S=D_S/(D_S∩Q r) with the orthogonal quotient metric. The saturated kernel is generated by r/g'. The weighted l1 norm of r is a log a+b log b+c log c<=2ch, while the Euclidean finite-coordinate norm is at least c h/sqrt(s) by Cauchy–Schwarz on the c-channel. Since s<=3h/log 2,

    log ||r/g'||=h+O(log(2+h)),
    deg(Q_S)=deg(D_S)+log ||r/g'||=log R+h+o(h).

Use the actual E of FL25, generator e_E with norm 1/sqrt(a²+c²). The marked forms dlog x and dlog y give b e_E and -a e_E. On Q_S the relation holds exactly, so there is a unique arrow f satisfying

    b f(e_E)=bar v(x),    -a f(e_E)=bar v(y).

It is integral by gcd(a,b)=1 and Bezout. It is nonzero: v(x),v(y) are independent for every primitive positive triple except (1,1,2), as is immediate from the disjoint supports (also when exactly one entry is 1). The norm of f(e_E) in the quotient is at most the smaller of ||v(x)||/b and ||v(y)||/a, hence at most C h/c. All finite norms of f are <=1, and its total positive budget is O(log(2+h)). This supplies a genuine inexpensive arithmetic Leibniz-lattice arrow, related to the dual lattice construction of Chapter 18/AD1–5, not a new proof of abc. The target's degree acquired a full height term and the original Kummer extension does not descend to it.

For precision one can track the saturated image **line**, not just the total quotient. Let Lambda be the saturation in D_S of the two-plane spanned by v(x),v(y). Write s_n=gcd_(p|n)(p v_p(n)), zero when n=1. The index of the lattice generated by the two marked vectors in Lambda is

    gamma=gcd(s_a s_b, s_a s_c, s_b s_c).

This follows from the disjoint supports and the gcd of their two-row minors. The saturated image line is Lambda/(D_S∩Q r); the index of the image of e_E in this line is gamma/g'. In a basis of Lambda this follows by taking the determinant of r/g' and v(x)/b in the quotient (or applying Bezout to the two marks). It also proves gamma/g' is an integer. The norm of f(e_E) is exactly ||v(x)∧v(y)||/||r||. The wedge norm is bounded below by (log 2)^2 using a nonzero integral weighted two-minor, and above by C h². Hence the degree of the saturated image line is

    log gamma - log ||v(x)∧v(y)|| + log ||r/g'||
       = h + log(gamma/g') + O(log(2+h)).

No independent upper bound of the required form follows from this identity. In particular proving a uniform upper bound log R+o(h) for this marked image line would already imply sharp abc. This is an explicit example of both a cheap additive arrow and an independent ambient degree, but not a cheap comparison to an independently bounded marked recipient on the original extension. Do not mix the metrics, remove the relation cost, or identify the quotient with an actual pre-dlog Kummer coefficient. The new global base must be genuinely relative/derived rather than an ordinary quotient of the universal toric 1-motive.

## AKS21. Globalizing all second Frobenius marks forces linear auxiliary support

The following obstruction concerns the **actual rational cusp parameters** of FL4/AKS11, not the Tate periods themselves. At an odd active p choose the usual small cusp coordinate x_p=a/c for p|a, b/c for p|b, c/a for p|c. Write x_(p,1)=1-(1-x_p)^p. The ratio x_(p,1)/x_p has numerator containing the cyclotomic factor

    Phi_p(c,b)=(c^p-b^p)/(c-b)        for p|a,
    Phi_p(c,a)=(c^p-a^p)/(c-a)        for p|b,
    Phi_p(a,-b)=(a^p+b^p)/(a+b)       for p|c,

with denominator respectively c^(p-1), c^(p-1), a^(p-1). The p-part of each factor is exactly p by the binomial valuation formula (p odd and the two arguments units with difference divisible by p). No other prime in S divides it: reduce the sum of p monomials at primes dividing either argument, or at a prime dividing the difference where it becomes p times a unit. The non-p part is >1 except possibly the single c=3, p=3 third-channel case: for the first two channels the factor is at least c^(p-1)>p; in the third it is at least (c/2)^(p-1) by convexity, with the c=3,p=3 case checked directly. For p=3,c>3 divisible by 3 this is >p, and for p>=5,c>=p it is also >p.

Every prime q in the non-p part has q≡1 mod p. Indeed the ratio of the two arguments has exact order p in F_q^×, since it is not one and its p-th power is one; q cannot divide either argument. In the third channel equivalently use a/(-b) (q odd). In each fixed cusp channel these non-p prime sets are disjoint for different odd p: the order of the same ratio cannot equal two distinct primes. Thus if T is the union of auxiliary prime supports needed by all these **rational** second endpoints, each selected auxiliary prime can cover at most three original odd primes, one from each channel, and its log is at least that of each covered p. We obtain

    log rad(T) >= (1/3) sum_(p|abc, p odd) log p - O(1).

Here rad(T) denotes the product of its primes, and the fixed exception can be absorbed in O(1). For a=1 only two channels occur, so 1/3 improves to 1/2. For the infinite squarefree pairs (1,b,b+1) of AKS13 (even b) this yields log rad(T)>=h-O(1), since rad(abc)=b(b+1). No assumption on radical sizes of individual large cyclotomic factors is used.

A rational Kummer class of such an endpoint has nonzero valuation at every indicated auxiliary prime q, and at q≠ell its ell-adic rational Kummer realization is ramified (the unramified class space for Q_ell(1) there is zero, or use tame inertia and the valuation Kummer class). Thus any ordinary global Kummer realization requiring all those rational endpoints, unramified outside the original support plus an auxiliary set, must include T except possibly the coefficient prime ell. The cost bound loses at most log ell for that omission; in particular a fixed coefficient prime cannot avoid the linear cost on the squarefree family. This is a support obstruction to globalizing the original two Frobenius **rational sections** in one ordinary S-unit root stack at negligible new conductor, not a lower bound for all possible local-channel derived comparisons. Keep the second endpoints as actual local maps in FL19 and account for any genuine global auxiliary support; do not identify their rational Kummer classes with the actual Tate periods.

Together AKS18–21 supply a concrete independent determinant on a global pre-dlog base, an exact bounded root-chart interface, and two decisive restrictions on direct globalization. They leave the full nonabelian marked comparison and the independent same-object degree inequality open. The local actual coefficient test in [AKS22–23](87-three-channel-kummer-compression.md) is not inferred from scalar root-stack descent.

## CP-086 continuation of AKS19 (same native chart)

[CP086-G](../intrinsic-comparison/graded-lattice-chains.md) gives the exact equivalence with periodic lattice chains, actual tensor convolution/dual and compatible refinements, coarse carries and a one-prime bound for genuine invariant Hom. [S10.3](S10-integral-tensor-comparison.md) computes the distinct extra split-character evaluation on the actual nerve: per-rank extra q ord(N)/(2 ord(pi)), not part of the positive native one-prime inverse. [CP086-B](../intrinsic-comparison/balanced-comparisons.md) proves the full balanced trace-free comparison retains a normalized per-rank positive and negative cost of order a sqrt(q) for N=p^a. These comparisons have different sources/targets; no unscaled original higher supported cup or full Galois/Frobenius realization follows. Use [F0.7b](../intrinsic-comparison/README.md) when proposing a tensorial realization of the actual objects.

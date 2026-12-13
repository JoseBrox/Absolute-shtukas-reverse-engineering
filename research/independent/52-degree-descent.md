# IR50 — From rational Jacobians to the bounded-degree inequality

We isolate one estimate on **integer polynomials evaluated on primitive integer vectors** sufficient for the bounded-degree logarithmic Vojta inequality over arbitrary number fields. The discriminant enters once, with coefficient one. This remains true for the degree of every subspace of the logarithmic cotangent fiber, provided the polynomial input is available in the indicated larger dimensions.

We treat the polynomial estimate as a **hypothesis**. This reduction and its precursor drafts were developed independently of consultation of the December OpenAI papers. The present text was completed after their release came to our attention. OpenAI’s [*Vojta’s conjecture and strong Bombieri–Lang*](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf) has closely related arguments in §§8–11, including a sharper charge for differential subspaces. Its [Proposition 13.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L6544-L6569) also addresses the rational compact input needed in [IR49](51-jacobian-minors.md). These external proofs are being audited separately. No conclusion of the preprint is used here.

Our reductions are qualitative. In particular we do not obtain the towers of equations and constants in the explicit part of the [statement archive](https://alpo.ge/statements_only.tar.gz). For the separate unbounded-degree problem see IR49, which uses algebraic points in its second assertion.

## 1. Statement

Let $X/k$ be smooth proper integral of dimension $a\ge1$ over a number field, $D$ a reduced normal crossings divisor, $A$ big. Take $r\ge1$ and put $d_0=r[k:\mathbf Q]$. Heights, counts and degrees have absolute normalization as in [IR47](49-logarithmic-lines.md). Fix model lattices and Hermitian metrics on $\mathcal E=\Omega^1_X(\log D)$, with bounded adelic changes allowed. Subspaces carry the induced metrics and saturated lattices.

**Theorem IR50.1.** Suppose $\mathrm J_{\mathbf Q}(n)$ of [IR49 §1](51-jacobian-minors.md) is available in dimensions $n\le d_0 a+1$. For any $\varepsilon>0$ there is a proper closed subset $Z\subset X$ containing $D$ such that, for every $P\in X(F)\setminus Z$, $[F:k]\le r$,

$$
h_{K_X+D}(P)\le N_D^{(1)}(P,S;F)+
       \frac{\log|\operatorname{disc} F|}{[F:\mathbf Q]}
                  +\varepsilon h_A(P)+O(1).                         \tag{1}
$$

The locus may be fixed independently of the finite omitted set $S$ and the fixed Weil functions. The constant may depend on them.

If the polynomial hypothesis is available through $d_0(a+\lfloor a^2/4\rfloor)+1$, one may replace the left side in (1) by

$$
\widehat{\deg} U,\qquad
             U\subset\mathcal E_P\otimes\overline{\mathbf Q}         \tag{2}
$$

simultaneously for all ranks, with one locus and constant. In (2) we use the original lattices pulled back to a field of definition of $U$, without recomputing the right side over that field.

In particular, taken in all dimensions, the bounded-degree part of the usual logarithmic inequality is equivalent to the single family of rational polynomial estimates. The converse follows by taking empty boundary and rational points in IR49. The reductions do not assume any estimate on an original marked cup.

We separate the proof into a consequence of rational-point Vojta for **subspaces of rational differentials**, and an application to the permutation of conjugate points. By [IR48](50-one-coordinate.md) and [IR49](51-jacobian-minors.md), the hypothesis gives rational-point logarithmic Vojta on all smooth projective varieties over $\mathbf Q$ through one less than the displayed dimension bound. This is the only Diophantine input in the rest of the proof.

## 2. A height limit on a rational sequence

Let $z_\nu\in Z_0(\mathbf Q)$ be a generic sequence on a smooth geometrically integral projective variety over $\mathbf Q$ of dimension $q$ within this bound. Here generic means that every proper closed subset contains only finitely many terms. Use a scale $H_\nu\to\infty$ such that an ample height is $O(H_\nu)$. Lift the sequence to each fixed smooth projective birational model on its isomorphism locus. Heights of any fixed line bundle there are $O(H_\nu)$ in absolute value, by writing a rational map with forms on a dense open and bounding both signs of a height by an ample height plus a constant.

Pass to a diagonal subsequence over models, line bundles and divisors over number fields. There are countably many. Use the limits

$$
\alpha_Z(L)=\lim_\nu h_L(z_\nu)/H_\nu,\qquad
     b(B)=\lim_\nu N_B^{(1)}(z_\nu)/H_\nu                            \tag{3}
$$

on a model $Z$, with $B$ reduced. Finite changes of the omitted places are immaterial. We can split geometric components over a fixed extension of constants for these calculations. Normalized counts agree off its finite set of ramified primes. For effective $G$,

$$
0\le b(G_{\rm red})\le\alpha_Z(G)
$$

because even the full finite contacts off a fixed set are bounded by the height plus a constant. The same holds for any chosen subcollection of the contacts. We use $\alpha_Z$ additively and $b$ on **unions**.

The functional $\alpha_Z$ is a movable numerical curve class in the convention dual to pseudoeffective divisors. Indeed for any numerically trivial $L$ and ample $H$, the bundles $H\pm jL$ are ample for all $j$, so $\alpha_Z(L)=0$. The functional is nonnegative on effective divisors and hence on their closed cone. One can work on the complex variety: the numerical divisor space and pseudoeffective cone are unchanged under extension of algebraically closed fields here. To see the needed assertions, spread a divisor and, for an effective divisor, its nonzero section over a finite type base over $\overline{\mathbf Q}$. After shrinking take a closed fiber. Algebraic equivalence in the connected family gives the same numerical class, with effectiveness retained. Testing numerical equivalence with curves works by the same spreading argument. The resulting classes on models over $\mathbf Q$ are invariant under automorphisms of the constants, since the points are rational. They are compatible with pullback under birational maps.

The rational hypothesis implies that on every such model over $\mathbf Q$ with strict normal crossings boundary $B$,

$$
\alpha_Z(K_Z+B)\le b(B).                       \tag{4}
$$

Apply it with arbitrary positive tolerance and use genericity. The same argument applies to a dominant rational image of the sequence over $\mathbf Q$, using its own ample height bounded by $O(H_\nu)$.

## 3. From top degree to arbitrary differential subspaces

For a rational subspace $V$ of the generic cotangent of $Z$, write $\mathcal V$ for its saturation in $\Omega^1_Z(\log B)$. Use the double dual of its top exterior power for its determinant. Let $R_B(V)$ consist of those components along which the generic residue of $\mathcal V$ is nonzero. Put

$$
c_{Z,B}(V)=\alpha_Z(\det\mathcal V)-b(R_B(V)).
$$

For $V=0$ take this number to be zero.

**Monotonicity.** Under a smooth birational modification and enlargement of the boundary to a strict normal crossings divisor $B'$ containing the reduced inverse image, $c(V)$ cannot decrease. In fact log pullback on exterior powers maps the old determinant into the new one with effective gap $G$, by saturation at every prime divisor. A new component with nonzero residue not over the old residual support must occur in $G$. Near the generic image of that component the old determinant form is ordinary regular: where it could have had a divisorial pole its residue vanishes, and regularity extends across codimension two. Thus its pullback cannot generate the new determinant with nonzero residue. The assertion about the determinant uses that a subspace with nonzero residue has a basis with just one residual direction at the generic point of the divisor. All other basis vectors reduce independently in the tangential directions by saturation. The new union count is at most the old one plus $\alpha(G)$, proving the claim.

On a fixed $(Z,B)$ write $a_E=\alpha_Z(E)$, $b_E=b(E)$ for each geometric boundary component. For rational weights $0<\beta_E<1$, constant on conjugate components, put

$$
c_\beta(V)=\alpha_Z(\det\mathcal V)
                 -\sum_{E\subset R_B(V)}\beta_E a_E,\qquad
                       \sum_E|\beta_E a_E-b_E|<\xi .                 \tag{5}
$$

Such weights exist for every $\xi>0$, including when some $a_E=0$. In particular
$c_\beta(V)\le c_{Z,B}(V)+\xi$ for a rational subspace defined over $\mathbf Q$, by the union bound. We will use the simultaneous estimate

$$
c_\beta(V)\le 2\xi                              \tag{6}
$$

for **all** subspaces, also on the corresponding finite covers as explained below. The constant 2 is inessential.

For the proof use the orbifold cotangent of the smooth pair
$(Z,\sum_E(1-\beta_E)E)$ on an adapted finite smooth Galois cover as in Campana–Păun [Definition 5.1 and Lemma 5.2](https://arxiv.org/html/1508.02456v4). In codimension one above $E$, in coordinates $x=t^e$, its lattice $\mathcal L$ in the pulled-back logarithmic cotangent has generators

$$
t^{e\beta_E}d\log x,\quad dy_2,\ldots,dy_q .
$$

Off $B$ use the pullback of the ordinary cotangent, including at the extra branch divisors of the adapted cover. Use the pullback movable class divided by the degree of the cover, that is, measure divisors by normalized pushforward. The determinant degree of the saturation of $V$ in $\mathcal L$ is precisely (5). Indeed if there is nonzero residue, one direction pays the indicated power. Otherwise all normal coefficients are divisible by $x$ and there is no loss. The calculation is unchanged by further finite pullback along divisorial discrete valuation rings with the pulled-back lattices.

Here are three details about maximization of degrees in this argument.

* Degree on rational subspaces with saturated lattices is supermodular. The degrees of the sum and intersection together are at least the two original degrees. This follows at each discrete valuation ring by saturating the image of the sum map and using the determinant exact sequence. The divisor gained is effective.
* Degrees in any fixed ambient lattice are bounded above in fixed rank. Project exterior powers in a rational frame, clearing a fixed divisor of poles. A nonzero projection bounds the determinant by that divisor. On a finite normalization one may use determinant divisors pushed to the smooth base, with the same argument. The upper bound and supermodularity persist after adding a real scalar times rank.
* The maximum of any such function, including the zero subspace, is attained and has a unique largest maximizer. To see this take the largest rank attaining the supremum as a rank-wise supremum. If it is below full rank, all larger ranks miss by a uniform positive gap. Two distinct subspaces of this rank close enough to the supremum contradict supermodularity, since their sum has larger rank. An approximating sequence is therefore eventually constant. Supermodularity then gives uniqueness of the largest maximizer.

In particular on the adapted cover apply this argument to

$$
\deg_{\mathcal L}(V)+\theta\dim V,
                     \qquad 0<q\theta<\xi .                        \tag{7}
$$

The unique largest maximizer is Galois invariant and descends as a rational subspace to the base by field descent. Thus the maximum equals that of $c_\beta(V)+\theta\dim V$ on the base. This last expression is invariant under automorphisms of $\mathbf C/\mathbf Q$, by (5) and the numerical construction in §2. The unique largest maximizer consequently descends to $\mathbf Q$. One may check descent by the reduced row echelon matrix in a frame over $\mathbf Q(Z)$. This argument uses no choice of an adapted cover over $\mathbf Q$.

If (6) fails on the adapted cover, the maximizing subspace $U$ has value $>2\xi$ in (7). It is proper since $c_\beta(\Omega)\le\xi$ by (4) and the union bound. It has $c_{Z,B}(U)>0$ by (5). Let $\mathcal F$ be the annihilator of its saturation in the orbifold tangent $\mathcal L^\vee$. Maximality against superspaces and subspaces, respectively, implies

$$
\mu_{\min}(\mathcal F)\ge\theta,\qquad
             \mu_{\max}(\mathcal L^\vee/\mathcal F)\le\theta.
$$

Indeed each subspace of the cotangent quotient has degree at most minus $\theta$ times rank, and each quotient of the saturated $U$ has degree at least minus $\theta$ times rank. Dualize, ignoring codimension two in determinants. Thus $\mu_{\min}>0$ and $2\mu_{\min}>\mu_{\max}$ of the complementary quotient. Campana–Păun [Theorem 1.4](https://arxiv.org/html/1508.02456v4) applies to this saturated, invariant subsheaf for the specified movable class. It makes the ordinary tangent annihilator of $U$ an algebraic foliation.

## 4. The quotient and the contradiction

Put $p=\dim U$, so $0<p<q$. Algebraic integrability gives $p$ independent rational first integrals over $\mathbf C$ whose differentials span $U$. We can choose them over $\mathbf Q$. First express them as quotients of homogeneous forms of some fixed degree in a projective embedding. Membership of the differentials in $U$ and nonvanishing of their exterior product give polynomial equalities and inequations on the coefficients, by clearing denominators in the function field. A solution exists over $\overline{\mathbf Q}$ by the Nullstellensatz. Over a finite field of constants $K/\mathbf Q$ containing its coefficients, write each first integral as $\sum b_j g_j$ with $b_j$ a $\mathbf Q$-basis of $K$ and $g_j\in\mathbf Q(Z)$. This uses geometric integrality. By coefficient comparison each $dg_j$ belongs to $U$. Select $p$ of these differentials independent over the function field. Their integrals give the required dominant rational map to $\mathbf P^p_{\mathbf Q}$.

Resolve the map and apply Abramovich–Denef–Karu [Theorem 1.1](https://arxiv.org/html/1010.6171v3) with the old boundary in the prescribed closed set, as in IR49. On a dominating smooth projective model $(Z',B')$ we get a dominant toroidal morphism $g:(Z',B')\to(T,C)$ over $\mathbf Q$. The image of the logarithmic cotangent of $T$ is saturated: the local monomial matrix on logarithmic differentials is a constant matrix of rank $p$ in characteristic zero. It spans $U$ generically. Its residual support is exactly $(g^{-1} C)_{\rm red}$, since any pulled-back boundary equation of positive order has a nonzero logarithmic residue. Therefore

$$
c_{Z',B'}(U)
        =\alpha_{Z'}(g^*(K_T+C))-b((g^{-1}C)_{\rm red})\le0 .        \tag{8}
$$

The image sequence is generic, the reduced counts agree off a fixed set of places by the support identity, and (4) applies on $T$. This contradicts monotonicity and proves (6).

In fact **on any further finite normalization** every nonzero subspace of the pulled-back lattice $\mathcal L$ has slope at most $2\xi$, with the same normalized pushforward convention. Take a finite Galois closure over the adapted cover. Saturated determinants and their degrees are preserved by pullback of the divisorial lattices. If the bound fails, maximize the degree minus $2\xi$ times rank there. Its unique largest maximizer descends to the adapted cover and has positive value, contradicting (6). This also works for a finite cover with a larger constant field by handling its geometric components separately. These slope comparisons use only codimension-one lattices. We take no arithmetic discriminant of the auxiliary Galois closure.

## 5. Symmetric products and an incidence cover

It suffices first to work on a smooth projective $X$ with strict normal crossings. An ample height $H_X\ge1$ can be used in place of $h_A$, since a big height dominates a positive multiple of $H_X$ up to a constant off a fixed proper subset. Regard $X$ as a $\mathbf Q$-variety as in IR49. We prove the assertion for $U$ of fixed rank $j$ defined over the point field, $1\le j\le a$. At full rank the argument uses no extra dimension.

If the claimed bound fails, choose a generic sequence $P_\nu$ with $U_\nu\subset\mathcal E_{P_\nu}$ and $H_\nu=H_X(P_\nu)\to\infty$, satisfying, for fixed $\varepsilon>0$,

$$
\widehat{\deg}U_\nu-
     N_D^{(1)}(P_\nu;F_\nu)-\delta_{F_\nu}>\varepsilon H_\nu .        \tag{9}
$$

Indeed enumerate the proper closed subsets over the ground field and avoid the first $\nu$ while requiring unbounded excess. We use genericity with respect to proper subsets over the ground field, or equivalently their pullbacks and any finite unions of their conjugates. For a variety with several geometric components these subsets must not contain a whole component. The ample height must diverge: on the relative Grassmannian of $j$-planes the tautological determinant has height $\widehat{\deg}U_\nu+O(1)$, and its inverse tensored by a sufficiently large ample pullback is ample. Consequently $\widehat{\deg}U_\nu\le C H_\nu+O(1)$. Moreover the lifted sequence of pairs has ample height $O(H_\nu)$ by positivity in (9). The height comparison here follows from the actual induced Plücker lattice, with bounded changes at the fixed remaining places.

Take $F_\nu$ minimal for the **pair**, including the embedding of $k$. The degree of $U_\nu$ is invariant under ordinary scalar extension, and the sum of count and discriminant cannot decrease by [IR47 (7)](49-logarithmic-lines.md) with full boundary support. We may always work with the full count outside the fixed bad places, at a bounded difference. After taking a subsequence put $s=[F_\nu:\mathbf Q]\le d_0$. The cycles of the $s$ distinct conjugates of the pairs form rational points of the $s$-th symmetric product of the Grassmannian. Their ample heights are $O(H_\nu)$, by the finite quotient of its $s$-fold product. Pass to a subsequence generic in a closed irreducible subvariety of minimal dimension containing infinitely many terms. It is geometrically integral: the rational sequence is dense also in the smooth locus. Resolve this subvariety to a smooth projective $Z$ and take a strict normal crossings boundary $B$ containing the complement of an open where the cycles have distinct support off $D$ and the model has not changed. Its dimension $q$ satisfies

$$
1\le q\le s\big(a+j(a-j)\big).                \tag{10}
$$

Use the limiting construction of §2 on this sequence $z_\nu$, also taking the limits of the bounded normalized terms in (9).

Over that open, the incidence covering selecting a member of the cycle is finite étale of degree $s$. Its generic fiber is connected over $\mathbf Q(Z)$. A splitting there would spread to a splitting on an open, impossible since the specialized algebra on our sequence is the field $F_\nu$. The generic evaluation to $X$ is dominant by genericity of the $P_\nu$. On the normalization $W$ in a Galois splitting field of this cover there are $s$ maps to the Grassmannian permuted transitively by the Galois group. They extend on the whole normalization, since the ordered product maps finitely to the symmetric product and the normalization is normal. Write $f_i:W\to X$ for the corresponding dominant evaluations. They remain dominant onto the respective geometric components after extending constants, by conjugacy. The same holds on higher models.

Measure divisors on $W$ by pushing forward along $\pi:W\to Z$ and dividing by its degree. For each label, the degree so obtained for the pullback of the tautological determinant is

$$
\lim_\nu\widehat{\deg} U_\nu/H_\nu .      \tag{11}
$$

Indeed for a Cartier divisor $M$ on $W$ one has $\pi^*\pi_*M=\sum_{\gamma}\gamma^*M$ over the Galois group, by the decomposition and ramification formula. The base is smooth. Apply the height identity at any lift of $z_\nu$, observing that the conjugates have the same normalized height up to bounded error. After extension of constants the degree on $W$ is the corresponding weighted average on its geometric components. The same argument applies after further finite pullbacks with the same lattices.

## 6. Ramification and the single normal direction

Fix $\xi>0$. Refine $Z$ by blowups of boundary strata so that primes where the lifted section meets two or more geometric components have normalized count with limsup $<\xi$ after division by $H_\nu$. For this, choose $L$ with $\alpha_Z(B)/L<\xi$ on the original model and insert a ray through every nonzero integral contact vector of coordinate sum at most $L$ in each original cone. To insert a vector off a ray, blow up the intersection indexed by its positive coordinates. In a blowup chart a smallest positive coordinate is kept and subtracted from all other positive coordinates. The sum decreases. This terminates and the subdivisions preserve previously inserted rays. Use smooth intersections over $\mathbf Q$, keeping the possibly disconnected smooth families of exceptional divisors together. Geometric components in each family are disjoint. Thus the blowups realize the same valuation procedure over a splitting field. Outside a fixed finite set a prime still having multiple contact had original total contact $>L$. The assertion follows by (3). Keep the notation $Z,B$ on the new model.

Above the geometric generic point of $E\subset B$ choose a lift and a generator $g_E$ of the cyclic inertia action on the $s$ labels. Write $e_i$ for the cycle length of $i$. Mark a label if $f_i$ maps the lifted generic point into $D$. The marking is constant on cycles. Up to permutation these data are independent of the lift. With $a_E,b_E$ taken on this new model, put

$$
C_E=\frac1s\left(\sum_{i\ {\rm marked}} b_E+
                   \sum_{i\ {\rm unmarked}}(b_E-a_E/e_i)_+\right),
            \qquad t_+=\max(t,0).                                  \tag{12}
$$

We compare this number first to determinants on the geometric cover, then to the arithmetic of the specialized field.

**Geometric comparison.** Form the compositum with an adapted cover as in (5), using a common Galois closure on each geometric component. In the completed divisorial valuation ring over $E$ use $x=t^e$ after unramified extension, with $e$ the total ramification index. Complete $x$ to local parameters by functions $y_2,\ldots,y_q$ lifting a separating transcendence basis along $E$. In the completion one can take these in the coefficient field by lifting the finite separable residue extensions. Inertia fixes that field and acts on $t$ by roots of unity.

Pull back the rank-$j$ tautological plane for label $i$ into the rational cotangent by $df_i$. It is still of rank $j$ by dominance in characteristic zero. In the basis $d\log x,dy_2,\ldots,dy_q$ all coefficients are integral. Indeed, at marked branches a local boundary equation evaluates to a power of $t$ times a unit. At unmarked branches one only differentiates regular functions. Such pulled-back functions are invariant under the inertia stabilizer of the label. Their positive exponents of $t$ are therefore multiples of $e/e_i$. Applying $t\partial_t/e$ shows that the normal coefficient of each differential is divisible by $t^{e/e_i}$. This assertion about coefficients persists for integral linear combinations. Away from the boundary the incidence cover is étale, so the differential map lands in the pullback of the ordinary lattice there, including after any extra ramification of the adapted cover.

In the determinant at most one $d\log x$ can occur. Relative to the lattice $\mathcal L$ the pole order is at most $e\beta_E$ for a marked label and $e(\beta_E-1/e_i)_+$ otherwise. Saturation of the image in $\mathcal L$ can only improve the determinant lower bound coming from this pole estimate. On pushing forward, the ramification factor cancels by the local degree formula. Average over labels and geometric components, using (11). Replacing $\beta_Ea_E$ by $b_E$ costs at most $\xi$ in total. The slope bound following (8) thus gives

$$
\lim_\nu\widehat{\deg}U_\nu/H_\nu-\sum_E C_E-\xi
                  \le \operatorname{avg}\deg_{\mathcal L}(\text{image})
                  \le 2j\xi .                                      \tag{13}
$$

**Arithmetic comparison.** At a good prime $p$ where $z_\nu$ meets just $E$, let $k_p\ge1$ be its contact order. Inertia acts on the specialized incidence fiber with the cycle lengths of $g_E^{k_p}$. A generically marked sheet specializes into $D$.

Here we give the justification that only finitely many primes must be excluded for these assertions. Split the geometric components over a fixed extension of constants, omitting its ramified primes. Work étale locally on the single-component locus and adjoin an $m$-th root of the local equation of $E$, with $m$ divisible by the inertia orders. [Abhyankar’s lemma](https://stacks.math.columbia.edu/tag/0EYG) and [purity of the branch locus](https://stacks.math.columbia.edu/tag/0BMB) give a finite étale normalization of the incidence cover on this regular root chart. The deck action on its sheets along the root divisor has locally constant cycle data. In fact the fixed loci of each power on the finite étale restriction are open and closed in that restriction. Use also the evaluation morphism on the normalization, which exists by finiteness of the incidence correspondence over the symmetric product. The components of the restriction generically mapping into $D$ map there on their closure. On each connected geometric stratum this gives the generic number of marked sheets, with their cycle lengths, allowing additional special markings. Spread out a finite system of charts, the finite étale algebras and actions, open and closed decompositions, ranks and closed inclusions, and omit primes dividing $m$. Over the strictly henselian arithmetic trait the unit in the equation of contact has an unramified $m$-th root. Inertia multiplies the root coordinate by the $k_p$-th power of a primitive root of unity up to choice of generator. Trivializing the étale sheets on the strict local root chart proves the specialization formula.

A local factor of the specialized field of ramification $e'$ and residue degree $f'$ accounts for $e'f'$ labels. It contributes at least $(e'-1)f'$ to the discriminant exponent and a further $f'$ to the count numerator if marked. As $e'=e_i/\gcd(k_p,e_i)$, the prime contributes to $N_D^{(1)}+\delta_{F_\nu}$, in units of $\log p$, at least

$$
\frac1s\sum_i
     \begin{cases}
       1,& i\ \text{marked},\\
       1-\gcd(k_p,e_i)/e_i,& i\ \text{unmarked}.
     \end{cases}                                                     \tag{14}
$$

This uses just the specialized field of degree $s$. We do not pass to its Galois closure. Equivalently one may calculate over all places above $p$ of the splitting field of the *constants*, weighting by their local degrees divided by its degree. This is an unramified change at the good primes and gives the geometric-component convention of (3).

For an unmarked label the summand in (14) is at least $(1-k_p/e_i)_+$. Its normalized sum over single contacts with $E$, divided by $H_\nu$, has liminf at least $(b_E-a_E/e_i)_+$ minus the normalized count lost at multiple contacts. Indeed use nonnegativity and the bound $\alpha_Z(E)$ for the limsup of the full contact sum. For a marked label the same assertion holds with $b_E$. One may take a further subsequence so that the finitely many omitted normalized counts have limits. At most $q$ components meet at a point, so summing gives

$$
\sum_E C_E\le
    \lim_\nu\big(N_D^{(1)}(P_\nu;F_\nu)+\delta_{F_\nu}\big)/H_\nu
           +q\xi .                                                  \tag{15}
$$

Equations (13) and (15) contradict (9) for $(2j+1+q)\xi<\varepsilon$.

## 7. Fields of subspaces and proper models

For a fixed $P$ over $F$ and a finite Galois extension defining an arbitrary $U$, maximize the normalized degree of a subspace of the extended fiber, including zero and all ranks. This is bounded above by a frame comparison with the standard Hermitian space, where the subspace degree is minus a Plücker height up to a bounded error. It is supermodular by saturation at finite places and the volume inequality at infinity. For the latter, divide out the intersection orthogonally. Projecting one remaining space orthogonally off the other can only decrease volume. Thus the maximization argument in §3 applies and the unique largest maximizer descends to $F$. Ordinary scalar extension preserves degrees. Apply (2) for this descended maximizer, using the union of the finitely many rank-exceptional sets and the largest constant, increased if necessary for rank zero. This proves (2) for all algebraic subspaces even when their individual fields of definition have unbounded degree.

For the smooth proper case take a smooth projective birational model with reduced strict normal crossings boundary the support of the inverse image of $D$, by Chow and resolution in characteristic zero. Logarithmic pullback is regular and generically an isomorphism. Its operator norms are adelically bounded on the model by properness. Hence on the isomorphism open the degree of any original subspace is bounded above by that of its image plus $O(1)$, uniformly in the subspace. Counts agree off a fixed set of places by the support identity. The pullback of $A$ is big. Enlarge the exceptional locus by the complement of the isomorphism open and the images of the exceptional sets upstairs. These are proper by dimension. Finally changing Weil functions or deleting any fixed finite set of places changes the inequalities by bounded terms, as asserted. At full rank the determinant is the log canonical bundle, proving (1).

The reason for the coefficient one can now be read at both ends of the proof. In (13) exterior multiplication uses just one normal direction. In (14) a marked local field costs at most one additional unit per residue degree beyond the different lower bound. This is the single modification of [IR47](49-logarithmic-lines.md). No positivity of a source cup or of a kernel on the original global object follows from this calculation.

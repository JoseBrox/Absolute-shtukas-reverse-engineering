# AI5–AI7 — Local growth, positivity and effective toric intersections directly from EV

**Scope:** A1 / A2, S-007. New project deductions on **exactly EV**, the effective fixed-field truncated Vojta hypothesis in [AI3 §1](skolem-from-vojta.md#1-exact-effective-input-for-ai3). No arithmetic Jacobian event, EffectiveSubspace, effective local noncancellation theorem or announced Skolem assertion is a premise. The proof uses AI3a's effective escape theorem and classical effective number-field and characteristic-zero projective geometry. Conditional mathematical proofs, not Lean certificates or executed general-purpose solvers. Priority unverified. The motivating separate arithmetic-Jacobian proof and its genuinely different uniform cancellation estimate are credited to GPT-6.3 Astra, piloted by [Francesco Baccetti](https://github.com/fcescob), [public release](https://github.com/fcescob/skolem/tree/31fa2fa0a4895f0bd7d2bbe0518a1d750a43c5fb); see [S-007 audit](../checkpoints/CP-S09-skolem-and-local-growth-audit.md). These new EV proofs are not attributed to the external authors.

## AI5. Effective local growth for polynomial-exponential sums

Let F be an explicitly given number field, v a specified place (absolute values extend the ordinary ones on Q), Q_i nonzero polynomials in F[T], and b_i nonzero in F, with b_i/b_j not a root of unity for i!=j. For every positive rational eta one can compute a cutoff B such that for every integer n>B,

$$
 \left|\sum_i Q_i(n)b_i^n\right|_v
 \ge e^{-\eta n}\max_i |b_i|_v^n. \tag{G1}
$$

The result holds for every order and polynomial degree. For several fixed places take the maximum of their cutoffs. The cutoff here depends on the actual field, place, coefficients, bases and eta. We do not obtain the external theorem's uniform inequality over arbitrary tuples with comparable heights and bounded degree solely from this argument.

### 1. Effective local heights: explicit finite-presentation convention

The following elementary implementation detail is needed: do not treat an ineffective O(1) from the height machine as a known constant. On a smooth projective F-variety, present each line bundle L as P tensor Q^{-1} with P,Q globally generated and explicit section lists. This defines local norms and the global height h_L (difference of projective heights). For an effective Cartier divisor C with canonical nonzero rational section s_C of O(C), define a local Weil function, at x outside C, by

$$
 \lambda_{C,w}(x)=\log\max|p_i(x)|_w-\log\max|q_j(x)|_w-\log|s_C(x)|_w ,
$$

where compatible trivializations are used. The sum with weights w_w=[F_w:Q_p]/[F:Q] (ordinary archimedean variants) equals h_{O(C)}(x) by the product formula. If the section lists of P,Q are complete bases, each s_C q_j is an explicit linear combination of p_i, giving lambda_{C,w}>=-c_w, with computable nonnegative c_w and c_w=0 at all but finitely many finite places. More generally the same lower bound holds with an arbitrary finite generating list.

Here is an effective justification for changing generating lists of the same bundle. For two basepoint-free lists (s_i),(t_j) use a fixed projective embedding and the graph of the map given by (s_i). On the affine chart where a chosen s_i and a chosen embedding coordinate are nonzero, each t_j/s_i is regular. Express it as a polynomial in the chart's normalized graph and embedding coordinates by exact ideal/module calculations (or enumerate identities whose validity is checked by clearing denominators). At a point choose each of the two chart indices with maximum local absolute value. Every normalized coordinate then has absolute value <=1. The finitely many polynomials give an upper bound by their coefficient sums at infinity and coefficient maxima at finite places. Reverse the lists for the opposite inequality. All these coefficients and the chart graph are finite algebraic data; the resulting two-sided metric comparison is bounded by an effectively summable family of local constants. For presentations as differences use the product lists in the cross-multiplied bundles, which are globally generated. Thus all additive height and local divisor relations used below can be arranged exactly by product presentations or with computable bounded errors. At good finite primes spread the morphisms, generating sections, isomorphisms and Cartier divisors over a computable localization so the sections generate integrally; the local Weil function is then the full valuation of the effective divisor times the logarithmic value-group step. This also follows by using primitive model trivializations. We always enlarge the fixed omitted set to include the exceptional primes of these finite presentations, and to include v if finite. Enlarging it at the outset is allowed in EV.

In particular if C'<=C as divisors, then lambda_{C',w}<=lambda_{C,w}+c_w, where c_w is computable: apply the lower bound to the effective difference and the additive comparison. A bundle with a specified nonzero section has global height bounded below effectively off that section's zero locus, by summing the same lower bounds. These statements also apply to pullback along a projective morphism by using pulled-back generating lists.

### 2. A local proximity theorem on an actual torus

Let beta_1,...,beta_r be multiplicatively independent modulo torsion in F, all of v-absolute value one. Allow r=0. For a nonzero Laurent polynomial G(T,z_1,...,z_r) on T0=G_m^{r+1}, put p(n)=(n,beta_1^n,...,beta_r^n), n>=1. We claim that for every rational xi>0 there is a computable cutoff with

$$
 G(p(n))\ne0,\qquad -\log|G(p(n))|_v\le \xi n
 \quad\text{for all sufficiently large }n.                       \tag{G2}
$$

There is no claim of such an estimate for arbitrary G when some beta_i have exponentially large or small v-norm. The unit-norm hypothesis at this one place is important.

Take Y=(P^1)^{r+1} and B the reduced toric boundary, and a smooth projective birational log resolution f:X->Y of B together with the zero/pole divisor of G and the indeterminacy of the rational map G:Y-->P^1. In characteristic zero we may require the map g=G∘f:X->P^1 to be a morphism and the total reduced divisor SNC (blow up the base ideal followed by principalization). Write

$$
 D_0=(f^*B)_{\rm red},\quad
 D_1=(\operatorname{Supp}\operatorname{div}_0(g))_{\rm red}
                      \text{ with all components of }D_0\text{ removed},
 \qquad D=D_0+D_1 .
$$

G is regular on the torus, so poles of g lie over B. Choose resolution isomorphic away from B and V(G) (or discard its additional proper nonisomorphism locus using AI3a). Both D0 and D1 are effective Cartier divisors, possibly empty; D is geometrically SNC. A nonzero constant G is immediate; otherwise the construction works also for a Laurent monomial, where D1 can be empty. Let A_0=div_0(g), with multiplicities. Compute an integer M>=1 such that A_0<=M(D0+D1). No assumption is made that the zero divisor is reduced or smooth.

The invariant form dT/T wedge dz_1/z_1 wedge ... wedge dz_r/z_r pulls back to a **nonzero section** of K_X+D0: locally the pullback of a coordinate has a divisor supported on D0 whenever the target coordinate vanishes or has a pole, so its logarithmic differential is logarithmic there; at the inverse image of the open torus it is regular. The simple normal crossings property ensures their wedge is logarithmic. In particular K_X+D0 is effective (not claimed big or trivial); its section is explicit and nonvanishing on a dense isomorphism open over the torus. By §1 we have a computable lower bound h_{K_X+D0}>=-C0 off the zero divisor of this section.

Spread X, f, g and the effective divisors with their generic supports over O_{F,S}. Choose the contact scheme in EV to be the union of the supports of the two effective model divisors, and choose S to contain all nonunit places of the beta_i, v if finite, the archimedean places and the finitely many bad model primes. Along p(n) and its unique lift x(n) on a dense isomorphism open, the reduced D0 count is at most log rad(n)<=log n. Indeed every coordinate is a unit outside S at primes not dividing n, and f maps the reduction to the torus there; choose the model of D0 to have the same support as the inverse image of B at good primes. The weight of primes over a rational p is <=log p by the residue-degree inequality. The full counting contribution of D1 outside S, with orders, is the weighted sum of its local Weil functions there. In particular the reduced D1 count is no larger. At a crossing the union count is <=the sum of the two reduced counts, which is the direction needed below.

For the specified place v, §1 therefore gives a fixed computable constant C1 such that

$$
 N^{(1)}_S(D,x(n))-h_{D_1}(x(n))
 \le \log n-w_v\lambda_{D_1,v}(x(n))+C_1.                         \tag{G3}
$$

At omitted places other than v use the effective lower bounds on the local Weil functions; at nonexcluded places the full D1 count cancels at least the reduced count. This is the decisive use of **truncated** counting with the full divisor height. It is not a bound for N(D1) by log n. The primes dividing G(p(n)) may be numerous and deep, and are not omitted from the argument.

Choose a very ample bundle A on X with explicit height. There is a computable C_A>=1 such that h_A(x(n))<=C_A(n+1) off a fixed proper algebraic locus in T0. For example express the projective coordinates of the rational inverse of f on a dense affine torus chart by a common tuple of Laurent polynomials; their heights are bounded by the coefficient heights plus a fixed degree times the sum of the heights of p(n)'s coordinates. Clear a common monomial if necessary. Here h(beta_i^n)=n h(beta_i), h(n)=log n, so the bound is linear. Exclude its base locus, the zero locus of the log-form section, the locus where the inverse is undefined, and the image of D. These are proper closed loci after intersecting with T0 and taking closures (the image of any proper closed subset of X under f is proper by dimensions). By AI3a one effectively excludes all their visits above a computable cutoff.

Choose the positive rational epsilon sufficiently small, to be specified below, and apply EV to (X,D,A), with the height of K_X+D presented additively as h_{K_X+D0}+h_{D1}. Compute Z,C. Its image under f is proper by birationality and dimension; apply AI3a to this further closed exceptional set. Then EV, the effective lower bound for K_X+D0, and (G3) imply for all sufficiently large n,

$$
 w_v\lambda_{D_1,v}(x(n))\le \epsilon C_A(n+1)+\log n+C_2,         \tag{G4}
$$

where C2 is an effectively bounded constant (including the fixed field discriminant). In particular this is a bound on local approach to the interior zero divisor, not a lower bound for all local valuations of the polynomial.

We must also handle zeros at the toric boundary. Since D0<=f^*B, and the local function on P^1 for [0]+[infty] is |log|z|_v| in the usual maximum metric (up to a bounded explicit archimedean norm conversion), we have

$$
 \lambda_{D_0,v}(x(n))\le
 |\log|n|_v|+\sum_i n\,|\log|\beta_i|_v|+C_3
 \le\log n+C_3.                                                  \tag{G5}
$$

This is where equal modulus of the relevant bases will enter. The toric boundary *at the chosen place* cannot simply be dropped for an arbitrary orbit. For finite v the inequality uses |n|_v>=1/n. By the effective divisor inequality A_0<=M(D0+D1), and the pullback from P^1 via g, we obtain

$$
 \begin{split}
 \log^+(1/|G(p(n))|_v)
 &\le \lambda_{A_0,v}(x(n))+C_4\\
 &\le M\{\lambda_{D_0,v}(x(n))+\lambda_{D_1,v}(x(n))\}+C_5\\
 &\le (M/w_v)\epsilon C_A(n+1)+O_{F,v,G,\beta,\epsilon}(\log n+1).
 \end{split}                                                     \tag{G6}
$$

The implied constants are computably bounded by §1 and the EV output, **after** epsilon is chosen. All leading factors M,w_v,C_A are known before epsilon. Choose epsilon<xi w_v/(4 M C_A). The remaining logarithmic term is eventually <=xi n/2 by an effective cutoff (e.g. log n<=sqrt n and rational upper bounds for constants). AI3a excludes V(G) as well, so G2 holds. This proof includes the rank-zero torus with only the slow coordinate, and uses no effectivity of an arithmetic Jacobian.

### 3. From local proximity to dominant and complete growth

Let rho=max |b_i|_v and I the set of indices attaining it. Determine I exactly: at finite places compute valuations, and at infinity compare squares of algebraic absolute values. Choose i0 in I. On I all ratios gamma_i=b_i/b_i0 are v-units of norm one. The multiplicative subgroup they generate is finitely generated; compute its torsion and free basis using certified S-unit arithmetic as in AI3. If there is torsion, pass to finitely many residue classes of n modulo its order. On each class write n=j+Pm; the non-torsion pairwise-ratio hypothesis ensures distinct surviving powers, and every ratio gamma_i^P is in a torsion-free subgroup. Any basis beta of that subgroup is v-unit of norm one. Substituting n=j+Pm into the polynomial coefficients and absorbing the fixed gamma_i^j produces a nonzero Laurent polynomial in (m,beta^m). Distinct monomials have nonzero coefficient polynomials, including the case of one term. Thus (G2) applies with an arbitrarily small exponent in m. Translating back to n and adjusting the finite cutoff gives, for any rational xi>0,

$$
 \left|Z_n\right|_v\ge \rho^n e^{-\xi n}
 \quad(n>B),\qquad Z_n=\sum_{i\in I}Q_i(n)b_i^n.                 \tag{G7}
$$

The case m=0 is part of the finite prefix. In a one-term block the conclusion also follows directly from a polynomial root bound and local leading term at infinity, or the height of its polynomial evaluation. The proof via G2 avoids a separate approximation case at a finite place.

If there are subdominant terms, compute a positive rational lambda such that |b_i|_v<=rho e^{-lambda} for all i not in I. Local upper bounds on the polynomial coefficients give |Q_i(n)|_v<=C(n+1)^a with computable C,a; at a finite place these are uniformly bounded. Consequently the remainder has norm <=C'(n+1)^a rho^n e^{-lambda n}. Choose xi<min(eta/2,lambda/2), and enlarge the effective cutoff so that the remainder has norm <(1/2)|Z_n|_v. At infinity the reverse triangle inequality gives |V(n)|_v>=(1/2)|Z_n|_v>=rho^n e^{-eta n} for large n; at finite v the strict inequality gives equality of the norms by ultrametricity. If there is no subdominant term, use G7 directly. This proves G1.

**Uniform versions.** For prescribed degree and coefficient/initial-entry bounds in an integer recurrence, finite enumeration of the finitely many actual inputs and exact residue classes gives a total computable uniform cutoff for the sign of the dominant block, for all their nonempty torsion-separated classes. The same holds for finitely specified places and prescribed rational tolerance, or for all places of a field over a finite rational-prime set by enumerating them. This is a finite-max consequence of the effective algorithm, not a uniform-in-unbounded-v estimate or a closed elementary/Ackermann cutoff. For arbitrary polynomial-exponential data bounded in degree and heights, a finite Northcott superset can be enumerated as in NC1; discard data violating the nonzero and non-torsion conditions by exact algebra. This gives a computable uniform cutoff for a fixed finite set of rational primes, without having to decide a logarithmic height threshold exactly. The external cancellation theorem has a different and stronger uniform local parameter (the value-group step and total reduced supports), which AI5 does not subsume.

## AI6. Positivity and ultimate positivity from EV, without a second proof search

Let an integer or rational linear recurrence be given, or a recurrence over a real number field with a specified real embedding. Remove a possible nilpotent zero-root transient and torsion by the exact AI3b decomposition. On each remaining nonempty class a real-valued exponential polynomial has pairwise non-torsion base quotients. Use G7 and the strict exponential gap to compute a cutoff after which the sum is nonzero and has the sign of its dominant block (maximal base modulus). This holds for **arbitrary polynomial degrees**: the subdominant polynomial factors are bounded by a fixed power of n, and the dominant block has an effective subexponential lower bound. The dominant block is real at every integer argument: conjugation invariance of the exact expansion follows from uniqueness of the exponential-polynomial representation, and the maximum-modulus subset is invariant. Alternatively, if only the full sum is known real, a strict bound |V-Z|<|Z| implies V Re Z>0 by squaring, sufficient for the sign conclusion. Thus this argument recovers the dominant-sign assertion for repeated as well as simple roots. It does **not** make arbitrary repeated-root positivity decidable.

For simple nonzero roots the polynomials are constants; zero roots of the original recurrence cause no issue after the finite transient. On one nonempty simple class, write Z_n=rho^n F(w^n), where w_i=b_i/rho are algebraic complex numbers of modulus one and F(z)=Re sum a_i z_i. The sign-transfer cutoff is already computable. Compute the full integer relation lattice

$$
 \Lambda=\{e\in\mathbb Z^{|I|}:\prod_i w_i^{e_i}=1\},
$$

including torsion relations, not merely its saturation. For this, choose a number field containing the w_i, compute their S-unit coordinates, and solve the free-coordinate equations and the finite roots-of-unity congruence by Smith normal form. This is unconditional exact arithmetic (the NC2 *implementation*; its conjectural S-unit enumeration is not needed). The finite basis yields the exact compact subgroup H_Lambda of the product of unit circles. Character duality/Kronecker gives closure of every forward tail {w^n:n>=t}=H_Lambda, with disconnected components retained. In real/imaginary variables, the equations for H_Lambda are algebraic over the algebraic coefficients; negative powers can be replaced by conjugates on the circle, or moved to the other side. Effective real closed field quantifier elimination with isolated real algebraic coefficients decides whether there exists z in H_Lambda with F(z)<0.

If no, all late terms are nonnegative by sign transfer. If yes, a negative term occurs after every starting index by density and the open negative locus; enumerate actual recurrence terms until a negative one occurs beyond the sign cutoff. Thus both ultimate positivity and positivity are decidable, with exact finite stopping for the latter. If a tail is eventually nonnegative the sign cutoff bounds the last negative term on that class. For each prescribed finite input class, enumerate all integer recurrences in the coefficient/initial range, compute the individual cutoffs and first negative witnesses where they exist, and take a finite maximum. This gives computable uniform finite-prefix and eventual thresholds. No explicit seven-fold exponential or other announced numerical bound is inferred.

There is also a direct proof of the external paper's negative-visit lemma independent of its second arithmetic-event proof search. For p-bounded a_i,b_i as in [Baccetti–Astra §6](https://github.com/fcescob/skolem/blob/31fa2fa0a4895f0bd7d2bbe0518a1d750a43c5fb/paper/skolem.tex#L727-L810), enumerate all roots of nonzero integer polynomials of degree and coefficient size <=p, and all choices of s,t<=p and both algebraic square roots of b_i/conj(b_i). They are finite, and all such w_i have modulus one. For each tuple decide the negative locus as above. When nonempty, search n>=t for the first negative visit by exact algebraic comparison; density proves termination. The maximum over this finite family, with 0 for an empty family, is B_rot(p). This is an ordinary computable alternative, not a kernel implementation of real quantifier elimination. It does not improve the external proof's formal certification status.

**Further restricted repeated-root class.** Suppose after the exact residue-class decomposition every nonempty dominant block has polynomial coefficients proportional to one common nonzero real algebraic polynomial P(n), i.e. Z_n=P(n) sum a_i b_i^n. The coefficients a_i may be complex. Compute a cutoff beyond which P has its fixed nonzero leading-coefficient sign, by the algebraic root bound. Then the preceding torus test, with that sign included, decides the eventual negative locus; inspect the finite prefixes and search for a negative witness only on classes where one exists. Arbitrarily repeated subdominant roots are allowed. The same applies to a single dominant real base after parity/torsion splitting. This supplies a precise extension of the simple result, but not positivity for all exponential polynomials with multiple independent varying dominant coefficient polynomials: for those, a torus minimum of the leading coefficient function can be zero and lower polynomial orders need independent control.

## AI7. Effective toric Mordell–Lang from EV alone

This is a second conditional derivation of the exact algorithmic output of NC2, now from EV rather than the announced EffectiveSubspace relation or NC1. Given a closed W in a split torus T over F and a finitely generated subgroup Gamma of T(F), compute a finite union of explicit cosets of subgroups of Gamma equal to W(F) intersect Gamma.

Use induction on dimension as in AI3a, but for the full torus point family rather than a single orbit. If W=T return Gamma. Decompose W into geometrically irreducible components (finite coefficient extensions can be computed); Gamma points are retained over the original field. For a proper nonempty component use its connected stabilizer H and split quotient q:T->T' and Y=q(W), with finite stabilizer. If Y is zero-dimensional enumerate all its algebraic points in the current field, then solve q(x)=y in Gamma by exact S-unit arithmetic. Each solution is empty or a single coset of ker(q|Gamma). Otherwise resolve the closure of Y in a projective toric compactification, with only the reduced inverse-image toric boundary D as in AI3a. Abramovich's Theorem 3 and §2.1.4 give K_X+D big with this convention; no extra interior exceptional primes counted. Choose the ample A containing the pullbacks of the standard coordinate classes and use the explicit big-height inequality h_A<=m h_{K_X+D}+C0 outside a computable effective section divisor, as in AI3 §2.3. Apply EV at epsilon=1/(2m).

Every q(Gamma) coordinate is an S-unit for one **fixed computable** S (the support of the finitely many generators). Thus the reduced boundary count is zero on this orbit group outside S for the chosen compatible model. Formula (4) of AI3 is now a **fixed computable bound** on h_A(x), hence on all quotient coordinate heights. Enumerate a finite Northcott superset of Y(F) within these heights, using the explicit polynomial coefficient bound as in NC1. It is not necessary to decide equality of a height with the threshold. For each point verify membership in Y by exact equations; solve q(x)=y in Gamma by the integer linear system and congruence, exactly as NC2's final step. Every point returned is in W, since W=q^{-1}(Y). Include the images of Z, the effective section divisor and the nonisomorphism locus as a proper closed subset of Y and recur on their inverse image inside W. Its dimension is strictly smaller than dim W even when H is positive-dimensional, because W=H times Y. The recursion terminates and all actual Gamma points occur either in the finite height part or in the lower-dimensional exceptional part. The empty and full locus edge cases are included.

In particular, choosing W the linear zero-sum subvariety and Gamma=(O_{F,S}^times)^m gives a finite union of subgroup cosets, not immediately a list of nondegenerate projective solutions. To extract NC1, on each computed coset parameterize by its finitely many generators. Distinct coordinate characters on the free parameter group are linearly independent (evaluate on finitely many integers or use the elementary independence of group characters). Equivalently first separate its finite torsion classes. Group coordinate terms according to equal characters; each group sums identically to zero because the full Laurent/character sum does. If there are multiple groups, every point has a proper zero subsum, so no nondegenerate solution occurs. If exactly one group, all ratios are constant, giving one projective tuple. Check actual nondegeneracy and unit conditions exactly. This is an alternative effective arbitrary-length S-unit algorithm on EV, not on qualitative Vojta with unknown exceptional equations. The only group computations used in the proof are ordinary certified unit/ideal/lattice computations. No claim of new priority for the geometric induction underlying toric Mordell–Lang.

## Limits

These three proofs use the same fixed-field EV algorithm as AI3, not the stronger all-degree field-cost estimates or the external two-frame arithmetic Jacobian theorem. In particular effective exceptional equations, not just effective constants with a noncomputable locus, are necessary for the recursive algorithms. The finite height and local comparison algorithms are existence/termination proofs with explicit algebraic operations; no general-purpose implementation or formal certificate is claimed. None yields the original absolute-shtuka same-object positivity or supported determinant map. The distinct external uniform cancellation bound remains valuable precisely because it controls a varying arithmetic tuple and place using a finite arithmetic event.

# CP-E01 / RA5–RA9 — Relative diagonal, cyclotomic isometries, and the Kummer descent obstruction

**Track F0.5c-E; E-001/E-002.** RA5 is a formal consequence of specified source statements (the global construction of Mon and the claimed properties of f are not independently proved here). RA6–RA9 are elementary local results, proved below. Independent mathematical review pending; no Lean verification, no RAG-P1 promotion, no AP4.

## RA5. The relative diagonal is affine at the lowest level, conditional on the stated Gestalt construction

Source: Peter Scholze, [Geometry and Higher Category Theory](https://people.mpim-bonn.mpg.de/scholze/Gestalten.pdf), preface dated February 2026, joint work with Germán Stefanich. Checked Theorem 7.1, §7.4, Proposition 8.1, Proposition 6.6, Definitions 6.9/6.12, Appendix to Lecture IX, and the end of Lecture XIII (printed pp. 116–118). The source is a mutable lecture-note URL; no byte-level version hash was obtained. Let
\[
B={\rm Mon},\quad X=[\mathcal M_{\rm arc}(\mathbb Z^{\rm cycl})_{\rm na}]_{\rm mot},\quad f:X\to B.
\]
Use the category of Gestalten as in §7.4, or a common sufficiently high finite étale level of Theorem 7.1 on which these objects and maps are defined. Theorem 7.1 supplies finite limits in its fixed-level category. The existence of the stated Mon and the asserted 1-affineness and 0-properness of f are source inputs, not consequences of the elementary model below. Lecture XIII gives a sketch, invokes joint work with Aoki (the notes list Aok25b as a thesis in preparation), and announces further details. We do not assume Conjecture 13.7.

In this setting define S=X times_B X and X_n=X^{times_B(n+1)}. For a test Gestalt T the functor of points of S is the homotopy fiber product of the two mapping spaces into X over the mapping space into B. In particular its datum includes an equivalence/path of the underlying monoid data, not just two unlabelled additions. Face maps omit a factor (composing adjacent identifications), degeneracies repeat a factor. Existence of this Čech object does not identify its colimit with B; that would be the effective-epimorphism assertion in §7.4. On the rational coefficient locus d(1,zeta_p)=0 the notes sketch surjectivity using vanishing between unequal Tate weights. This is not the mixed-characteristic integral locus, and is not the same statement as Conjecture 13.3; Proposition 13.4 and Theorem 13.6 concern separate coefficient/geometric restrictions.

**RA5 (conditional on the asserted f).** The diagonal Delta:X->S is 0-affine. Indeed by Definition 6.12, 0-properness of f implies 0-primality of its diagonal; Proposition 8.1(1) with n=0 then applies to the asserted 1-affineness. Thus there is an actual relative commutative algebra
\[
D=\Delta_{0,*}\mathbf 1\in\operatorname{CAlg}(\mathcal O(S)_1),\qquad
\mathcal O(X)_1\simeq\operatorname{Mod}_{D}(\mathcal O(S)_1).
\]
Here the index 1 is the category of coefficients, not a classical structure sheaf on a scheme. This is the 0-affine description (§7.4 and Proposition 6.6(i)). Under it the diagonal pullback is free D-module formation and its right adjoint is forgetful.

There is a right-adjoint diagonal identity already at this level. If p_i:S->X are projections and E is in O(X)_1, then
\[
p_{2,0,*}(p_1^*E\otimes D)
\simeq p_{2,0,*}\Delta_{0,*}\Delta^*p_1^*E
\simeq E.
\]
The first equivalence is the free/forgetful module identity, and the second is composition of right adjoints and p_i Delta=id. The right adjoint exists here (in particular p_2 is a base change of the asserted 0-proper f). This is a diagonal identity for the right-pushforward operation, NOT an arbitrary !-convolution or an intersection product. No truncation assumption was used for this identity.

Where O(S)_1 is stable, the unit cofiber cofib(1->D) is a defined relative defect object; it is zero iff Delta is an equivalence, by 0-affineness. The pullback D along Delta is the algebra D tensor D in D-modules with augmentation given by multiplication. These are formal candidates for secondary invariants. Neither the cofiber nor the augmentation fiber is thereby an ordinary ideal sheaf or the CB13 torsion-section collision line. No nonvanishing in the internal motivic category is established by RA6. An actual realization of these objects, including the marked higher Eisenstein extensions, is missing.

The !-formalism in Definition 9.14 and Proposition 9.17 is more restrictive: the latter requires truncated, 1-étale and 1-proper objects over its base; the preceding discussion leaves general coherence and comparison with original six-functor formalisms unresolved. In particular the two stated properties of f do not here establish all the hypotheses for !-convolution on X_n. No such convolution is claimed.

**A second, genuine restricted stack model.** Lahoti–Manam, [Cohomology theories in the moduli of ring stacks, v3 (1 Dec 2026)](https://arxiv.org/abs/2510.09582v3), Theorem 1.7.4 (printed p.24), characterizes the essential image of A^Syn in A-AlgStk over p-nilpotent R via the local underlying monoid-stack condition in (3). It is fully faithful on the ring-stack side, not a theorem asserting arbitrary monoids admit an addition. Their Remark 5.4 (p.38) explicitly anticipates relative powers over the stack of monoid stacks as a multiple-leg construction; compatibility with the earlier p-adic shtuka theory is conditional on Conjecture 5.10. Conjectures 5.9–5.10 are not used as theorems.

For A=Z_p use the map U:A^Syn->AbMonStk obtained by the forgetful operation. In the ambient category of stacks (with suitable universes) its homotopy self-product exists, with the functor of points just described and fully faithful identification of the ring-stack endpoints by Theorem 1.7.4. This is a restricted syntomic base, not an identification with Scholze's Mon.

There is an addition-sensitive test object for Remark 1.7.7 (printed pp.25–26): take the monoid M=Z^2 with absorbing zero and A_0=Z[M]/([0])=Z[t^{+-1},u^{+-1}]. Let Y=Spec(A_0/(t+u-1)); the affine Legendre chart is Spec(A_0[z,y]/(t+u-1,y^2-z(z-1)(z-t))). At a syntomic test ring stack Rcal with a chosen monoid map M_m->Rcal as in that remark, apply the displayed relative transmutation to Y/A_0, or this affine chart. On a test affine the relative point is a lift of the prescribed monomial evaluation into the ring-stack value, with its relation t+u=1 (and the curve equation) and the associated homotopy data. In discrete rings this is the usual vanishing relation; in a derived value one must keep the actual mapping space, not simply its pi_0. A pair of ring-stack points with compatible monoid maps can therefore be tested against the *same* prescribed multiplicative t,u and different additions. The existence of this construction is from Remark 1.7.7, not a claim that the actual AP38 period-ring stalk or the original dyadic marked curve is such a transmutation. No such identification, nor a local-to-real comparison, has been supplied. At 2 the naive Legendre affine equation is not the separated marked semistable model. This is a concrete starting family for E-001c, not its completion.

## RA6. A cyclotomic-marked isometric extension of RA1 to C_p

Let C=C_p, normalized additive valuation v(p)=1, and U=1+m_C. Fix a compatible embedding Q/Z->C^* of all roots of unity. Let log denote the usual p-adic logarithm on U, extended by log(p)=0 and zero on roots of unity. This extends uniquely to C^*: for x nonzero choose an integer b>0 with b v(x)=a integral, divide x^b by p^a, separate the Teichmuller root of its residue, and take 1/b times the log of the resulting principal unit. Independence follows from the multiplicative logarithm on U and passage to common multiples; the value group is Q and residue field is the algebraic closure of F_p. On the ball v(z)>1/(p-1) the exponential and logarithm are mutually inverse isometries in their usual coordinates.

**RA6.** There exists a continuous group homomorphism
\[
e:(C,+)\longrightarrow U,\qquad \log e(z)=z,
\]
equal to the usual exponential on the open additive ball v(z)>1/(p-1). For s in p Z_p put
\[
F_s(x)=x\,e(s\log x)\quad(x\ne0),\qquad F_s(0)=0.
\]
These are multiplicative, cyclotomic-label-preserving isometries of C; they preserve the algebraic subfield Q_p^alg and restrict to RA1 on Q_p, including at 2. They satisfy
\[
F_sF_t=F_{s+t+st},\quad F_s^{-1}=F_{-s/(1+s)}.
\]
In particular the ordinary marked fiber over the fixed multiplicative metric set C has a nonconstant family of complete algebraically closed field additions x plus_s y = F_s^{-1}(F_s(x)+F_s(y)), with the same full cyclotomic labelling.

**Proof.** Extend the ordinary exponential on the indicated additive ball to a homomorphism C^+->C^* by the injectivity of divisible abelian groups (or the elementary Zorn argument: to adjoin an element outside the current subgroup, choose an appropriate root of the prescribed value of its least positive multiple in the subgroup, if such a multiple exists; otherwise choose its value freely). C^* is divisible because C is algebraically closed. For any z, choose n with p^n z in the ball. Then e(z)^{p^n}=exp(p^n z), hence e(z) is a unit with residue 1 (Frobenius is injective on the residue field). The extension is continuous because it is the ordinary exp near zero. Taking logs of the last power identity proves log e(z)=z. If z is algebraic, p^n z belongs to a finite local field K and exp(p^n z) converges in K, so e(z) is algebraic. This argument also proves continuity of the multiplicative maps and preservation of algebraic inputs. No canonical choice of e is asserted.

Multiplicativity, preservation of v and roots of unity, log F_s(x)=(1+s)log x, and the composition formula follow directly. The inverse parameter belongs to p Z_p. It remains to prove the metric assertion, since continuity alone is insufficient at highly ramified points.

Write r_0=1/(p-1), let u be in U with r=v(u-1)>0 finite, and let y=e(s log u). Choose n minimal nonnegative with p^n r>r_0. The binomial theorem gives
\[
v((1+w)^p-1)\ge\min(pv(w),1+v(w)),
\]
with equality when v(w)<r_0. Iteration (the lower bound is increasing in v(w)) gives v(u^{p^n}-1)>=p^n r: at every step before n the lower comparison depth p^j r is at most r_0. Thus
\[
v(y^{p^n}-1)=v(s)+v(\log(u^{p^n}))\ge p^n r
\]
when s log u is nonzero, and the inequality holds with infinity otherwise; the argument of the exp is in its ordinary convergence ball. If v(y-1)<r then at every step j<n the actual depth p^j v(y-1)<r_0 and the binomial equality gives v(y^{p^n}-1)=p^n v(y-1)<p^n r, a contradiction. So v(F_s(u)-1)>=r. When u=1 this is automatic. When u is a unit outside U or is a nonunit, multiplying by y in U does not change v(u-1); thus the inequality holds for all u nonzero. Apply it also to the inverse F_{-s/(1+s)} and use multiplicativity to obtain v(F_s(x)-F_s(x'))=v(x-x') (the zero case follows from preservation of v). This covers the threshold r=r_0 and p=2, with no bound on ramification.

On Q_p the argument s log x lies in the ordinary exp ball (log of Q_p units has v>=1 at odd p and >=2 at 2), hence the restriction is exactly RA1. In particular the exact finite defects and the shallow dyadic exception of RA2 are unchanged. Distinct s give distinct marked additions: an additive transition F_t F_s^{-1} would restrict to a continuous unital automorphism of Q_p, hence the identity there, contrary to its principal-unit exponent (1+t)/(1+s) unless s=t.

The external model now has divisibility, completeness, the full cyclotomic labels, and the numerical metric axioms (iv)–(v) of Lecture XIII: the power-distance identity is the factorization of x^n-y^n over the labelled roots, and a primitive root of non-prime-power order has residue different from 1, so distance from 1 is 1. This last assertion is for n>1. The source's cohomological smoothness, proper projective line, contractible disks and invertibility on the coefficient Gestalt are categorical conditions, not conditions established by this ordinary valued set. In particular we do NOT have a functor realizing C_p as the required internal ringgestalt. The 0-affine diagonal RA5 and this external model are not yet identified.

For precision about equivalences, in the ordinary groupoid of complete algebraically closed valued fields with cyclotomic labels, forgetting addition lands in the groupoid of metrized divisible labelled monoids. A pair over the latter has a specified monoid isometry. The pair (C,C,F_s) cannot be isomorphic to a diagonal pair for s nonzero, since conjugating on either side by additive field isomorphisms cannot make a nonadditive map additive. In the fixed-marking fiber, different additions have no identity-marking arrow. If the monoid marking is forgotten the transports F_t^{-1}F_s are genuine field isomorphisms with strict composition. The induced categorical distinction is external only. Metric distortion and inverse distortion of F_s on the valued set are exactly 1; these are not operator norms on a Q_p-linear class space. No Archimedean linear realization follows.

## RA7. Rigidity under the original full Galois action

**RA7.** Let G=G_{Q_p}. A continuous multiplicative automorphism F of C_p fixing every root of unity and preserving the algebraic subfield, and commuting with G, is the identity. The algebraic-preserving hypothesis is explicit and holds for every RA6 transport. This proof does not need an assertion about fixed elements of the completed algebraic closure.

**Proof.** For x in a finite K/Q_p inside Q_p^alg, let z=F(x)/x. It lies in K by the algebraic fixed-field theorem. For each n choose y with y^{p^n}=x. If g in G_K, gy=ζ y for ζ in μ_{p^n}; equivariance and F(ζ)=ζ imply g(F(y)/y)=F(y)/y. This ratio is algebraic, so lies in K, and its p^n-th power is z. Hence
\[
z\in\bigcap_{n\ge1}(K^\times)^{p^n}=\mu_{|\kappa_K|-1}(K).
\]
The equality follows by valuation (which vanishes in the intersection), decomposition of units into Teichmuller units and principal units, and the finite p-group quotients of the principal unit filtration. For x in the principal units of K the map F(x)/x is a continuous homomorphism from a pro-p group to a finite group of order prime to p, hence trivial. F already fixes the Teichmuller units, so F fixes every algebraic unit. Consequently F(x)/x factors through the valuation group Q. Its value for any g(x) equals the value for x since their ratio is a unit. Equivariance then implies that every value is G-fixed and is an algebraic root of unity in Q_p, a finite group. A homomorphism Q->finite group is zero by divisibility. This proves F=id on the dense algebraic subfield and hence everywhere.

This does not rule out changed Galois actions or higher descent data. The original marking of the full Galois action is the essential hypothesis. In particular it does not prove that the internal Gestalt diagonal is an equivalence. Conjugating the action by a transport to make it equivariant changes the arithmetic marking and cannot simply be treated as an identification with the original extension object.

## RA8. The nonzero descent defect is exactly a Kummer difference, with finite-order formula

For u in Q_p^*, take compatible p-power roots y_n of u. Put w_s=F_s(u)/u=exp(s log u), z_n=F_s(y_n)/y_n. The z_n are compatible roots of w_s. For g in G,
\[
\frac{gF_s(y_n)}{F_s(gy_n)}=\frac{g(z_n)}{z_n}\in\mu_{p^n}.
\]
Thus the failure to commute with the original deck action on this tower is the ordinary Kummer cocycle of w_s, independent in cohomology of all choices of roots and of e. The compatible cocycles give the integral Kummer class in H^1(G,Z_p(1)); its rational valuation and logarithm are respectively 0 and s log u. The assertions use the usual Kummer exact sequence and Hilbert 90; equivalently the cocycle is a coboundary at level n exactly when w_s has a p^n-th root in Q_p. On the rational Kummer group, valuation and log identify the two-dimensional completion.

Write a_p=1 for odd p and 2 for p=2; if log u is nonzero and s nonzero put m=v_p(s log u)>=a_p. The exact order of the class in H^1(G,mu_{p^n}) is
\[
p^{\max(0,n+a_p-m)}.
\]
Indeed on 1+p Z_p (odd p) or 1+4 Z_2 the log isomorphism identifies taking p^n-th powers with multiplying p^a Z_p by p^n. Any p^n-th root of a unit is a unit; separating its torsion factor does not affect the principal component. Thus w_s^b is a p^n-th power iff v_p(b)+m>=n+a_p, proving the formula. When log u=0 or s=0 the defect is trivial at every level. This applies to the actual norm-witness multiplicative data whenever the original rational u and its compatible Kummer roots are being compared by F_s; no identification of the nonabelian central phase of A with this ordinary Kummer cocycle is intended. The nonzero class here comes from Galois descent, not from the strict ordinary Čech associativity cocycle of RA3. Increasing tower depth does not remove it. Its finite order is a cohomological obstruction, not automatically a metric comparison cost.

## RA9. Obstruction on the actual pure Tate coefficients at any positive weight, including k=4

Let q in Q_p^* be an actual Tate parameter with D_q=v_p(q)>0 and L=log_p(q) nonzero. Put q'=F_s(q) with s nonzero in p Z_p. Then D_q'=D_q and L'=(1+s)L. Write H_q for the rank-two Kummer representation (extension of Q_p by Q_p(1)), with the same cyclotomic character as in A96. The classes of H_q and H_q' in H^1(Q_p,Q_p(1)) are not proportional: valuation forces the proportionality scalar to be 1, while the logarithms differ. Hence the two rational Galois representations are nonisomorphic even if endpoint scalars are allowed. The Tate submodule is preserved by any isomorphism, since Hom(Q_p(1),Q_p)=0, and a commutative diagram of short exact sequences would give proportional classes.

In fact for every integer k>=1, the representations Sym^k H_q(1) and Sym^k H_q'(1) are nonisomorphic. Use their filtration F_j spanned by monomials with exponent of the Tate basis vector at least j, with successive characters Q_p(j+1). Every equivariant isomorphism preserves this filtration: first the highest-weight line maps to the highest-weight line since it has no maps into any lower-weight successive character; descend by induction to the quotients. The bottom two-grade quotient F_0/F_2 is an extension with class k times the Kummer class of q (after twisting to remove the common character); this follows by expanding the action on the monomial of exponent zero modulo exponent >=2. The same holds for q'. Isomorphism of these two-grade quotients forces proportionality, a contradiction since k is nonzero in Q_p. This uses precisely the ordinary symmetric-power frame of A96–A99; it is not the assertion that arbitrary different weight systems have no relative morphisms.

**Actual unbounded primitive family.** Take p=5 and
\[
a=5+125\cdot31\cdot3\cdot41 N,\quad b=a+31,\quad c=2a+31,\quad N\ge0.
\]
Then gcd(a,c)=gcd(a,31)=1, all three channels have odd active primes (5,3,41 respectively), c>32, and x=a/c tends to 1/2 from below. At p=5, x is congruent to 5/41 modulo 125 and v_5(x)=1. The Legendre curve has split multiplicative reduction (the node at x=0 has tangent slopes sqrt(-1), which exist modulo 5). Its j-invariant is 256(1-x+x^2)^3/(x^2(1-x)^2). The integral Tate expansion j(q)=q^{-1}+744+O(q) gives q=j^{-1}+O(j^{-2}); the inverse series is integral by formal inversion of j^{-1}=q+O(q^2). Hence v_5(q)=2 and
\[
q/25\equiv (a/5)^2\,[256c^2]^{-1}(1-x)^2(1-x+x^2)^{-3}\equiv21\pmod{25}.
\]
Here a/5=1 mod25, c=41 mod25, x=5 mod25, and the product on the right is 16*6=21 mod25. Thus log_5(q) has valuation 1. For s=5, the finite Kummer descent defect has order 5^{max(0,n-1)} at level n. The pure weight-four coefficient representations on this genuine balanced family are nonisomorphic under the raw transported Tate parameter, already over Q_5. This is an actual local obstruction with independent arithmetic marking; no conjectural height inequality or comparison-ring identification was used.

**Scope for C/A/D.** RA9 rules out a rank-preserving equivariant identification of the pure Tate systems by the raw transport while retaining their actual logarithmic and monodromy data. It does NOT rule out a filtered relative comparison between distinct extensions, a derived operation retaining the difference Kummer torsor, or a nonzero map between the selected exterior determinant lines without an isomorphism of pure systems. RA6 is not linear, so its zero metric distortion cannot be used as a bound for the norm of Phi on CB16. In particular no claimed map takes the full AP32/AP42 primitive and the two other cusp residues into a common target, no pure Frobenius ideal factor has been canceled, and no real regulator or original higher integral wild comparison has been established. The signed log defect (RA2) and the Galois Kummer defect (RA8) are different invariants. The promising next construction is a relative *torsor* comparison retaining RA8 and the actual pure system rather than identifying two different Tate systems: build an appropriate syntomic/log coefficient object on the marked Legendre chart of RA5, and explicitly evaluate its action on the actual AP42 boundary and weight-four exterior. This requires a realization theorem, not just the normed-set transport.

## Verification and dependencies

The local proofs use standard facts about C_p, p-adic exp/log, Kummer theory and Tate uniformization. Exact finite checks in [check_e01.js](check_e01.js) were run in an ECMAScript isolate using BigInt, yielding 1000 primitive-family/nome congruence checks and 195 finite principal-unit order checks. These are checks of the elementary arithmetic, not computational verification of the full C_p existence proof, Galois rigidity or Gestalt realization. No Lean check. Source and specialist pins, status and next tasks are in [CP-E01](../../checkpoints/CP-E01-cyclotomic-relative-descent.md).

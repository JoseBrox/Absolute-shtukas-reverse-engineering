# AHE64 — Fixed algebraic Hodge reference and exact finite return, true-metric tradeoff

CP-H15 / H-013 / F0.7b / T-005. Inputs AHE32, AHE41–46/54/57/60 and Main CP092-R / CP093-N at their stated scopes. This distinguishes the universal rational-family rigidity of AHE60 from a fixed actual algebraic orthogonal reference. It also removes the reference-shear loss from the lower side of CP092-R for a precise filtration-preserving comparison class. No original higher supported realization or independent height inequality is assumed.

## 1. Exact fixed-point content criterion on actual Hodge multiplication

Let E/K be semistable on the actual Hodge-lattice hypotheses, U subset L, W,B,I and the genuine primitive section s_0:B→U as in AHE41. Suppose at this **fixed curve** there is a K-linear section \(s_\perp\) of the generic Hodge quotient whose complex images are the actual orthogonal sections at every embedding. This is an additional algebraicity hypothesis, not a result for general non-CM curves. In the actual fixed-field CM good-reduction examples of AHE32 it is satisfied after adjoining the actual endomorphisms; the section need not be integral even there.

Write \(c=s_\perp-s_0\in P_K,\ P=\operatorname{Hom}(B,W)\), a rational section of the actual line. Fix positive block degrees \(k_1,\ldots,k_r\), \(k=\sum_a k_a\), and use the actual evaluated coarse multiplication of AHE54
\[
 \mu:X=\bigotimes_a M_{k_a}\longrightarrow Y=M_k.
\]
At v let \(c_{i,v}=\lceil i\theta_v\rceil\) at bad places and zero at good places. Let \(D_v\) be the actual least local exponent killing coker(mu), the max-min carry of (54.1). Twist both source and target by the invertible line \(B^{-k}\) with its true metric for the proof, and use the same symbols for these twists. Put
\[
 u=s_\perp^{[k]},\qquad t=\bigotimes_a s_\perp^{[k_a]},
\]
the two actual generic reference vectors in Y and X after this twist. They have norm one at every embedding, since the orthogonal section is an isometry of the Hodge quotient. They satisfy \(\mu t=u\).

For a generic vector z of a finite projective O_K-module M, its content is the fractional ideal \(I_z\) obtained by evaluating all of \(M^\vee\) on z. Locally its valuation is the minimum valuation of the coordinates in an integral basis. The following elementary criterion is exact, with no free gluing of local inverses:

For \(\mathfrak C\) a nonzero integral ideal, an actual integral ideal-valued map \(K:\mathfrak C\otimes Y\to X\) with composition the natural inclusion and
\[
 K(\gamma\otimes u)=\gamma t\qquad(\gamma\in\mathfrak C)
\]
exists if and only if (i) \(\mathfrak C Y\subset\operatorname{im}\mu\) and (ii) \(\mathfrak C t\subset I_u X\). Necessity is direct. For sufficiency, the image of mu is projective, so choose an actual integral map \(K_0:\mathfrak C\otimes Y\to X\) lifting the inclusion \(\mathfrak C Y\subset\operatorname{im}\mu\). The error \(\delta(\gamma)=\gamma t-K_0(\gamma\otimes u)\) lies in \(I_u X\cap\ker(\mu_K)=I_u\ker\mu\) by saturation of the kernel (check in the local DVRs). Evaluation at u on \(Y^\vee\) has image \(I_u\) by definition. Since the kernel and \(\mathfrak C\) are projective, evaluation on \(\operatorname{Hom}(\mathfrak C\otimes Y,\ker\mu)\) surjects onto \(\operatorname{Hom}(\mathfrak C,I_u\ker\mu)\); use \(Y^\vee\otimes\ker\mu\) and projectivity of \(\mathfrak C\). Lift delta by this map and add the correction to K_0. This proves an actual global compatibility assertion on the original projective modules.

We compute (ii) in the actual Hodge frames. At v let \(z_v=v(c)\in\mathbf Z\cup\{+\infty\}\) in integral W,B line generators (infinity for c=0). The i-th pure coefficient of \(s_\perp^{[l]}\) has valuation
\[
 v\binom li+i z_v-c_{i,v}.
\]
Its minimum over i is \(\min(0,l z_v-c_{l,v})\). At a bad place, if \(z_v\ge1\) every term is integral and the constant term is a unit; if \(z_v\le0\), the nondecreasing ceilings show the top monomial attains the minimum. The same proof at good places uses all \(c_{i,v}=0\). Thus at a bad place
\[
 v(I_u)-v(I_t)=
 \begin{cases}
 0&z_v\ge1,\\
 \sum_a c_{k_a,v}-c_{k,v}&z_v\le0.
 \end{cases}
\]
At good places the gap is zero. The nonnegative carry in the second case is exactly the carry of the unique top-degree route; it is at most \(D_v\). Therefore condition (ii) is automatic from (i). We have proved
\[
 \boxed{\mathfrak C_{\min}=\prod_v\mathfrak p_v^{D_v}}
 \tag{64.1}
\]
in the sense of the largest allowed clearing ideal (equivalently least exponents), for actual reference-preserving rational right inverses of the evaluated Hodge multiplication at this fixed algebraic reference. No extra scalar is forced merely by the nonintegrality of this one algebraic orthogonal section. This is an ideal-valued global theorem; if a scalar is required, the actual principalization cost is charged. It does not assert an integral reference-preserving return through the full coherent derived family; there the additional constraints of AHE63 apply. Nor is the constructed map necessarily invariant under permutations of factors, or a family of rational functions in the shape parameter.

At good reduction the carry ideal is the unit ideal. For example take a fixed CM elliptic curve in AHE32's rational-j list with maximal CM order and all endomorphisms defined over an actual stable field, so it has good reduction everywhere and an algebraic orthogonal lift, nonintegral at a CM ramified prime by AHE32. Then (64.1) gives an integral fixed-reference return for any block degrees, despite that nonintegrality. For the all-one grouping with k>=2 the canonical polarization itself has the usual binomial denominators. In particular with k=2 its scalar is 2. This is a genuine distinction on actual Hodge coefficients between fixed-point reference preservation and universal family reference preservation (AHE60). It is not a claim that the finite-optimal return has real operator norm one.

## 2. True Hermitian cost of the fixed-point return

In the actual positive tensor and symmetric quotient Hodge metrics, multiplication is a coisometry and canonical polarization \(J_{\rm pol}=\mu^*\) is its isometric adjoint, as in AHE54. For any right inverse J, not necessarily filtered, integral, or invariant, its difference from \(J_{\rm pol}\) has image in the orthogonal kernel of mu. Consequently the following is an exact identity at each embedding:
\[
 \boxed{\|J\|_\sigma^2=1+\|J-J_{\rm pol}\|_\sigma^2.}
 \tag{64.2}
\]
For each unit vector v in the target the squared norm is \(1+\|(J-J_{\rm pol})v\|^2\); take the supremum. In particular an actual norm-one right inverse at even one embedding must equal canonical polarization as a rational map. Thus the exact real norm-one condition forces the canonical finite denominators, even at a fixed algebraic reference where (64.1) gives strictly smaller finite clearing. If a smaller finite scalar is chosen, the real optimum cannot attain one. No positive lower gap uniform in the arithmetic data is inferred just from this identity.

There is also a constructive charged real bound for preserving this fixed reference. For a single nonzero scalar \(\alpha\in\mathfrak C_{\min}\), start with any actual integral lift \(K_0\) of alpha id (for common jumps the monomial route of AHE54 suffices; CP092-R gives actual global constructions for variable jumps). Set \(J_0=K_0/\alpha\). Choose a rational functional \(\varphi\in I_u^{-1}Y^\vee\) with \(\varphi(u)=1\), possible by the content criterion and projectivity. Then
\[
 J=J_0+(t-J_0u)\varphi
\]
is an actual reference-preserving right inverse; alpha J is integral since alpha times the rank-one correction belongs to \((I_u\ker\mu)\otimes(I_u^{-1}Y^\vee)\). The actual norms satisfy
\[
 \|J\|_\sigma\le\|J_0\|_\sigma+
                 (1+\|J_0\|_\sigma)\|\varphi\|_\sigma.     \tag{64.3}
\]
No reference displacement is hidden: both u and t have true norm one and J sends one to the other exactly.

For an explicit functional bound, in the actual s_0 split frame after untwisting, Y is the sum of \(I_i P^i\), with \(I_i\) the conductor ideals of AHE46. If c=0 use the quotient functional of norm one. Otherwise put
\[
 \mathfrak b=(c^k)(I_kP^k)^{-1},\qquad
 A_0=I_u^{-1},\quad B_0=I_u^{-1}\mathfrak b .
\]
Here (c^k) denotes the image of O_K generated by that nonzero rational line section. The extreme coefficient calculation shows \(I_u=O_K+\mathfrak b\). Thus A_0 and B_0 are integral comaximal ideals. Choose \(a\in A_0,\ \beta\in B_0\) with \(a+\beta=1\) by CRT, and choose a representative modulo \(A_0 B_0\) with house bounded by \(C_K (N(A_0B_0))^{1/[K:\mathbf Q]}\) using CP092-R's fixed-field balanced ideal rounding. This is an actual ideal cost, not a free Bezout coefficient. The functional \(\varphi\) has just its bottom and top coefficient terms: a times the bottom quotient and \(\beta/c^k\) times the top projection relative to s_0. It belongs to \(I_u^{-1}Y^\vee\) and evaluates on u to one. In actual orthogonal Hodge units let \(x_\sigma=\|c\|_\sigma>0\). The top projection along s_0 has operator norm \(\sqrt{1+x_\sigma^2}\) in degree one and its k-th symmetric power has norm \((1+x_\sigma^2)^{k/2}\). Hence
\[
 \|\varphi\|_\sigma\le |a|_\infty+
        (1+|a|_\infty)\left({\sqrt{1+x_\sigma^2}\over x_\sigma}\right)^k .
\]
This bound and (64.3) explicitly charge the fixed-point return in the original metric, including the actual algebraic denominator/content and the archimedean inverse of the nonzero shift. They are upper bounds for this construction, not a claim of optimal real rate or a uniform bound when \(x_\sigma\to0\). In the CM everywhere-good examples, J_0 is integral monomial routing of the actual line factors and AHE54 bounds its true norm; thus (64.3) is a concrete global metric comparison there. No analogue for a general transcendental fixed-point reference is inferred. The family rigidity theorem AHE60 remains in force on any open interval.

## 3. No shear loss in the lower bound for filtration-preserving returns

For the fixed actual multiplication diagram of CP092-R, equip the target and source with the decreasing Hodge filtration by total number of W factors. On each copy of an m-fold tensor amplification retain this filtration separately, using the resulting multi-filtration. Require an admissible rational right inverse to preserve each such filtration. This is an explicit restriction on the allowed maps; arbitrary independent-factor or original marked morphisms are not presumed to satisfy it.

The associated multigraded lattices are exactly the actual monomial line summands in CP092-R's reference presentation. This is independent of the chosen integral primitive splitting, since filtration is defined by the actual W line; the integral section frame identifies its saturated lattice filtration and quotient line modules. The associated graded at infinity carries the genuine subquotient metric: orthogonal W and quotient lifts give an orthogonal monomial decomposition with exactly the binomial factors of AHE41/54. Thus this metric is precisely the split reference metric on the associated graded, not on the original nonorthogonal tensor.

An integral scalar clearing of a filtered return also clears its associated graded return: at each lattice step intersect the rational filtration with the actual lattice, apply the cleared map, and take quotients. The composition with multiplication is still the cleared identity. At every embedding the norm of the associated multigraded map is at most the norm of the actual map. For one filtration this is the norm-decreasing passage to invariant subspaces and their metric quotients; iterate through the multi-filtration, whose subquotients in orthogonal Hodge units are the individual orthogonal monomial blocks. Thus no off-diagonal shear can cancel the diagonal associated-graded norm. It follows that for the actual filtered admissible class the lower side of CP092-R holds with **no** subtraction of \(2kL_y\) per copy:
\[
 \begin{split}
 \liminf_m m^{-1}\log\inf_{J_m\ {\rm integral,\ filtered}}
                   X_{\rm true}(J_m)&\ge\log C_{\rm int},\\
 \inf_{J_m\ {\rm rational,\ filtered}}
                   {\cal C}_{\rm true}(J_m)&\ge \log X_m-O_K(1).
 \end{split}
\]
Use the actual CP092-R definitions of \(C_{\rm int}\) and \(X_m\), including the common scalar and all route capacities. Its constructed reference-optimal matching-route returns are themselves filtered, so its original true-shear upper bounds still apply in this class. We have removed the lower shear loss, not proved equality with the reference rate in general. Maps mixing filtration degrees in the opposite direction are outside this improvement. This supplies a precise nonaligned true-metric restriction on an actual arithmetic diagram, rather than importing a point-metric spectrum or a determinant-only estimate.

The exact checker verifies the local pure-reference content identities with the actual ceiling exponents at four residue primes, varied valuation and five actual groupings. The global content, rank-one correction and filtered norm comparisons are mathematical proofs, not numerical optimizations of a hypothetical Hodge norm. No uniform critical lower size, intrinsic canonical jump or original higher supported comparison follows from them.

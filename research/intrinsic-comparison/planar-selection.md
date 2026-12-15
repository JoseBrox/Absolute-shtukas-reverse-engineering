# CP110-P. Finite-place construction on unrestricted planar arrays

Main/D · F0.7b · [Finite obstruction and exact dependencies](planar-obstruction.md) · [Earlier polar comparison](adelic-bodies.md)

**Claim.** On free coefficient labels with arbitrary planar placements and arbitrary integral maps at each grouped site, the following construction gives the simultaneous geometric and finite-place comparison and a joint entropy improvement. It uses [CP110-B](planar-obstruction.md) including the explicitly listed **external** network and geometric inputs from OpenAI. It does not import a simultaneous existence theorem. This is a derivation using substantive parts of their proof. It is not a proof independent of their methods. We do not construct Archimedean spectral functions. All new arguments await review.

## 1. Statement

For nonzero arrays over $\overline{\mathbb Q}$ there is a homogeneous geometric function $H$ and for each prime a law of $(v,P)$ with the normalized place marginals. They have all three rules of [OpenAI A1](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L121-L238). Values on zero are $-\infty$. Products add. An integral map at one point cannot raise the price. A direct sum with a common tag on each point of $S$ takes the soft maximum with parameter $W(S)$. The local scalar price is $\log|a|_v$ at scale one. For each draw put $P_\lambda(T;x)=\lambda P(T;x/\lambda)$. On integral arrays the inequality $P_\lambda\le H$ holds throughout the support. In particular
$$
       \sum_p\mathbb E[H(T;x)-P_\lambda(T;x)]\le\lambda h_\infty(T).
       \tag{1}
$$
This includes crossings, auxiliary sites and maps that destroy every original splitting.

Here is a strengthened version of (1). For a constant integral array and positional slope $u\in K_T$ of [CP109-P](adelic-bodies.md), define $c_v(u)=\sup_x(u\cdot x-P(T;x))$, with the local function part of the draw. At each complex embedding $\sigma$ independently choose orthonormal coordinates on each leg. Let $q_\sigma$ be the probability table of squared moduli of the coordinates of $\sigma T$, normalized by $\|\sigma T\|_F^2$. For a probability table $p$ on the same joint alphabet denote its leg marginals by $p_i$. Set
$$
 \mathcal D(q,u)=
 \min\Big\{\sum_j p_j\log(p_j/q_j):
        \operatorname{Ent}(p_i)\ge |u_i|\ \text{on every leg }i\Big\}.
 \tag{2}
$$
Here $j$ in the sum denotes a joint letter. Use the usual infinite cost outside the support of $q$, and zero contributions for zero masses. For any field of definition $F$,
$$
 \boxed{\quad\sum_p\mathbb E c_v(u)
 \le h_\infty(T)-\frac1{2[F:\mathbb Q]}\sum_\sigma
             \sup_{\text{local orthonormal bases}}\mathcal D(q_\sigma,u).\quad}
 \tag{3}
$$
For each common slope this allows all the adaptive local tests of CP109-P. The correction is nonnegative, and is positive if in some basis a single marginal entropy of the squared entries falls short of its required positional response. Formula (3) uses much less information than a complete local spectrum. The explicit two-site index and branch estimates in CP109-F remain useful.

## 2. A finite-place envelope

Work first over $K$ as in CP110-B, with its $H$. For one finite place use the following optimization on the coefficient arrays recovered from the integral laws. Put
$$
 c(A)=H(A)+\log F_v(A),\qquad
 r(A)=\inf_{A=\sum A_j}\operatorname{soft}_{W(S)}(c(A_j):j),
 \qquad p_v(A)=\lim_n r(A^n)/n
$$
on a fixed finite set $S$, using ordinary sums over $K$. Zero terms are ignored, $\operatorname{soft}_0=\max$. This is the finite-only version of [OpenAI A7](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L1503-L1654). Ultrametricity allows width $W(S)$ without a norm surcharge. The limit exists by product subadditivity of $r$ on one set, between $\log F_v$ and $c$. It is exact on powers. Equivalently use decompositions of powers with subexponentially many terms and minimize their maximum $c$ per copy. Indeed take a near optimizer of a fixed power and expand further powers by counts. A type of multiplicity $M$ costs at most the common summand price plus $W\log M$ by the geometric sum inequality and ultrametricity. This is at most the soft price of the expansion. Bounded remainders and a diagonal choice suffice. The reverse bound follows from the count. This characterization removes dependence on the ambient list and gives translation invariance and subadditivity on all products. Any local matrix increases $p_v$ by at most log maximum entry modulus, also with extra factors, by applying it to every term. The same applies to coordinate extraction.

For later use the envelope is the maximum of additive functions $P$ dominated by it, respecting local matrix bounds, and satisfying
$$
                  P(A+B)\le\operatorname{soft}_{W(S)}(P(A),P(B)).
                  \tag{4}
$$
Here the sum constraint is for ordinary addition. We give details of the mixed-product argument adapted from A7. On a finite list set $f(x)=p_v(\prod_i A_i^{x_i})$ for integer multiplicities. It extends to a homogeneous convex function on the nonnegative orthant by passing through rationals using power equality. Slopes in each coordinate lie between $\log F_v(A_i)$ by extraction and $p_v(A_i)$ by subadditivity, so it is Lipschitz. Product equalities and matrix inequalities hold with arbitrary extra multiplicities.

For any listed nonzero $C=A+B$ and $h>0$ the inequality
$$
 f(x+h[C])\le
 \max_{0\le t\le1}\{f(x+ht[A]+h(1-t)[B])+hW(S)H_2(t)\}
$$
follows by expanding powers and grouping by binomial counts. Use $r$ before taking limits. For a varying maximizing count tending to fraction $t$ one may pass to $f$ by approximation with fixed rational block proportions from below, filling the few remaining factors at bounded $r$ per copy. Explicitly approximate the limiting multiplicity vector from below by rationals strictly smaller in its positive coordinates. Repeat a fixed common power of that vector with $r$ per unit within any prescribed error of $f$. Remaining counts have arbitrarily small total density. Zero limiting coordinates are simply left over. For an extra product on sites outside $S$, perform this expansion on the whole finite site set, using its width. Accordingly impose (4) first with that ambient width. The exact widths on subsets will be obtained by the tag argument below. At an interior differentiability point let $h$ decrease to zero. The gradient therefore satisfies (4) with ambient width, and all the linear identities and bounds. Such points are dense, for instance by the coordinate-line argument in CP109-P. Let them approach the coordinate ray for a desired array. Boundedness and Euler's identity force that coordinate to tend to $p_v$ there. Compactness in the product of the coordinate intervals gives the assertion on each fixed ambient set. We use only this **ambient** version on a finite set until the tag argument, so no sum bound with an unjustified smaller width is needed.

## 3. What to charge at infinity

A certificate for $T$ at an infinite place is a sequence of splittings of $T^n$ as in CP110-B (1) with a fixed positive gap in geometric price and upper limit of $n^{-1}\log F_v(E_v)$ at most $a_v$. Allow $Z_v=0$. For a single list one may work along a common unbounded subsequence. To multiply finitely many certificates, for each tensor multiply its own decomposition, then multiply across tensors. For fixed numbers of copies, every term except the product of remainders $E_v$ contains a low $Z_v$, while $H(E_v)\le nH(T)+W\log 2$. The finite sum is still strictly low per copy. Thus rates add. Different subsequences are unnecessary below. We use certificates valid for all sufficiently large $n$.

For a finite set of finite places $S_f$ containing nonintegral places, the following inequality holds for all such certificates,
$$
           \sum_{v\in S_f} n_v(H(T)-p_v(T))
                         \le\sum_{v\mid\infty} n_v a_v .            \tag{5}
$$
Include places over 2 first and drop the extra nonnegative costs afterwards. Otherwise use short decompositions at the finite places. Put terms with $H<n(H(T)-2\delta)$ into $Z_v$. Their sum has price at most $n(H(T)-2\delta)+o(n)$. On the rest the bound on $c$ gives log norm per copy at most $p_v(T)-H(T)+2\delta+o(1)$. Choose $\delta$ smaller than the available margin and gaps. This contradicts CP110-B. Notice the use of the actual Archimedean certificates in (5).

**Shared labels can be charged zero.** We need (5) for products of ordinary certified factors and any number of binary shared labels, using the sum of rates of the ordinary factors only. Here a finite-only construction shortens the parity method in [OpenAI A8](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L1673-L1774). Translate copies of the entire product by an integer box of side $R$ in the free lattice on the distinct label sites, sending the generator $e_x$ to the actual position $x$. Write $M$ for the box cardinality. For one label on $S$, copy $b$ has a port of kind $x$ at $b+e_x$, $x\in S$. At each touched lattice point take the even parity check of one port of every kind, supplying missing ports as **external** indices. Projected coincidences allow all these checks independently. Other factors are untouched.

In a generic direction, designate the port with greatest projected displacement as output of each check. Every internal copy bit is the output of exactly one check. Its other uses are lower down. Sweeping from high to low gives exactly one completion per choice of incoming external bits. The output is a binary linear code indicator with $O(M/R)$ external bits, hence log Frobenius norm $O(M/R)$ without any random lift. Its geometric value is exactly $M W(S)\log 2$. For completeness the lower estimate uses [T's Gaussian cut formula for abelian codes](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7036). At a generic cut the log rank in bits is the sum of the two projection dimensions minus the code dimension. The upper side reads at least all its incoming bits for the descending sweep, the lower side at least its incoming bits for the reverse sweep. The total number of incoming bits is the same. Subtracting the incoming high-side counts of the two sweeps cancels the fixed number of inputs per check. Each internal copy exempts its highest instead of its lowest port, contributing one exactly when cut. Integrating gives the claimed lower bound, and restriction gives the upper bound. This also covers a singleton with zero price.

Use (5) on the checked tensor. At infinity take its actual boundary code as part of the remainder, and multiply the original certificates for the $M$ translates. At finite places its envelope is at most $M p_v(T)$ by integral contraction and translation invariance. Its geometric value is $M H(T)$. Divide by $M$ and send $R$ to infinity. This proves the zero charge, also in any fixed product with other certificates. This step requires no Archimedean local functional.

## 4. A single law

On a fixed finite set of sites and finite set of places impose the following constraints on probability measures on the compact spaces of additive functions from §2. Use (5) with $\mathbb E P$ in place of $p_v$, for each integral test and its certificates, including the zero-charge shared labels. Any finite list is feasible. A nonnegative integer combination of constraints is a product test by §3. At each place maximize at that product by §2. Thus no such combination separates the attainable vectors from the required orthant. The assertion follows by rational scaling and continuity for real separating coefficients. For different finite prime lists take their union, since omitted integral costs are nonnegative. Compactness gives all constraints. In particular every binary shared label has its full geometric price everywhere on the support, since it is integral and charged zero. Arbitrary label sizes follow by sandwiching powers between adjacent powers of two using coordinate restrictions.

Expand the power of any synchronized sum on a subset of the ambient sites by counts. A fixed type projects out by integral maps. Local permutations using the tags identify it with the product of its factors in standard order and a common label whose size is the multinomial count. Thus the price is at least the largest such type price, and at most that price plus the **ambient** width times log number of types by (4). Division by the power gives the exact soft sum with the **subset** width by entropy maximization. Zero terms and coincident sites use padding and projection. The scalar price is forced by the bounds in §2. We have all three rules, so we may restrict the resulting laws to fewer sites. Compactness over finite lists now supplies the simultaneous system.

For precision about the field limit, take an increasing exhaustion of $\overline{\mathbb Q}$ by totally imaginary number fields. At each prime mix the laws by $n_v$ over that prime. On finite tests the place distributions are compatible under restriction by the local degree formula. Use compact products of the coordinate intervals, adjoining the place coordinate. Each local value on a fixed nonzero array is between log max coordinate and that plus $W\log\operatorname{rank}$, uniformly bounded over places above this prime. Missing coordinates at early stages can be filled arbitrarily within enlarged compact bounds. Take a subnet limit of the geometric values and weak limits of the laws on these compact products. Closed constraints pass to supports. The requirement of integrality for a specified map is clopen in its place coordinate. For any fixed finite field test one can equivalently project to the compact set of its possible values and use eventual closed constraints there. The rule for each test holds throughout the support, since the measures are Radon. Consequently even an uncountable set of tests causes no exceptional-set problem for these rules. For (1) use the trivial certificates at infinity, first finite prime sums and then monotonicity. Recover all scales by dilation. Continuity in position follows by supplying a wire to move each leg, hence also continuity in scale. This proves the unrestricted A1–A3 conclusion on coefficient arrays from the listed inputs.

## 5. A joint entropy improvement

Here is the extra estimate. Begin over $K$ and fix $x,T$. At each infinite place choose invertible changes of coordinates $B_i$ over $K$ on the separate legs. Denote by $A$ the transformed tensor at this embedding and by $q$ its normalized squared entry table. In $A^n$ project each leg separately onto the words of a prescribed empirical distribution on its letters. Undo the changes afterwards. There are polynomially many tuples of marginal types. A retained tensor $Y$ with marginal types $s_i$ has
$$
 H(Y;y)\le n H(T;y),\qquad
 H(Y;x)\le H(Y;y)+n\sum_i |x_i-y_i|\operatorname{Ent}(s_i) .
$$
The first follows by restriction at every placement. For the second, move only the compressed legs. Their dimensions are bounded by the type counts, at most $\exp(n\operatorname{Ent}(s_i))$. Independent reinsertions are available by the original invertible changes.

Suppose $H(T;\cdot)$ has a unique supporting slope $u$ at $x$. A type whose $i$th entropy is below $|u_i|-\epsilon$ is strictly low in geometric price per copy. Take $y$ by moving leg $i$ a small fixed distance opposite $u_i$ and use the directional derivative at $x$. There are finitely many legs. Thus the sum of all these bad types is a permissible $Z$ in §3. On the other types the squared norm **before undoing the changes** is at most
$$
 \|A\|_F^{2n}(n+1)^{|\mathrm{alphabet}|}
 \exp\big[-n\min_p D(p\Vert q)\big],
$$
where the entropy lower bounds in (2) are relaxed by $\epsilon$. Indeed partition the surviving coordinates by their full joint type $p$, use the multinomial bound and sum their squared entries. No projection by a joint type was used to bound geometric value. Undoing the changes adds at most $\sum_i\log\|B_i^{-1}\|_{\rm op}$ to the rate. The subspace projected away and the remainder are defined over $K$. At least one type must survive for all large powers, since otherwise the entire tensor would be strictly low. In particular compactness gives feasible types in the zero-slack limit. Approximate arbitrary unitary coordinates independently at each complex place using density of the image of $K$ there. Lower semicontinuity of relative entropy, including at zero probabilities, and compactness of the simplex give the desired bound as $\epsilon\downarrow0$. Orientations at conjugate embeddings need only be conjugate for this argument and give identical optimized bounds.

The same estimate holds in the limiting law at a unique supporting slope of the **limiting** $H$. In fact the finitely many strict finite-difference inequalities just used hold with half the margin at all sufficiently late stages by pointwise convergence. Use the same entropy thresholds and arbitrary bases at the embeddings extending the finitely many base embeddings. The argument works at $nx$ for every fixed positive integer $n$ by homogeneity. Consequently (1) at scale one there holds with the improved right side. By [CP109-P (4)](adelic-bodies.md), $H(T;nx)-P(T;nx)$ increases to the polar cost at $u$. This proves (3) at exposed points. The constraints in (2) are jointly convex in $(p,u)$ and the objective is lower semicontinuous convex in $p$. Compactness gives a convex lower semicontinuous minimum as a function of $u$. Supremum over bases preserves these properties. The exposed-point hull and Fatou argument of CP109-P proves (3) everywhere.

For example, on $\operatorname{diag}(1,m)$ at maximal distance slope the two marginal constraints force $p$ uniform in the indicated basis. Subtracting half the divergence gives $\frac12\log(2m)$ in place of $\frac12\log(1+m^2)$ for positive integer $m$. The sharper two-site determinant cost is $\frac12\log m$. The gain in (3) requires only the positional response and measured coefficient table, so it also applies without a two-site decomposition.

## 6. A computable polynomial version

Use the formal Gauss extension and notation of [CP109-P §§1–2](adelic-bodies.md). For an integral polynomial tensor $T(X)$ and $g=(u,m)$ in its body, replace the Archimedean contribution in CP109-P (3), independently at each embedding, by the infimum of
$
 \log\max_{|X_j|=e^{\rho_j}}\|(\bigotimes_i D_i)\sigma T(X)\|_F
          -\rho\cdot m-\sum_i b(\theta_i,|u_i|),
 \qquad
 b(\theta,t)=\min_{\operatorname{Ent}(p)\ge t}\theta\cdot p,       \tag{6}
$
where $D_i=\operatorname{diag}(e^{\theta_{ia}})$ in any chosen orthonormal basis of leg $i$. Use arbitrary real tilts and radii. The sum of expected local polar costs is at most the resulting average. Taking zero tilts recovers the earlier bound. For $t=\log d_i$ the correction is the arithmetic mean of the tilts, allowing arbitrary determinant-one diagonal rescaling at that embedding at zero extra cost. No prime must admit that rescaling integrally.

**Proof.** Take a direction $(x,a)$ uniquely exposing $g$. Use a geometric maximizing coefficient $A_l=[X^{e_l}]T^{\otimes l}$ as in CP109-P. Then $e_l/l\to m$, and every supporting position slope $v_l$ of $H(A_l;x)$ has $v_l/l\to u$ when the $l$ copies of each leg are grouped at its site. Indeed the supporting inequality for $A_l$ at any new position and the same term of the Gauss maximum at any new reward show that every cluster point of $(v_l/l,e_l/l)$ supports at $(x,a)$. Boundedness follows by changing one coordinate at a time by $\pm1$ in the same inequalities. Use (3) on the constant array $A_l$ in product bases. For any feasible joint table $p$ there the marginal entropy of the length-$l$ word at leg $i$ is at least $|v_{l,i}|$. Subadditivity of entropy followed by concavity gives entropy at least $|v_{l,i}|/l$ for its average single-letter law. Hence the expected total tilt is at least $l\sum_i b(\theta_i,|v_{l,i}|/l)$. The elementary log-sum inequality applied to the tilted squared coordinates gives
$
 \log\|\sigma A_l\|_F-\tfrac12\mathcal D(q,v_l)
 \le \log\|(\bigotimes_i D_i^{\otimes l})\sigma A_l\|_F
       -l\sum_i b(\theta_i,|v_{l,i}|/l).
$
Vector coefficient extraction bounds the first term on the right by $l$ times the first term of (6) minus $\rho\cdot e_l$. The local gap for $A_l$ at any positive multiple of $x$ is bounded by the cost at $v_l$, since $v_l$ still supports there. Apply the finite-prime coefficient argument of CP109-P at fixed dilation, then let $l$ grow and finally send the dilation to infinity. The function $b$ is convex, increasing and lower semicontinuous in $t$ by mixing and compactness. This justifies the limit and makes (6) concave upper semicontinuous in the slope for fixed choices. The closed convex hull argument applies as before. This uses the same law, including when coefficients cancel on parts of the torus.

For example with $T(X)=\operatorname{diag}(X,M)$ and $M>1$ use the maximal response and exponent mass $1/2$. This gives the balanced bound $\frac12\log(2M)$, also obtainable here by optimizing radii alone. With $T(X)=X\operatorname{diag}(1,M)$ the radius term cancels, and the same bound improves strictly on the untilted $\frac12\log(1+M^2)$.

## 7. Scope

This supplies the planar comparison on free coefficient laws with the integral, field and local realizations of CP110-B. Formal parameters and simultaneous rewards are available by the coefficient extension used in CP109-P. Equation (3) is the joint form for constant tensors and (6) is the tilted form for polynomials. It does not transport a chosen arithmetic degree on a rank completion to these local laws. In particular existence of a law on all arrays and equality with a **particular** earlier valued optimization on every overlapping star are separate assertions. The latter is not used. Removing the external combinatorial and grid inputs would require new proofs.

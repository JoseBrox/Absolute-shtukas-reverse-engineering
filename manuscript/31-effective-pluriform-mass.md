# 31 — Effective general metric comparison via integrable logarithmic pluriforms

**Status:** general local-to-family theorem, with a computable comparison constant on supplied finite algebraic atlas/chart data. No effective evaluation of the Wolpert metric is needed. The universal presentations have not been produced or executed, so no numerical genus-uniform constant for all pointed curves is claimed. Track F0.5d. Uses Chapters 6, 10, 13 and 15 and standard relative Riemann–Roch.

**Sources.** The stable-curve setting and arithmetic metric background are Deligne–Mumford–Knudsen, Wolpert and Freixas i Montplet ([stable disc metrics](../references.md#intrinsic-stable-disc-metrics)). The nodal chart, dualizing generator, Fitting ideal and base-change arguments use standard algebraic geometry; see Stacks Project Tag 0CBY and the references in [pluriform mass and localized descent](../references.md#pluriform-mass-and-localized-descent). The effective mass estimates below are particular local and family calculations, not a new arithmetic Riemann–Roch theorem.

## PM1. An integrable logarithmic cubic with prescribed first jet at the mark

Let $\pi:\mathcal C\to S$ be a characteristic-zero algebraic family of stable curves, with distinguished mark $P$ and omitted marks $Q_1,\ldots,Q_n$. All sections are smooth and disjoint. Let
$$\mathcal L=\omega_{\mathcal C/S}(P+Q_1+\cdots+Q_n).$$
Work on an affine base chart with a relative parameter $u$ along $P$, as in U1. Let $Z$ be the disjoint union of the doubled section $2P$, the other reduced sections, and the relative singular subscheme of the nodal family. The singular subscheme is finite over $S$: it is closed in a proper family and has finite fibers. It is defined by the relative singular ideal, which on the étale-local node model $xy=t$ is $(x,y)$ (formation commutes with base change). See Stacks Project, Tag 0CBY and Lemma 31.10.1 (the relative singular scheme and its base change).

**Theorem PM1.** There is a relative section $\eta$ of $\mathcal L^3$ over this affine base chart such that:
- in the frame $(du/u)^3$ its coefficient along $2P$ is $u\bmod u^2$;
- it vanishes on each $Q_i$ and on the relative singular subscheme.

**Proof.** On a geometric fiber, normalize each component. If its genus is $g_i$ and it has $s_i$ special points (including markings and both branches of a self-node), stability gives $\ell_i=2g_i-2+s_i\ge1$. The pullback of $\mathcal L$ has degree $\ell_i$. Prescribing the values at all its special points and the extra jet at $P$ imposes a divisor of degree $s_i+\mathbf1_{P\text{ on component}}$. The remaining line has degree
$$3\ell_i-s_i-\mathbf1_{P\text{ on component}}
=2g_i-2+2\ell_i-\mathbf1_{P\text{ on component}}>2g_i-2.$$
Serre duality gives vanishing of its first cohomology. Therefore arbitrary prescribed values at the markings, both branches of every node, and the additional first jet at $P$ can be attained on the components. At a node prescribe compatible branch values according to the identification of fibers of $\mathcal L^3$; this guarantees that the sections glue on the nodal fiber. In particular restriction from global sections of $\mathcal L^3$ onto the specified finite subscheme is surjective.

The same normalization argument (or duality and the negative degree of $\omega\otimes\mathcal L^{-3}$ on each component) gives $H^1(\mathcal L^3)=0$ on every fiber. Cohomology and base change imply that $\pi_*\mathcal L^3$ is locally free and commutes with base change. The pushforward of $\mathcal L^3|_Z$ also commutes with base change since $Z$ is finite over $S$. The fiberwise surjectivity just proved implies surjectivity of the restriction map of coherent modules by Nakayama's lemma. Its desired target section is defined by the chosen parameter near $2P$ and zero on the disjoint remaining components of $Z$. Since the base chart is affine, the surjection lifts that section. ∎

On a smooth complex fiber, $\eta$ is a meromorphic cubic differential with poles of order at most two at all markings and no other poles. Its conformally invariant mass is
$$\operatorname{mass}(\eta)=\int_C |f(z)|^{2/3}\,dA(z),\qquad \eta=f(z)(dz)^3.$$
This integral is finite: near a pole of order at most two the local singularity is bounded by a constant times $|z|^{-4/3}$, integrable in two real dimensions.

## PM2. Mass controls the derivative of every embedded disc

Let $f:\mathbb D\to C\setminus\{Q_i\}$ be an analytic embedding centered at $P$, and let $\lambda$ be its derivative in the frame $u$ at that point. On the disk, the pullback of $\eta$ has a pole of order exactly two at zero and is holomorphic elsewhere. By the normalization at $P$,
$$f^*\eta=F(X)X^{-2}(dX)^3,\qquad F(0)=\lambda,$$
where $F$ is holomorphic on the whole disk. Indeed $u(f(X))=\lambda X+\cdots$ near zero and $\eta=(u+O(u^2))(du/u)^3$. Subharmonicity of $|F|^{2/3}$ and the circular mean inequality at every radius give

$$
\operatorname{mass}(\eta)\ge
\int_{\mathbb D}|F(X)|^{2/3}|X|^{-4/3}dA(X)
\ge 3\pi|\lambda|^{2/3}.
$$

The first inequality uses injectivity of the disc and the nonnegative mass on the rest of the curve. For the last, integrate $2\pi|\lambda|^{2/3}r^{-1/3}$ from 0 to 1. Consequently the maximal embedded-disc radius satisfies
$$R_{\rm emb}(u)\le\left(\frac{\operatorname{mass}(\eta)}{3\pi}\right)^{3/2}.$$

This controls *all* admissible embedded discs, without requiring that they lie in a chosen algebraic chart or have a finite algebraic parameterization. By S4, the marked Wolpert norm satisfies $\|du\|_{\rm W}\le e^{2\pi}R_{\rm emb}(u)$. Hence an effective upper bound for the mass gives the needed upper norm bound in the chosen frame.

## PM3. Uniform elementary mass estimate through a nodal degeneration

The standard relative nodal model is $xy=t$ after étale localization of the base and curve. The relative dualizing line there is generated by $dx/x=-dy/y$, using the residue description for the hypersurface $xy=t$. On a neighborhood of a node without markings, the vanishing condition in PM1 writes the coefficient of $\eta$ in the cubic of that frame as $xA+yB$, with $A,B$ regular on the chart. The crucial point is that one can use the whole ideal $(x,y)$ and not just a power of the smoothing parameter; this controls the mass independently of the length of the neck.

Consider finitely many étale local charts of the following three types over a supplied finite algebraic family presentation (they may involve étale base lifts).
1. Away from the marks and nodes: $\eta=A(du)^3$, with the relative étale coordinate $u$.
2. At a mark: $\eta=u A(du/u)^3$, using a centered relative coordinate.
3. At a node: $\eta=(xA+yB)(dx/x)^3$ on $xy=t$ as above.

Assume that on chosen subsets of the charts covering a smooth fiber, the complex moduli of the coordinates and the indicated regular coefficients are all at most an integer $M\ge1$. Assume at most $J$ charts are used, and that for any fixed fiber and coordinate value their projection to the coordinate line has at most $D$ points over that value on these subsets. For node charts use both coordinate maps restricted to $x\ne0$ or $y\ne0$, respectively, with the same bound. The bound includes all étale base lifts over the fixed base point.

**Proposition PM3.** Under these conditions
$$\operatorname{mass}(\eta)\le6\pi J D M^3.$$

**Proof.** Pull the differential back to the chart subsets. The maps to the original curve are étale, so the sum of their nonnegative pullback masses dominates the mass of the covered fiber. The coordinate projection of a chart on the smooth fiber is locally biholomorphic on the indicated locus, with multiplicity at most $D$; the change-of-variables formula bounds each integral by $D$ times the corresponding planar integral.

In type 1, use $|A|\le M$ and $|u|\le M$ to bound the mass by $D\pi M^{2+2/3}$. In type 2, the integrand is bounded by $M^{2/3}|u|^{-4/3}$, giving $3\pi D M^{4/3}$ on $|u|\le M$. In type 3, subadditivity of the power $2/3$ yields
$$|xA+yB|^{2/3}\le M^{2/3}(|x|^{2/3}+|y|^{2/3}).$$
Use $dx/x$ for the first term and $-dy/y$ for the second. Each is bounded by the same integral as in type 2, so the total is at most $6\pi D M^{4/3}$. If $t=0$ on part of a chart mapping to a smooth fiber, split into the smooth branches $x\ne0$ or $y\ne0$; no point over the node itself lies in that smooth fiber by étaleness. The same integrals apply. These bounds are valid on arbitrary measurable subsets of the indicated coordinate domains, including the annuli when $t\ne0$. All are at most $6\pi D M^3$. Summing over the cover proves the result. ∎

In particular no estimate on the hyperbolic density of a degenerating surface, no lower bound for its injectivity radius, and no numerical uniformization of the Wolpert norm has entered the calculation.

## PM4. A fully algebraic certificate for a uniform metric constant

Use the normalized blowup charts of Chapter 10, with their pole-band functions and section parameter $u$, and choose the cubics from PM1 on these charts. On each chart the total family admits covers by finitely many étale charts of the types in PM3 (after any needed étale base refinements), because nodal families have the local model in Stacks Tag 0CBY, and the ordinary smooth locus has relative étale coordinates. The expressions for the coefficients of the cubics on these charts are finite algebraic data.

Suppose these finite charts are given, with the input data of Chapter 15 for the small normalized pole-band functions. They may be given on a proper modification of an affine base open. For a specified compact semialgebraic subset of that base, the following algorithm terminates.

- Find an integer $D$ bounding the geometric multiplicities of the coordinate projections on the specified loci. These projections are quasi-finite on the smooth fibers: the relative chart maps are étale, and any étale base lift is quasi-finite. At a node, $xy=t$ determines the other coordinate where the selected coordinate is nonzero. A quasi-finite finite-type morphism has uniformly bounded finite geometric fibers (alternatively use a bound by degrees of its polynomial equations on a finite affine cover). Testing that no fiber has $D+1$ distinct points is a real-closed-field sentence on the algebraic presentations. This gives a terminating exact search.
- Find a common integer $M\ge1$ bounding the data of the implicit-function small-disc construction M2 (coefficient sums and marked values), and the coordinate and cubic coefficient moduli on enough lifts of the mass charts to cover every point of the smooth fiber. Test this by real quantifier elimination: for every base point there must be a lift to an appropriate base chart with the M2 bounds, and for every point of its fiber there must be a lift to one of the finite mass charts with the indicated modulus bounds. All chart equations, functions and modulus inequalities are semialgebraic in real and imaginary parts. For a compact original base subset, the inverse image under the proper normalized blowup and then under the proper family is compact. Étale chart maps are analytic local isomorphisms; around each point one can choose a local lift in a relatively compact neighborhood where all finitely many regular functions are bounded. Finite subcovers give the existence of a suitable $M$, hence termination of the search. Base refinements or affine covers are handled by local lift choices; one first restricts to finitely many compact representatives of the base patches, as in U2.

The same termination proof can be used without providing compact representatives explicitly if a finite algebraic atlas and finite-type isomorphism groupoid of the full stable marked moduli stack are supplied. Quantify universally over the points of the original atlas, allowing an isomorphic representative on any of the charts just described. This is again a finite real-closed-field sentence. Properness of stable moduli and compact chart representatives give existence of some integer $M$ by the same argument. The isomorphism condition and change of frames are algebraic; the inequalities apply to the chosen representative, and the final radius ratio is invariant under marked isomorphism.

Write $J$ for a bound on the number of mass charts over any selected base chart. Taking the common $M$ sufficiently large in the search, M2 gives a normalized pole-band disc of scale at least $1/(64M^2)$ in $u$ (the scale $1/(64M^2)$ itself works). PM2–3 give
$$\|du\|_{\rm W}\le e^{2\pi}(2JDM^3)^{3/2}.$$
Changing to any reference parameter $t$ multiplies the two radii/norms by the same factor. Combining with the previous universal upper bound $R_{\rm band}(t)\le8\|dt\|_{\rm W}$ gives the explicit certificate

$$
h_\psi^{\rm st}-\log8\le h_{\rm band}\le h_\psi^{\rm st}+C,\qquad
\boxed{C=2\pi+\log(64M^2)+\tfrac32\log(2JDM^3).}
$$

The global inequality assumes the finite-place stable-model comparison and normalized extension convention of S5. For algebraic fibers one may choose the necessary atlas lifts over algebraic extensions, since the finite algebraic equations and semialgebraic inequalities over real algebraic numbers have algebraic solutions whenever they have complex solutions (apply real-closed-field transfer to real and imaginary parts). Pole functions are algebraic at the selected lift and the chosen scale is rational. A common finite field suffices for the finitely many archimedean choices, as in S5; this argument does not bound its degree.

**Scope.** This improves the effectivity reduction of EFF2: the previously missing effective comparison with a transcendental Hermitian cusp metric has been replaced by finite algebraic chart bounds and elementary integrals. It applies without hyperelliptic or Weierstrass-point restrictions. A universal numerical $C_{g,n}$ still requires the explicit stable-moduli atlas, groupoid, normalized blowup and relative cohomology presentations and execution of the finite searches. We have not supplied or computed those universal presentations in this chapter. The result is a terminating algorithm given those finite algebraic data, not a closed genus-only formula and not the source's advertised explicit constants. The sharp global cotangent degree inequality GP remains entirely separate.

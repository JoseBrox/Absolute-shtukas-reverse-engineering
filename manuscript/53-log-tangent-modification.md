# 53 — Intrinsic stable logarithmic tangent bundle and its reduced motion modification

**Status:** unconditional identification of the simultaneous motion lattices with an elementary modification of the actual stable genus-zero moduli logarithmic tangent bundle. Exact finite-place functoriality and determinant/forgetful-flag formulas. An explicit counterexample excludes a naive grade-by-grade positivity assertion. The independent lower quotient-slope theorem and GP remain open. Tracks F0.5c/F0.6. Independent review pending. This uses the stable moduli geometry of Knudsen and the actual lattice of Chapter 51, not the conjectural additive-period category.

## LT1. The untruncated motions are the stable logarithmic tangent lattice

Let $m\ge3$, let $X_m=\overline M_{0,m+1}$ over $\mathbb Z$ with its horizontal boundary $\Delta_m$, and distinguish the last labeled mark, denoted infinity. Write
$$\mathcal E_m=T_{X_m/\mathbb Z}(-\log\Delta_m)=(\Omega^1_{X_m/\mathbb Z}(\log\Delta_m))^\vee.$$
We use the standard fine smooth proper genus-zero stable moduli scheme, the relative simple normal crossings boundary, and the description of its strata by pointed rational components. At a node of the universal stable curve there is a smoothing parameter with the local equation $xy=t$. These standard inputs follow from stable-curve deformation theory (Knudsen; see also Alper, *Stacks and Moduli*, §5.6.4, Proposition 5.6.19 and the relative-over-$\mathbb Z$ statement on p.256). All markings in this chapter are individually labeled and rational over the number field.

Fix a smooth configuration $a=(a_1,\dots,a_m)$ of distinct finite marks over $K$ with the other mark at infinity. Its point extends uniquely to $f:\operatorname{Spec}\mathcal O_K\to X_m$ by properness. At the generic point the tangent space is the space of motions $y=(y_i)$ modulo translation and infinitesimal scaling. At a finite DVR $O$ write $g=\min_{i<j}\operatorname{ord}(a_i-a_j)$ and $e_{ij}=\operatorname{ord}(a_i-a_j)-g$. Let
$$L_{\rm full}=\{y\bmod K\mathbf1:\operatorname{ord}(y_i-y_j)\ge\operatorname{ord}(a_i-a_j)\text{ for all }i<j\}.$$
Here and below valuation of zero is infinite. The Euler vector $x=(a_i)\bmod\mathbf1$ generates a saturated $O$-line in this lattice.

**Theorem LT1.** There is a canonical identification inside the generic tangent space
$$
f^*\mathcal E_m\otimes O=L_{\rm full}/Ox.
$$

**Proof.** For oriented edges $e=(i,j)$, put $d_e=a_i-a_j$. The rational functions $d_e/d_{e'}$ are units on $M_{0,m+1}$, since they are affine-invariant and all differences are nonzero. More formally, after the three-point normalization of the labels infinity and two finite marks their numerators and denominators are invertible functions on the smooth configuration scheme over $\mathbb Z$. Their divisors on the smooth integral scheme $X_m$ are supported on the horizontal boundary. Therefore the differential forms
$$\alpha_{e,e'}=d\log(d_e/d_{e'})$$
extend as relative logarithmic one-forms: locally such a rational function is a product of integer powers of the normal crossing parameters and an invertible regular function. The letter $d$ here is the ordinary relative differential on the positive-dimensional moduli scheme, not a derivation on the number field $K$.

These forms generate the logarithmic cotangent sheaf. To check at a geometric point of a boundary stratum, root the dual tree at the component carrying infinity. Every component has at least two outgoing special directions, counting both marks and child nodes. Choose two of them as anchors and a representative label beyond each outgoing direction; the incoming direction contains infinity (or is infinity on the root). For every extra outgoing direction the cross ratio given on the smooth locus by $(a_k-a_i)/(a_j-a_i)$, with the three representative labels and infinity, restricts to that normalized component position, neither zero nor one nor infinity. It is an invertible regular function locally on the stratum. Its logarithmic differential spans the corresponding component-position cotangent direction (the coordinate is a unit). Together these differentials span the cotangent space of the stratum, a product of smooth pointed-line moduli.

For each edge connecting a child component to its parent, choose representatives $i,j$ from distinct outgoing directions of the child, and $k$ from another outgoing direction of the parent. Forget all but $i,j,k,\infty$. The reduced four-point subtree has exactly one surviving internal edge, the chosen edge: the two branching vertices are the child and its parent. In a neighborhood of the given stratum the cross ratio $(a_j-a_i)/(a_k-a_i)$ vanishes along that boundary component alone, with multiplicity one. The multiplicity can be checked at its generic point using the node smoothing model, by writing the two colliding points in the scaled child coordinate; their difference is a uniformizer times a unit. The other boundary components through the original point do not separate the chosen labels into the required two pairs, so contribute no order. The logarithmic differential has residue one in this edge direction and zero in every other node direction. In the exact log-cotangent residue sequence on the stratum, the remaining directions are its ordinary cotangent directions. This proves spanning at every geometric point, including in positive residue characteristic, by the normal-crossings local description. Nakayama gives generation over the integral local rings.

Now choose a pair $i_0,j_0$ with $e_{i_0j_0}=0$ at the place. Normalize affine coordinates to $a_{i_0}=0,a_{j_0}=1$, and choose the unique motion representative with $y_{i_0}=y_{j_0}=0$. This gauge is also valid on the lattice, since the original logarithmic velocity of this anchor edge was integral. Put $b_e=(y_i-y_j)/(a_i-a_j)$. Pairing with all $\alpha_{e,e'}$ gives $b_e-b_{e'}$. With the anchor value zero, the log tangent integrality condition (all these pairings integral, because the forms generate) is exactly $b_e\in O$ for every edge. This is the defining full lattice modulo Euler. The identification is intrinsic and does not depend on the gauge. ∎

## LT2. A canonical elementary enlargement at bad primes

Let $T_{\rm mot}$ be the reduced motion quotient of GM1, in the same generic tangent space. In the chosen local normalization let the reduction of the finite coordinates partition the marks into $k_v\ge2$ nonempty classes (the level-one clusters of GM2). These are the directions on the component carrying infinity. This description of the root follows directly by separating colliding sections by successive blowups of the normalized projective-line model, then contracting unstable chains, as in DSR1. A deeper collision stays in the corresponding outgoing direction; distinct initial residues remain distinct there. Pick one representative from each class; forgetting the other labels and stabilizing gives a morphism to $X_{k_v}$ whose special point lies in its smooth locus. Let $K_v$ be the kernel on the special fiber of the logarithmic tangent map to this root moduli tangent space.

**Theorem LT2.** If $\pi$ is a uniformizer, then
$$
(T_{\rm mot})_v=\pi^{-1}\{\xi\in(f^*\mathcal E_m)_v:
  \bar\xi\in K_v\},\qquad \dim K_v=m-k_v.
$$
The kernel in this formula is independent of the chosen representatives. The quotient by the ordinary log tangent lattice has length $m-k_v$ and is canonically the corresponding residue subspace tensored with $\mathfrak m_v^{-1}/O_v$.

**Proof.** Continue in the root anchor gauge of LT1. In the reduced lattice the logarithmic velocities $b_e$ may have valuation at least $-1$ on colliding edges ($e_{ij}>0$), and must be integral on all other edges. Thus $\pi T_{\rm mot}\subset f^*\mathcal E_m$, and the extra condition on this multiple is that $b_e$ vanish modulo $\pi$ on edges between distinct root classes. After root normalization, the positions $a_i$ extend as regular functions near the moduli point: they are the four-point forgetful cross ratios with the two anchors and infinity, and have finite values on the stratum. On the stratum each equals the position of its root direction. Relative logarithmic differentiation of any such regular function, on the special fiber, kills the node-smoothing log tangent directions (in a normal crossing coordinate it pairs with $t\partial_t$). On root-distinct edges the differences are units, so vanishing of the reduced $b_e$ is equivalent to vanishing of all root-position velocities, with the two anchor velocities already zero. This is exactly the kernel of the differential of the described forgetful morphism; replacing a representative by another in its class leaves those velocities unchanged. The root moduli has dimension $k_v-2$, and the root positions are independent coordinates of the stratum, so this map is onto. Its kernel has dimension $(m-2)-(k_v-2)=m-k_v$. This proves the claimed formula and length. ∎

This supplies a geometric realization of the arithmetic reduced lattice, not just its determinant. With the convention in GM3, its local rank budget is $m-k_v$ and not in general the number of nodes. It is also not the pullback of a fixed rational family homomorphism to a line of smaller degree. The elementary modification depends on the arithmetic special point and the reduction partition. It does not construct an independent global estimate on its slopes.

### Ramified pullback

Over a finite extension of DVRs $O\subset O'$ of ramification index $e$, the root partition is unchanged and the stable log tangent lattice itself pulls back. The two modifications after base change use respectively one step over $O'$ and $e$ steps from the pullback of $\pi^{-1}$. In a local basis lifting a basis of $K_v$, the new reduced lattice lies inside the ordinary base change of the old one with quotient length
$$(e-1)(m-k_v).$$
For number fields $E/K$ this gives
$$\widehat{\deg}_{\rm norm}T_{{\rm mot},E}
-\widehat{\deg}_{\rm norm}T_{{\rm mot},K}
=-[E:\mathbb Q]^{-1}\sum_{w\mid v}(e_{w/v}-1)(m-k_v)\log Nw,$$
where the sum is over finite primes of the extension, and the infinite metric is the one in GM1. Tensoring by the inverse different adds $(m-2)$ times the normalized different degree in the tower. The resulting difference of degrees is nonnegative, by $\delta_{w/v}\ge e_{w/v}-1$ and $0\le m-k_v\le m-2$. In contrast to ordinary base change of a fixed Hermitian bundle, reduction of the conductor is recomputed in the new field. This exact comparison includes wild extensions and requires no principality of the original difference ideal.

## LT3. The actual moduli log-canonical height

The metric in GM1 has a useful global property. Set $M=\binom m2$. On the quotient by scaling the Archimedean norm is
$$
\inf_{\lambda\in\mathbb C}\sum_e|b_e-\lambda|^2
=\sum_e|b_e-\overline b|^2
=\frac1M\sum_{e<e'}|b_e-b_{e'}|^2,\qquad
\overline b=M^{-1}\sum_e b_e .
$$
Here the left-hand side is the **square** of the quotient norm; the bar over $b$ denotes its mean, not complex conjugation. By LT1 the right-hand expression is the sum of squares of evaluations of global sections of the log cotangent sheaf. These sections span every fiber. Consequently it defines a fixed smooth strictly positive Hermitian metric on the vector bundle $\mathcal E_m$ over the entire compact complex moduli space, including its boundary. It is independent of the arithmetic configuration apart from evaluation there. The metric is a metric on the logarithmic extension, not on the ordinary tangent bundle.

Give the log-canonical line $\mathcal K_m=\det\Omega^1_{X_m/\mathbb Z}(\log\Delta_m)$ the dual determinant metric of this log tangent metric, and its actual integral model. Write $h_{\mathcal K_m}(f)=\widehat{\deg}_{\rm norm}f^*\overline{\mathcal K}_m$. From LT1–2 and the degree of the elementary enlargement,
$$
\boxed{\widehat{\deg}_{\rm norm}T_{\rm mot}=r_{\rm tree}-h_{\mathcal K_m}(f).}
$$
In particular comparison with GM3 identifies $h_{\mathcal K_m}=h_{\rm tree,2}-\tfrac12\log M$ in these precise metric conventions. This is now a log-canonical height of the actual compactified moduli scheme.

## LT4. Exact forgetful images and allocation of the reduced budget

Fix an ordering of the finite labels. Write $S_j$ for the first $j$ labels ($2\le j\le m$), and $E_j$ for the pullback of the log tangent lattice of $X_j$ for this subconfiguration. Its rank is $j-2$. Let $P_j$ be the image lattice of the full reduced $T_{\rm mot}$ under forgetting all finite marks outside $S_j$, with its quotient metric from the full object. These are actual image lattices, not new reduced lattices chosen independently for each subset.

At a finite prime write $k_j$ for the number of **original full root classes** met by $S_j$. Then
$$E_j\subset P_j\subset\pi^{-1}E_j,\qquad
\operatorname{length}(P_j/E_j)=j-\max(2,k_j).$$
If $k_j\ge2$ the image is exactly the reduced motion lattice of the subconfiguration; if $k_j=1$ the image is all of $\pi^{-1}E_j$.

**Proof.** Restriction of motions before quotienting by scaling and translation is onto the lattice on the subset defined by the original edge thresholds. For a prescribed subset motion add a missing vertex $i$ and choose an existing vertex $j_0$ maximizing $\operatorname{ord}(a_i-a_{j_0})$. Give $i$ the velocity of $j_0$. For any other retained $l$, the ultrametric inequality gives
$$\operatorname{ord}(a_{j_0}-a_l)\ge\operatorname{ord}(a_i-a_l).$$
Both the full threshold $\operatorname{ord}(a_i-a_l)$ and the reduced threshold $\max(g,\operatorname{ord}(a_i-a_l)-1)$ are nondecreasing functions of this edge valuation. Hence every new constraint holds. Iterate to extend a motion to all marks. The full Euler motion restricts to the Euler motion, so surjectivity on these images persists after quotienting.

If the subset meets at least two full root classes, its minimum edge valuation is $g$, and its thresholds coincide with those of its own reduced lattice. Its collision rank is $j-k_j$ by LT2. If the subset lies in one original class, its minimum valuation is greater than $g$, so every retained reduced threshold is simply the full threshold minus one. Its image is therefore the one-step enlargement of the whole rank-$j-2$ log tangent lattice, including the scaling quotient. This gives the formula. ∎

The restriction maps $E_j\to E_{j-1}$ are integral surjections. In the stable universal-curve description of the forgetful map $X_j\to X_{j-1}$ the relative logarithmic cotangent line is the relative dualizing line twisted by the old sections: near a node use $xy=t$ and $d\log x+d\log y=d\log t$, near an old section use its logarithmic coordinate, and elsewhere use the ordinary relative differential. This gives an exact sequence of locally free relative logarithmic cotangent bundles. The relative line is the new marking's $\psi$-line on the universal curve (the standard identity $\psi_{\rm new}=\omega_\pi(\sum D_{i,{\rm new}})$; one can check at a generic collision divisor by the separating blowup, as in GP1, and extend across codimension two on the smooth total space). Dualizing, the kernel of $E_j\to E_{j-1}$ is the inverse of that cotangent line, denoted $\psi_j^{-1}$.

The image maps $P_j\to P_{j-1}$ are also surjective by definition. Let $\mathcal V_j$ be their rank-one kernels, with subspace metrics from $P_j$. The ordinary kernel $\psi_j^{-1}$ is contained in $\mathcal V_j$. Exactness of the two sequences, or additivity of lengths, proves at each place
$$
\operatorname{length}(\mathcal V_{j,v}/\psi_{j,v}^{-1})=\delta_j(v),\qquad
\delta_j(v)=
[j-\max(2,k_j)]-[(j-1)-\max(2,k_{j-1})]\in\{0,1\}
$$
for $3\le j\le m$. Indeed $k_j-k_{j-1}\in\{0,1\}$. The sum of the $\delta_j(v)$ is $m-k_v$, so there is an exact allocation of the full reduced budget into one-layer modifications of the individual flag lines.

At infinity the quotient/subspace metrics on these kernels extend continuously and positively: the maps of log tangent bundles are surjective everywhere, by the exact relative log sequence just described, and the metric of LT3 is smooth positive. On compact stable complex moduli these induced metrics on $\psi_j^{-1}$ differ by uniformly bounded logarithms from the dual Wolpert metrics of Chapter 13. Thus with normalized heights
$$
\widehat{\deg}_{\rm norm}\mathcal V_j
=-h_{\psi_j}^{\rm st}(S_j)+[K:\mathbb Q]^{-1}\sum_v\delta_j(v)\log Nv+O_m(1).
$$
Here the stable height is for the added finite mark distinguished on the curve with all the marks in $S_j$ and infinity; it is not the height for the original distinguished infinity mark. Additivity of degrees in the flag with the quotient/subspace metrics gives the independent consistency formula
$$h_{\mathcal K_m}(f)=\sum_{j=3}^m h_{\psi_j}^{\rm st}(S_j)+O_m(1).$$
It is the same formula as the iterated relative log-canonical identity. No uniform effective value of the metric comparison constant in this last formula is claimed.

### A necessary warning about the coupled slope problem

Grade-by-grade positivity of this flag is false, even up to arbitrarily small relative height error. Take $K=\mathbb Q$ and ordered finite marks
$$0,\ 1,\ x=2+2^k,\ 2,\qquad k\ge1,$$
with the extra mark infinity. At every finite prime the first two anchors have distinct reductions. For the last flag line $\delta_4(v)=1$ precisely when $2$ shares a residue class with an earlier mark: this occurs only at 2. Thus its entire reduced budget is $\log2$. To compute its stable cotangent height use the coordinate $1/(u-2)$ making the last mark infinity. The other values are $0,-1/2,-1,2^{-k}$. Their difference height is $k\log2+\log(1+2^{-k})$, by the maximum-difference formula (at 2 the maximum is $2^k$ and at all odd primes it is one). DSR3 gives
$$\widehat{\deg}\mathcal V_4=-k\log2+O(1).$$
So these negative graded degrees cannot themselves satisfy a uniform subpower lower bound. This is a counterexample to one **specific** way of trying to prove positivity by requiring each of these flag kernels to be almost nonnegative. It is not a counterexample to the minimum quotient-slope conjectural estimate for the whole motion lattice: a negatively graded subline is not necessarily a quotient of the whole lattice. The geometry must retain the extension and quotient norms.

## Verification and next task

The standard-library script [check_log_tangent_flags.py](../computations/check_log_tangent_flags.py) constructs cluster-coordinate differential rows and independently computes maximum-tree bases in the root anchor gauge. It checks integral invertibility of the full coordinates, the one-step enlargement in precisely the nonroot coordinates, and the reduction ranks of every prefix projection. The 288 executed tests include primes 2,3,5,7, sizes 3 through 8, random integer configurations and deliberately nested collisions. They verify the arithmetic lattice formulas, not moduli deformation theory or a global height inequality.

The missing arithmetic theorem is now a genuinely geometric slope question for the actual reduced elementary modification of a fixed metrized logarithmic tangent bundle. At $m=3$ its degree is still the abc-equivalent deficit of NF2 (up to the stated constants); the construction does not bound that deficit. The forgetful filtration explains where extension-sensitive estimates are needed. Neither GP nor the full higher-rank sharp estimates follow from these identifications.

**Subsequent correction:** [Chapter 55](55-parallel-motion-counterexample.md) proves that the proposed blanket lower bound on all quotient slopes of this higher-rank lattice is false, and even its determinant can have a linear deficit. LT1–4 remain the stated identifications; the last research suggestion must be restricted to appropriate comparisons, not the whole tangent object.

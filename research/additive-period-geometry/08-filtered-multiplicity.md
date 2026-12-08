# AP17–AP18 — Filtered multiplicity, exact colength, and the rank-sandwich test

**Status:** explicit geometric filtered operations and an exact full-rank multiplicity calculation in their associated graded; restricted quantitative obstruction to using this family as the missing arithmetic short-section engine. No proof of the required large-rank all-place comparison, no absolute definition, and no integration with main. Independent review pending.

## Relation to the competing reconstruction and main-track division of labor

The clue is the short-column covolume sandwich, not the competing candidate's absolute-shtuka definition. We inspected [jconorgrogan/statements_only PR #1](https://github.com/jconorgrogan/statements_only/pull/1) at head b7d8fbc00fc3b6fe1fc5e5a25b4ea9d4c373c1f6, specifically the statements and proof of short_columns_sandwich and shtuka_jet_slope_comparison, the structure AbsoluteShtuka, and BLOCKERS.md. Its sandwich is conditional on the supplied height of the twist family, a nonsingular set of columns and their carrying colength. Its own blocker explicitly identifies the missing simultaneous non-CM construction. No theorem about that construction follows from the sandwich alone. We do not import its definition, reproduce its formal code, or claim to have kernel-checked it. Main investigates the earlier GRH machinery; this branch investigates the realization of the multiplicity idea in AP4 and the coupled period geometry.

The rigidity warning in the handoff is taken as a design constraint. We use geometric filtered maps between bundles and their pullbacks, and chartwise comparisons of connections as in AP6/AP10/AP14; we never require that each member of a single rational family of evaluated lattice sections is an exact image of every off-leg Frobenius. The latter requirement can force all cleared positive-order evaluated jets to vanish, as identified in the main-track audit. Integral connection matrices and horizontal morphisms are not assertions of that simultaneous exact section-image condition.

## AP17a. A nonzero geometric lowering chain from the mixed regulator

Write $J=\Omega^1_{\mathbb P^1}(\log\{0,1,\infty\})|_X$, $\alpha=dx/(x(1-x))$, $L=\mathrm{Fil}^1H^1$, and $H/L=L^{-1}$ by polarization with the fixed Tate convention. Untwist the filtered extension of AP11 by tensoring with the Tate twist $(-2)$. The Hodge-graded pieces are the top Tate line in degree 2, the elliptic Hodge line in degree 1, and its quotient in degree 0. Write $e,w,v$ for their rational frames (the class of the top lift, $\omega=dz/y$, and $\bar\eta$ from $\eta=z\,dz/y$, respectively). This is an actual filtered variation on the geometric base in the de Rham realizations. Griffiths transversality and the explicit connection formulas in AP14b give its Higgs map
$$
\theta(e)=k\, w\otimes\alpha,\qquad
\theta(w)=l\, v\otimes\alpha,\qquad
\theta(v)=0,\qquad k=-2x,\quad l=-1/2.
$$
This operation is not an ordinary mixed-Hodge morphism across unequal pure weights (AP5), nor an ordinary differential on $\mathbb Q$. It acts between different Hodge grades, with the indicated base cotangent factor. Contracting by the dual frame $D=x(1-x)\partial_x$ gives the actual nilpotent derivation $N$ on the graded symmetric algebra. The coefficient $k$ comes from the same nonzero regulator of AP11, not an independently assigned extension. All formulas specialize to rational fibers $0<x<1$.

On $\operatorname{Sym}^m$ the orbit generated from a single top vector $e^m$ by divided powers $N^j/j!$ has dimension exactly $2m+1$: the exponential generating function is $(e+k w T+k l v T^2/2)^m$, its coefficients have distinct Hodge grades and are nonzero for $0\le j\le2m$. The whole space has rank $R_m=\binom{m+2}2$. For large $m$ the fraction $(2m+1)/R_m$ tends to zero. On the full tensor power the rank is $3^m$ and the nilpotent index is still at most $2m+1$; any method using only such individual cyclic chains needs at least $3^m/(2m+1)$ starting vectors. Thus nonzero coupling by itself does not give near-full-rank short families.

## AP17b. Full-rank multiplicity using genuine extra primitive directions in the graded algebra

There is nevertheless an elementary way to supply the missing starting directions in the symmetric power. It is the usual decomposition of the symmetric powers of a three-dimensional nilpotent representation (equivalently the binary-quadratic representation of $\mathfrak{sl}_2$), but the explicit integral determinant in this normalization matters.

For any nonzero rational $k,l$, set
$$
I=k w^2-2l e v,\quad NI=0,\qquad
B_{r,j}=\frac{N^j}{j!}(I^r e^{m-2r}),\quad
0\le r\le\lfloor m/2\rfloor,\quad 0\le j\le 2m-4r.
$$
These are **independent** geometric filtered sections in the stated fiber frames. They are the coefficients of
$$
I^r(e+k w T+k l v T^2/2)^{m-2r}.
$$
They give $R_m$ columns, without requiring distinct independent motivic K2 classes. The invariant seeds are algebraic combinations of the actual graded period directions. They do not purport to be independent rational motivic lifts of those columns or horizontal sections.

Here is a proof and an exact determinant formula. For $k=l=1$, put $I_0=w^2-2ev$. The quotient of the homogeneous degree-$m$ polynomial space by the subspace $I_0\operatorname{Sym}^{m-2}$ is identified with binary forms of degree $2m$ by $e=A^2,\ w=AB,\ v=B^2/2$. Indeed reducing $w^2$ leaves a monomial basis with $w$ exponent 0 or 1, whose images are distinct binary monomials times powers of $1/2$. Under the substitution $N_0$ corresponds to $(B/2)\partial_A$, so the images of $B_{0,j}$ are $\binom{2m}{j}2^{-j}A^{2m-j}B^j$, a basis. Apply the same argument inductively to $I_0\operatorname{Sym}^{m-2}$. The determinant $C_m$ in the ordinary monomial basis is nonzero and belongs to $\mathbb Z[1/2]$. Over $\mathbb Z_p$ for $p>2m$ it is a unit: reduction of monomials by the monic relation in $w$ and the indicated powers of 2 are unimodular, and all the binomial coefficients in the displayed quotients are units. This also establishes the requisite independence without using numerical period independence.

For general $k,l$, use $S=\operatorname{diag}(1,k,kl)$ so that $N=S N_0 S^{-1}$. On the symmetric algebra $S(I_0)=k I$. Each $B_{r,j}$ is the image of the corresponding unit-parameter column divided by $k^r$. Each of the three coordinate exponents sums to $mR_m/3$ across the full monomial basis, so
$$
\boxed{\det(B)=C_m k^{E_m} l^{F_m},\quad
F_m=\frac{mR_m}{3},\quad E_m=2F_m-\sum_{r=0}^{\lfloor m/2\rfloor}r(2m-4r+1).}
$$
In particular $E_m\ge mR_m/2$. To check the inequality, for $m=2n$ the sum is $n(n+1)(4n-1)/6$ and $mR_m/6$ minus the sum is $n(n+1)/2$; for $m=2n+1$ the sum is $n(n+1)(4n+5)/6$ and the difference is $(n+1)^2/2$. This gives exact independent rank and determinant information for all $m$, not just a generic rank assertion.

## AP18a. Independent source metrics, colength and cancellation obstruction

Use the split graded source consisting of the ordinary Tate line (norm one on $e$), the Hodge line with its stable norm on $w=\omega$, and the polarization-dual norm on $v=\bar\eta$. The algebraic pairing of $w,v$ is $\pm4$ (AP16). At odd primes this factor is a unit. One may replace $v$ by the exactly dual frame to get $\|w\|\,\|v\|=1$ everywhere; this just replaces the constant $l$ by $\pm2$ and changes the invariant seeds by the corresponding fixed rational normalization. Use symmetric monomials as the orthogonal basis with the product of the three indicated line norms, and the associated diagonal Euclidean metric at infinity. This is a specified split-graded metric, not a claim about the full extension metric or the canonical symmetric tensor metric. Its determinant norm on the monomial frame is one at every place, by equality of the total three exponents, so its independent Arakelov degree is zero. In particular no negative main Hodge-height term arises in the full-rank determinant of this source. This is the exact cancellation of the $+h_F$ and $-h_F$ contributions, not a bound for $h_F$ in terms of the radical.

At odd primes the following precise local calculation applies, with either fixed convention for the constant $l$ (a unit). Use normalized finite stable norms as AP16, with possibly fractional exponents; when integral lattices are desired at $p\mid c$ work over the indicated tame local extension. Let $d_p=v_p(abc)$ at a prime of bad reduction. Allow an arbitrary scalar multiplier $u_p$ of $N$ in this local frame, and build the same invariant-and-orbit family with $k'=u_pk,l'=u_pl$. Suppose $u_pN$ is integral in the split stable metrics (a norm at most one), and use the exact column formula above. Then:

- At $p\mid a$, $w$ and $v$ have unit norms, $v_p(k)=d_p,\ v_p(l)=0$, so $v_p(u_p)\ge0$. The determinant valuation relative to the stable lattice is at least $E_m d_p$, since $C_m\in\mathbb Z[1/2]$. For $u_p$ a unit and $p>2m$ it is exactly $E_m d_p$.
- At $p\mid c$, the normalized valuations of the frame norms are $d_p/2,-d_p/2$ on $w,v$ and zero on $e$, while $v_p(k)=-d_p$, $v_p(l)=0$. The two arrows of $u_pN$ have norm at most one only if $v_p(u_p)\ge d_p/2$ and $v_p(u_p)\ge d_p$, respectively. Thus $v_p(u_p)\ge d_p$. The determinant valuation is at least
$$
-E_m d_p+(E_m+F_m)d_p=F_m d_p.
$$
For $v_p(u_p)=d_p$ and $p>2m$ equality holds. The determinant frame has norm one, so this is not an artifact of measuring the Hodge frame by an inconsistent norm.
- At $p\mid b$ or at odd good primes, the coefficients $k,l$ are units and the stable Hodge frame is integral. With $u_p$ a unit there is no height-dependent determinant colength (at $p>2m$ it is zero).

These are determinant valuations for the specified full-rank columns. If the columns themselves are integral, the valuations are their lattice colengths (normalized by the local degree on extension). Integrality at $p\mid c$ of the displayed seeds after the chosen scalar follows directly: $k'w^2$ and $l'ev$ are integral, and $e+k'wT+k'l'vT^2/2$ has integral coefficients. At $p\mid a$ integrality follows from the same formula. No extra sign denominators at odd primes occur from divided powers, because that coefficient formula has denominators only powers of 2.

Thus for this actual full-rank family of local integral operations the normalized colength at the old numerator and denominator primes is at least
$$
\frac1{mR_m}\sum_{p\mid ac,\ p\ {\rm odd}}\log[\Lambda_p:\langle B_{r,j}\rangle_p]
\ \ge\ \frac12\sum_{p\mid a,\ p\ {\rm odd}}v_p(a)\log p
+\frac13\sum_{p\mid c,\ p\ {\rm odd}}v_p(c)\log p .
$$
Here local index notation denotes the normalized valuation times $\log p$ as above. In particular taking $a=1,c=q^n,b=c-1$ with any fixed odd prime $q$ gives at least $h/3$ for **every** $m$, including $m$ growing with $h$. Taking $a=q^n,b=1,c=a+1$ gives at least $h/2-O(1)$ from the numerator. The good-prime integrality of AP14 and the sublinear depth-normalization saturation of AP13 do not change this fact. The loss is from repeated Hodge-lowering arrows, not from dividing a single residue by its depth. Independent rescaling of individual columns may shrink colength, but then the columns are no longer the specified integral invariant-and-orbit family with their original source norms; the cost and actual lifting of that saturation must be proved separately. No general obstruction to other multiplicity constructions is asserted.

At infinity, for the unscaled geometric operation, $|k|\le2$, $|l|$ is fixed, and $\max(\|w\|,\|v\|)\ll(1+h)^{1/2}$ by AP16. The sum of absolute coefficients of the polynomial generating columns is at most $(|k|+2|l|)^r(1+|k|+|kl|/2)^{m-2r}$ before inserting norms. The triangle inequality in the orthogonal monomial metric then gives an independent upper bound $\log^+\|B_{r,j}\|_\infty=O(m(1+\log(2+h)))$. This upper bound is genuine, but it does not produce a large set of columns that are simultaneously short in the relevant global lattices. The exact product formula for the unscaled determinant transfers the $k^{E_m}$ term between numerator and denominator; it is impossible to discard it on both sides by a common rational scalar. Allowing prime-dependent integral scalars yields the explicit linear colength lower bound above. This is a restricted failure of the short-column engine, not a failure of its underlying determinant inequality.

## AP18b. Formulate the real cancellation obligation

For a rank-$r$ Euclidean lattice $\Lambda$ and independent integral columns $b_1,\dots,b_r$, the independent lower covolume estimate and Hadamard's upper estimate meet in
$$
\log\operatorname{covol}(\Lambda)+\log[\Lambda:\langle b_j\rangle]\le\sum_j\log\|b_j\|.
$$
In an arithmetic construction with local modifications, one must separately prove the ambient covolume bound in the actual finite and infinite metrics, the local index divisibilities, and the column shortness/completion bounds, before using this elementary inequality. For AP17 the full split determinant has degree zero, the exact columns have the colength just calculated, and there is no new independently controlled negative-height ambient twist-volume ratio. Restricting to a collection of Hodge-biased subspaces can create a nonzero ambient Hodge degree but removes the dual-direction cancellation, and its independent short-column bound is precisely a new obligation. It is not justified by the full symmetric-power determinant.

For an AP4 map to the actual negative Hodge target $T_m=\mathcal B^{\otimes m}L^{-2m}$, direct replication to rank $r$ simply multiplies the degree and signed log determinant costs by $r$. A genuine gain requires an operation with an improved **average** loss after normalization by $mr$, or an independently proved large-rank comparison to a different target with an effective degree formula. The source line in AP13 does not on its own supply this. The geometric Higgs map of AP16 has target $J$ of degree $h$, whereas $\mathcal B$ has degree $\log R$; their difference is exactly the missing arithmetic height deficit. An all-place $O(\sqrt h)$ estimate for residue saturation and a bounded stable metric comparison to $J$ cannot be substituted for an estimate of a map $J\to\mathcal B$.

## AP18c. Which additional period directions are worth pursuing?

1. Ordinary algebraic endomorphisms of a non-CM elliptic curve over $\overline{\mathbb Q}$ act by scalars on its rational $H^1$ (the endomorphism algebra is $\mathbb Q$). Degree-normalized isogeny transports followed by return to the same elliptic curve also do not create independent directions from a single class in this realization. This applies to the simple point-extension or regulator realization, not to all correspondences on powers or to derived normal functions. The rank-versus-ramification constraint AP7 and the cup-square obstruction AP9 are still relevant.
2. There are genuine higher-weight motivic classes available without simply taking powers of $\beta$: Beilinson–Levin's elliptic polylogarithm and its Eisenstein classes on modular curves, with coefficient systems $\operatorname{Sym}^k H^1$ and appropriate Tate twists. See Bannai–Kings, *p-adic elliptic polylogarithm, p-adic Eisenstein series and Katz measure* (2010), and Sprang, *The algebraic de Rham realization of the elliptic polylogarithm via the Poincaré bundle* (2020), and *The syntomic realization ...* (2019). The latter syntomic formulas concern the ordinary locus, not an all-place estimate. These sources identify a **candidate** for independently constructed new seeds, not a verified family for AP4. Need examine descent to the Legendre level-two rational base (involution parity and level structure), bounded denominators and actual specialization nonvanishing, independent lower covolume, and the bad-prime comparison. Merely adding torsion levels or pulling back to increasingly ramified fields risks repeating AP8.
3. The next viable multiplicity test is a sequence of genuinely new weight-changing correspondences or independent elliptic–Tate classes whose integral image has normalized colength $o(h)$ and whose ambient negative degree is independently tied to the stable Hodge line and reduced conductor. Use AP17b as a baseline for rank, not as evidence of arithmetic shortness; AP18a is a quantitative obstruction that any proposed repair of this particular scheme must beat. Do not revive the exact off-leg section-image condition of the competing reconstruction.

The [checkpoint CP-C04](../../checkpoints/F0-5c-C04-multiplicity.md) records the verified scope. The new positive all-good-prime norm estimate and complete odd semistable residue computation merit continued priority for the regulator route, but the all-place AP4 gate is not met.

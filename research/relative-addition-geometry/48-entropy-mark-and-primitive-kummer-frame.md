# RA141–144. The entropy mark, a sublinear-conductor Kummer frame, and the actual reduced exterior

**CP-E18 correction to RA143.** The additional tame-conductor estimate is not valid for literal raw torsion-section labels: their scalar inertia row is not proportional to the root row. Use AP19's Bernoulli-normalized indexed basis instead. The fixed basis change, proof of the corrected estimate and stronger two-tag primitive frame, and the limitations of the resulting coupling are given in [RA149–150](50-residue-aligned-frame-and-compensation.md). This correction also applies to the conductor scope in the conclusions of this note.

**Scope.** F0.5c-E, CP-E17 / E-019. These results respond to the characteristic-one Witt lead. Work on the actual primitive triple $a+b=c>32$, $a\le b$, three active CB16 channels, at weight four. The arithmetic realization inputs are AP19/AP97 and CB36–41 at their pinned scopes (also RA114/132–135). In particular we use their actual root Eisenstein classes, common moving relation, finite sandwich and polarized real metric, not a new proof of their geometric realization. The added coefficient is an ordinary arithmetic Kummer construction on the same rational fiber; it does not reconstruct the discarded relative affine kernels. RAG-P1 remains open.

## RA141. The universal entropy is the moving marked column, not the surviving quotient

In additive notation let $\mathscr L=\mathbb Q\otimes\mathbb Q_{>0}^{\times}$, with prime basis $[r]$ and $[uv]=[u]+[v]$. Put
\[
 \mathscr E(x)=x[x]+(1-x)[1-x],\quad x=a/c.
\]
Connes, *The Witt construction in characteristic one and Quantization*, [arXiv:1009.1769v1, Thms 5.2–5.3, Lemma 7.1, Prop. 7.3](https://arxiv.org/abs/1009.1769v1), identifies the corresponding universal rational coefficient law under the stated symmetry and associativity equations. The positive ordered version imposes extra real vector-space/order-closedness hypotheses. We use only the rational group law here. The exact universal identity
\[
 c\mathscr E(x)=a[a]+b[b]-c[c]=[U],\quad U=a^ab^b/c^c
\]
gives the genuine Kummer class $E_\ell=c^{-1}\kappa_\ell(U)$, with integral numerator before normalization. At infinity its scalar logarithm is $H_\infty(x)$ and at coefficient prime $p=\ell$ its logarithm is $H_p(x)$; at any finite place $r$, its valuation is $xv_r(a)+(1-x)v_r(b)-v_r(c)$. Do not identify these three different realizations as one norm.

Use the raw label frame $e_a,e_b,e_c$ of RA134, with $u=(1,1,1)$, $v=(a,b,-c)$, and the two actual marked columns $\beta u,\alpha v$ where $\beta=252/5,\alpha=-24$ in that normalization (apply the actual fixed integral clearings when required). The scalar association
\[
 e_i\longmapsto\kappa_\ell(n_i),\quad (n_a,n_b,n_c)=(a,b,c)
\]
sends $v$ exactly to $cE_\ell$ and $u$ to $\kappa_\ell(abc)$. It can be realized by first putting each class in its own copy of $\mathbb Z_\ell(1)$ and then summing the three copies. Thus the **normalized entropy belongs to the scalar image of the moving marked relation itself**. A scalar map taking the raw labels to these three classes cannot factor unchanged through the two-mark quotient, since neither marked image vanishes rationally. In the actual two-top extension the marked connecting columns are killed on the cohomology quotient by the long exact sequence; a scalar projection to an unextended Kummer coefficient does not commute with this quotient. The corresponding entropy class can be retained as a boundary/cup tag, not mistaken for the remaining determinant direction.

### Exact global scalar integral content

Let $g_i=\gcd_{r\mid n_i}v_r(n_i)$ (all $n_i>1$ on this domain), and $m=\gcd(a g_a,b g_b,c g_c)$. Pairwise coprimality gives disjoint prime supports. Thus the integral numerator $\kappa(U)$ in the full rational Kummer prime lattice has content **exactly $m$**, and the primitive rational generator of that line is the Kummer class of the positive rational number $U^{1/m}$. It exists by integer prime exponents; no radical field extension is needed. The elementary divisibilities
\[
 m^2\mid g_ag_bg_c,\qquad
 \gcd(c,m)=\gcd(c,g_a,g_b)
\]
follow prime by prime: at most one of $a,b,c$ is divisible by a given prime. Therefore normalizing the entropy costs the exact denominator $c/\gcd(c,g_a,g_b)$ in the global prime lattice, whose logarithm is $h-O(\log(2+h))$, $h=\log c$. This applies to the actual integral cohomology image (modulo torsion): valuations of integral Kummer classes are integral, and the primitive root is itself a rational Kummer unit. It also applies on the original allowed support with the coefficient prime included. In particular a cheap coefficient-completion calculation does not justify discarding the other-place valuations.

For the three original scalar tags in separate coefficient copies the inverse image of their global integral lattice is exactly $\bigoplus_i g_i^{-1}\mathbb Z_\ell e_i$ for each $\ell$, since $n_i^{1/g_i}$ is integral and the valuation rows bound divisibility. The same holds for simultaneous pure local cohomology images if one includes all the original support places, including $\ell$ if it belongs to that support. This can be seen using all the valuations of each $n_i$, and conversely using the primitive roots. The index log is at most $3\log(h/\log2)$. It introduces no auxiliary ramification.

In raw coordinates set
\[
 w=(a+2b,-2a-b,a-b),\quad g_0=\gcd(3,b-a),\quad w_0=w/g_0.
\]
Then $w_0$ is primitive and annihilates $u,v$, and the rational label quotient by those marks is identified with $\mathbb Q$ by $w_0$. On the primitive difference labels $(0,1,-1),(-1,0,1),(1,-1,0)$ the values of $w_0$ are $-3a/g_0,-3b/g_0,3c/g_0$ respectively. The fixed $\alpha,\beta$ factors of RA134 are independent of the triple. The exact projected saturation of the three scalar tag lattice on the raw quotient is
\[
  q_0^{-1}\mathbb Z,\qquad q_0=\operatorname{lcm}_i\frac{g_i}{\gcd(g_i,(w_0)_i)} .
\]
Indeed $w_0$ takes the value ideal generated by the three fractions $(w_0)_i/g_i$; this ideal contains $\mathbb Z$ by primitivity, and its denominator is the least common multiple of their reduced denominators. On the marked plane the exterior saturation index of the integral pair $u,v$ in the scalar coefficient lattice is the gcd of the three minors $g_i g_j(v_j-v_i)$. This last assertion is the usual two-column Smith calculation in the basis of primitive roots, not an assertion about the saturation of the entire mixed coefficient.

## RA142. A sparse global primitive Kummer frame (no Hecke field required)

**Lemma.** For any finite nonempty prime set $\mathcal P$ there exist positive squarefree integers $U_1,\ldots,U_J>1$ such that
\[
 J\le1+\lfloor\log_2|\mathcal P|\rfloor,\quad
 \forall p\in\mathcal P\ \exists j:\ 
 v_p(\log_p U_j)=\epsilon_p,\qquad
 \epsilon_p=1\ (p\ne2),\quad \epsilon_2=2 .
\]
All their prime factors lie in one set $\mathcal Q$ with
\[
 \sum_{q\in\mathcal Q}\log q\ \le C\sum_{p\in\mathcal P}(1+\log\log(3p)).
\]
In particular if $\sum_{p\in\mathcal P}\log p\le3h$ then the bound is
\[
 L_{\mathcal Q}\ll \frac{h(1+\log\log(3+h))}{\log(2+h)}=o(h),
 \qquad \log U_j\le L_{\mathcal Q}.
\]
All constants are absolute. Selection can be made deterministically by finite search, and no assertion of polynomial-time factoring of $abc$ is needed.

**Proof.** For each odd prime $p$, there is a prime $q_p\ne p$ at most $C(\log p)^3$ such that $q_p^{p-1}\not\equiv1\bmod p^2$. This is a classical least nonzero Fermat-quotient problem, with stronger known bounds (Lenstra/Granville and Bourgain–Ford–Konyagin–Shparlinski, see the [MPIM seminar abstract, 2010](https://www.mpim-bonn.mpg.de/node/348/index.html)). We give an elementary weaker proof to avoid an analytic input. For large $p$ let $L=\log p$, $B=\lfloor L^3\rfloor<p$, $M=\pi(B)\gg B/\log B$ by the Chebyshev bound (see also RA136). If every prime at most $B$ has zero Fermat quotient mod $p$, all their products lie in the Teichmüller subgroup of $(\mathbb Z/p^2)^\times$ of size $p-1$ (simple-root lifting from $\mathbb F_p^\times$). Take $k=\lfloor 2L/\log B\rfloor$. The products of $k$ distinct primes at most $B$ are distinct integers below $p^2$, none divisible by $p$. There are at least $(M/k)^k$ of them. Its logarithm is at least $(4/3+o(1))L$, larger than $\log(p-1)$. Contradiction. The same proof works with any fixed exponent $2+\eta>2$. Finitely many small primes are covered by a prime factor of $1+p$, which has nonzero Fermat quotient; the quotient is additive on units. For $p=2$ take $q_2=3$ since $v_2\log_2 3=2$. This proves the claimed bound on chosen primes and log values.

Put $\mathcal Q=\{q_p:p\in\mathcal P\}$ (duplicates removed). The residue row
\[
 L_{p,q}=p^{-\epsilon_p}\log_p q\bmod p
\]
is nonzero for every $p\in\mathcal P$; it is computed by the Fermat quotient with negative sign at odd $p$, and by $(q^2-1)/8\bmod2$ for odd $q$ at two, with $L_{p,p}=0$. For a uniform random binary vector $e\in\{0,1\}^{\mathcal Q}$, a fixed nonzero row has probability at most one-half of evaluating to zero: condition on all but a coordinate with nonzero coefficient. Thus on any remaining set of primes a binary vector exists covering at least half the primes. Choose one by finite search and repeat, giving the claimed $J$. Set $U_j=\prod_{q\in\mathcal Q}q^{e_{j,q}}$. None of the chosen vectors is identically zero because each covers at least one uncovered prime. The log homomorphism gives the required primitive unit-log digit, whether or not a different $U_j$ is divisible by $p$. Its Kummer image in $H^1(\mathbb Q_p,\mathbb Z_p(1))$ modulo torsion is therefore primitive. For the last estimate, split $\mathcal P$ at $\sqrt{2+h}$: small primes contribute $O(\sqrt{2+h}(1+\log\log(3+h)))$ by their count, and on larger primes $(1+\log\log(3p))/\log p\ll(1+\log\log(3+h))/\log(2+h)$. Sum $\log p$ and increase the constant for bounded $h$. QED.

The small-prime estimate is not a priority claim in number theory. The compression and its use below are the relevant constructions. Unlike RA136 it is unnecessary to specify translated elliptic marks or split fields. The selected integers are common rational units at all realizations; picking a row for a local test does not change the underlying object.

## RA143. A weight-four root graph with exact local saturation and sublinear added conductor

**Theorem (reduced-marked arithmetic calibration).** On the CB16 domain there is a common arithmetic graph on the root curve, requiring neither the varying Hecke level nor a quadratic sign field, whose actual reduced marked quotient has the same two-sided $O(\log(2+h))$ labelled comparison as RA132–135. In addition the sum of logarithms of all **new** tame conductor contributions away from the coefficient prime is $O(h(1+\log\log(3+h))/\log(2+h))=o(h)$, with no unspecified extra support. The pure and marked cohomological image saturation is exact in the raw cleared basis at every active coefficient prime and on the common global/localized label span. It retains the original two cup rows by a projection to the original extension, and the universal entropy as a separate marked boundary. There is also an actual global mixed-dual detector in this *enlarged* graph at every active coefficient prime, described in RA144. This graph is a different reduced comparison, **not** a globalization of the synchronized relative six-curve operation. In particular it cannot replace that operation when its nonzero centered secondary classes, node and affine kernels, curvature or pure thick-support ideal are required.

**Construction and realization.** Use the actual root pure coefficient $V$ and its raw root Eisenstein classes $g_i$ in the normalization of RA134, with fixed integral clearing $D$ as in AP19/RA110. Use the actual corresponding polarized Hodge classes and their polynomial upper growth from CB9/CB40 and AP24 (the Legendre height $Y\ll 1+h$). Let $\mathcal P$ be the original active primes and take RA142's common rational units $U_j$. Form
\[
 T=V\ \oplus\ \bigoplus_{j=0}^J \mathbb Z_\ell(1)^3,\qquad
 \Gamma_i=(Dg_i,\ \kappa_\ell(n_i)e_i^{(0)},\
                         (\kappa_\ell(U_j)e_i^{(j)})_{j=1}^J).
\]
Here $V$ in the integral formula means its given integral model. The real coefficient is the direct sum of the actual polarized root realization and the indicated Tate coefficients, each with its usual fixed polarization; each scalar class is a genuine Kummer extension with real Carlson regulator $\log n_i$ or $\log U_j$ in that basis. These are arithmetic points and arithmetic extensions with realizations of one labelled operation. Use the same two marked top lattice columns (including their given integral clearings/nonsaturated image) as RA134/AP97, applied to the $\Gamma_i$. This gives an extension $0\to T\to M_\Gamma\to H\to0$, $H$ the constant two-top lattice. Projection to $V$ maps it to the cleared original root extension, then the rational pure map $1/D$ and identity on the marked tops recover the original. Pullback on the old dual complex carries both original cup rows and their local restrictions exactly by naturality. If the allowed ramification set is enlarged keep the map from the old complex to the enlarged one, or its homotopy pullback as in RA137; do not assume injectivity of cup inflation. In particular this extension does not alter the original constrained integral evaluation ideal. It is not a claim that the original classes arose from bare Tate motives.

The auxiliary scalar tags are not transported norms: the pure lattices, Kummer classes and Carlson metrics are their independently defined arithmetic ones. The fixed root component can instead be the actual uncentered $S_i$ of RA132 if that reduced secondary operation is desired; after its polynomial clearings all arguments on the label span below continue to hold and the root recovery uses its normalized trace. **In that version the costs/ramification of the Hecke packet itself remain**; the no-field assertion above is about the root version.

**Finite lattices.** In raw cleared coordinates all $\Gamma_i$ are integral. Fix $\ell$ and take any rational label vector $z\in\mathbb Q_\ell^3$ whose image lies in the global integral cohomology image. Some $U_j>1$ is squarefree; at a prime $q\mid U_j$ the valuation of its Kummer class is one. Projection onto its three scalar copies and restriction to $\mathbb Q_q$ gives the three coordinates of $z$ with integral valuations, so $z\in\mathbb Z_\ell^3$. This works also when $q=\ell$, with the local integral valuation. Hence global saturation is **exactly** $\mathbb Z_\ell^3$. At an active $\ell=p$, choose a row with primitive local log in RA142; projection to the three copies makes any integral image vector have integral coordinates, since the free part of $H^1(\mathbb Q_p,\mathbb Z_p(1))$ has coordinates $(v_p,\log_p/p^{\epsilon_p})$. This proves exact local saturation there, not only rank or a logarithmic upper bound. In particular the localization indices of RA114 vanish identically in this cleared basis. These tests are on the joint three-label span, not the whole ambient cohomology group.

For shared localizations use exactly the homotopy pullback of RA135 with the *one* common $H$ and with any finite collection of places containing a prime dividing one nontrivial $U_j$. One can include all original and auxiliary supports and the coefficient prime. The joint inverse image of the integral pure tuple lattice is still $\mathbb Z_\ell^3$ (the same valuation test, and the global integral columns satisfy every additional condition). In the marked quotient, the cohomology sequence shows the integral image on the rational marked line is precisely the projection of this lattice: an integral lift of a rationally pure class has integral top projection zero since $H^1(H)$ is torsion-free; lift it to integral pure cohomology. Its rational pure lift differs from the original by a single rational combination of the two connecting columns. Thus it belongs to the joint label span. Conversely every integral pure tuple gives an integral mixed class. This argument applies to the global, local and shared derived localization complexes (the latter has pure term the sum of local cochains and top term the global cochains). It does not say that separately imposing the two marks in each local scalar direction gives the same answer.

On the exterior with first labelled factor $\eta$, use the marked quotient of $\eta\wedge\langle\Gamma_i\rangle$ by $\eta\wedge\Gamma_{x_K}$. The finite lattice before reduction is the image of the raw lattice on this line, with the fixed first-factor normalization as in RA114. By RA141 its lattice in the labelled $i$th difference coordinate is centered at $1/n_i$ up to the fixed factors $g_0,3,\alpha,\beta$. Apply the *original* one-layer reduced modification at each original active prime exactly once. The result is centered at $R_*/n_i$. Inactive coefficient primes use the global image, or the same shared localization. This does not impose a separate saturated p-adic log lattice at infinitely many inactive primes; that would be a different adelic object. The CB37 sandwich with $A_i/n_i\in\{1,2\}$ and fixed-weight error $O(1+\log G_*)=O(\log(2+h))$ proves the finite two-sided estimate. No new auxiliary prime is counted in $R_*$, and no original carrying factor is deleted.

**Real metric.** The genuine regulator column map in the raw labels has a lower singular-value bound $\log 2$ (up to the fixed Tate convention), by projection to the three independent copies for any $U_j>1$. Its upper singular values are polynomial in $2+h$: the root column norms are polynomial in $1+Y$, the entropy logs are at most $h$, $J=O(\log(2+h))$, and $\log U_j\le L_{\mathcal Q}\ll h$. Taking the exterior with the first labelled mark and passing to the Hilbert quotient therefore compares both ways with the raw Euclidean quotient at polynomial cost. The distance in the latter to the marked plane is $|(w_0)_i|/\|w_0\|$ on a raw basis vector; on the actual three difference labels it is a fixed-normalization multiple of $n_i/\|w\|$. Since $\|w\|\asymp c$, the actual labelled exterior quotient norm is
\[
 \|\bar e_i\|_\infty=(n_i/c)\exp(O(\log(2+h))).
\]
Here and below $\bar e_i$ denotes the CB36/RA114 selected difference exterior, not the raw label vector itself. This is the norm on the genuine marked exterior with the first factor $\eta$, not the norm of the entropy scalar alone. CB36/CB9 supply the matching source norm. Thus the label association on the three channel lines has
\[
 B^++B^-=O(\log(2+h)),\qquad
 \log\operatorname{covol}Q_\Gamma^{\rm red}=\log R_*-h+O(\log(2+h)).
\]
There are no new theta or higher log-prismatic comparisons implicit in this assertion. The cheap quotient still has precisely the old deficit degree.

**Added conductor.** At every rational prime $r\ne\ell$ all added pure Tate coefficients are unramified. Scalar Kummer inertia for an integer is tame, rationally nonzero precisely when its valuation is nonzero (the unit group contributes no rational $\ell$-adic inertia class). Consequently the new support is contained in the union of original primes and $\mathcal Q$. At original active $r\notin\mathcal Q$ the only extra nonzero inertia row is the isolated-channel row $v_r(n_i)e_i^*$ from the raw entropy tags. It is already detected by the original root on the two marked tops: restrict to a split Tate field and apply the actual scalar top valuation of AP19b/RA109 (depth $d'_r\ne0$), which is precisely a nonzero multiple of the same isolated label row. If a top vector is in the kernel of the original connecting homomorphism on inertia, that scalar row must vanish on it. Hence it is also in the kernel of the added scalar inertia. By the exact invariant sequence, the dimension of the image of $M_\Gamma^I\to H$ is unchanged at these places. The pure Tate invariants have their whole dimension, so the tame conductor exponent does not increase there. This uses the actual isolated residue, not an assumption that all the other local mixed classes vanish. At the possible original inactive two-adic place the new tame exponent is at most one. At any $q\in\mathcal Q$, the increase in the tame exponent is at most $\dim H=2$, regardless of the number of copies; Swan conductors do not increase anywhere away from $\ell$, because the added classes and pure coefficients are tame and unramified respectively. Thus the sum of log-prime weighted extra tame exponents is at most $2 L_{\mathcal Q}+\log2=o(h)$. There is no auxiliary sign discriminant, Hecke field or unrecorded prime-factor support in the root version. At the coefficient prime the finite Kummer lattice computation includes the wild integral class in ordinary cohomology; it is NOT the full original log-prismatic filtered/Frobenius comparison. No assertion about a separately defined $p$-adic conductor normalization at $p=\ell$ is inferred.

The proof removes a difficulty of the *reduced* comparison. Its scalar conditioning is deliberately auxiliary. The construction must not be used to replace the intrinsic RA132 nonzero relative Hecke directions or claim a solution of RAG-P1 simply by adding independent coefficients.

## RA144. A genuine auxiliary global marked dual, and the exact price of extracting its independent line

Use RA143's actual graph and primitive annihilator $w_0$ of RA141. For every $j\ge1$ the integral pure map
\[
 T\longrightarrow\mathbb Z_\ell(1),\qquad
 (t_i^{(j)})\longmapsto \sum_i(w_0)_i t_i^{(j)}
\]
kills the two marked connecting classes exactly, because all three scalar classes in that row are the same Kummer class $\kappa_\ell(U_j)$ and $w_0$ annihilates both $u,v$. It therefore extends to a map of the mixed extension $M_\Gamma\to\mathbb Z_\ell(1)$ with target top zero. This follows by pushout: the induced extension of the two constant tops by $\mathbb Z_\ell(1)$ has zero extension class; choose its splitting and then project to its coefficient. The splitting is unique since the global invariants of $\mathbb Z_\ell(1)$ vanish, and the same construction applies to the integral models. The corresponding rational Hodge extension splits canonically in this projection as well (the Kummer log of the same linear combination is exactly zero and there are no morphisms from the weight-zero top to the Tate coefficient). All the maps can be made simultaneously to the direct sum of the $J$ scalar rows. This is not a proposed map from the original root coefficient to a Tate line: it is zero on that coefficient. In particular it does not contradict CB51/60 or solve the original two-zero integral lift problem.

Write $C_\ell=\log_\ell\chi_\ell$ for the global cyclotomic log character with values in $\ell^{\epsilon_\ell}\mathbb Z_\ell$. At every active $\ell$ choose a row $j$ with primitive log, as in RA142. Then $C_\ell/\log_\ell U_j$ is an **integral global** class in the constant Tate dual. Pull it back along the displayed coefficient projection (dualized and twisted by 1). The two original marked cup obstructions on this pure dual vanish integrally by the exact linear annihilator, so this is an actual integral global lift in the Tate dual of $M_\Gamma$. By local Tate duality and the reciprocity formula for the cyclotomic character, its local evaluations at the coefficient prime on the three pure $\Gamma_i$ are $\pm(w_0)_i$ (one common sign according to reciprocity convention). Indeed the pairing of the Kummer class of $U_j$ with the cyclotomic log is $\pm\log_\ell U_j$, since the cyclotomic character is zero under log on the uniformizer and evaluates the unit part by local reciprocity. Thus it is a primitive functional on the **unmodified** raw quotient. The construction gives actual simultaneous nonzero global mixed-dual detectors at all active coefficients of this graph, with no new global Selmer lifting calculation. On the original root pure channel their evaluation is zero.

There is also a precise reciprocity test: at a place $q\ne\ell$ the evaluations are $\pm(w_0)_i v_q(U_j)\log_\ell q/\log_\ell U_j$ with the corresponding local sign. Summing the off-coefficient values gives the opposite of the coefficient-prime evaluation. Thus the old reciprocity defect is not removed; it has been realized on explicit auxiliary support. The reduced image lattice is $\ell$ times the ordinary lattice at an active $\ell$, so this integral functional has image $\ell\mathbb Z_\ell$ there. Dividing by $\ell$ introduces a necessary off-coefficient nonintegral value by reciprocity, just as CB57 predicts. A coefficient-prime primitive evaluation on the reduced lattice cannot be claimed at zero extra cost. Separately, one can retain the two original raw entropy scalar cup rows: take $C_\ell$ on each of the three $j=0$ dual copies. At any original $r\ne\ell$ the local row on the two raw marks is $\pm v_r(n_i)\log_\ell r(1,v_i)$ in fixed raw normalization. At least two channels have an off-$\ell$ prime because their supports are disjoint, and the two corresponding $v_i$ differ. The two added global cup classes are rationally independent by restriction there. They are distinct from the original elliptic cup rows, which are recovered by projection as before.

### The independent primitive scalar line and its comparison budget

The simultaneous projection on the $J$ rows sends the rational unmodified moving quotient by $w_0$ to the single line spanned by the actual tuple
\[
 K=(\kappa(U_j))_{j=1}^J
\]
in the independent Tate coefficient. Its global integral-image lattice is primitive (some squarefree $U_j>1$ and a valuation equal to 1); at every active local coefficient it is primitive by RA142. Give it the corresponding integral lattices without the original reduced divisor, and the actual real norm $\|(\log U_j)\|_2$, between $\log2$ and $\sqrt J L_{\mathcal Q}$. Its independently bounded absolute log covolume is therefore $O(\log(2+h))$ and bounded below by a fixed constant. This is a genuine independently metrized target and a common nonzero arithmetic morphism of the reduced graph, not a transported norm. However the source-to-target extraction has **linear forward cost for the specified labelled morphism**: the target image of a selected difference exterior is a fixed nonzero factor times $n_i K$ (using the fixed first-factor identification), while the source real norm is $(n_i/c)\exp(O(\log(2+h)))$. The archimedean log ratio is $h+O(\log(2+h))$. At finite active places the source has the one-layer reduced lattice, and the map contracts it by the corresponding factor, up to the previously charged fixed/source indices. The positive finite sum is $O(\log(2+h))$, while the inverse finite sum is $\log R_*+O(\log(2+h))$.

The signed log-degree difference is $h-\log R_*+O(\log(2+h))$. For arbitrary rational scalar rescaling of a rational line map the optimal forward budget is the positive part of that signed difference (make all finite norms one with a rational product of prime powers). Thus the optimized transfer remains equivalent to the height–radical problem up to the logarithmic allowances. On CB55–56's unconditional logistic families its forward cost is at least $(4\sqrt e-o(1))\sqrt h/\log h$, which is compatible with epsilon-height bounds but excludes a uniformly logarithmic one. The explicit scalar map is not the scalar optimizer. Consequently the auxiliary global detector, despite solving the formal two-mark dual-lift problem on this graph and the entire extra tame support bound, has not solved the required determinant comparison. The marked quotient retains the radical-minus-height degree; the primitive scalar extraction has a different degree.

### Stronger standalone obstruction for the normalized entropy line itself

The independent line spanned by $\kappa(U^{1/m})$ of RA141 has global integral primitive generator and actual real norm $c|H_\infty(a/c)|/m$. Since $0<a/c\le1/2$,
\[
 a\log(c/a)+a/2\ \le\ -cH_\infty(a/c)\
             \le\ a\log(c/a)+a .
\]
(The second term is $-b\log(1-a/c)$, between $a b/c$ and $a$.) Its signed log covolume is
\[
 \log a+\log(1+\log(c/a))-\log m+O(1).
\]
This is independently bounded below by $-O(\log(2+h))$, since $m\le a g_a$, but it has a stronger cost obstruction on a simple balanced primitive family. Fix an integer $N\ge5$ and take $a=n^N$, $b=(n+1)^N$, $c=a+b$, $n\to\infty$. These are primitive and all three channels are active eventually, including the even one (ordinary dyadic depth at least five). We have $\log a=h+O_N(1)$, $\log R_*\le (1+2/N)h+O_N(1)$, and $m$ grows at most polynomially in $h$. By the product formula, **every** rational isomorphism from a CB16 weight-four line to this independent saturated entropy line has forward budget at least
\[
 (1-2/N)h-O_N(\log(2+h)).
\]
This excludes arbitrary scalar renormalization on this target unconditionally, unlike a local inverse-only obstruction. It does not assume abc or any exact size of the radical of $c$. On the logistic families the general necessary budget is $h-\log R_*+\log a+\log(1+\log(c/a))-\log m-O(\log(2+h))$; do not assume these witnesses are balanced or equate their attained height with the source's upper height parameter.

**Conclusion.** The characteristic-one entropy interface provides a canonical original moving-relation boundary, a useful primitive scalar frame and an exact diagnostic separating a formal new dual from the genuinely missing elliptic comparison. It is substantial supporting work, not the claimed foundational promotion. The discarded affine/node kernels, primitive elliptic residual, curvature and original supported filtered Frobenius comparison remain outside this graph; no independent lower bound has been proved on its cheap common reduced line. A new coupling must transmit the auxiliary detector into the genuine higher relative information without paying the above extraction cost.

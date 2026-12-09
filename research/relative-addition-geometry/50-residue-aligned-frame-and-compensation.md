# RA149–150. Corrected residue-aligned scalar graph, two primitive tags, and exact global cup compensation

**CP-E18 / E-020, F0.5c-E.** Use the actual AP19/AP20/CB38–41 indexed classes on the original primitive triple $a+b=c>32$, all three channels active, at fixed weight four. This corrects and strengthens the root-graph construction in [RA141–144](48-entropy-mark-and-primitive-kummer-frame.md). It does not replace the nonzero six-node secondary packet of E15 or give the original constrained integral dual evaluation.

## RA149. The normalization correction and a constant-rank primitive frame

### Correction of RA143

There are two distinct label bases. Write $E_i$ for the three raw torsion-section Eisenstein classes and $g_i$ for the AP19 Bernoulli-normalized indexed classes, so $g=E A_4^{-1}$ in column notation. At an active cusp in channel $i$ the actual top valuation row on the raw classes is $d'_r e_i^* A_4$, not $d'_r e_i^*$. On the indexed classes it is $d'_r e_i^*$.

The eigenvalues of $A_4$ on the sum direction $u=(1,1,1)$ and the sum-zero plane are $5/252$ and $-1/24$, respectively. Indeed AP19 has $b_4=-4/189$, $r_4=-31/32$. Thus the actual two marks, in indexed coordinates, are $u$ and $v=(a,b,-c)$, and in raw coordinates are $\beta u,\alpha v$ with $\beta=252/5,\alpha=-24$, before fixed integral clearings. At any active $r\ne\ell$, the root rational $H^1$ is one-dimensional and its restriction to inertia is injective (the unramified part of $H^1$ vanishes by the positive-weight toric bottom). Therefore the two marked root inertia columns are controlled by the single row $(1,v_i)$, up to a nonzero common factor and the chosen top clearings.

If the additional coordinate tags $\kappa(n_i)e_i$ of RA143 are attached to the **raw** $E_i$, their row on these two tops is proportional to $(\beta,\alpha v_i)$, which is not proportional to $(1,v_i)$, since $v_i\ne0$ and $\alpha\ne\beta$. At an active prime outside the new frame support this adds precisely one to the tame conductor of the two-top extension. Hence the no-increase claim in RA143 cannot be applied literally in the raw torsion-section basis. This is a material normalization correction.

**Repair.** Attach all extra coordinate tags to the *indexed* $g_i$ instead, using an integral clearing $Dg_i$ and retaining the actual two top maps with their fixed clearings. The rational map of extensions to the root divides the pure coefficient by $D$ and is the identity on the marked tops. The original root object is unchanged. The Bernoulli basis change and its inverse are fixed rational matrices at weight four; in particular this repair changes no height-dependent lattice or real budget. On the indexed label plane the scalar image of $v$ remains precisely $\kappa(a^ab^b/c^c)$ on summing the three original tags, and the sum maps to $\kappa(abc)$. The entropy identity, quotient formula and scalar dual of RA141/144 apply in the indexed label frame. On the raw frame the independent scalar readout must be pulled back by this actual change of basis, not independently reassigned.

The extra inertia row $(1,v_i)$ is now aligned with the root row. The additional pure Tate coefficients are unramified and all extra extension ramification away from the coefficient prime is tame. Thus at original active places outside the new frame support the repaired graph has **no increase** in Artin conductor. At the possible original inactive prime 2 the extra row costs at most one. At any new frame prime the increase is at most the dimension two of the common top. All statements here are about the ordinary rational/integral cohomology and the away-from-$\ell$ conductor, not a filtered wild comparison at $\ell$.

### Two common tags with a stronger support bound

Let $\mathcal P$ be any finite nonempty prime set, and suppose $\sum_{p\in\mathcal P}\log p\le3h$ with $h\ge1$. There are **two** positive rational integers $U_1,U_2>1$, with a common prime of exponent one in both, such that at every $p\in\mathcal P$ at least one has
\[
 v_p(\log_p U_j)=\epsilon_p,\qquad \epsilon_p=1\ (p\text{ odd}),\quad \epsilon_2=2.
\]
There is one common prime support $\mathcal Q$ with
\[
 L_{\mathcal Q}=\sum_{q\in\mathcal Q}\log q\ll
                   (h\log(2+h))^{2/3},\qquad
 \max_j\log U_j\ll(2+h)L_{\mathcal Q}.
\]
In particular the number of auxiliary primitive scalar copies in the three-label graph can be fixed (six copies), not logarithmic in the height. The tags need not be squarefree; the fixed common exponent-one prime replaces the squarefree hypothesis in the saturation proof.

Proof. First sharpen the elementary least nonzero Fermat-quotient estimate used in RA142. For odd $p$, set $L=\log p$ and $B=\lfloor C L^2\rfloor$. For large $p$ this is less than $p$. If all primes at most $B$ have zero Fermat quotient mod $p$, their distinct squarefree products of $k=\lfloor 2L/\log B\rfloor$ factors lie in the Teichmüller subgroup mod $p^2$, which has only $p-1$ elements. Each product is strictly less than $p^2$ since it is prime to $p$. Write $M=\pi(B)\ge c_0 B/\log B$ by the elementary Chebyshev bound. Then
\[
 \log\binom Mk\ge k\log(M/k),\qquad M/k\ge c_0 B/(2L).
\]
Choose $C$ sufficiently large that $\log(c_0 B/(2L))\ge \frac12\log B+\delta$ for some fixed $\delta>0$ and all sufficiently large $p$. The right side in the logarithmic count is then at least $L+2\delta L/\log B-O(\log B)>L$. This is impossible. The finite small primes are covered as in RA142 by a prime factor of $1+p$ (and at two take 3). Consequently for every $p$ a witness $q_p\ll(\log(3p))^2$ exists. This is a direct elementary estimate for our use, not a priority claim on the classical least-Fermat-quotient problem.

Take $\mathcal Q=\{q_p\}$ with repetitions removed. Split at $\log p=T$. The witnesses of the small primes belong to the primes at most $O((1+T)^2)$, so their total logarithmic support is $O((1+T)^2)$ by Chebyshev's upper bound. There are at most $3h/T$ large primes and each witness costs $O(\log(2+h))$. With $T=(h\log(2+h))^{1/3}$ we obtain the asserted $L_{\mathcal Q}$ bound.

For each $p$ the linear row $L_{p,q}=p^{-\epsilon_p}\log_p q\bmod p$ is nonzero. Fix $q_*\in\mathcal Q$ and take its exponent equal to one in both proposed tags. For all other coordinates choose two independent random vectors of exponents uniformly in $\{0,\ldots,M_0-1\}$, where $M_0=16(|\mathcal P|+1)$. If the row has no nonzero coefficient outside $q_*$ it is automatically detected. Otherwise, conditioning on the other exponents, the probability of vanishing for either vector is at most $1/p+1/M_0$. The union bound for failure of both vectors at some prime gives at most
\[
 \sum_{p\in\mathcal P}(1/p+1/M_0)^2
 \le 3/4+|\mathcal P|/M_0+|\mathcal P|/M_0^2<1.
\]
Here $\sum_{n\ge2}n^{-2}\le1/4+\int_2^\infty x^{-2}dx=3/4$. Thus such vectors exist, and finite search is a deterministic selection rule. Set $U_j=q_*\prod_{q\ne q_*}q^{e_{j,q}}$. Since $|\mathcal P|\le3h/\log2$, the logarithmic height bound follows. Neither selection changes a rational Kummer class from place to place.

Apply this to the repaired graph. Its global pure three-label inverse-image lattice is exactly the raw cleared *indexed* coordinate lattice: restriction to the place $q_*$ and the valuation row on the three copies of either $U_j$ gives the three coordinates, with coefficient one, at every coefficient prime. At an active coefficient prime use the primitive unit-log digit instead. The global and shared marked quotient saturation argument is the actual one in RA135/143, using the single common two-top lattice. Adding further integral classes on the same labels cannot invalidate these two inclusions. The genuine real Carlson column norms remain polynomial in $2+h$ and a lower singular value is supplied by $\log U_j\ge\log2$. Consequently the reduced moving quotient still has two-sided budget $O(\log(2+h))$ and signed degree $\log R_*-h+O(\log(2+h))$, while **the total additional tame log-conductor** away from the coefficient prime is at most $2L_{\mathcal Q}+\log2=O((h\log(2+h))^{2/3})$. This is the corrected stronger root-graph result. When attached to the genuine E15 secondary packet the packet's separate conductor and metric costs must still be charged. No return to a single raw torsion-section comparison is intended.

## RA150. Exact rational and integral compensation of an existing elliptic dual on a common enlarged graph

This result answers a restricted coupling question on the rational root, beyond a dual which simply vanishes on the original elliptic coefficient. It is conditional on the existence of the original **relaxed** pure dual of CB52 if a nonzero original evaluation is requested; it does not manufacture that dual. We explicitly keep both of its original global cup classes, rather than asserting they vanish.

Use the repaired indexed classes $Dg_i$, $D$ fixed, in RA149's graph. Add a separate Tate coefficient copy for every original active prime $r$. In that copy put the integral Kummer class $\kappa_\ell(r)$ on the isolated indexed label $i(r)$ and zero on the two other labels. Keep the same two marked tops on the entire enlarged graph. All new copies use only original support; their away-from-$\ell$ inertia rows are aligned with the old row just proved. They do not add another original tame conductor layer. The frame of RA149 still enforces exact integral saturation. The total additional rank is $O(1+h)$ and the real Carlson upper singular value remains polynomial in $2+h$ (each extra log is at most $h$), so the reduced marked-line comparison and the new conductor bound remain unchanged at their stated scopes.

Fix a coefficient prime $\ell$, let $V$ be the original weight-four pure coefficient and $V^D=\operatorname{Hom}(V,\mathbb Q_\ell(1))$. Let $y\in H^1(G_{\mathbb Q,S},V^D)$ be any rational pure dual, where $S$ contains the original support, $\ell,\infty$ and all the new support. Keep the old $S_0$ complex and its map to the enlarged one. Write
\[
 s_r=\langle Dg_{i(r)},y_r\rangle_r
 \quad(r\ne\ell,\ r\text{ active}).
\]
By CB51 the other two indexed local pairings at that place vanish, and all pairings at other off-$\ell$ places vanish. Define the integral primitive character $C_\ell=\log_\ell\chi_\ell/\ell^{\epsilon_\ell}$ in $H^1(G_{\mathbb Q,S},\mathbb Z_\ell)$. Put
\[
 L_{r,\ell}=\langle\kappa_\ell(r),C_\ell\rangle_r
       =\pm \log_\ell r/\ell^{\epsilon_\ell}\ne0
       \quad(r\ne\ell).
\]
The sign is fixed by the local reciprocity convention. Nonvanishing follows from the kernel of the Iwasawa log on positive rationals: $r$ cannot be a power of $\ell$. On the copy indexed by $r\ne\ell$ choose the global scalar dual
\[
 z_r=-s_r C_\ell/L_{r,\ell},
\]
and take $z_\ell=0$ if that copy occurs. The original component $y$ together with these scalar components gives a pure dual of the graph. Every off-$\ell$ local cup with each of the three **combined** graph labels vanishes separately by construction. Global reciprocity gives vanishing at $\ell$ too. The graph's original two marked global cups therefore vanish, even though the old pure $y$ need not annihilate either old cup globally.

For precision about global lifting, the map
\[
 H^2(G_{\mathbb Q,S},\mathbb Q_\ell(1))
       \longrightarrow\bigoplus_{r\in S}H^2(\mathbb Q_r,\mathbb Q_\ell(1))
\]
is injective by rational Poitou--Tate (as in CB52) and the absence of locally trivial rational additive characters of $\mathbb Q$. In fact every global rational additive character of $\mathbb Q$ unramified outside $S$ is a scalar multiple of $C_\ell$: by global class field theory the abelian Galois group of $\mathbb Q$ is the product of the $\mathbb Z_p^\times$, whose $p\ne\ell$ factors have finite image under a continuous $\mathbb Q_\ell$-valued additive character, and the $\ell$-factor has its single principal-log direction. Its restriction at $\ell$ is nonzero. This also follows from the usual rational global Brauer reciprocity sequence. Hence the vanished local cups are zero globally, and the connecting exact sequence for the *actual* dual two-top extension gives a rational global mixed-dual lift.

There is no hidden integral torsion obstruction in these **scalar target cups** over $\mathbb Q$. Indeed $H^1(G_{\mathbb Q,S},\mu_{\ell^n})$ is the group of rational $S$-units modulo $\ell^n$th powers: use Kummer theory and unramified valuations outside $S$, with $\ell\in S$. In the direct limit the sign torsion disappears, giving the group of prime exponents tensored with $\mathbb Q_\ell/\mathbb Z_\ell$. It is the image of $H^1(G_{\mathbb Q,S},\mathbb Q_\ell(1))$ under reduction to torsion coefficients. The coefficient long exact sequence thus makes $H^2(G_{\mathbb Q,S},\mathbb Z_\ell(1))$ inject into its rational version. If $y$ is integral, and
\[
 e_\ell=\max_{r\ne\ell,\ r\text{ active}}
       (v_\ell(L_{r,\ell})-v_\ell(s_r))_+
\]
(with empty maximum zero), then multiplying the entire construction by $\ell^{e_\ell}$ gives an integral pure dual annihilating the two actual cleared cup rows integrally, hence an integral mixed-dual lift. This argument concerns ordinary cohomology, with the original local Tate duality convention. It does not compute the old global Selmer space or its integral image.

Moreover the denominator is **optimal for the specified exact cancellation at every individual off-coefficient place** by integral Kummer tags and global constant Tate-dual characters over $\mathbb Q$: by the character calculation, every such integral auxiliary pairing at $r$ lies in $L_{r,\ell}\mathbb Z_\ell$. Taking any number of copies does not enlarge this ideal. The single prime tag attains the needed cancellation after precisely the indicated clearing. There is no uniform sublinear estimate here on the additional $\ell$-adic losses $v_\ell(L_{r,\ell})$ for arbitrary pairs of primes; these are cross-prime Fermat-quotient orders, not controlled by the primitive log at the coefficient completion. This is a precise new local obstruction to an uncharged compensation by Tate characters.

Finally suppose $y_\ell$ annihilates the original marked plane and its original values on the cleared indexed classes are $\lambda(w_0)_i$, with $w_0$ the primitive annihilator of $u,v$ in RA141. Choose a primitive frame row at $\ell$ from RA149. On its three scalar copies add the graph dual of RA144 scaled by $\lambda$ (the normalizing log is a unit multiple of $\ell^{\epsilon_\ell}$). It annihilates the marked plane identically and restores the coefficient-prime evaluation to **exactly** $\lambda(w_0)_i$: the compensation part canceled all three, and this last part supplies that same evaluation. Integral clearings apply as above; when $y$ is integral, $\lambda\in\mathbb Z_\ell$ since the three indexed classes are cleared integral and $w_0$ is primitive. Thus a pre-existing relaxed original dual can be carried into an actual enlarged global mixed dual without losing its evaluation on the cleared indexed quotient, with explicit compensation and no new off-support ramification. The original nonzero evaluation must already exist; the old localization criterion CB52 and the original two-zero integral lifting problem remain binding. The scalar projection supplying the restored evaluation is not a new independent measurement of the old pure coefficient. CB57's reduced-layer denominator, and RA144's real extraction/degree obstruction, are unaffected. This distinction is essential to RAG-P1.

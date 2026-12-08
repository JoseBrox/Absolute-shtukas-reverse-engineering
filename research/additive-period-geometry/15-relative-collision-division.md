# AP30–AP32 — Collision division in a relative geometric object

**Track:** F0.5c-C, C-002 (main 87ca8c10ad6dedcebada0576f4d0b79284515c8a), following C-001 and CP-C07. **Status:** exact polynomial, characteristic-zero relative cohomology and formal log-Frobenius results; actual local exterior detector at isolated active primes (AP33). No assertion that the integral log connection is an integral geometric prismatic realization, no division of the original global integral Eisenstein classes, no global detector or AP4 inequality. Independent review pending. The main branch owns the common determinant/abundance argument.

## AP30a. Correction of the AP29 normalization

The displayed AP29.1 and AP29.2 at CP-C07 missed the factor 1/k! in the rational ordinary symmetric-power convention. Kings, arXiv:1304.7161v2, §2.2.7, Lemma 5.1.6 and the proof of Theorem 5.2.2 explicitly convert the divided-power moment to the ordinary moment by this factor. With the nominal level 4, the smoothed ordinary moment still has the comparison factor -4(C^2-C^{-k}) after that conversion. Thus the corrected formulas are
$$
 \log_p\operatorname{pr}_{\rm Tate}(E_k(T_+)-E_k(T_-))
 ={2^k\over k!}F_k(t),\qquad
 L_{p,k}(\xi_k)=u_k F_k(t),\qquad
 u_k={2^k\over k!\,b_k(1-r_k)}.
$$
Here $k\ge2$ is even, $F_k(T)=\sum_{n\ge1,\ n\ {\rm odd}}\sigma_{k+1}(n)T^n/n$, $t=\sqrt q$ at the isolated active cusp, and the last equality is up to the chosen collision orientation. AP29's product calculation gives the *ordinary* raw moment before division by k!; its coefficient checks and the series identity are unchanged. AP19's Bernoulli matrix already includes k! and is unchanged. AP20's clearing denominators and AP24's logarithmic estimates allow this weight-dependent factor. In particular every order estimate for $F_k$ and the depth-free local comparison budget remain valid. Main CB18 and A-002 should use the corrected $u_k$ in any exact comparison.

## AP30b. Actual geometric collision division in the top Hodge representative

Let a Weierstrass equation have integral coefficients $a_1,a_2,a_3,a_4,a_6$, let $b_2,b_4,b_6$ have their usual meanings, and use its differential $\omega_N=dz/(2y+a_1z+a_3)$. Set
$$
 B(z)=4z^3+b_2 z^2+2b_4 z+b_6,\quad
 D_B f=B f''+(B'/2)f',\quad P_m=D_B^m z.
$$
Since $B=(2y+a_1z+a_3)^2$, differentiating by the invariant differential twice gives $D_B$ on coordinate polynomials. Also $B'/2$ is integral, so $P_m$ is an integral polynomial of degree at most $m+1$. For distinct nonzero 2-torsion points $P,Q$, and even $k=2m\ge2$, put
$$
 \Sigma=(z(P)-z(Q))\omega_N^2,\quad
 H_k=(P_m(z(P))-P_m(z(Q)))\omega_N^{k+2},\quad
 Q_k={P_m(z(P))-P_m(z(Q))\over z(P)-z(Q)}\omega_N^k .
$$
Then $H_k=\Sigma Q_k$. The quotient polynomial has integral coefficients and total degree at most m in the two coordinates. These are intrinsic tensors: under an affine Weierstrass coordinate change $z'=v^2z+r,\ \omega'_N=v^{-1}\omega_N$, the invariant derivatives of positive order transform by the corresponding powers of v and kill the constant r. The difference transforms in the same way at order zero. Thus the formulas define geometric sections of the indicated Hodge powers, independently of a presentation. They apply also to generalized Weierstrass equations in mixed characteristic 2 at rational points.

**Identification with the de Rham class.** Use the algebraic de Rham Eisenstein formula (Sprang, arXiv:1802.04996v2, Theorem 6.1; Bannai–Kings, 2010, Proposition 3.8 and §3.4). The formula expresses the top filtered representative of the elliptic polylogarithm class by the holomorphic Eisenstein series of weight $w=k+2$, using the Kodaira–Spencer map. At two half periods the smoothed formula has a common weight-dependent scalar (the smoothing integer fixes the two sections). The difference of their character-weighted lattice sums is a nonzero fixed multiple of the difference of the shifted lattice sums of order w; hence it is a fixed multiple of the difference of $\wp^{(k)}$ at the two points. For example, on the rectangular lattice $\mathbf Z+\tau\mathbf Z$, the moving pair difference has character $(-1)^m(1-(-1)^n)$ in the sum over $m+n\tau$. Partition into even/odd $m$ and $n$, then rescale the lattice by 2. This identifies the difference with $2^{1-w}$ times a difference of shifted lattice sums (up to orientation). The two other pairs follow by a change of lattice basis. With the differential $\omega_N$, the coordinate $z$ is $\wp$ plus a constant. Thus $H_k$ is the actual geometric top Hodge tensor for the collision difference up to a nonzero weight-only normalization. No identification of its scalar norm with the whole real or p-adic extension is used. Below the local log-coordinate normalization is fixed instead by the cusp residue in AP19.

**Explicit Tate formula.** At the isolated active cusp, work over the actual rational Tate parameter $q=t^2$, and use $du/u$ on the Tate curve (GT7 for the even powers). From the standard Tate X-coordinate series in AP19,
$$
 X(t)-X(-t)=4 S_0(t),\quad
 (D_u^kX)(t)-(D_u^kX)(-t)=4 S_k(t),\quad
 S_k(T)=\sum_{n\ge1,\ n\ {\rm odd}}\sigma_{k+1}(n)T^n,
$$
where $D_u=u\,d/du$. Indeed write the nonconstant terms as sums of $f(q^nu)$ for $f(z)=z/(1-z)^2$ over all integers n. Use $f(z^{-1})=f(z)$, $k$ even, and $D_u^kf(u)=\sum_{d\ge1}d^{k+1}u^d$ on the positive powers. The difference retains precisely the odd multiples, with the factor 4 from the two signs and the two directions of the annulus. Termwise differentiation is legitimate on the convergent annular expansions. It follows that
$$
 Q_k=(S_k(t)/S_0(t))(du/u)^k .
$$
For an active isolated prime $v_p(t)=d'_p\ge1$. Both $S_k(t)/t$ and $S_0(t)/t$ are units: they have leading coefficient one and all higher terms integral of strictly larger valuation. Thus the divided geometric tensor has exactly unit stable norm at every such prime, including active 2. The standard differential is a stable generator after the splitting extension, and the norm descends; its sign disappears in the even power. Our $\Sigma$ equals CB13's $\sigma/4$ if $\omega=dz/y$ as in AP16. In particular the valuation of $\Sigma$ at 2 in this active case is $d'_p+2$, whereas that of $\sigma$ is $d'_p+4$. No additional depth cost appears in the quotient.

At the real place use the cusp chosen by $s=\min(a,b)$, $t_\infty=e^{-\pi Y}$ with $Y\ge1$ as in AP24. The series $S_k/t_\infty$ is positive, at least one, and has log bounded by $O(k\log(2+k))$ uniformly for $t_\infty\le e^{-\pi}$. This follows by the bound $\sigma_{k+1}(n)\le n^{k+2}$ and splitting the exponential tail into two halves, bounding polynomial times one half by its maximum and summing the other half. The squared norm of the Tate differential is comparable to Y in the polarization convention. Consequently
$$
 \log\|H_k\|_\infty=-\pi Y+O(k\log(2+k+Y)).
$$
The independent lower and upper estimates of AP24 for the actual real Eisenstein collision regulator give the same leading term. In particular the line of the geometric representative and the line of the actual real regulator have a two-sided real comparison of log cost $O(k\log(2+k+Y))$, using the indicated fixed normalization. This is a comparison of specified lines at infinity, not a proof of the required comparison of their global arithmetic lattices.

**All-place upper bound and original dyadic Hodge model.** On an integral minimal semistable/good equation after local extension, any 2-torsion coordinate has valuation at least $-2v_p(2)$, from the leading term of $B(z)=0$ (if the valuation were smaller, the leading term would strictly dominate). The polynomial formula then bounds $\|Q_k\|_{\rm st}\le1$ at odd p and $\le2^k$ at 2. Here and below v_p(p)=1 even after extension. This also applies directly in a minimal integral equation over the original local field and its minimal differential norm.

For the Legendre curve at 2, write $d=v_2(abc)$. If c is odd, the original Legendre equation is integral and has discriminant exponent $4+2d$. If c is even, substitute $z'=2^{2n}z,\ y'=2^{3n}y$ with $n=\lceil d/2\rceil$; the resulting original-base equation is integral and has exponent $4-4d+12n\le10+2d$. The stable exponent in either case is $\max(0,2d-8)$ by AP16. The original minimal exponent lies between the stable exponent and the exhibited exponent. Their difference is at most 18. Hence comparing the original minimal differential to the stable metric costs at most $(3/2)\log2$ per Hodge factor, independently of contact depth and also in the potentially good case. Thus the **holomorphic tensor and its divided polynomial** exist directly on the original-base Weierstrass model, with the stated bounded integral denominator, not only after restriction to the degree-at-most-48 good-reduction field of GT20. This does not identify an invariant crystalline evaluation lattice or a descended geometric log-prismatic extension with the full relative log connection. Ordinary crystalline descent remains excluded by GT20 on its stated family.

## AP30c. A single graded coordinate is not an all-place inverse comparison; two weights give an actual geometric quotient

Choose the cusp by $s=\min(a,b)$ and write $x=s/c$ in the following reflected Legendre presentation (the even Hodge powers are unchanged by the quadratic sign convention). Use the differential $\omega=dz/y$ and set $A=\omega^2$, $B=x\omega^2=\sigma$ up to orientation. The tensors $Q_k$ are independent of whether the invariant derivation and Hodge factor are normalized by $\omega_N$ or by $\omega$ in the divided formula. Applying the polynomial operator now with $z(z-1)(z-x)$ gives
$$
 Q_2=(B-2A)/2,\qquad Q_4=B^2-AB+A^2.
$$
For instance, on any balanced prime family with odd numerator $s=p$, the integer $2c-s$ is odd and coprime to abc. At its prime divisors, $A$ is a stable unit and the first divided tensor has precisely the valuation of $2c-s$ (up to the fixed normalization). Consequently the positive inverse log norm of the single weight-2 divided tensor relative to the stable Hodge line can cost $\log(2c-s)=h+O(1)$ outside the original support. Collision divisibility at the isolated primes cannot be substituted for an all-place inverse norm.

There is, however, an actual bounded *joint geometric* comparison from the two weights. The three sections of $L^4$
$$
 s_1=(B-2A)A,\quad s_2=(B-2A)B,\quad s_3=B^2-AB+A^2
$$
satisfy $s_3-s_1-s_2=3A^2$. They are obtained by multiplication of the divided tensors by the actual geometric Hodge sections. At every finite place put $M=\max(\|A\|,\|B\|)$. The maximum of the three section norms is between $|3|_p M^2$ and $M^2$: when B strictly dominates A, the B-square term dominates in $s_3$; otherwise use the displayed identity. AP16 gives $M=1$ at odd primes and $1/2\le M\le1$ at 2. At infinity the section $s_3$ has norm $(x^2-x+1)\|A\|^2\ge(3/4)\|A\|^2$, and all three are bounded by a fixed multiple of $\|A\|^2\asymp (1+h_\infty)^2$. Thus the nonzero map from the standard rank-three coefficient space to $L^4$ defined by these sections has a two-sided quotient metric comparison of total positive log cost $O(\log(2+h_\infty))$, including both directions (the finite cost is bounded by $2\log2+\log3$). The source is a specified standard coefficient lattice, not the actual CB16 exterior lattice. This is a useful geometric graded detector, but its target has positive Hodge degree. It does not supply the independent arithmetic lower norm required for AP4.

## AP31. Actual relative cohomology lift and the divided logarithmic connection

For clarity take the cusp x=0 (the other choice is obtained by reflection). Write $Y=\mathbf P^1_{\mathbf Q}-\{0,1,\infty\}$, $U=\mathbf P^1_{\mathbf Q}-\{1,\infty\}$, $j:Y\hookrightarrow U$, and $i:\{0\}\hookrightarrow U$. Let $T_{\ell,k}=\operatorname{Sym}^k T_\ell E(1)$ denote the integral local system of the Legendre family on Y and $V_{\ell,k}=T_{\ell,k}[1/\ell]$. Use the actual higher Eisenstein difference in AP19 on the *family*, not merely its evaluations on rational fibers.

### AP31a. Rational and integral relative class

At the cusp, after the finite level-4 extension used in Kings, the moving sections are supported on the two torsion positions (2,0),(2,2). Their residues in Corollary 5.2.3 coincide. Furthermore Kings Corollary 6.3.5 gives zero *arithmetic cusp specialization* for this residue-zero combination: its support has first coordinate 2, whereas the formula for the specialization contains only first coordinate zero. The residue-zero specialization is the unique lift of the boundary restriction to the cohomology of the invariant local system, by the inertia spectral sequence. Thus the entire rational restriction to $H^1(\{0\},i^*Rj_*V_{\ell,k})$ vanishes. The assertion descends from the finite cusp extension by rational restriction/corestriction; the even symmetric power is unaffected by the sign twist. This is stronger than just the vanishing of the residue. The localization triangle
$$
 j_!V_{\ell,k}\longrightarrow Rj_*V_{\ell,k}
 \longrightarrow i_*i^*Rj_*V_{\ell,k}
$$
gives a genuine relative lift of $\xi_k$ in $H^1(U,j_!V_{\ell,k})$. The invariant line at the cusp is $\mathbf Q_\ell(k+1)$, with no rational invariants under the cusp field's Galois group. Hence the rational lift over Q is unique. The restriction to Y, and in particular the two nonzero other-cusp residues, is unchanged.

An explicit integral bound is possible. AP20's $D_k$ clears the actual integral theta moments on Y, not only at a particular fiber. The boundary restriction of this integral lift is torsion. To bound it, use the actual geometric inertia generator at the cusp, with Tate width 2. In the standard symmetric-power lattice basis $b_j=t_0^{k-j}t_1^j\otimes t_{\rm Tate}$ the inertia difference has first k columns to last k coordinates triangular of determinant $C_k=2^k k!$ (as in GT8). A rational coboundary representing a torsion boundary class is $g v-v$ with v in the rational pure space and integral differences. The inertia condition and the adjugate show that $C_k v$ modulo the integral lattice lies in the bottom invariant line modulo its lattice. That line has cyclotomic power $n=k+1$. Invariants of its rational-mod-integral quotient are killed by
$$
 B_n=4n\prod_{\substack{\ell\ {\rm odd\ prime}\\\ell\le n+1}}\ell .
$$
Indeed the cusp is rational and its cyclotomic image is full. For $\ell>n+1$ an element modulo $\ell$ has nth power different from one; at the remaining odd primes use $1+\ell$ and the valuation $1+v_\ell(n)$ of its nth power minus one; at 2 use 5, of corresponding valuation $2+v_2(n)$. This proves the asserted bound on the boundary class for each coefficient prime, by applying the continuous-cohomology description on the punctured henselian cusp. The boundary complex has the same cohomology (equivalently compute it by the decomposition group and its geometric inertia). The integral localization triangle therefore gives lifts of
$$
 D_k C_k B_{k+1}\xi_{k,\ell}\quad\text{in }H^1(U,j_!T_{\ell,k}),
$$
uniformly at all coefficient primes, including 2 in characteristic-zero geometry. The clearing factors have log size $O(k\log(2+k))$ (use the elementary bound on the product of primes, or the bound by a factorial). Rational uniqueness makes the chosen relative lift compatible with its original rational family realization; no assertion of a motivic integral comparison between these integral lifts is made.

This is an actual arithmetic relative cohomology object over the original rational moduli base. It is not a new G_Q-stable lattice in the same pure coefficient fiber representation. In fact at a point of Y the sheaf $j_!T$ restricts to T. On the balanced family $a=p,b=p+1,c=2p+1$ choose an odd prime dividing c; its normalized residue of $\xi/p$ at coefficient p is nonintegral when p is large because its positive depth is less than p. Thus restriction to a rational interior point cannot by itself turn this relative construction into the collision enlargement of CB14. This is a concrete limit in addition to CB17's homothety obstruction.

### AP31b. Integral geometric log connection

Over characteristic zero the relative de Rham complex for this single filled cusp is the log complex of the canonical nilpotent extension with coefficients twisted by the vanishing ideal of that cusp. Its logarithmic differential preserves the ideal. Locally at a cusp coordinate t its stalk of horizontal sections and local first de Rham cohomology at t=0 vanish: the positive-power coefficient recurrence uses $nI+N$ for $n>0$ with nilpotent residue N, which is invertible in characteristic zero (the solutions converge on smaller complex disks). On the punctured disk this is the usual connection. This is the log realization of extension by zero at that boundary, not the meromorphic extension without the ideal. Use the actual filtered cocycle of the de Rham Eisenstein class described in AP30b. By its polynomial factorization it lies in the collision ideal times the top Hodge representative, including all its coefficient-system coordinates. Thus the relative cocycle gives an extension of the trivial object by that ideal-twisted full rank-(k+1) log coefficient system, with connection on the lift of 1 given by the Eisenstein form. The filtration is the original filtration on the ideal-twisted coefficient system and the trivial top lift in Fil^0; the representative lies in Fil^{-1} times differentials. Integrability follows on this relative curve and Griffiths transversality follows from the indicated filtered form.

Concretely on the chart $\mathbf Z[1/2,x,(1-x)^{-1}]$, use the Legendre rational de Rham frame and its logarithmic Gauss–Manin matrix of AP14, integral away from 2 after fixed weight normalization. The collision ideal is (x) and the top representative is given by the polynomial divided difference. Clearing the fixed rational weight factors gives an integral algebraic log connection extension with pure coefficient lattice $x V_{\rm dR}$ on this chart. No assertion is made that this integral algebraic log lattice is the realization of the integral étale extension-by-zero lift in mixed characteristic. In particular the canonical rational de Rham connection and the arithmetic cohomology lifts above do not by themselves establish a full filtered integral p-adic comparison at the bad boundary.

## AP32. Full formal Tate-chart primitive and Frobenius compatibility

Use $t=\sqrt q$ at the chosen characteristic-zero formal Tate cusp. In the standard rational logarithmic Tate frame $b_0,\ldots,b_k$ (with top Hodge line generated by $b_0$), choose signs so the connection is $D+N$, $D=t\,d/dt$, $Nb_j=2(k-j)b_{j+1}$ and $Nb_k=0$. This is the Gauss–Manin Tate logarithmic frame (see Bannai–Kings §4.3); the factor 2 is from $q=t^2$. The pure Frobenius matrix in the covariant twist convention is $P_p=\operatorname{diag}(p^{-j-1})$, satisfying $NP_p=pP_pN$.

In these logarithmic conventions the holomorphic representative of the actual collision difference has coefficient $u_k S_k(t)b_0\,d\log t$, up to the orientation/sign convention, where $u_k$ is corrected in AP30a. One can calibrate the scalar directly without comparing arbitrary integral models: for weight $w=k+2$ the isolated-section holomorphic Eisenstein character sum has constant term $2\zeta(w)=-(2\pi i)^w B_w/w!$. For the moving-pair difference, summing over m even and odd by the partial-fraction expansion of the cotangent and differentiating $w-1$ times gives $2^{3-w}(2\pi i)^w S_k(t)/(w-1)!$ (both signs of the odd n). Their ratio is $-2^{3-w}w/B_w$ times $S_k(t)$. The isolated-section residue in the log t coordinate is the Bernoulli constant $b_k$ of AP19. Multiplication and the difference normalization give precisely the corrected scalar. This uses the standard de Rham representative and its residue, not a p-adic integral comparison theorem.

The unique positive-power solution of the full inhomogeneous log connection equation $(D+N)U=u_k S_k(t)b_0$ is
$$
 U_j(t)=u_k(-2)^j(k)_j\sum_{\substack{n\ge1\\n\ {\rm odd}}}
              {\sigma_{k+1}(n)\over n^{j+1}}t^n,\qquad 0\le j\le k ,
$$
where $(k)_j=k!/(k-j)!$. Indeed each coefficient is solved by the finite nilpotent inverse of $nI+N$. In particular $U_0=u_k F_k(t)$, exactly the corrected quotient in AP29. The full formal solution is not a guess from this first coordinate. If $\nabla e=u_k S_k b_0 d\log t$, then $e-U$ is horizontal. The pure matrix $P_p$ and the map
$$
 \Phi(\varphi^*e)=e-U(t)+P_p U(t^p),\qquad \varphi(t)=t^p
$$
give a horizontal Frobenius on this rational formal logarithmic extension, normalized to fix the cusp top lift. This follows by applying the map to the horizontal section $e-U(t^p)$ and using the relation between N and $P_p$. The solution is an explicit log-connection/Frobenius model on the formal Tate chart. At 2, the parameter substitution does **not** assert an integral Frobenius lift of the family with its labeled sections. Identifying this normalized model with the actual intrinsic arithmetic splitting parameters at a bad rational specialization requires the relative log-syntomic/period comparison, including its normalization at the filled cusp. Ordinary-locus syntomic formulas (Bannai–Kings Thm. 5.11, Sprang arXiv:1802.04999) do not alone prove that comparison on the bad boundary or at level 2. We therefore do not claim that the displayed higher $U_j$ are the intrinsic arithmetic filtered coordinates. The actual first coordinate was separately proved by the theta moments in AP29.

**Depth-free divided bounds.** Let $t\in p\mathbf Z_p$ and $d=v_p(t)\ge1$. After division by t each term has valuation at least
$$
 v_p(u_k)+(n-1)d-(j+1)v_p(n).
$$
For odd p this is at least $v_p(u_k)-B_{p,k}$ with
$$
 B_{p,k}=\max\big(0,\max_{r\ge1}((k+1)r-(p^r-1))\big);
$$
at 2 take $B_{2,k}=0$ since n is odd. The series converge; these estimates are independent of contact depth and vanish as extra denominator loss at p>=k+2. The sum of $B_{p,k}\log p$ at all primes is $O(k^2\log(2+k))$ by the same elementary maximization as AP27 (or the bound by the sum over integers p<=k+1). For a direct sum over weights up to K the maximum bound and scalar denominators cost $O(K^2\log(2+K))$, sublinear at the AP20 cutoff.

In the Frobenius defect $\delta=U(t)-P_p U(t^p)$, at odd p the nth coefficient in coordinate j is $u_k(-2)^j(k)_j/n^{j+1}$ times
$$
 \sigma_{k+1}(n)-{\bf1}_{p\mid n}\sigma_{k+1}(n/p)
$$
for n odd, zero otherwise. The difference is divisible by $p^{(k+1)v_p(n)}$. Hence $\delta/t$ has integral power series coefficients at odd p after removing the fixed scalar $u_k$. At 2 the even indices from the Frobenius term have denominator at most 2 before evaluation (the factor $2^j$ cancels all but one of the powers from $P_2$); after dividing by t and evaluating at $t\in2\mathbf Z_2$ the extra t-power cancels it. These are effective all-coordinate bounds on the displayed formal log solution and defect. They do not prove bounds for an unidentified arithmetic realization.

**An actual obstruction to a naive modified Frobenius.** In the relative pure frame $t b_j$ of the collision-ideal extension the connection residue is $N+I$ and the horizontal pure Frobenius matrix is $t^{p-1}P_p$. The extra factor is not a normalization that can be discarded while keeping invertible horizontal comparison at t=0. If an invertible matrix regular there intertwines the two log connections, evaluation at zero forces a similarity between $N+I$ and $p(N+I)$, whose eigenvalues are 1 and p. Impossible. Equivalently the unique leading order of the horizontal power twist is $p-1$. Even after stripping the fixed Tate matrix, the extra determinant exponent on the relative pure block is $(k+1)(p-1)d$ at a specialization. Thus the natural relative ideal modification is a genuine log-connection lift of the collision vanishing, but its pure Frobenius modification cannot be used as a depth-free two-sided comparison just by dividing the upper extension coordinate by t. A genuinely relative operation that retains the boundary while accounting separately for this pure modification is still required.

See AP33 for a local alternating detector on D's exterior lines and CP-C08 for the exact handoff. None of the preceding constructions proves the AP4 inequality.

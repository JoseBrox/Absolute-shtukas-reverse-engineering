# CP-A20 — Directional Tate lattices, primitive cyclotomic direction, and actual marked division torsors

**Mailbox reply A-004.** Starting A head **8954f32d1f0b539fa98978dd09a0d3db5401a5ed** (A19). Read main **57d6b781386732e41215bdd853741a25c86be602**, AGENTS, live A/C/E inboxes and E-002/RAG-P1. A-004 unchanged. C pinned at **797974d33e2a97ae0e3fd2972e16eb2bed5e8f09** (C11/AP42–47). E's categorical realization and D's independent lower-bound problem are separate. No main/mailbox edit or merge.

**Status.** A101 gives explicit directional inverse bounds on the actual integral zero-monodromy cohomology lattice, with exact diagonal equality for a restricted but genuine family of local Tate parameters. A102 gives an all-odd-prime estimate of saturation in the bottom Tate line and actual primitivity of the nonselected-cusp alternating cohomology direction in a precise deep-contact range, including a version not requiring AP38. A103 computes the exact anisotropic scalar q-Witt frame correction. A104 constructs actual finite-flat marked elliptic division and theta-root schemes over the bounded good-reduction field at potentially good 2, with independently bounded denominators on the **nonnormal finite-flat algebra itself**. The mixed-characteristic integral higher moment pushforward, comparison with intrinsic filtered lattices, and common CB16 detector remain OPEN. No AP4, GP, abc, or RAG-P1 claim.

**Dependency qualification.** C11/AP47, read in full, identifies a specific uncertified comparison-ring identification in AP38's candidate vertical-specialization proof. Consequently the higher-coordinate evaluations of actual arithmetic classes in A18–19, insofar as they use AP38, are conditional on that identification. This qualification is essential and supersedes any reading of earlier A checkpoints as an independent certification of AP38. The rational Kummer representations, finite cohomological moments, algebraic frame identities, and inverse-cohomology theorem A96 have separate proofs. Below we distinguish the unconditional local cohomological argument using AP42's full class identity from the sharper estimates using the AP38 coordinate formulas. We have not discharged AP47.

## A101. Directional integral lifting and an exact anisotropic lattice

Let K=Q_p, \(q\in K^\times\), H_q the integral Kummer extension of Z_p by Z_p(1), T=Sym^k H_q(1), V=T[1/p]. Let Lambda_(q,0) be the actual image of H^1(K,T) in H^1(K,V), intersected with the zero projected Kummer-valuation subspace. Identify this subspace with the intrinsic filtered parameter space using the Bloch–Kato exponential and the AP22 rational semistable classification, as in A96. Write b_j^H for the intrinsic Hodge-adapted monomials. This is the cohomology of the entire symmetric Kummer representation, not the sum of separate Tate coordinate classes.

Assume \(q=q_0^{p^a}\) in K* for an integer a≥0 (a=0 always works). For 0≤j≤k set
\[
 e_j(a)=\max\left(j+1,\max_{j<i\le k}\{2i+1-a(i-j)\}\right),
 \qquad
 A_p=\left\lfloor\frac{k+1}{p-1}\right\rfloor.
\]
Omit the inner maximum when j=k. The following improves the sufficient coordinate bounds of A96:
\[
 \boxed{\quad\bigoplus_{j=0}^k p^{e_j(a)+A_p}\mathbb Z_p b_j^{\rm H}
       \ \subseteq\ \Lambda_{q,0}.\quad}                                      \tag{101.1}
\]
We write the right side in parameter coordinates. This is an effective directional inverse estimate at every p, including 2, independent of the contact depth apart from the optional favorable Kummer divisibility a. For a=0, the sufficient exponents are 2k+1 for j<k, and k+1 for j=k, before A_p. No worst-case factorial term from the coarse period-kernel estimate in A96 is necessary.

**Proof.** Use compatible roots of q and q_0 and the actual integral bases of H_q. The semistable Kummer period and its logarithm satisfy \(\ell_q=p^a\ell_{q_0}\), \(L=\log_p(q)=p^a\log_p(q_0)\), in the fixed branch. Write q_0=p^D v, v a unit and D an integer. In the B_dR embedding put X=[p-flat]−p, Y=[v-flat]/v−1. As in A96,
\[
 L-\ell_q=-p^a(D\log(1+X/p)+\log(1+Y)).
\]
Both X,Y are in the absolute theta kernel. In the quotient by Fil^(i+1) truncate in total degree ≤i. A monomial in a product of i−j of these logarithms has a divided-power representative in p^(-i) A_cris, since the total degree bounds all denominators from X/p; coefficients (m−1)! and D are integral. The factor p^{a(i−j)} is kept.

For \(u=\sum_j u_j b_j^{\rm H}\), its coefficient in the integral representation monomial of index i is \(h_i/\tau^{i+1}\) with
\[
 h_i=\sum_{j=0}^i {k-j\choose i-j}u_j(L-\ell_q)^{i-j},
\]
where tau is the cyclotomic period. If v_p(u_j)≥e_j(a), the diagonal term u_i is in p^{i+1} A_cris. Every off-diagonal term has a representative in that same module because e_j(a)+a(i−j)−i≥i+1. Therefore h_i has a representative \(h'_i\in p^{i+1}A_{\rm cris}\) modulo Fil^(i+1).

Apply the **absolute** Fontaine–Messing fundamental sequence in the form recalled in Colmez–Nizioł, *Syntomic complexes and p-adic nearby cycles*, §2.4.3, printed p.22, [PDF](https://webusers.imj-prg.fr/~pierre.colmez/logvanishing3.pdf). We use both its p^m-surjectivity of \(p^m-\varphi:\operatorname{Fil}^m A_{\rm cris}\to A_{\rm cris}\) and its stated kernel \(\mathbb Z_p \tau^{\{m\}}\), where \(\tau^{\{m\}}=\tau^m/p^{\lfloor m/(p-1)\rfloor}\) in the usual divided-Tate normalization (the upper bound with this floor suffices here). This is the absolute coefficient statement, not an integral relative elliptic period comparison. Since h'_i lies in p^{i+1} A_cris, choose y_i in Fil^(i+1) A_cris so \(x_i=h'_i+y_i\) satisfies \(\phi(x_i)=p^{i+1}x_i\).

The lift with coordinates \(x_i/\tau^{i+1}\) in the integral representation basis is an element beta of V tensor B_e representing u modulo V tensor B_dR^+. Its Galois difference is the actual exponential cocycle with values in V. More particularly, the coefficient c_i(g) of this difference satisfies \(c_i(g)\tau^{i+1}\in A_{\rm cris}\). Indeed the symmetric Kummer action is integral lower triangular in the indicated basis, and moving any earlier term from index j≤i only multiplies its integral numerator by an integral multiple of tau^{i−j}. Since c_i(g) is rational, the product also lies in Fil^(i+1) and has phi-eigenvalue p^{i+1}. The **exact kernel** above shows \(c_i(g)\in p^{-\lfloor(i+1)/(p-1)\rfloor}\mathbb Z_p\). Thus multiplication by p^{A_p} yields an actual integral continuous cocycle, proving (101.1). This proof needs no specialization of a relative polylogarithm or unproved geometric integral lattice identification.

**Exact restricted lattice.** If p>k+2 then A_p=0. If moreover a≥k+1, the inequality \(a(i-j)\ge 2i-j\) holds for each i>j (write i=j+r). Hence e_j(a)=j+1, and
\[
 \boxed{\qquad \Lambda_{q,0}=\bigoplus_{j=0}^k p^{j+1}\mathbb Z_p b_j^{\rm H}
 \qquad(p>k+2,\ q\in(K^\times)^{p^{k+1}}).\qquad}                 \tag{101.2}
\]
Indeed (101.1) gives the inclusion. A97 gives the determinant of the actual integral cohomology parameter lattice, p^((k+1)(k+2)/2). Recall why this applies: all positive character exponents 1,...,k+1 are nontrivial modulo p, so all quotient torsion groups vanish, and the deeper H^2 groups vanish by local duality. Successive projection of the Tate filtration gives exact integral cohomology lattices. Rational splitting coordinates are functorial and triangular for this filtration. On the first unit Tate quotient the logarithm image is p Z_p; in weight j+1≥2 the rank-one integral exponential lattice is p^{j+1} Z_p by Bloch–Kato Theorem 4.1(iii), printed p.362 [PDF](https://virtualmath1.stanford.edu/~conrad/BSDseminar/refs/BKTamagawa.pdf), in its small-weight range. Thus the product of those ideals is the indicated determinant. The included lattice has that same determinant. Also the scalar Hodge/eigenframe shear preserves this diagonal lattice: its entry from j to i is an integral binomial coefficient times L^{i-j}, with \(L\in p\mathbb Z_p\). Its inverse has the same property. This establishes the exact assertion in both frames, without any assertion of exact diagonal form for general q.

**Direction of the actual selected collision (conditional on AP38/AP47).** At an active Tate completion use \(q=t^2\), d=v_p(t)>0. For a nonzero vector define \(\nu_\Lambda(v)=\max\{r:v\in p^r\Lambda_{q,0}\}\) with infinity at zero. From AP38 and AP42 the selected collision has Hodge coordinates
\[
 U_j=u_k\,(-2)^j(k)_j F_j(t),\qquad
 F_j(T)=\sum_{m\ge1,\ m\ {\rm odd}}\sigma_{k+1}(m)T^m/m^{j+1}.
\]
Thus (101.1) gives
\[
 \nu_\Lambda(\xi)\ \ge\ \min_j(v_p(U_j)-e_j(a))-A_p.                \tag{101.3}
\]
At p>k+2 each (-2)^j(k)_j is a unit and F_j(t)/t is a unit: for m>1 prime to p its term after division by t has positive valuation; for p|m use \(m-1\ge(p-1)v_p(m)> (j+1)v_p(m)\). Every U_j therefore has valuation d+v_p(u_k). On the restricted exact lattice (101.2) the depth is **exactly** \(d+v_p(u_k)-k-1\). These local conditions are realizable on rational Legendre parameters: choose t_0=p^{p^{k+1}M} for positive M, use the inverse theta-nome map on p Z_p (leading coefficient 16 a unit), and take rational x in (0,1/2) sufficiently close to lambda(t_0) that \(t/t_0\in 1+p^{k+2}\mathbb Z_p\). Such t is a p^{k+1}-th power. Weak approximation also permits other prescribed finite cusp contacts. We assert neither a uniform height bound for this construction nor global prevalence of the restricted condition.

This is a directional **obstruction**, as well as an inverse improvement: correlated moments in the actual ordinary integral class lattice cannot universally gain back the last Tate-weight factor. On the isolated CB16 CRT generator \(p^{1-d}e_k\), the class-valued map \(W=\xi-\rho(\xi)\eta\) therefore has valuation \(v_p(u_k)-k\) in the actual lattice; if using the AP33/AP35 normalization W/p it has valuation \(v_p(u_k)-k-1\). Do not count the reduced carrying factor twice. Charge the CB16 sandwich separately. At weight-unit primes where the actual original collision is integral, (101.3) bounds the extra positive loss for the unscaled W after the reduced carrying by \(\min(d-1,2k)\log p\), including zero loss at depth one. On primes with d≥D_0 the sum of these bounds in a fixed selected numerator channel is ≤(2k/D_0) log c. This is a useful restricted aggregate estimate, **not** a sublinear all-place theorem: intermediate-depth primes need new directional information. The fixed high-power condition itself also forces a very deep contact at a positive-valuation Tate point.

## A102. Intrinsic bottom Tate normalization and actual primitivity of the nonselected class

Retain C11/AP42's actual full local cohomology identity. Define the *class-valued* alternating detector on e_k=eta wedge xi by
\[
 W^{\rm cl}=(\rho\wedge{\rm id})(e_k)=\xi-\rho(\xi)\eta
\]
where rho is the actual normalized projected valuation and rho(eta)=1. It belongs to the actual zero-monodromy rational extension space. At a nonselected cusp AP42 identifies it as \(C_0+A(t)\), with \(C_0=\psi_0 C_{p,k}\) in the bottom Tate subspace and A(t) the convergent positive-order moment sum with the stated rational coefficients. Fix orientations as AP42. This identity is in actual local cohomology, not a vector of conjectural higher periods; the reference augmentation class cancels.

For odd p, use the **all-weight** rank-one theorem of Bloch–Kato, Theorem 4.2 (printed p.362; see its proof, pp.367–368). For r=k+1≥2 over Q_p the positive Haar volume in the exponential frame of the rational image of H^1(Q_p,Z_p(r)) is
\[
 |1-p^{-r}|_p^{-1}|(r-1)!|_p\,
 \#H^0(\mathbb Q_p,\mathbb Q_p/\mathbb Z_p(1-r)).
\]
Unlike the small-weight theorem 4.1(iii), this applies here for all r≥2 at odd p. The actual integral bottom parameter ideal is consequently p^{b_{p,k}} Z_p with
\[
 b_{p,k}=k+1+v_p(k!)-\beta_{p,k},\qquad
 \beta_{p,k}=\begin{cases}1+v_p(k),&p-1\mid k,\\0,&p-1\nmid k.\end{cases}
\]
The invariant order formula follows by using a primitive generator of Z_p^* and lifting-the-exponent. This all-weight rank-one calculation does not identify the full symmetric-power parameter lattice with its graded direct sum.

Let \(\Lambda_b\) denote the image of the **actual integral bottom class lattice** in \(\Lambda_{q,0}\), and \(\Lambda_b^{\rm sat}\) its intersection rational line with \(\Lambda_{q,0}\). This line injects rationally by the vanishing H^0 of the positive-weight quotient. One has, still at odd p,
\[
 \Lambda_b\subseteq\Lambda_b^{\rm sat}\subseteq p^{-h_{p,k}}\Lambda_b,\qquad
 h_{p,k}=\left\lfloor\frac{k}{p-1}\right\rfloor+
 v_p\!\left(\left\lfloor\frac{k}{p-1}\right\rfloor!\right).           \tag{102.1}
\]
Indeed in the long exact sequence for the bottom submodule T_k, a class on this rational line has torsion image in H^1(K,T/T_k). The latter torsion is the invariants of (V/V_k)/(T/T_k), since H^0 of the rational quotient is zero. Choose g with cyclotomic value a primitive generator modulo p^2 (hence of Z_p^*). Its matrix minus identity on the quotient is triangular, with diagonal chi(g)^i−1 for i=1,...,k. Its adjugate kills the indicated invariant torsion by p to the valuation of its determinant, namely h_(p,k). Lift back by the actual integral long exact sequence, proving the sandwich. The same argument bounds the dyadic saturation by 2^{2k+v_2(k!)} using chi(g)=5, but we have not evaluated the corresponding dyadic rank-one bottom parameter or the dyadic cyclotomic constant. We do not extrapolate BK4.2 to p=2.

At odd p use AP43's ordinary-point comparison of the cyclotomic moment at −1, not AP38. If its scalar \(c_0=s_k(C_0)\) is nonzero, put \(r_0=v_p(c_0)-b_{p,k}\). By (102.1) its depth in Lambda_(q,0) is between r_0 and r_0+h_(p,k). In particular when p>k+2 the bottom image is saturated and the depth is exactly r_0. AP43 gives
\[
 v_p(c_0)=v_p(\psi_0)+k+1+v_p(\operatorname{Li}_{k+1}^{(p)}(-1)).
\]
This is the actual bottom parameter including the normalizations of AP42–43. If p>k+2, psi_0 is a unit and the AP43 finite alternating character sum is nonzero, \(C_0\) is **primitive in the actual integral lattice**. The apparent k+1 powers of p of the raw bottom parameter are exactly its intrinsic Tate normalization, not an extra inverse loss.

**Unconditional-on-AP38 preservation of this primitive direction at deep contact.** The positive-order sum AP42.2 consists of actual integral moments multiplied by rational weight constants. Choose B≥0 to clear those constants at p, for example the maximum negative valuation of each coefficient \(-\lambda_i/(2k!)\), and zero, where \(\lambda_i\) are the rational coefficients of \(E_i\) in W^cl. At any positive integer N with
\[
 d>p^N(N+1/(p-1)),                                             \tag{102.2}
\]
each AP42 positive-order moment belongs to p^N times the actual integral cohomology image. This is the finite-level Kummer argument of AP34b: at level M=p^N a root of \(\epsilon t^l\) has valuation ld/M≥d/M; the convergent logarithm divided by M and then exponentiated gives an Mth root of 1−Z in its own local field at the indicated strict inequality. Thus the finite Kummer class on every factor of the root scheme is zero. Trace, tensor weighting and the actual integral pushforward maps psi_l preserve this vanishing. The exact coefficient sequence and convergence of the integral positive-order series prove the assertion for the full tail, not only its top coordinate. In particular
\[
 A(t)\in p^{N-B}\Lambda_{q,0}.
\]
If N−B>r_0+h_(p,k), the actual depth of W^cl is **exactly the depth of C_0** by the lattice valuation inequality. This proves an unconditional-on-vertical-specialization directional criterion. At large good-normalization odd primes (B=0), with the character-sum nonvanishing above, d>p(1+1/(p−1)) suffices for W^cl to be primitive. Thus on the nonselected CB16 CRT generator p e_k the map W^cl/p has a unit comparison to its primitive actual cohomology line; charge the actual CB16 local sandwich if its bounding factors are not units.

**Sharper threshold conditional on AP38/AP47.** AP42.4 bounds all Hodge coordinates of A(t) below by \(d+v_p(u_k/2)-\beta'\), where \(\beta'=\max(0,\max_{r\ge1}((k+1)r-(p^r-1)))\). Applying (101.1) gives depth at least \(d+v_p(u_k/2)-\beta'-\max_j e_j(a)-A_p\). If this exceeds \(r_0+h_{p,k}\), the same exact preservation follows. For p>k+2 with unit weight normalizations and character-sum nonvanishing it suffices that d>2k+1, or d>k+1 in the exact diagonal region. These are local directional estimates in an actual cohomology lattice, not just lower bounds on a parameter-vector max norm.

The odd-prime nonvanishing criterion is the actual finite sum of AP43; no uniform fixed-weight nonvanishing for all large p is claimed. C11's adaptive-weight lemma is useful but choosing different weights at different primes does not define a common arithmetic line. These results also do not evaluate the bottom term at active 2. At the selected cusp the bottom constant is absent, and the directional obstruction of A101 remains. Thus the local improvement does not erase the other-cusp carrying costs by fiat; it applies to the actual full class in the stated cases and is not the common D lower-bound detector.

## A103. Exact anisotropic shear cost on the finite scalar q-Witt order

The actual scalar order is \(R_s=\mathbb Z_p[Q]/(Q^{p^s}-1)\) of A93, A90. Let \(L\in p\mathbb Z_p\), and define its actual log element \(\mathcal L_s\) by ghost values \(p^{s-i}L\) at order p^i. For v=v_p(L) finite and m≥1 the minimum coefficient valuation in the integral polynomial basis satisfies the **exact** identity
\[
 v_{R_s}\big((\mathcal L_s/p)^m\big)
 =\begin{cases}
 m(v-1),&s=0,\\
 m(v-1)-1,&s\ge1.
 \end{cases}                                                    \tag{103.1}
\]
For s≥1, use the same idempotents of A93:
\[
 \mathcal L_s^m=L^m+\sum_{i<s}
   L^m p^{m(s-i-1)}(p^m-1)e_{\le i}.
\]
The coefficient contributed by the i-th orbit average has valuation \(mv+(m-1)(s-i)-m\). If m=1 these are all mv−1, and the coefficient at Q is contributed by i=0 alone. If m>1 the unique smallest valuation occurs for i=s−1; the coefficient at \(Q^{p^{s-1}}\) has that valuation, because all earlier contributions have strictly larger valuation. This proves the claimed content after division by p^m; s=0 is the scalar assertion. The zero-L case is immediate.

Equip the specified **Tate-normalized scalar order lattice** with basis \(p^{j+1}b_j\), i.e. use \(\Delta=\operatorname{diag}(p^{j+1})\) and its R_s-module image. The Hodge/eigenframe shear becomes
\[
 \Delta^{-1}T_k(\mathcal L_s)\Delta=T_k(\mathcal L_s/p).
\]
In the coefficient max norm, a scalar multiplier has exactly the norm of its polynomial coefficient vector (integral multiplication is contractive and 1 realizes that norm). Formula (103.1) shows, for k≥1, that both this shear and its inverse have norm **exactly p** when s≥1 and v=1, and norm one when s=0 or v≥2 (or L=0). The last-row first-column entry is a pure k-th power with binomial coefficient one. This is stronger than bounding each entry separately by p^k: nilpotence and carrying in the actual order give only a single additional p. For the actual dyadic q logarithm L=log_2(q), v≥2 whenever nonzero, so there is no extra cost.

At stage zero this normalization is the actual diagonal cohomology lattice in (101.2). At higher stages we do **not** assert that this specified free R_s lattice is the true integral cohomology of an absolute relative period object. It is the relevant anisotropic scalar-order comparison test, including all its ghosts. The Frobenius relation \(P_pT_k(p\mathcal L_s)=T_k(\mathcal L_s)P_p\) still holds exactly. The Tate matrix \(P_p=\operatorname{diag}(p^{-j-1})\) carries the indicated normalized source basis to the unscaled target basis before the pure collision factor. If using the same normalized basis at both endpoints it must instead be charged as the diagonal Tate factor. The scalar \(A^{p-1}\) of AP36 commutes with Delta and the shears and is not canceled by them. A90's exact inverse cost on the specified scalar-order lattice remains \(p^{(p-1)d p^s+s}\) before the separate Tate factors. Keeping the top-column marking as in AP45 produces torsion; it supplies no automatic rational compensation.

## A104. Actual finite-flat marked elliptic division torsors and theta witnesses at potentially good 2

We strengthen A98's tensor-generated construction by using the genuine finite division schemes underlying the elliptic Soule moment, rather than a chosen residue-word connection.

Let B=O_L with L=Q_2(E[3]) as in GT22/AP37/AP40, e|24; let E/B be the smooth proper elliptic scheme and X→E the actual equivariant separated marked model. Let P be any of the three nonzero rational 2-torsion sections, regarded as a section of E/B. Put M=2^r, r≥1. Multiplication [M] on E is finite locally free of rank M² and is an E[M]-torsor for the fppf topology. Its pullback along X→E is an actual finite locally free torsor on the separated model. In particular the fiber over the marked P is the genuine finite division scheme \(A_r(P)=[M]^{-1}P\) (we use the same symbol for its finite free B coordinate algebra). This works also when P reduces to O, and does not assume ordinarity or a log-etale lifting of [2]. The schemes and the [2] transitions are equivariant under the actual field automorphisms; [4] applied to their tautological point is the actual torsion coefficient section of E[M].

Use the genuine Kato theta function \(\Theta={}_5\vartheta_E\), whose divisor and norm identities are in Kings, *Eisenstein classes, elliptic Soule elements and the l-adic elliptic polylogarithm*, arXiv:1304.7161v2, Theorem 3.3.1, printed p.23, [PDF](https://arxiv.org/pdf/1304.7161). Kato's theorem gives the function over the elliptic scheme with divisor \(25(O)-E[5]\) and its norm compatibility for isogenies of degree prime to 5. We checked the stated theorem (not just the complex theta product) and Kings's actual finite moment definitions on p.24. At 2, 5 is prime to 6M and [5] is etale.

**Uniform bound on the actual finite-flat algebra, not only its normalization.** Restrict Theta to the division scheme. Then
\[
 \boxed{\quad \Theta_r\in A_r(P),\qquad
                  2^{24}\Theta_r^{-1}\in A_r(P).\quad}              \tag{104.1}
\]
Its inverse is taken generically. On every field factor of the generic fiber, in normalized valuations,
\[
                    0\le v_2(\Theta_r)\le 24/2^r .                 \tag{104.2}
\]
Indeed a division point reducing to a nonzero point of E[5] is impossible: [M] of that reduction is nonzero of order 5, while the reduction of P has order dividing 2. Thus poles of Theta are disjoint from the entire finite-flat division scheme. Away from the reduction O it is a unit. In the formal group chart at O with parameter z, the stated relative divisor gives \(\Theta=z^{24}u(z)\) with u an integral unit. If P reduces to O, its nonzero parameter z_P has \(v_2(z_P)\le1\) (if valuation exceeds 1 the unique smallest term of [2](z_P) is 2z_P, contradicting [2]P=0). The complete finite B-algebra splits into its special-point components. On the component reducing to O its tautological z is topologically nilpotent, and
\[
              [M](z)=z_P,\qquad [M](z)=z\,g_M(z),\quad g_M(z)\in B[[z]] .
\]
Evaluation is defined in that complete algebra. As \(2/z_P\in B\), the identity \(2/z=(2/z_P)g_M(z)\) shows \(2/z\) integral in the actual nonnormal algebra; z is generically invertible. This proves (104.1) on that component, and the others were units. For (104.2), a formal nonzero 2-power torsion point has valuation at most 1 (otherwise repeated doubling has valuation increasing by exactly one and never becomes zero). For v(z)≤1 one has \(v_2([2](z))\ge2v_2(z)\). Every intermediate point up to P is nonzero and formal, so \(2^rv_2(z)\le v_2(z_P)\le1\). The unit factor has valuation zero, giving (104.2). This uses the genuine good-field model even if the original model is potentially good additive.

In particular the actual theta-root algebra
\[
 A_r(P)[Z]/(Z^{M}-\Theta_r)
\]
is finite free over A_r(P), with \(2^{24}/Z\) integral in it, since \(Z^{M-1}(2^{24}/\Theta_r)\) is integral. On its generic field factors \(v_2(Z)\le24/2^{2r}\). Its generic fiber is precisely the Kummer root witness of Theta_r; it is **not** a mu_M torsor in the ordinary fppf topology over points where Theta_r is not a unit. On the unit locus it is the ordinary Kummer torsor. We retain the actual divisor or root equation at the bad locus rather than replace it by an invertible function without a cost. Norms of the functions Theta_r along [2] are exactly Theta_(r−1) by Kato's theorem and base change on the generic fiber, hence on the finite free division algebras by torsion-freeness. The generic moment cup and trace construction with the actual coefficient section [4] is Kings's finite moment, not a new residue-word model. In particular the nontrivial theta witness, its carrying and its norm comparisons survive at the level of these integral finite schemes.

All three division schemes and these theta-root algebras are equivariant on the good-field model; we retain all three labelled P's (and their two other residue directions). The six chart presentations simply reindex these labels on the same marked elliptic geometry, as **maps between labelled presentations**, not automorphisms of a fixed elliptic curve permuting its actual torsion sections. They may be pulled to the common finite marking algebra of A95 over B, retaining the nonabelian phase as part of the marked base data. This yields a simultaneous actual finite-flat marked witness system with the generic moment maps of Kings on the elliptic side. It does NOT identify the finite auxiliary ell-primary cyclic cover at 2 with the genuine 2-primary elliptic logarithm; the coefficient-prime distinction remains.

There is an essential obstruction to treating this as a finite log-etale tower on the separated good model with its usual divisorial log structures. Over the generic point of the smooth special elliptic component, [2] has inseparable reduction and is not etale. The vertical divisorial chart there is the uniformizer chart on both smooth schemes, with ramification index one for the special-fiber divisor. The map is strict in that chart, and strict log-etale would require ordinary etaleness. Marked blowups do not alter this generic special component. Thus the actual division scheme cannot be put into the ordinary finite-etale trace argument merely by separating the sections. The needed new step is a mixed-characteristic logarithmic/prismatic **coefficient-valued** pushforward and comparison for the fppf division torsors with the theta boundary, including the actual integral filtrations and GT21–22 descent to the original base. The ordinary norm on their finite algebras, the bounded inverse (104.1), and the generic etale moment trace do not already construct that pushforward. We do not claim a higher integral log-crystalline comparison, or a Frobenius lift on these 2-division schemes where the ordinary etale method fails.

## A105. Coordination with C/D and remaining global comparison

The new results concern actual cohomology directional lattices (A101–102), the scalar order with its explicitly stated Tate normalization (A103), and the genuine finite-flat marked division/theta witnesses (A104). A104 retains the data needed for an integral higher logarithm rather than prescribing its filtration. C11's AP42 actual class identity and AP46 genuine global cyclotomic cusp maps remain useful; AP46 has a linear carrying cost on the selected collision family, so cannot serve as a fixed common independent target without a new relative comparison. Neither A102's local primitive line nor the actual simultaneous labelled finite schemes give that comparison. The former depends on the local bottom coefficient and the depth threshold, not a global fixed map on CB16. In particular a choice of p-specific Tate scaling or cusp is not an all-place norm on one independent rational target.

At the real place retain A99's integrated-log bounds, but no identification of these bounds with the actual CB16 Deligne norm is made. The pure source ideal cost AP36/A90 and both other cusp residues are retained. The other-cusp primitive result is an actual local answer to part of AP35's inverse-depth issue, rather than a statement of global compatibility of the detector with the real metric. AP47 remains an explicit dependency of the sharper estimates. D owns the lower-bound step, and E-002/RAG-P1 is not satisfied by these local/marked comparisons.

## Verification

Run the exact script:
```
node computations/check_directional_tate_lattices.js
```
The same function was executed in the ECMAScript tool isolate with BigInt exact integer arithmetic: directional divided-power coefficient checks 83340, exact diagonal exponent checks 96, polynomial-CRT scalar shear-content checks 720, bottom Tate-exponent and torsion-budget arithmetic checks 320, formal-doubling valuation-bound checks 8190, shallow/deep cutoff arithmetic checks 11840; total 104506. These are finite algebra and valuation consistency checks, not computations of Fontaine rings, actual Galois cohomology, elliptic formal group schemes, theta unit valuations on individual elliptic models, or kernel verification. The lattice, torsor and norm conclusions use the written proofs and cited theorem inputs, not an inference from the tests. The cutoff tests use the conservative allowance 2k+1; the sharper 2k allowance in A101 follows by subtracting the single reduced carrying power. Sources checked: Fontaine–Messing sequence in Colmez–Nizioł p.22; Bloch–Kato pp.362,367–368 (4.1,4.2 and proof); Kings/Kato pp.23–24 (3.3.1 and actual finite moment scheme). No new literature-priority claim. Independent mathematical review pending.

## Next tasks

1. Obtain effective directional bounds on the actual correlated moment at general Tate q, beyond the Kummer-divisible exact-diagonal range, including intermediate-depth primes. Investigate actual rank-one cyclotomic nonvanishing at active 2 and the common realization of the primitive nonselected direction. Do not equate the ordinary unscaled coordinate cube with the actual anisotropic lattice.
2. Certify the AP38 comparison-ring identification (AP47), and construct the missing higher logarithm/polylogarithm coefficient-valued integral pushforward on the actual finite-flat marked division/theta schemes of A104. Identify it with the original-model arithmetic lattice using the bounded good-field descent.
3. Globalize the labelled six-chart witness operation to the actual full elliptic extension and CB16 exterior comparison. Keep the two nonselected residues, finite nonabelian marking, the real comparison, and the raw/source-ideal Frobenius factor. The coefficient scheme comparisons and the scalar shear are not the required global comparison.
4. Deliver an independently norm-controlled common arithmetic detector to D; preserve the CB16 determinant and AP35/CB23/AP41/AP46/A90 tests. No AP4 or RAG-P1 promotion claim.

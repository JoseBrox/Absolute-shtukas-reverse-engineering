# CP-S03 — S-004: audit of the independent jump through IR76 and strengthened degree/contact principles

## Scope and pins

Maintainer requested a comparison with the last observed project state, a graded assessment, and substantive repairs/strengthenings. Acknowledge **S-004**. Main is [a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/a26553bc902baaeecc984869e18ca43cecc0be38), with reviewed mathematical baseline CP-082. The previous observation included the reported A45, C39, E27, H06. Audit the independent [IR76 snapshot](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/c0777599c9e5f6b68bff51d41717416fa0e3adf7/research/independent), A47 at 67a65dfce3237340fb7c76946ab20baee8dfb576, C39 at 3a87dff68e9fc4bae46e994df17c5521a24142a9, E27 at 65ef8d73a418d0bf1ed0e43fdadbabb6d37d2030, H06 at fe71dd9a85feb4555cd7dfcdb8b4047f8706126f. C/E/H did not advance beyond the last observed reports. Carbon remains inactive. B's independent scalar obstructions remain relevant. This is a separate support branch, not an edit of any specialist or experiment branch and not an approval or merger.

The review covers the experiment's summary/index and selected decisive arguments, not a complete line-by-line independent validation of 76 research entries. Checked the IR9 energy argument, IR30 cubic construction and asymptotic normalization, IR42 generic semistability and metric/discriminant mechanism, IR43 counting and optimization, IR44 final rational constant, IR17–18 integral row consequences, and selected IR41/62/76 interfaces. The actual IR17 global Galois arithmetic, IR46 analytic discriminant proof, all underlying supported comparisons, and the December external tensor/Witt proofs have NOT received complete independent replays or kernel verification. The results below distinguish new elementary/theorem-level deductions on explicitly stated inputs from reported advances.

## 1. Assessment

Overall strength of reported jump: **outstanding (9/10)**. Not all of the increase is a shortening of the path to the originally proposed proof: important proposed paths are now ruled out. Negative theorems prevent wasted work.

Subjective work-package rubric for the central Diophantine programme, with weights inherited from the earlier project forecast: models/calibration 15%, supported comparison 20%, fixed/global marked arithmetic 10%, prime incidence 15%, independent positivity 30%, final uniformity/verification 10%. Approximate previous estimates (85,60,70,30,15,30) give 43.75%; current provisional estimates (92,65,90,50,20,35) give 52.8%. Thus about **44% -> 53%, +9 percentage points**; whole programme (broader foundations, effectivity and distinct spectral objectives) approximately 25–30% -> 35%. This is a research-planning judgment, not a theorem, fraction of a formal proof, or a statistical probability. In particular independent positivity retains the largest unresolved weight. External announcements are not credited as project proofs.

### Principal results

1. **BN-05, outstanding, concrete completion on pinned inputs:** [CP-IR17](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0777599c9e5f6b68bff51d41717416fa0e3adf7/checkpoints/CP-IR17-exact-ideal.md) reports that the original AT-1 exact two-zero evaluation ideal is zero: b/4 is odd, v_2(b)=2. Integral normalized Smith factors are (4,32), not merely upper/lower bounds. IR15 supplies the integral reference lift and IR17 evaluates the actual marked parity. IR18 computes the finite-precision structure up to one bit. This is a solution of a specific arithmetic problem, not a construction of a nonzero exact marked cup or a proof of uniform positivity. A47's degree-32 reconstruction is a substantial independent reduction but not yet an actual evaluation of its remaining character. Review IR15–17 before repeating A47's global search. Do not equate solving a zero/nonzero decision with obtaining a favorable nonzero value.
2. **BN-01, outstanding constructive advance:** [IR42](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0777599c9e5f6b68bff51d41717416fa0e3adf7/research/independent/44-two-modifications.md), [IR43](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0777599c9e5f6b68bff51d41717416fa0e3adf7/research/independent/45-general-height.md), [IR44](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0777599c9e5f6b68bff51d41717416fa0e3adf7/research/independent/46-number-fields.md) use arithmetic Bogomolov–Gieseker on a regular arithmetic surface and semistability from circular character separation, with a specific smooth metric and cancellation of secondary classes. The rational result is log log c <= (4/3 + 1/sqrt(6) + o(1)) sqrt(W log W), W=log rad(abc), using the cited Pasten product-of-valuations bound. Over fixed number fields there is also a subpower bound for logarithmic height in the support norm. This is not abc: the desired log c=O(W) is much stronger. Key generic argument and rational counting/optimization are consistent on inspection; the entire surface/reference proof and all number-field local details still require independent review. Pasten's arXiv:1705.09251v4 theorem numbering should be distinguished from the published version; use the actual valuation-product statement as the dependency. The arithmetic discriminant theorem is Moriwaki, arXiv:alg-geom/9305005v1. New generalization S03.1 below.
3. **BN-01/07, outstanding negative results:** [IR25](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0777599c9e5f6b68bff51d41717416fa0e3adf7/research/independent/27-negative-degrees-at-every-weight.md) reports explicit families with negative actual CB100 degrees at every retained weight, and a negative sum linear in the height over a growing band (on its pinned mixed-lattice/regulator inputs). This excludes a uniform nonnegative or sublinear-cost repair by a small section of the fixed squared detector on that domain. Restricting to a specified different family or paying the actual costs is not excluded. [IR30](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0777599c9e5f6b68bff51d41717416fa0e3adf7/research/independent/32-cubic-hodge-obstruction.md), IR31 and [IR38](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0777599c9e5f6b68bff51d41717416fa0e3adf7/research/independent/40-gaussian-lifts.md) refute the full-family sharp lower-size target in H. In particular IR30 gives s(U_E) <= -(2/3) h_F(E)+O(1) over Q with the genuine conductor lattice; this does not refute abc, the Hodge-extension construction, or a sufficiently restricted deficit-family estimate. IR38 has arbitrary interior shapes and dispersed prime powers. New repair and necessary coefficient S03.2 below.
4. **BN-06, substantial to potentially outstanding:** [IR9](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0777599c9e5f6b68bff51d41717416fa0e3adf7/research/independent/10-joint-contact-energy.md) shares the determinant collision budget across the actual prime-exponent pool, expanding the full-contact range from approximately H^(6/5) to H^(9/5-o(1)) without assuming irregular-prime distributions. [IR46](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0777599c9e5f6b68bff51d41717416fa0e3adf7/research/independent/48-first-digit.md) reports lower relative density >1/9000 of p with p not dividing B_{p-5}, a serious finite multiple-zeta/nonvanishing result if correct. The rational discriminant proof and its analytic constants need a dedicated review; neither finite certification nor first-digit nonvanishing gives the missing upper depth tail. IR26 remains open. Improve the verified IR9 proof in S03.3.
5. **BN-02, substantial/outstanding local-foundation programme:** [IR62](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0777599c9e5f6b68bff51d41717416fa0e3adf7/research/independent/64-qwitt-slopes.md) and its companion give nonnegative quotient slopes for a specified marked q-Witt trace dual with its Parseval metric, including arbitrary marks and composite levels. This is a valuable independently positive target; IR63 records the norm obstructions. IR55–75 develop explicit wild different, local filtration, Frobenius and trace constructions. They are genuine progress on specified local/algebraic objects, not a global identification with the actual coupled extension or a signed Weil theorem. In the proposed tensor comparison, record the map and its finite-real norm, not just the sign of the target.
6. **BN-03/04/08, substantial precise negative progress:** IR35–36 rule out the specified proper-row supported lift through generic idempotents, and [IR41](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0777599c9e5f6b68bff51d41717416fa0e3adf7/research/independent/43-marked-trace.md) obstructs the homogeneous signed trace even after joint corrections on the indicated positive supports. IR41 expressly assumes the oriented scalar support, trace and forgetful square; it does not exclude arbitrary new supports or a different integral source/operation. C39 scalar Nygaard construction and E27 enlarged-precision ordinary cup cannot simply be declared a full higher-gauge lift. The experiment's vector-extension rational-direction obstruction constrains B; no general non-scalar capacitary result follows.
7. **Conditional new external interfaces, substantial:** the [December release](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1) changes the landscape (abc, bounded-degree Vojta, effective Zilber–Pink and extended RH). [IR51](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0777599c9e5f6b68bff51d41717416fa0e3adf7/checkpoints/CP-IR51-december-audit.md) compares their hypotheses/quantifiers with the project's goals. In particular the unbounded-field single exceptional locus, tower-explicit/effectivity requirements, and Artin holomorphy are not automatically delivered by these statements. [IR76](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0777599c9e5f6b68bff51d41717416fa0e3adf7/checkpoints/CP-IR76-linear-degree.md) gives reported linear degree bounds for Fermat and torus division loci on its December tensor/Witt inputs; its rank-one estimate is independent of those inputs. None of the external major proofs is kernel-verified by this audit. Preserve separate statuses and pursue precise actual transfers rather than assuming a conjecture's announced truth supplies the missing geometric map.

## 2. S03.1 — Multiple arithmetic-surface transformations with an exact rank criterion

**Status:** new proof on the stated geometric and smooth arithmetic-surface hypotheses. Generalizes IR42's two nonzero rows to simultaneous structured quotient matrices; it does not assume or construct an actual absolute-shtuka comparison.

Let k be algebraically closed of characteristic zero, C a smooth projective curve with a finite Galois map to P^1_T, containing the intermediate cover P^1_t, T=t^N. Write E0=O_C^d. For rational theta_i with N theta_i integral use the rational frame X_i=t^(N theta_i)e_i and the natural diagonal Galois action fixing X_i. All divisors J_j are Galois invariant effective Cartier divisors over points away from 0,infinity, pairwise disjoint on the generic curve. Their normalized degrees are a_j=deg(J_j)/deg(C/P^1_T)>0. Make elementary transformations by constant matrices A_j of rank r_j in the X_i frame, to the rank-r_j quotient on J_j. Let E be the resulting bundle. Put tau=sum_j r_j a_j. Assume tau>0 and pairwise circular separations of the theta_i at least tau/d. This assumption entails tau<=1 by circle packing; no stronger range is asserted.

**Theorem.** Under these assumptions E is geometrically semistable if and only if for every coordinate subset I,

$$
 \sum_j a_j\,\operatorname{rank}(A_j|_I)\ \ge\ {\tau |I|\over d}. \tag{S03.1}
$$

In particular full-spark rows (each r_j-subset of columns independent) satisfy this criterion, since rank(A_j|_I)=min(r_j,|I|) and d min(r_j,|I|)>=r_j|I|. More importantly the criterion also covers sparse and marked quotients that are not full spark.

**Proof.** Necessity: intersect the coordinate bundle O_C^I with E. Its normalized degree is exactly minus the left side, since each restricted quotient has constant rank on the indicated Cartier thickening in the X_i frame, and the supports on the curve are disjoint. The intersection is saturated in E and has rank |I|. Compare slopes with mu(E)/deg(C/P^1_T)=-tau/d.

For sufficiency, any maximal destabilizing subbundle is invariant under the finite group by uniqueness of the maximal HN subbundle. Saturate it in E0, obtaining V. Its rational subspace descends to k(T) in the X_i frame. Let I be the set of coordinate axes in V's rational subspace, ell=|I|. Saturation in a trivial bundle gives a direct decomposition V=O_C^I plus its saturated intersection with the complementary coordinate bundle. The residual subspace in the complement contains no coordinate axis: otherwise it would already have belonged to I.

The residual bundle is the pullback of its saturation V_t in the trivial bundle on P^1_t. This follows by field descent and flat pullback of the locally free quotient. Put m=N min_{i neq i'} ||theta_i-theta_i'|| in R/Z. The residual V_t is mu_N equivariant and has no sections after twisting by (m-1)infty: a nonzero section would yield an eigensection, and two different coordinate indices cannot have monomials of degrees 0,...,m-1 with the same cyclic character. An eigensection thus supplies a coordinate axis. By genus-zero Riemann–Roch, deg(V_t)<=-m(rank V-ell). (If the residual rank is zero this is vacuous.) Dividing the pullback degree by deg(C/P^1_T) gives at most -(rank V-ell)m/N <= -(rank V-ell)tau/d. Intersecting with E pays at least sum_j a_j rank(A_j|_I), since V contains the coordinate summands I. The normalized degree of the destabilizing subbundle is consequently <= -rank(V)tau/d by (S03.1), contradiction. This proves both directions. No special-fiber stability assumption is used.

**Arithmetic consequence.** Suppose these are the geometric generic fibers of a regular projective arithmetic surface X with the actual successive Cartier-quotient maps E_{j-1} -> L_j|_{J_j}, L_j of rank r_j, each surjective on the integral model. At intersections of supports the successive maps must really be defined; no automatic independence at vertical intersections. Assume the smooth Hermitian metrics permit the orthogonal constant quotient splits of IR42 section 5 (disjoint complex neighborhoods suffice, or verified flat frames at each step), and E0 is metrically trivial. Write J_j also for its arithmetic class, l_j=c1hat(L_j), and degrees normalized by the degree over the base.

Then the exact inequality is

$$
0\le \sum_j l_j J_j
-\sum_j {r_j(d-r_j)\over2d}J_j^2
+{1\over d}\sum_{i<j}r_i r_j J_iJ_j . \tag{S03.2}
$$

Proof of metric identity: locally split E_{j-1}=V plus L_j orthogonally with the stipulated quotient metric. The modification twists the L_j factor by -J_j. In the pair bundle E_{j-1} times_{L_j|J_j} L_j, use the IR42 symmetric two-coordinate metric h[[1,-k],[-k,1]] tensor the quotient metric on L_j, and V as orthogonal summand, with h=||s_J||^-2 and k=(1-1/h)^(1/2). The same local smoothness and induced-metric checks work in r_j coordinates. Swapping the two L_j coordinates is an isometry, so the two second fundamental form traces agree; the V summand contributes zero. Off the support neighborhoods use the split metric. Subtract the Chern identities of the two exact sequences to obtain the exact Chern-character changes ch1=-r_j J_j, ch2=-l_j J_j+(r_j/2)J_j². Summing and applying Moriwaki's arithmetic Bogomolov–Gieseker inequality on the geometrically semistable E gives (S03.2). This uses the arithmetic theorem on regular surfaces with smooth metrics, not mere algebraic K-theory additivity. All limits of cutoff metrics must be justified as in IR42 if taken.

**Use:** (S03.1) is a finite necessary-and-sufficient criterion within this separated-character model. It permits testing structured multirow marked maps without demanding every row be generically nonzero in all coordinate directions. An actual comparison to C/E/D's coupled classes would additionally require the original integral row ideals, both endpoint maps, both marked homotopies, and independently bounded l_j terms. Formula (S03.2) does not by itself control them or improve IR44's numerical constant. It gives a broader route to do so.

Reference: IR42 sections 2–7, and Moriwaki, [Inequality of Bogomolov–Gieseker's type on arithmetic surfaces](https://arxiv.org/abs/alg-geom/9305005), main theorem.

## 3. S03.2 — Repair H's sharp lower-size target; coefficient one is necessary

**Status:** elementary rigorous strengthening of the negative result on the accepted AHE1–2 and explicitly checked IR30 family; stronger dispersed version on the stated IR38 construction. This does not revise the operative gate without Main's decision.

Use h=h_F(E), s=s(U_E) in the project's normalization and define conductor slack B(E)=max(0,log N_E-2h). Consider the possible repaired estimate

$$
 s\ge-\lambda B(E)-r(h)-C,\qquad r(h)=o(h),\quad 0\le\lambda<1. \tag{S03.3}
$$

**Claim:** (S03.3) is false even over Q, for every such lambda and every such r.

Proof: take IR30's D=3^n, n=4 mod 8, A=(D-1)/2, B0=(D+1)/2, C0=(D²+3)/4. The gaps are L=B0³, R=A³, H=D C0=L+R. The primitive lift coefficient m0=A B0 satisfies m0-L=-B0 C0, and H-L+m0=A C0. The explicit minimal equation is Y²+XY=X³+((L-R-1)/4)X²-(LR/16)X. The discriminant (LRH)²/256 and c4=L²+LR+R² are coprime. The only possible odd nodes have raw abscissa zero or -L, and the indicated lift meets their conductor congruences, since rad(D)=3 divides C0; at two the node is zero, v2(R)=9, and m0/4 is even. Thus the lift is in the actual truncated ordinary extension, not a relaxed lattice.

The accepted physical-size normalization gives S_lift=|f(t)-u/H|/w(t), t=L/H, u/H=B0/D, w(1/2)>0. The identities t-1/2=(3/D+1/D³)/(2(1+3/D²)) and f(1/2)=1/2, f'(1/2)>1/2 (differentiate the complete elliptic integral ratio as in IR30) show S_lift=κ/D+O(D^-3), κ>0. Consequently s<=-log D+O(1) and 2h=3log D+O(1). Since N_E=rad(A B0 C0)<=A B0 C0, log N_E<=4log D+O(1), so B(E)<=log D+O(1). Hence

$$
s+\lambda B(E)+r(h)+C\le -(1-\lambda)\log D+o(\log D)\longrightarrow-\infty.
$$

This also refutes a version with error epsilon h+C_epsilon for every epsilon<2(1-lambda)/3. In particular the coefficient in front of positive slack **cannot be smaller than one**. It is not shown that coefficient one suffices.

On IR38's dispersed-contact families, the same necessity holds for any prescribed o(h) error, even with arbitrary limiting interior shape and max_p v_p(LRH)log p/log H ->0. Here use IR38 (6),(13) with its k=2r0 and a (r0 denotes the exponent parameter, distinct from the error r(h)). They give log N_E-2h<=log a+O(log k+1) and s<=-(1+o(1))log a, since b/a remains bounded and the slope ratio x is bounded away from zero or asymptotic to 1/k. At each stage choose the exponent parameter fixed first, then a sufficiently large so |r(h)|=o(log a), possible because h~k r0 log a for the fixed exponent and r(h)=o(h). Let exponent parameters tend to infinity as in IR38. Thus the preceding negative comparison survives dispersed prime powers. This part explicitly uses IR38's construction/selection theorem; it is not an independent full replay of its proof.

**Recommended correction to the research target:** do not seek the false full-family sharp s>=-epsilon h-C_epsilon. The existing Milestone 3 explicitly allows another sufficient estimate. A viable target is the latter lower bound only on the conductor-deficient domain log N_E<2h, or a full-family bound s>=-B(E)-epsilon h-C_epsilon. Indeed AHE0 gives 2h+s<=log N_E+O(1), so the lower bound on the deficient domain implies the required (2-epsilon)h<=log N_E+O_epsilon(1), and outside the domain the conclusion is already immediate. The full-family corrected target is stronger than necessary on the surplus side and its truth remains open. The cubic example also forces delta>=2/3 in an unrestricted version of Milestone 2. Do not infer the remaining delta<2 range or sharp height from these counterexamples. AHE7's low-dyadic barrier and AHE31's field cost must remain.

## 4. S03.3 — Shared-order energy and a stronger full-contact cutoff

**Status:** new exact refinement of IR9 on the same calibrated A229/A233 witness family. No claim for all triples, original AP129 logistic witnesses, or the unrestricted upper-order sum.

Use IR9 notation: N distinct reduced precursors a_i/c_i with log c_i<=bar H<=H0=8z², J eligible w in the common prime-exponent pool, u_w=2^s w<=U=H/bar H, active subsets I_w of size n_w>=beta N. The previously imposed surplus, calibration, truncations, and abundance hypotheses are retained. The exponent primes lie in the A229 narrow interval about H/(2^s bar H), so w_min>=H^(3/5-o(1)), J>=H^(3/5-o(1)), 2^s=H^o(1), and N is superpolynomial in H. Set rho=log log H.

First generalize the IR9 energy. Suppose instead any exponent list u is used, with eligible residue orders m|u, and all tested primes p are prime to u. If at most B distinct exponents can share any one eligible order m, the IR9.1 right hand side is replaced by

$$
2B\bar H(1-1/N)+{H\over N^2}\sum_u n_u. \tag{S03.4}
$$

Proof: for a common root class modulo p^r, at most phi(m) distinct Hensel roots of exact order m occur. Cauchy–Schwarz bounds the square of the occupancy divided by phi(m) by the number of ordered pairs in the same class. Diagonal layers contribute at most H for each active (u,i), because log(c_i^u-a_i^u)<=H. An off-diagonal pair has p^r dividing its nonzero cross determinant. Its common residue has a unique order; each layer is charged at most B times over all exponents. Sum valuation times log p to get (S03.4). This permits mixed exponent families with bounded order-sharing; no abundant family is asserted for a new exponent scheme. IR9 has B=1 on the orders containing w.

Second, improve the individual cap in A229 itself. Let P=exp((log 2)r0/2) be A229's superpolynomial ceiling (r0 denotes the prime-alphabet size). Use depth floor(2bar H/log p)+1 instead of floor(2H0/log p)+1: distinct precursors in the common grouped pool have cross determinant of absolute value <exp(2bar H). Thus their residues are distinct at this depth. For z<p<=P the odd-prime unit group is cyclic and has at most u_w roots of X^u_w=1. Delete at most u_w P=o(N) precursors from each active set. This leaves an absolute positive fraction beta' and

$$
v_p(c_i^{u_w}-a_i^{u_w})\log p\le2\bar H\quad(z<p\le P). \tag{S03.5}
$$

The removal is uniform in w, takes place after the older selection, and does not change any inherited individual conditions. The common retained-weight envelope stays the fixed-tolerance A241 envelope if it was imposed earlier.

Third, retain the **full exact order** m=2^j w, 0<=j<=s, in the prime count, rather than only w|p-1. Let Y be the already paid A229 cutoff. For any polynomial Z>max(Y,U) below P and layers with Y<p<=Z and exact orders containing w, take omega=1 in IR9.2. The layer sum with the strengthened cap satisfies

$$
\begin{aligned}
S_Z&=\sum_{w,j,p,r}\varphi(2^j w)\log p\\
&\le 2\bar H\sum_{w,j}\varphi(2^jw)\pi(Z;2^jw,1)\\
&\le {4\bar H ZJ(s+1)\over\log(Z/U)}.
\end{aligned} \tag{S03.6}
$$

Here r ranges only over the cap (S03.5); the last inequality is the classical Montgomery–Vaughan Brun–Titchmarsh bound for prime counts, pi(Z;q,1)<=2Z/(phi(q)log(Z/q)) for Z>q. In contrast to counting p only modulo w, the full modulus cancels phi(m). This saves a potential extra factor 2^s/(s+1).

Apply IR9.2 with beta' and its exact diagonal term JH/N=o(bar H):

$$
{\mathbb E}(\text{unpaid full contact to }Z)
 \ll \bar H\sqrt{{Z(s+1)\over J\log(Z/U)}}. \tag{S03.7}
$$

In particular choose

$$
 Z_*=\min\left(H^3,\ {H^2J\log H\over\bar H^2(s+1)\rho^2}\right). \tag{S03.8}
$$

On the pinned pool, Z_*>=H^(9/5-o(1)), so Z_*>Y and log(Z_*/U)>>log H for large H. Thus the mean is O(H/rho). By Markov at four times the mean, at least half the eligible exponents each have at least half their remaining active ratios below this bound. Add the previously paid mass to Y, the w-free factors and LTE, just as in IR9. This controls the full contact for the selected witnesses to Z_* with O(H/rho), and preserves a positive fraction at both stages and the actual dyadic calibration. The construction height h~H retains IR9's normalization.

For comparison IR9's cutoff before conversion to actual height is Y'=HJ²/(H0 rho²). The untruncated second term of (S03.8) divided by Y' is

$$
 {H_0\over\bar H}{U\over J}{\log H\over s+1}.
$$

Since the exponent primes are comparable to U/2^s, J<<U/(2^s log H). Thus the ratio is >> (H0/bar H)(2^s/(s+1))(log H)^2. If clipped at H³, H³/Y'=H² H0 rho²/J²>=H0 rho², which is also larger than (log H)^2. This gives at least a logarithm-squared gain over IR9's stated cutoff, and stronger savings when the group height is small or the dyadic exponent is large. It does NOT claim a new fixed polynomial exponent beyond 9/5 or settle the upper depth tail. All implicit constants may retain the fixed pool/tolerance data. Non-effectivity of the underlying A229 sieve thresholds is unchanged.

References: IR9; [A229](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2bd23eb3d395f4c7099839ce9e540430e18863de/checkpoints/CP-A40-uncarried-jets-and-abundant-precursor-sieve.md); [A233](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e93e89a650b0df483140b80337602a7ab36eef81/checkpoints/CP-A41-scalar-artin-and-joint-averaging.md); classical Brun–Titchmarsh in Montgomery–Vaughan's form (e.g. Lemma 11.1 in Lenstra–Pomerance, *Primality testing with Gaussian periods*, https://math.dartmouth.edu/~carlp/aks240817.dvi, published article theorem statement also available in the authors' PDF). No new analytic distribution theorem used.

## 5. S03.4 — A normalized binary determinant for the remaining precision-boundary bit

**Status:** exact corollary of the reported IR17 row values and the IR18 residual stabilization, not an evaluation of new Galois data.

On the IR17 integral basis, eta(y1)=4, H'(y1)=4+8a, Z'(y1)=8c, eta(y0)=0, H'(y0)=32u with u odd, Z'(y0)=32v. For any integral lift t with first two marks zero mod 2^n, the free coefficients of y1,y0 are divisible by 2^max(n-2,0), 2^max(n-5,0) respectively (use X=H'-(1+2a)eta); the third normalized mark vanishes mod 2^n because Z'= (v/u) X + 2c eta on K. This verifies the zero ideal and Smith-factor interpretation on the pinned arithmetic hypotheses.

IR18's extra residual class z7 can be tested using the two binary rows

$$
 \epsilon=\det\begin{pmatrix}
 H'(y_0)/32 & [H'(z_7)-(1+2a)\eta(z_7)]/8\\
 Z'(y_0)/32 & [Z'(z_7)-2c\eta(z_7)]/8
 \end{pmatrix}\pmod 2. \tag{S03.9}
$$

All divisions are of actually divisible integers. Indeed the determinant is u R(z7)/8 where R=Z'-(v/u)X-2c eta is the annihilator of K. Reduction modulo 2 removes u. Thus this determinant avoids computing a 2-adic ratio or solving the F9 simultaneous target. It needs actual stable integral evaluations on y0 mod64, y1 mod16 (and eta(y1)=4), and the actual nonstable residual coset lift z7 with evaluations mod16. The prescribed classes must be correctly normalized; arbitrary local realizability is not enough. This does not compute epsilon or d/4. It is a cheap exact alternative for checking the remaining boundary torsion after the exact ideal decision, if the necessary global class data become available. Finite approximation of unstable lifts is distinguished from stable integral reduction; do not identify their two-zero images.

## 6. Reproduction, corrections and next work

Run the new [check_support.js](../computations/CP-S03/check_support.js) with Node.js, no packages. The exact JS body was executed in the available runtime before publication; expected output:
{"cubic":15,"rank":343398,"parities":364500,"energy":126,"cap":80,"ratios":179}

It checks cubic identities, integral minimal equation discriminant and c4, pairwise gcd and node divisibilities for n=4,12,...,116; the full-spark rank budget for d<=100; exact binary determinant arithmetic for bounded parameter boxes; primewise energy with shared residue orders on 179 reduced ratios of denominators <=24 and exponents 6,10,14,30,42 at the listed 16 primes; the individual root cap. These are finite arithmetic checks, not independent replays of the large IR17/46 certificates, generic semistability proofs, or analytic theorems. No full kernel verification. The new semistability and energy arguments above are mathematical proofs on the specified hypotheses; no numerical evidence is used as asymptotic proof.

Priority recommendations for Main (not new assignments):

1. Review IR15–17's actual global phases, duality and dyadic evaluation as a first-class independent arithmetic audit. If accepted, record BN-05's exact fixed-fiber decision and retarget A's remaining effort away from repeated searches for a nonzero two-zero ideal on the same lattice. Keep the finite-boundary bit and any genuinely new coefficient/realization comparisons separate.
2. Mark the full-family sharp H size statement as refuted on IR30's verified semistable inputs, while retaining the existing sufficient-alternative clause and a clearly scoped critical deficit-family goal. S03.2 gives a necessary loss coefficient. Do not weaken the conductor-height goal.
3. Review IR42–44 and exploit S03.1/2 to seek an actual coupled multirow comparison with bounded independent degrees. A stronger determinant inequality on another object is not automatically a proof of BN-01. Use the IR25 negative detector families as mandatory controls.
4. Integrate the improved IR9 contact argument with its precise retained abundance and A241 tolerance factors, but keep the logistic-family and full upper-tail gates open. Independently audit IR46 before citing the finite multiple-zeta result as established.
5. C/E should test the scope of IR36/41 against the genuine higher source and simultaneous marked fiber, rather than insist on the specifically obstructed ordinary proper row. Use IR62–75 as a candidate base/trace target only with a proved actual comparison and correct norm.
6. Separately audit the newly released external proofs and their tensor/Witt assumptions. Even their success would not establish the entire original absolute-shtuka programme or the desired unrestricted field/effectivity/Artin conclusions.

No changes to main, live assignments, specialist branches, promotion decisions or PR review status. The remaining major bottlenecks are still independent same-object positivity and genuine higher supported comparison, with full prime-contact tail and spectral/trace goals distinct.

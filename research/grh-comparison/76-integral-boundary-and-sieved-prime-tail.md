# CP-068 / CB91–92: exact integral boundary kernel and a sieve gain on the concentrated prime tail

Base CP-067, 82a53498999c366fa3b364e934fa7b5f02cd24bf. A35, C28 and E19 are pinned in CP-068. The strict-group statements concern the actual fixed E_(96/215) coefficient. The asymptotic prime statement concerns the calibrated constructed families only.

## CB91. Integral kernel of the unbounded-support precision obstruction

Use E19/RA161's countable towers C_n=H^1(G_Q,T/2^n), B_n=prod_(v in S) H^1(Q_v,T/2^n), I_n=image(C_n->B_n), and K_n=kernel(C_n->B_n). These are unrestricted finite-precision global groups; do not confuse this I_n with the earlier residual dual space. Here T=Sym^4 T_2 E(1), L=T^D, S the original seven places, and W the three scaled actual local primal rows 2 eta,4 H',4 Z' with zeros at all other original places. A208 supplies finite global representatives at every precision with four varying auxiliary primes. Thus W maps to lim I_n, and the short exact sequence of towers gives the actual connecting map
\[
 \partial: W\longrightarrow R^1\!\varprojlim K_n.
\]
We refine the exact rational kernel and finite compensation dichotomy of RA161 to an integral statement:
\[
 \ker\partial=W\cap \operatorname{loc}H^1(G_{\mathbf Q,S},T),
 \quad
 \partial(W)\simeq W/(W\cap\operatorname{loc}H^1(G_{\mathbf Q,S},T)).
\]
In particular its image is a finitely generated Z_2-module even though the unrestricted groups C_n need not be finite and the derived limit need not be finitely generated.

The key extra observation is that every compatible integral class in lim C_n is actually unramified outside S, not merely a global class with possibly infinite support. Compatible cohomology classes can be represented by compatible cocycles by correcting the next representative with a lifted degree-zero coboundary; taking the limit gives a continuous integral T-cocycle. At a good prime p!=2, inertia acts trivially on T, and the restriction of this cocycle to inertia is an equivariant homomorphism to a torsion-free Z_2-module. Wild inertia is pro-p and prime-to-2 tame factors give zero, so a possibly nonzero value is on the pro-2 tame quotient Z_2(1). Frobenius compatibility would give an eigenvector of arithmetic Frobenius of eigenvalue p in T. But its eigenvalues have complex absolute value p^3. There is no such eigenvector even rationally, so the integral inertia homomorphism is zero. This argument works at every good prime and needs no uniform bound on the supports of the finite representatives. The integral cocycle factors through G_{Q,S}. Conversely every integral fixed-S class reduces compatibly. Thus lim C_n is exactly H^1(G_{Q,S},T), by the same coefficient/cocycle argument. The exact sequence of inverse limits proves the claimed integral kernel. This is stronger than only observing that the off-S rational local cup sums vanish. No infinite summation is used.

Keep the actual fixed-S dual L. Pairing any integral global L-class with a local tuple in W factors through partial(W) by finite reciprocity, as in RA161. The rational kernel of partial on W[1/2] is exactly the annihilator of that global rational dual, by fixed-S Poitou–Tate and compactness (CB52/RA161). Thus its non-torsion part detects precisely the same actual original evaluation map, of rank at least one by A205; the quotient by the two actual marked images is nonzero if and only if the original rational two-zero detector exists. Clearing a nonzero detector integrally is possible, but the existence of this detector is not proved.

There is a useful exact finite stopping criterion in the rank-three alternative, and an improved conditional torsion bound. Write F_n^D=H^1(G_{Q,S},L/2^n) for the finite global dual groups, and R_n=image(F_n^D->F_1^D) for their residual spaces. If m>=4 is a level from which R_n is exactly the true integral residual image, then for every alpha in W annihilating the integral global dual,
\[
 \partial(\alpha)=0\quad\Longleftrightarrow\quad
 \langle\alpha,F_{m-1}^D\rangle=0\bmod2^{m-1},\qquad
 2^{m-4}\partial(\alpha)=0.
\]
For the proof take y in F_n^D, n>=m. Subtract an integral reduction with the same residual. The remaining class is the included image of a class in F_{n-1}^D by the coefficient exact sequence. No injectivity of that inclusion on H^1 is needed. The subtracted integral class pairs to zero. Iterating reduces the finite pairing to 2^(n-m+1) times a pairing at level m-1. Thus the vanishing test at that level suffices at all larger levels; at smaller levels one must also test those smaller groups, which need not be reductions of F_{m-1}^D. More precisely the stopping test is the set of pairings with **every F_i^D, 1<=i<=m-1**, and the single top-level criterion is valid only when those lower pairings follow by coefficient inclusion. They do here: inclusion from level i to m-1 multiplies the local pairing by 2^(m-1-i), so its vanishing implies vanishing at i. A208/CB76 show that W annihilates all pairings on F_3^D modulo eight. At every n with 3<=n<=m-1, reduce the pairing to that level; it is divisible by eight and killed by 2^(m-4). The same holds for n=1,2 by coefficient inclusion into F_3^D. Therefore 2^(m-4) alpha annihilates all finite dual groups. Fixed-S finite Poitou–Tate and compactness of the nonempty finite solution sets supply an actual integral fixed-support lift. The assertion follows by the integral kernel just proved.

If the actual free dual rank is three, A205 and the known upper bound dim R_8<=8 give R_8=R_infty=J_4 (dimension eight including torsion); hence m=8 works. The torsion subgroup of the derived boundary image on W is killed by **16**, rather than the coarser 128 allowance from the full degree-two torsion exponent. Testing the exact annihilator on the finite level-128 dual group then suffices for integral globalization, conditional on the rational annihilation and rank-three hypothesis. In rank two the remaining finite long factor is unresolved, so no known uniform stopping level is asserted. This bound does not determine the actual two-zero detector, its exponent, or the rank alternative. It bounds a particular finite-to-integral compensation defect on the prescribed three scaled rows.

For a direction with nonzero rational boundary, RA161 gives the lower conductor growth from pairing with an actual integral dual. CB89's Frobenius *exponent* estimate applies to each such direction, not just the one chosen row: if e(alpha)=min_y v_2(<alpha,y>)<infinity, any finite globalization at precision 2^n has some good auxiliary prime with
\[
 \log p\ge (n-e(\alpha)-7)\log 2/6 .
\]
Together with A208's O(n+1) upper bound this gives the same Theta(n) dichotomy for the full span, with a strengthened lower constant. For zero rational boundary the fixed-S integral correction is controlled as above in the rank-three alternative. No choice of varying auxiliary support supplies an integral lift outside the actual fixed-S localization image.

**Strict 714 test.** C28/AP140 has a genuine unrestricted T/32 cocycle on its finite elliptic/rational-Kummer overgroup and a relator proving failure to lift CB81's particular mod16 cocycle on that overgroup. Neither computation is a strict order-32 lift at modulus64 or a nonexistence proof on the true Galois group. The distinction matters: an actual global Bockstein lift of a fine representative may require additional radical data beyond that overgroup, and other strict short-factor corrections remain possible. AP141's exact synchronized formula
\[
 \delta_2(J_{n,m})=2^{m-1}(B_f[2^m]\cap2^{n-m}B)
\]
follows by coefficient exactness (B=H^2(G_S,L), B_f its fine kernel). Its Pontryagin dual expression uses the annihilator of the strict group S_(n-m), and applies without choosing separate local representatives. This and CB86/A205–206 isolate the next strict order-32/64 tests but do not evaluate them. We reviewed the new quotient and correction arguments; the true strict divisions remain unresolved, as does the exact integral two-zero scalar. In particular no numerical stable rank or I_6,I_7 dimension is asserted here. Do not equate the above new conditional compensation bound with a solution of those divisions.

## CB92. One more logarithmic prime-range gain by sieving the final cyclotomic factors

This is an unconditional asymptotic refinement of CB90/A209 on their calibrated positive-discounted-surplus families. No GRH or irregular-prime distribution assumption. Use the same precursor a_0<c_0 with h_0=log c_0<=8z^2, z=kappa H^(1/5)/(log H)^2, and the prescribed s and odd residue class w mod Q=2^(A+3) from CB82. The precursor is fixed before w is chosen, and all its local and real collision bounds are unchanged. Put X=H/(2^s h_0), so X>=H^(3/5-o(1)), and choose w prime in ((1-1/log H)X,X] and the prescribed class. A209's Siegel–Walfisz count supplies at least c_1 X/(Q log^2 H) candidates for all large H, with an absolute c_1>0 (the onset can be ineffective). The modulus Q is O(log H/log log H) and a power of two. Put u=2^s w, h=u h_0; both prescribed dyadic calibrations are still separately available and the positive surplus remains >>z/log z.

We show that on the selected family the full contact mass for primes z<p<=Y(h) is O(h/log log h) with
\[
             Y(h)=c_\kappa h^{3/5}(\log h)^5/\log\log h
\]
for a sufficiently small fixed positive c_kappa. This improves the logarithmic factor in CB90/A209 by another log h, using a sieve specifically on the high-order factors rather than merely their low-order mass. It is not the unrestricted prime mean.

**Uniform two-form bound on the actual short progression.** Parameterize the admissible integers w by consecutive integers t in w=w_0+Q t; their number N is asymptotic to X/(Q log H). Thus log N is comparable to log H. For any positive integer b, the number of these positions with w and b w+1 both prime is
\[
  \ll \frac{N}{(\log N)^2}\mathfrak S(b)+N^{4/5},\qquad
  \mathfrak S(b)=\prod_{\substack{\ell\mid b\\\ell>2}}\frac{\ell-1}{\ell-2},
\]
with absolute constant for the ranges below. Here is a derivation including the error and uniformity. For odd primes ell the two affine forms have nu(ell)=1 root if ell|b and 2 distinct roots otherwise (Q is a 2-power and the roots cannot coincide). For squarefree odd d use nu(d) multiplicatively; CRT counts the forbidden simultaneous divisibilities with main N nu(d)/d and error bounded by nu(d). Use the Selberg upper bound in Kedlaya, [chapter 13, Theorem 13.1](https://kskedlaya.org/ant/chap-selberg.html), with its parameter y=N^(1/5) and sieving primes up to Z=N^epsilon for fixed sufficiently small epsilon>0. Its main denominator is H_sieve=sum_{d<sqrt(y),d|P(Z)} prod_{ell|d} nu(ell)/(ell-nu(ell)). The unrestricted product is
\[
  \prod_{3\le\ell\le Z}(1-\nu(\ell)/\ell)^{-1}
   \gg (\log Z)^2/\mathfrak S(b).
\]
For b-primes the correction is precisely the reciprocal of the factor in S(b); the bound for the full nu=2 product follows from (1-2/ell)<=(1-1/ell)^2 and the harmonic-series Euler product (or Mertens). Under the normalized product measure with weights prod nu/(ell-nu), the expectation of log d is sum nu(ell) log ell/ell <=C log Z by Chebyshev and partial summation. Choose epsilon small enough that this is at most (log sqrt(y))/2. Markov leaves at least half the product in d<sqrt(y), proving the same lower bound for H_sieve. The Selberg coefficients have absolute values at most 3^omega(d) (Theorem 13.1, the bound on rho), supported in d<y. The total error is bounded by sum_{d<y}6^omega(d)<=sum_{d<y}d^(log_2 6)=O(N^((1+log_2 6)/5))=O(N^(4/5)). Both affine primes are larger than Z. This proves the claimed bound, with no restriction on the size of the odd prime divisors of b in the constants. The counting formula and its squarefree error are uniform in b and the initial residue. We use only upper-bound sieve, not a prime-pair asymptotic.

The multiplicative correction has bounded mean:
\[
  \sum_{t\le B}\mathfrak S(t)\ll B
\]
for B>=1, by expanding the product as a sum over odd squarefree divisors d with weight prod_{ell|d}1/(ell-2) and then bounding their contribution by B/d. The Euler product prod_{ell>2}(1+1/(ell(ell-2))) converges.

**Avoid all small prime cofactors in the final orders.** Let rho=log log H and J=ceil(log_2 rho). Choose B=floor(c_2 log H/2^J) for a sufficiently small positive constant c_2. Exclude every candidate prime w for which some 2^j t w+1 is prime, with max(0,s-J+1)<=j<=s and 1<=t<=B 2^(s-j). The summed upper bound is
\[
   \ll N B2^J/(\log N)^2 + B2^J N^{4/5},
\]
because S(2^j t)=S(t) and the geometric sum of the cutoffs is <=B2^J (also if s<J). By choosing c_2 small this is less than the number of candidate primes for all sufficiently large H; the error is negligible. Thus a prime w in the specified calibrated interval and residue survives. We exclude these prime forms entirely, regardless of whether they would have divided the powered difference. This preserves the precursor and both calibration options (choose a w separately for each).

For any odd p>z dividing c_0^u-a_0^u, m_p=ord_p(c_0/a_0) divides u and p-1. In the high orders m_p=2^j w, if j is among the last J factors and
p<=B(1-1/log H)H/h_0, then p=2^j t w+1 with t<=B2^(s-j), excluded. The earlier orders j<=s-J have total log contact mass <=(h_0+log2) 2^(s-J)(w-1) by CB90, hence O(h/2^J); if s<J there are no such orders. The power-of-two-only orders have mass o(h/rho), since w>=H^(3/5-o(1)); the additional LTE term v_p(u) costs at most log u. This proves full mass O(h/rho) for p up to the displayed threshold, which is at least c_kappa H^(3/5)(log H)^5/rho using h_0<=8z^2. The actual height h/H tends to 1 from below; choose c_kappa smaller so Y(h) lies inside the threshold. This proves the theorem on the actual common weight bands, pointwise in every retained weight and hence for the distinguished mean in this range. No asymptotic numerical threshold is claimed. The argument works with other slowly growing rho in the same regime; the proof above uses rho=loglog H.

Only primes above this improved range in the last factors, with potentially large repeated depth and distinguished order, remain uncontrolled; neither the sieve nor their congruence p=1 mod w gives a bound for those repeated powers. The smaller positive discounted surplus of CB87 is retained, not a fixed multiple of z. All independent determinant and abundance gates remain unchanged.

**Checks and scope.** The new checker verifies the squarefree CRT root counts for the two affine forms and the final-order totient cutoff. The singular-factor mean and the dyadic calibration inputs are justified in the proof and pinned earlier notes, not independently tested by this checker. These finite checks are not a proof of the analytic prime count; the latter follows from the named A209 Siegel–Walfisz input and the uniform Selberg estimate proved above. No actual global order-32/64 strict class or independent lower bound is computed.

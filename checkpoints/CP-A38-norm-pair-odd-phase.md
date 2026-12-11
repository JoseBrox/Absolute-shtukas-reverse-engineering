# CP-A38 — explicit norm-pair cocycle and odd-place relative carrying

**Status:** specialist checkpoint, not a promotion. Main pin be32d7edcbd2f25cb57716ab39ec9a30056c1ff1 (CP-074, A-031); predecessor CP-A37 at 1ef51766cc79dfb790588313a9d36aaabe83b3aa. C29 dd3808bca5c1599a957faa48a70c05eace8e0d20 and E20 d0506bbea3e67e9439337684bf99df2fbcb7b758 reviewed at checkpoint level. Issue #10, claim 7605890334. The central positivity gate is unchanged.

## A218. An explicit actual norm-pair cocycle, and a higher overgroup obstruction

Keep the actual E at lambda=96/215, mu=119/215, weight four, S={2,3,5,7,17,43,infinity}, L=(Sym^4 T_2 E)^*, T=L^*(1), F_n=H^1(G_S,L/2^n). A210–211 give the stable rank-two plane modulo torsion; A214 gives the shifted residual e3 chi_mu and the four Frobenius tests. It is necessary to distinguish a representative in F_4 from a reduction of F_6 or F_7. We construct the former explicitly, not the latter.

Use the actual elliptic frame at good reduction 2857 from CB93 (lambda=625 in the residue field): A8=(231,2726), B8=(262,2508), i=896. Prime-to-2857 torsion lifts uniquely in the unramified good reduction field with chosen embedding. For f0=(x²-lambda)/(2y), f1=((x-1)²-mu)/(2y), the A210 translation identities and direct evaluation give f0(A8+B4)/f0(A8)=-i and f1(B8+A4)/f1(B8)=i. These signs are exact: the ratios square to -1 and reduction is injective on fourth roots of unity. Thus the signed quartic coordinates are lambda^{-1}, mu. The A210 formulas for their exponents, in the marked elliptic matrix g=(a,b;c,d), are
\[
e_\lambda=c/2+2((a-1)/2)(1-(c/2\bmod2)),\quad
e_\mu=b/2+2((d-1)/2)(1-(b/2\bmod2))\pmod4.
\]
Let r=x(A4), s=x(B4)-1. Adjoin the genuinely nonrational conjugate pair alpha0=1-r, alpha1=1+r (norm mu). Their square roots u0=i f1(A8), u1=i f1(A8+B4) satisfy u0u1=s, since their squares multiply to mu and the checked product at 2857 is 1419=s. All these units are units away from S. The roots are therefore part of actual unramified-outside-S Kummer data, not freely assigned local signs.

Let sigma=c/2 mod2. The sign of g on the square root u_j relative to u_{j xor sigma} is the binary exponent
\[
(\det g-1)/2+(1-\epsilon)/2+(a+2jb-\epsilon)/4,\qquad
\epsilon\in\{1,-1\},\quad \epsilon\equiv a+2jb\pmod4.
\]
Indeed g(A8+jB4) has coordinates (a+2jb,c+2jd); reduction to the chosen target up to sign and rational 2-torsion translations, followed by the f1 translation identities, gives this exponent, including the action on i. This phase is essential.

For M=2^n, n>=4, use Kummer coordinates k in (Z/M)^7 for 2,lambda^{-1},mu,3,5,7,alpha0, with the final coordinate indexed by **target** rather than source. The other conjugate exponent is k2-k6 (zero-based indexing). Choose compatible roots whose product for the norm pair is the chosen root of mu, possible by the square-root product identity. Let J(g) fix the first six coordinates and, for sigma=1, replace k6 by k2-k6. Then the group law is
\[
 (g,k)(h,l)=(gh,k+\det(g)J(g)l).
\]
The overgroup consists of the CB77 elliptic matrices modulo M and all k congruent to e(g) with steps (2,4,4,1,1,1,2). Here e(g) comprises the chi2 bit from determinant modulo eight, the two quartic exponents above, three zero entries, and the target-zero square-root sign (source j=sigma). There is an actual homomorphism G_S into this overgroup; surjectivity is not asserted. All 128² mod-eight phase congruences were checked. This construction keeps conjugation of the nonrational radicals, unlike the rational-radical quotient excluded by CB95.

At M=16 put D(g)=Sym^4(g^{-1})^t. Values of the cocycle on the seven step translations are the following row vectors:
~~~
0 0 0 0 0
0 8 0 0 0
0 0 0 4 0
0 0 0 0 0
0 0 0 0 0
0 0 0 0 0
0 8 0 0 0
~~~
Values on the five section generators L(2), diag(-1,1), diag(5,1), diag(1,5), U(2), with radical coordinates e(g), are
~~~
0 0 0 0 0
0 0 0 0 0
0 4 4 0 0
0 0 0 0 0
0 0 0 1 4
~~~
Write T(k) for the corresponding step-divided translation homomorphism. For the section values B(g), start B(1)=0 and use
\[
 B(gh)=B(g)+D(g)B(h)-T(e(g)+\det(g)J(g)e(h)-e(gh)).
\]
The translation order and conjugation identities and every generator edge (2048 vertices, 10240 edges, 8193 non-tree edges) pass. Since the generators generate the finite elliptic image, this proves the cocycle identity for Y(g,k)=B(g)+T(k-e(g)). Pulling back gives an explicit global F_4 representative with residual e3 chi_mu and mod-eight pure projections (0,4chi_mu,0).

On this representative the A214 projected characters a,b_*,delta are zero and the remaining r-r0 is chi2+chi_mu. In the fixed frame the A214 norm torsor r0 for sqrt{s(1+s)} uses roots f1(B8) f0(B8) and i f1(B8) f0(B8+A4); their squares give the two conjugate radicands. Its sign can be read from b/2 modulo four and d modulo eight by
\[
r_0=\lfloor(b/2\bmod4)/2\rfloor+(1-\epsilon_d)/2+(d-\epsilon_d)/4\bmod2,\qquad \epsilon_d\equiv d\pmod4,\quad\epsilon_d=\pm1 .
\]
This follows from the same translation identities, now interchanging the marked points; the formula and projections are checked by the finite cocycle calculation. For the four good primes 1667,1171,1997,137 the projection values in A214's order are **(0,1,0,0)**: chi_mu vanishes there; at 1171 both conjugate radicands s(1+s) are squares (s=402,769), whereas chi2=1. Hence both A214 parity expressions are zero for this explicit finite representative. This is not a determination of the stable digits b,d: F_6 (respectively F_7) is required for canonicity.

At moduli 32 and 64 we also impose necessary order and conjugation relations and residual/pure congruences on 60 generator coordinates. For the elliptic normal word use the lower-unipotent, diagonal, upper-unipotent decomposition (a odd, det(g)/a in 1+4Z/M); compare reversed pairs of generator powers and generator orders with the normal word and the corresponding radical translation. Every equation is necessary for an overgroup cocycle; no sufficiency of this list of relators is needed for the negative test. Exact modular elimination yields contradictions 0=16 mod32 (1761 rows, rank60) and 0=32 mod64 (6045 rows, rank60). This excludes the specified norm-pair overgroups at these precisions, **not** cocycles on the actual Galois image or larger radical extensions. A210's existence theorem for genuine stable classes is unaffected. No F_6 or F_7 representative is constructed.

Reproduction: node computations/A38/check_norm_pair_cocycle.js. The finite-group witness, elliptic good-reduction sign checks, phase congruences and necessary-relation negative tests were executed. An actual higher splitting-field computation was not done.

## A219. Off-coefficient-prime actual phase and minimal carrying

Complement the p=ell compression in main AKS23 (CP-074), now at coefficient ell=2, odd p in {3,5,7,17,43}. Use the original local Tate half-nomes t_*,t0,t1 at the three marked endpoints, x_*=x, x0=x^p, x1=1-(1-x)^p. The original chosen x=a/c at these p is as in AKS22. Their valuations are (1,p,2) and t_i/(x_i/16) is a principal unit, by the Tate lambda series. Write q_i=t_i², B=Z2(1). Since the principal units are uniquely 2-divisible,
\[
H^1(Q_p,Z_2(1))=Z_2\oplus C_{2^{v_2(p-1)}}.
\]
The valuation relation q0/q_*^p has trivial Kummer class: its residue unit is 16^{2(p-1)}=1. The valuation-zero unit q1/q_*² has residue (16p/x)^2. The residues of 16p/x at the five primes in order are 1,2,1,13,32. Their squares have 2-primary order 1,2,1,2,1. Thus the second relation has **nontrivial order-two phase at 5 and 17**, even after passage to squared periods.

Put m=2 at these two primes and 1 elsewhere. For the joint rank-four extension H with common bottom B and three tops indexed *,0,1, the actual kernel of the top-to-Kummer map is
\[
Z_2(e_0-p e_*)+Z_2\,m(e_1-2e_*).
\]
At m=2 this is not saturated. Push out B into B'=B/m; in coordinates the old bottom maps to m times the new generator. Multiplication by m kills the torsion relation and is minimal among bottom enlargements for that purpose. The primitive saturated relation lattice now has unique invariant lifts, since H^0(Q_p,Z2(1))=0. Quotient by these lifts to obtain a rank-two Tate extension. In appropriate top lifts its maps from the three original extensions are, with common old bottom going to mB',
\[
X_*\mapsto X,\quad X_0\mapsto pX,\quad X_1\mapsto 2X+(m-1)B'.
\]
For the last map the phase requires an odd coefficient of B' when m=2: a zero or even coefficient would trivialize the original order-two class. Shifts of the original lift by integral old bottoms permit normalization to 1. This gives actual equivariant maps, with all three original endpoints retained. It is not a global identification of the theta or supported log-prismatic coefficient.

Let U be the three Sym^k H_i(1) with common bottom identified (rank 3k+1), W the carried Sym^k of the rank-two extension (rank k+1). The induced P:U→W has primitive kernel K of rank 2k and finite cokernel. At m=1 the root already fills W. At m=2 put Y=2X+B'. The two sublattices supplied by root and second lift have simultaneous bases (X,2Y) and (Y,4X), and lift0 supplies the same lattice as the root (p odd). Hence the image exponents in X^j Y^{k-j} are min(k-j,2j). For n=floor(k/3) their sum is n(n+1)+(k-n-1)(k-n)/2. At k=4 the exponents are (0,0,1,2,2), total 5. The bottom map has its inherited factor m^k; no zero-cost carrying is asserted.

The free top-coordinate lattice of the kernel satisfies a+p^k b+2^k c=0. At m=2 the additional integral restriction is c in 2^{ceil(k/3)}Z2, with b arbitrary. Indeed in the second basis Y^{k-j}(4X)^j intersection with the root image requires coefficient divisibility by 2^{max(k-3j,0)}. Its top image has order at least j+max(k-3j,0), with minimum ceil(k/3); a coefficient attaining the minimum proves equality. At m=1 there is no further restriction. In particular at weight four the primitive rational relation is not the complete integral lattice.

Rationally the filtration has positive Tate twists, with two top Tate(1) directions on K. H^0(K)=0, H^2(K) has dimension two by duality (the only trivial dual quotients are supplied by the top), and H^1(K) has dimension two by the local Euler characteristic away from ell. Analogously H^1(U),H^1(W) have dimensions 3,1. The root valuation gives surjectivity rationally. The relation space is exactly the two-dimensional H^1(K) image, and its dual annihilator has codimension two. This carries the actual local nonabelian Tate/Kummer phase but neither proves the compatibility of both marked cups nor gives the supported FW–Nygaard comparison. It cannot replace the p=ell local theorem or compute the bit at 3.

## A220. Integral local cohomological determinant calibration

The actual tame cohomological calculation for A219 can be made without replacing torsion by rational vector spaces. With arithmetic F fixing the root half-nome roots and normalized tame generator I, the toric generator transforms by p under F; I fixes it. The original top shears for I are 2,2p,4; for F they are 0,0,(p-1)(m-1)/m. The carried shears are 2m and 0. With n=(1,p,2), a=(0,0,m-1), the three linear maps X_i→n_i X+a_i B', B_i→mB' commute with these generators; take symmetric powers and the common Tate twist.

For local 1-cochains with entries (F,I) the exact tame relation is
\[
R=(1-I^p,\ F-\sum_{j=0}^{p-1}I^j).
\]
Degree-zero differential is (F-1,I-1)^t. This is the ordinary local tame group calculation (CB73/A173; wild and prime-to-two inertia contribute no 2-primary cohomology). H^1 torsion lengths are given by the nonzero Smith exponents of d0, H^2 torsion by those of R. For the latter, the sum of powers of I is invertible over Z2 and the cokernel agrees with that obtained from the inertia coinvariants and F-p; this is also the tame Hochschild–Serre calculation. For an integer relation matrix R of rational rank r, append l independent free functionals on its kernel. The difference of the summed Smith exponents at ranks r+l and r is the index length of the functional image of ker R in Z2^l: the rational stacked image is im R_Q ⊕ Q^l, and projection to the first factor gives the asserted saturation exact sequence.

At weight four the free top lattice of H^1(U) is Z2³ and that of H^1(W) is Z2, with surjective forward valuation map. For H^1(K), impose both P F-value=P I-value=0 in addition to the tame relation. Appending the two lift-top inertia evaluations gives exact index length 2 at p5,17 and 0 elsewhere. Thus the H^1(K) free image inside the free kernel of forward valuation has index 4 at 5,17 and 1 elsewhere (first projection primitive). This is an integral cohomological relation cost, not just a coefficient index. The checked torsion lengths, in order (U H^1,U H^2,W H^1,W H^2), are
~~~
3   (20,11,5,4)
5   (27,17,10,8)
7   (22,11,5,4)
17  (38,22,15,11)
43  (20,11,5,4)
~~~
The checker verifies equivariance, relation complexes, Smith exponents and the functional-index calculations at k=2,4,6,8 on all five places. It uses exact BigInt modular Smith elimination mod 2^24, with the rational ranks independently fixed by the filtration and local Euler characteristic; all nonzero pivots occur below precision. In particular the 20 cases were executed, not extrapolated. Reproduction: node computations/A38/check_odd_phase_compression.js.

This is a candidate determinant calibration on the original local coupled endpoints, complementary to A216 and AKS23. Coefficient quotient and cohomological kernel lengths are linked by exact triangles, not independent losses to be added indiscriminately. The signed Euler torsion determinant on these local lattices does not give an independently metrized global real determinant; the central same-object lower bound and both marked supported cup maps remain unresolved.

## A221. One exponent for joint factor-and-scale truncation

On the separate CB92/94/96–A217 calibrated family (not the original AP129 witnesses), retain the surviving set of prime exponents w after CB94; its cardinality is bounded below by cN/log H. Write h=u h0, u=2^s w, h0<=8 kappa² H^(2/5)/(log H)^4, rho=log log H, J=ceil(log2 rho). On a last factor i=s-j, the mean number of possible prime forms p=1+2^jtw up to Y is O(Y h0 2^i/(H log H)) by the uniform upper-bound sieve and the mean of its singular factors (CB92/94; Y polynomial in H). This bound is zero when the multiplier cutoff is below one. It holds for a single fixed surviving pool; no simultaneous prime-pair asymptotic is needed.

Fix an A217 anchor scale Y0 and fixed polynomial upper exponent Gamma. Partition the polynomial range H^(3/5)/2<=p<=H^Gamma into dyadic bins with upper endpoints Y_nu=2^nu Y0 (including partial boundary bins). Set
\[
D_{i,\nu}=\left\lfloor \frac{H^2}{h_0 Y_\nu \rho\,2^i(i+1)^2(|\nu|+1)^2}\right\rfloor.
\]
For each bin the mean truncated contact times log p is at most O(H/[rho(i+1)^2(|nu|+1)^2]), by multiplying the prime-form mean by D and the upper bound O(log H) on log p. Sum the two convergent allocations. Earlier factors and w-free orders retain their previous O(H/rho) budget. Add the A217 fixed-anchor truncated sum, whose expected bound is also O(H/rho), or take the larger depth on the overlap. Markov's inequality now yields a **positive fraction** of the surviving candidate pool meeting all these aggregate bounds simultaneously, with both calibrations retained separately and the original positive surplus. A bin with D=0 gives no useful truncation. This is an unconditional joint, weight-independent bound, not an unrestricted high-order estimate beyond these depths.

For the remaining tail on that pool, write M for the number of selected w. Suppose the already retained weight sets W_w have size >=cL in the stipulated common band. Each remaining prime with precursor order 2^j w identifies at most one w, because its order for the fixed precursor is independent of the selected exponent. Let E be the number of exceptional (p,k) incidences over this pool, counted with weight 2^{-i(p)} on the last factors; include only the actual remaining depth/order pairs (and, above the polynomial range, all remaining high-order pairs if necessary). The cyclotomic contact cap d_p log p<=C2^{-i}H, from the degree of the order factor, yields
\[
\frac1M\sum_w\frac1{|W_w|}\sum_{k\in W_w}\mathrm{remaining\ tail}(w,k)
\ \le\ C H E/(M L).
\]
Thus E=o(ML) would give one calibrated exponent with o(h) per-weight tail and, by Markov, a density-one subfamily within its retained weight set. Conversely a uniform linear mean obstruction on the entire pool forces E>=c' ML. No asymptotic scarcity of these actual Bernoulli/order incidences has been proved; the bound is a precise conditional target, not a resolution of the residual tail. It does not bound the sum over growing rank. AP147's finite-window algorithm is compatible as a test but not an asymptotic input.

## Next priorities

1. Highest: lift the explicit actual F_4 witness (or a corrected one) through the genuine global coefficient exact sequences to F_6/F_7, or construct further nonabelian radical data; the displayed finite zero parities do not settle the stable scalar, much less exact vanishing of b.
2. Use the actual odd-place phase/relative kernel and the p=ell AKS23 interface in the original supported comparison, with both endpoints, both cups, primitive residual and all finite costs.
3. Prove the remaining weighted exceptional-incidence bound or a stronger independent high-order estimate, preserving the calibrated common band and abundance.
4. Construct the independently metrized determinant on the same global object. Do not equate signed local torsion cancellation with the desired real positivity.

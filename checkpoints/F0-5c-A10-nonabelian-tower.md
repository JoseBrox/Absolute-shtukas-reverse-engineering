# F0.5c-A10 — Compatible nonabelian Kummer towers, actual q-Witt descent, and quantum addition

**Track:** F0.5c-A, now prioritized for genuinely coupled comparisons. Continues [A9](F0-5c-A9-steinberg-extension.md), base 2c6cc904cc1a1e14cf8663678a0c8481b5d107e6. **Status:** explicit compatible Heisenberg towers over the cyclotomic bases and over Q; geometric identification of the class-two covers; an actual relative étale q-Witt comparison away from the auxiliary prime and exact wild central-commutator rank/index accounting at all q-Witt depths; controlled central pairings and a canonical quantum-addition projection with a proved linear-loss obstruction. The required arithmetic Higgs comparison and subpower transverse norm estimate remain OPEN. No proof of GP/abc. Route C remains independent.

The norm construction at the first prime level is classical (Mináč–Tân, cited in A9). Our tower calculations extend the particular norm-witness model of A9; the geometric class-two fundamental group of the three-punctured line and its Tate weights are established objects. We distinguish these known structures from their explicit local arithmetic budgets in this checkpoint.

## A47. A compatible global tower through every auxiliary prime power

Let a,b,c be positive primitive integers, a+b=c>2, u=a/c, v=b/c, h=log c. Choose two primes in the supports of two distinct nontrivial entries of the triple, with respective positive exponents k_1,k_2. Their valuation rows for (u,v) have nonparallel directions among (1,0),(0,1),(-1,-1). Choose a prime ell>=5 distinct from both selected primes and not dividing k_1 k_2. This is possible with ell=O(sqrt(1+h)) uniformly: take D>=5 with D²>h/log2; choose five distinct primes in the successive Bertrand intervals (2^j D,2^(j+1)D), j=0,...,4. Each exponent can be divisible by at most one candidate, and at most two candidates are the selected primes. The extra exclusion of the selected primes, compared with A44, is necessary for independence throughout the cyclotomic tower.

For n=ell^r, r>=1, put F_n=Q(zeta_n) with compatible primitive roots. Choose compatible roots x_n^n=u, y_n^n=v. Define
$$f_{n,i}=1-\zeta_n^i x_n,\quad
\omega_n=\prod_{i=0}^{n-1}f_{n,i}^{i},\quad
z_n^n=\omega_n,\quad
E_n=F_n(x_n,y_n),\quad L_n=E_n(z_n).$$
The selected primes are unramified in all F_n. Their two valuation rows have determinant prime to ell, hence invertible mod n. Therefore a relation u^i v^j in F_n^{*n} implies i=j=0 mod n, and Kummer theory gives [E_n:F_n]=n². No unproved independence hypothesis is required.

The identities
$$\prod_i f_{n,i}=v,\qquad
\omega_n(\zeta_n x_n)/\omega_n(x_n)=f_{n,0}^n/v$$
give actual lifts S,T,Z of the two Kummer automorphisms and the central action:
$$S(x,y,z)=(\zeta x,y,f_0 z/y),\quad
T(x,y,z)=(x,\zeta y,z),\quad Z(x,y,z)=(x,y,\zeta z).$$

**Theorem A47.** These fields can be chosen nested and their Galois groups over F_n are U_3(Z/n). The restriction maps from level N=ell n, after allowing the corresponding cyclotomic base, are the usual reduction of the three unitriangular entries. Moreover L_n/Q is Galois and
$$\operatorname{Gal}(L_n/\mathbb Q)\simeq U_3(\mathbb Z/n)\rtimes(\mathbb Z/n)^\times,$$
where k acts on the two noncentral entries by k and on the central entry by k². The action and splitting are compatible with all the restriction maps.

**Proof of degree.** If the degree of E_n(z_n)/E_n were d<n, then d divides n and z_n^d would lie in E_n (Kummer cyclic subgroup). The commuting automorphisms of E_n would take z_n^d respectively to an nth-root-of-unity multiple of (f_0/y)^d z_n^d and to an nth-root-of-unity multiple of z_n^d. Commuting them forces zeta_n^d=1, impossible. Thus the degree is n, the displayed lifts have order n and satisfy ST=ZTS with Z central, and give all n³ automorphisms.

**Transition.** With N=ell n and compatible x_n=x_N^ell, y_n=y_N^ell, the actual norm identity gives
$$f_{n,i}=\prod_{j=0}^{\ell-1} f_{N,i+jn}.$$
Put D=\prod_{i,j}f_{N,i+jn}^j. Then omega_N=omega_n D^n. Choose the root z_N so that
$$\boxed{z_n=z_N^\ell/D.}$$
This is possible since changing z_N by zeta_N changes the right side by zeta_n. Applying S_N to D gives S_N(D)/D=f_{N,0}^ell/f_{n,0}, by shifting the cyclic weights; thus S_N(z_n)=f_{n,0}z_n/y_n. T_N fixes D and z_N; Z_N multiplies z_n by zeta_n. This proves generator compatibility, not just equality of field degrees.

**Cyclotomic descent.** For k a unit mod n write d for its inverse mod n and [i]_n for the least nonnegative representative. Extend zeta→zeta^k fixing x,y by
$$\boxed{\theta(k)(z)=z^d\prod_{i=0}^{n-1}f_i^{([di]_n-di)/n}.}$$
Its nth power is theta(k)(omega_n) by reindexing. The formula is independent of the integer representative of d, using z^n=omega_n. Substituting twice and collecting exponents proves theta(k)theta(l)=theta(kl): at f_i the two reindexing corrections telescope to the correction for the product of inverse exponents, with the difference of inverse representatives canceled by z^n. Thus these are automorphisms splitting the cyclotomic quotient. The same exponent identity yields
$$\theta(k)S\theta(k)^{-1}=S^k,\quad
\theta(k)T\theta(k)^{-1}=T^k,\quad
\theta(k)Z\theta(k)^{-1}=Z^{k^2}.$$
For the first equality, writing kd=1+nt, compare the two images of z. The exponent in S^k(theta(k)(z))/theta(k)(z) is that of f_0(\prod f_i)^t/y^{kd}=f_0/y. The other equalities follow directly from the displayed formulas. The resulting group has order phi(n)n³, the full degree over Q.

For compatibility of theta at N, insert z_N^ell/D. At an index i+jn the correction exponent simplifies to ([di]_n-di)/n, independent of j: explicitly it is
$$d j+([d(i+jn)]_N-d(i+jn))/n-\lfloor[d(i+jn)]_N/n\rfloor.$$
The expression reduces to the required exponent. This proves the claimed compatibility. ∎

In particular there is a continuous representation on a fixed rank-three Z_ell lattice (not just a disjoint sequence of fields)
$$\rho(g)=
\begin{pmatrix}1&A(g)&C(g)\\0&1&B(g)\\0&0&1\end{pmatrix}
\operatorname{diag}(\chi_\ell(g)^2,\chi_\ell(g),1),$$
where chi_ell is the cyclotomic character, A,B are the Kummer cochains of u,v, and the central cochain satisfies the twisted equation
$$\delta C(g,g')=-A(g)\chi_\ell(g)B(g').$$
This follows by multiplication at every n and inverse limit. Thus C is an actual compatible integral null-homotopy of the cup product with the usual Tate twists, relative to the chosen roots. We use **cyclotomic weights** 1 and 2, i.e. Z_ell(1) and Z_ell(2); these are Hodge weights -2 and -4 in the usual cohomological convention, not Hodge weights 1 and 2.

## A48. Exact geometric identification and the boundary of the Habiro comparison

The same construction with u=lambda, v=1-lambda over the function field F_n(lambda) gives a finite étale cover of U=P¹ minus {0,1,infinity}, even over O_{F_n}[1/ell]: x,y and every f_i are units since their product is v, and all defining root derivatives are units when n is inverted. Over the algebraic closure, independence of u,v follows from their boundary valuations and the degree proof A47 applies. Over C the fundamental group of U is free on two loops. Its maximal quotient of nilpotency class at most two and exponent dividing n is U_3(Z/n) for odd n: collect words in the two generators and their central commutator to get at most n³ elements, and the unitriangular group realizes exactly that order and exponent. The finite cover above has that group, so realizes this characteristic quotient (use the usual Riemann existence/étale comparison for complex curves). Near the tangent basepoint lambda=0 with unit tangent choose x=lambda^(1/n), and y,z with constant term one, given by binomial expansions in x. The cyclotomic action on these formal Puiseux branches is exactly theta(k) from A47, by the root formula and its constant term. This gives the tangential splitting. Specialization at u=a/c is therefore an explicit depth-two nonabelian Kummer torsor of U with this normalization. This geometric identification is not an assertion of an integral comparison between all the arithmetic realizations.

The de Rham test connection of C's AP5/AP6 is the familiar triangular log/dilog connection with the same two noncommuting geometric residue directions. The new [C02 checkpoint](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/913aea79be53b53a459a214455b814942051a517/checkpoints/F0-5c-C02-period-transport.md) supplies useful independent local Frobenius transports (normalized by the diagonal modification (1,p,p²)); their raw inverse cost must not be dropped. Nonabelian Kummer/de Rham comparison is an established subject, e.g. L. A. Betts, *Local constancy of pro-unipotent Kummer maps*, Proc. LMS 127 (2023), 836–888, [arXiv:2203.03701](https://arxiv.org/abs/2203.03701), §5. We do not invoke a quantitative integral or tangential comparison theorem here; its precise compatibility with our lattices remains to be proved.

**Concrete cyclic dilogarithm connection.** The central generator has a known interpretation:
$$d_n^*(x)=(1-x^n)^{(n-1)/(2n)}
\prod_{i=1}^{n-1}(1-\zeta_n^i x)^{-i/n}
=y_n^{(n-1)/2}/z_n$$
with the specified coherent roots. This is the cyclic dilogarithm normalization (Ip–Yamazaki, *Quantum Dilogarithm Identities at Root of Unity*, IMRN 2016, 669–695, [arXiv:1412.5777](https://arxiv.org/pdf/1412.5777), §3, footnote to Definition 3.3, equation (53), PDF p.10 checked). In particular A47 is a concrete compatible arithmetic root model for these cyclic factors. No pentagon identity is invoked without its branch/phase data; Ishibashi's 2026 correction [arXiv:2610.23572](https://arxiv.org/abs/2610.23572) explicitly warns of such phases.

There is a decisive limit to identifying this with the known K3-graded Habiro lines. Garoufalidis–Scholze–Wheeler–Zagier, *The Habiro ring of a number field*, August 13, 2025 version, [PDF](https://people.mpim-bonn.mpg.de/stavros/publications/habiro-ring-number-field.pdf), pp.8–9, equations (16)–(18), use a Bloch class with vanishing sum of x wedge (1−x) in the exterior square (rationally). Our single symbol [u] does NOT satisfy that condition. The two chosen valuation rows give a nonzero determinant on u wedge v, even after tensoring with Q. Vanishing of the Milnor K2 Steinberg symbol is different. The central cochain C is not a Galois 1-cocycle in Z_ell(2); its differential is the cup product. Thus it is not the étale regulator of an ordinary Bloch-group class by that theorem. A relative or coupled extension of those constructions, retaining the nonzero boundary, is a plausible research direction, not a result imported from the Habiro paper.

## A49. Ramification and explicit wild splitting regimes

At p≠ell dividing abc to depth k, the index of E_n/F_n is e=n/gcd(n,k) (only one valuation direction is nonintegral; unit radicals are unramified). At p|a all f_i are units, at p|b exactly one has valuation ek, and at p|c they all have valuation -ek/n in the integer valuation of E_n. Hence ord(omega_n) is respectively 0, i ek or -ek(n-1)/2, always a multiple of n. Good primes have all factors units. The central extension L_n/E_n is therefore unramified at every p≠ell, since after division by a local nth power a root of a unit is finite étale. Its extra normalized discriminant satisfies
$$0\le d_{L_n}-d_{E_n}\le \log n+\log\ell.$$
Here d means absolute log discriminant divided by degree; apply the local different bound delta/e'<=1-1/e'+ord(n) in the central degree-n step at ell and transitivity, exactly as A45. The reduced support cannot increase on degree normalization. In particular no new tame contribution is spent at ANY depth r. The bound is for each finite level; the discriminant need not stay bounded as r tends to infinity.

There are also actual wild splitting regimes. Use v_ell(ell)=1 on the algebraic closure, with exp and log inverse on v>1/(ell-1). A unit in 1+m with v(unit-1)>r+1/(ell-1) has an nth root in the same complete field, by dividing its log by ell^r. If ell divides a to depth k and k/n>r+1/(ell-1), every f_i differs from 1 by that much and the central extension splits locally. If ell divides c under the same depth hypothesis, remove the leading nth power \prod(-zeta^i x)^i from omega_n: both the x exponent sum and the zeta phase are multiples of n, using ell>=5. The remaining factors 1-zeta^(-i)/x satisfy the same unit criterion, so it splits there too.

If ell divides b to depth k>2r+2/(ell-1), choose the root x of 1-v near 1 by exp(log(1-v)/n). It has v_ell(x-1)=k-r. For i≠0, each quotient (1-zeta^i x)/(1-zeta^i) differs from 1 by valuation at least k-r-1/(ell-1)>r+1/(ell-1). The reference product \prod_{i=1}^{n-1}(1-zeta^i)^i is itself an nth power in F_n: pair i,n-i, obtaining f_i(1)^n times (-zeta^(-i))^(n-i); the total zeta exponent mod n is the sum of squares up to (n-1)/2, equal to n(n²-1)/24 and divisible by n since n is coprime to 6. The sign is an nth power since n is odd. This proves central splitting at that wild boundary as well. Other choices of x change the radicand by an nth power over E_n by the shift formula. These are sufficient splitting conditions, not a complete wild Kummer ramification classification.

## A50. Actual q-Witt comparison of the nonabelian central extension

Fix n and a rational prime p. Write C_E=O_{E_n} tensor Z_p, C_L=O_{L_n} tensor Z_p, products of local integer rings, and W_k(C)=q-W_{p^k}(C), R_k=Z_p[q]/(q^{p^k}-1). Use the actual absolute q-Witt rings with their ghost embeddings into the product D_i(C)=C tensor Z_p[zeta_{p^i}], i=0,...,k, and the graph/Tor descriptions HQ1–2 of [Chapter 47](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e14092532acc2b4c5f191c788b02c1c349fdbfa8/manuscript/47-higher-ramified-qwitt.md). The coefficient automorphisms S,T,Z act on these rings and commute with the q-Witt transitions by functoriality. The central group J=<Z> has order n.

**Invariant theorem at all primes.** W_k(C_L)^J=W_k(C_E), including p=ell. Indeed in the top ghost D_k invariants are D_k(C_E), since the cyclotomic polynomial quotient is free over Z_p and C_L^J=C_E. Lift an invariant top value to W_k(C_E) by surjectivity of the top ghost. Subtract it; the difference is V_p of a uniquely determined invariant at level k-1 by the exact sequence and injectivity of V_p. Induct. This also proves saturation over Z_p. The ordinary group-sum trace is onto after inverting n, has cokernel killed by n at p=ell, and commutes with the Frobenius maps; positive-degree finite-group cohomology is killed by n by the transfer identity. No vanishing of wild invariants after reduction mod p is asserted.

**Étale relative descent at p≠ell.** Since C_L/C_E is finite étale of constant rank n by A49, Wagner, *q-Witt vectors and q-Hodge complexes*, October 8, 2025, Proposition 2.48 and Corollary 2.51 (PDF pp.32,34 checked), apply with base Lambda-ring Z. Hence W_k(C_L) is finite étale over W_k(C_E) and the relative Frobenius and each ghost square are actual base-change squares. Finiteness follows also from finite Z_p rank; the étale rank is n on each component since every idempotent component of the Z_p-free order meets its generic fiber. The central torsor property holds on the generic fiber and hence on the finite étale cover: the usual torsor morphism is a map between finite étale objects of equal rank, and is an isomorphism on every connected component by the generic fiber check. Thus this is a genuine torsor over the ramified graph order, not a claim that the graph order itself is finite étale over R_k.

For either cyclic specialization B=R_{k-1} or R_k/(Phi_{p^k}), relative flatness and the periodic resolution of HQ2 give the exact base change
$$\operatorname{Tor}_j^{R_k}(W_k(C_L),B)=
 W_k(C_L)\otimes_{W_k(C_E)}\operatorname{Tor}_j^{R_k}(W_k(C_E),B).$$
This holds also for the degree-zero fibers. In particular the length of every positive Tor group is multiplied by n; its length divided by the full coefficient-ghost rank is unchanged. The projection index of the whole graph order in its ghost product, normalized by rank, is (1-p^(-k))/(p-1) times log p by HQ1, and is unchanged at ALL primes under the central extension. The relative étale assertion also applies at p=ell in the explicit local splitting regimes of A49, factor by factor.

**Wild correction not discarded.** In general at ell the graph is not flat over R_k. HQ2 identifies its actual positive Tor groups with the kernel and additive cokernel of gamma_k, not with ordinary residue Frobenius at higher k. Each group is killed by ell and has normalized log order at most log(ell)/ell (dimensions at most rank(C)ell^(k-1), divided by full rank(C)ell^k). This bound is per stage and degree, not a summability theorem for infinitely many stages. At k=1 the fraction relative to rank(C) is exactly 1-ceil(e/ell)/e for the common absolute ramification index e at ell. For r>=2, e is already divisible by ell in F_n, so it is 1-1/ell for both E_n and L_n, regardless of the central ramification. At r=1, if e_E=ell-1 and e_L=ell(ell-1), the increase relative to rank(C) is exactly 1/[ell(ell-1)]; otherwise it is zero (including if e_E is already divisible by ell). This is an exact first-stage comparison, not a formula for the higher gamma ranks.

## A51. The central commutator on the actual q-Witt eigenlattice

On W_k(C_L) let theta_k be the multiplicative Teichmüller lift of zeta_n, from the coefficient subring; its i-th ghost is zeta_n^(p^(k-i)). Define the actual saturated Z_p-lattice
$$P_k=\{w\in W_k(C_L):Z(w)=\theta_k w\}.$$
In the generic ghost product it is the product of the indicated central eigenspaces; each is rank one over the corresponding E_n ghost algebra (the cyclic extension is a regular representation, also after local splitting). Thus rank_Zp P_k=[E_n:Q]p^k. Its generic description is valid because the actual order has full rank in the ghost product and the lattice is the kernel of the difference of two integral operators. S,T preserve it and commute with multiplication by theta_k. The actual commutator difference satisfies
$$D_k:=ST-TS=(\theta_k-1)TS\quad\text{on }P_k.$$
At p≠ell the factor theta_k−1 is a unit of W_k(C_E): each ghost is a primitive n-th root minus 1, invertible at p, and its inverse belongs to the order, for example use the polynomial relation Phi_n(theta_k)=0 whose value at 1 is ell, a unit at p. The divided commutator is exactly TS, an integral automorphism. At p=ell division by theta_k−1 may NOT be possible on all ghosts.

**Theorem A51 (exact central information loss).** At p=ell write n=ell^r. The kernel of D_k is saturated, and its fraction of the full rank of P_k is zero if k<r and exactly 1/n if k>=r. On P_k/ker D_k the induced endomorphism is injective with finite cokernel. Its logarithmic index divided by the ORIGINAL rank of P_k is exactly
$$\boxed{\log\ell\begin{cases}
k/n+1/\varphi(n),& k<r,\\
r/n,& k\ge r.
\end{cases}}$$
This is an index on the specified quotient, not a claim about the full torsion cokernel before quotienting.

**Proof.** In ghost i the multiplier is zeta_n^(ell^(k-i))-1, and vanishes exactly for k-i>=r. The ghost dimension is [E_n:Q]phi(ell^i), with phi(1)=1. Summing the zero ghosts gives [E_n:Q]ell^(k-r) if k>=r. In the nonzero ghosts the p-normalized valuation of the multiplier is 1/phi(ell^(r-k+i)), from the ordinary cyclotomic norm formula. TS is an integral automorphism of the actual lattice and the kernel, with determinant a unit on the quotient. The length of the finite cokernel of the injective multiplier on that quotient is the valuation of its generic determinant, independent of the chosen full quotient lattice. Divide the weighted ghost sum by p^k. For i>=1 every nonzero term contributes 1/n, and for i=0 (only when k<r) the contribution is 1/phi(n). This proves the formula. ∎

The actual Frobenius W_k→W_{k-1} sends theta_k to theta_{k-1}^p, so the central eigencondition maps to the raised eigencondition, not to an unchanged primitive eigenlabel. This gives a precise example in the present nonabelian tower where a formally normalized commutator loses rank at wild overlaps. The index estimate is independent of h. It is not a bound for the inverse operator on the full lattice, or a mechanism making torsion classes nonzero after rationalization.

## A52. Independently bounded central operations and a quantum-addition obstruction

The Lie algebra of the class-two group over Z_ell has a genuine filtered weight-raising bracket: on associated graded, the bracket is the determinant pairing
$$\wedge^2(\mathbb Z_\ell(1)\oplus\mathbb Z_\ell(1))\ \xrightarrow{\sim}\ \mathbb Z_\ell(2).$$
This is integral and equivariant under the cyclotomic action in A47. Its coordinate norm as a map on exterior powers of the standard lattices is one. Those are NOT independently constructed global arithmetic metrics on an absolute Tate object.

There is a nonzero norm-controlled central pairing on the actual finite field lattices. Use M_L=the ordinary codifferent of L_n/F_n with the fixed RMS metric, B_L=O_{L_n}, degree N=n³. For any nontrivial central character j take the saturated lines of eigenspaces over F_n (dimension n² each) M_j and B_{-j}. The normalized commutator (ST-TS)/(zeta_n^j-1) on M_j is exactly TS, an integral isometry, even at ell because this equality holds on the actual field eigenspace. Define
$$\beta_j(w,b)=\operatorname{Tr}_{L_n/F_n}(b\,TS(w)).$$
It is integral by trace duality, nonzero by the nondegenerate pairing between opposite character spaces, and has independent Archimedean norm at most N in the fixed RMS metrics by Cauchy–Schwarz. This is a genuine central-sensitive pairing (the divided commutator is undefined on the trivial character as a division), but the output cancels the two central weights. Direct trace of one nontrivial central eigenspace is zero. Composing with an arbitrary map into T_F again retains the unknown transverse degree. This does not constitute a weight-changing arithmetic comparison to T_F.

A more geometric attempt uses the cyclic dilogarithm from A48 rather than selecting arbitrary character coefficients. On K=F_n(x_n), let X be multiplication by x and S_0 the automorphism x→zeta x. Put
$$Y=(1-X)S_0,\qquad P=X+Y=S_0+X(1-S_0).$$
These are actual noncommutative operators:
$$X^n=u,\quad Y^n=v,\quad YX=\zeta XY,\quad P^n=1.$$
For Y use the norm identity. For P, in the basis e_i=x^i the matrix is triangular if ordered e_1,...,e_{n-1},e_0, with distinct diagonal entries zeta^i (the e_0 off-diagonal coefficient is zero); hence P^n=1. The relation is exact, not just a small additive defect. On L_n the cyclic factor gives the actual intertwiner Y=y z^{-1} S z as operators on coefficients, with multiplication by z understood. This follows from S(z)/z=f_0/y. It is a concrete quantum torus realization of the additive relation. At infinity ||X||<=1, ||Y||<=2 and ||P||<=3 in the fixed RMS norm. Finite pole losses must still be paid.

The eigenprojection of P for eigenvalue 1 is canonical: P_1=(1/n)sum_{i=0}^{n-1}P^i, with image F_n times 1. Its scalar functional lambda in the basis e_i has lambda(1)=1 and lambda(x^i)=u for 1<=i<n. Indeed lambda P=lambda imposes equal successive values for i>=1, and lambda(x^n)=u. Thus by trace orthogonality
$$\lambda(w)=\operatorname{Tr}_{K/F_n}(g w),\qquad
g=\frac{1+x+\cdots+x^{n-1}}n=\frac{v}{n(1-x)}.$$
This is an actual rank-one canonical operation exploiting quantum addition, with lambda norm between 1 and sqrt(n) at infinity: its dual RMS norm is n||g||, and the monomial norms are u^(i/n), mutually orthogonal.

**Obstruction.** Its total log norm from the actual codifferent M_K to O_{F_n} with ordinary scalar metrics is at least (1-1/n)h. At any finite v, the finite operator norm is determined by the content of g in the integral closure B_K by exact trace duality (TN2). Since Tr(g)=1, that content exponent is <=0 everywhere. At every v over p|c, x has negative valuation and the highest monomial uniquely dominates, giving normalized base valuation of g exactly -ord_v(n)-(n-1)ord_v(c)/n in every factor. Rounding down only increases its finite norm loss. Summing over these primes and dividing by [F_n:Q] gives at least (1-1/n)h, with no negative finite terms elsewhere, and the infinite norms are >=1. This bound is independent of the tuple quality. Rescaling lambda by a rational scalar does not change the total signed log norm. Composing with multiplication by a frame of the actual transverse line adds minus its normalized degree; it does not remove this extra linear-height term. Thus a direct spectral projection of the quantum addition operator is not the desired small-norm comparison. The good infinite bound of the noncommutative operator itself does not descend to a small total norm of its weight-changing use.

## A53. Foundational synthesis and exact open problem

There is now a global compatible depth-two arithmetic object, an actual central q-Witt correction and a geometric cyclic-dilogarithm interpretation. This is more substantial than the split local shear of A8. It does NOT supply an arithmetic Higgs structure on the Legendre Hodge line. Two distinct restrictions matter.

1. Over the complex punctured line every ordinary tensor construction of the geometric unipotent local system has trivial irreducible constituents. The Legendre rank-two local system has Zariski-dense SL_2 monodromy (the two nontrivial unipotents about 0 and 1 have distinct invariant lines, as in B26). Its traceless adjoint is nontrivial irreducible. A horizontal morphism in either direction between a unipotent tensor object and this adjoint is zero, by the constituent argument. Thus an ordinary flat map cannot create the Legendre Higgs field; a filtered/derived operation not of this type is needed. This is a geometric obstruction, not a claim of vanishing of all arithmetic regulators.
2. Independently, C02 AP7a identifies the Shioda–Tate rank formula for the generic Legendre family on a finite cover of the base. Our class-two covers are étale over the three-punctured line, so every generic algebraic Legendre section on any finite level is torsion by the classical cusp-only theorem of Shioda (also Corvaja–Zannier, *Unramified sections of the Legendre scheme and modular forms*, J. Geom. Phys. 166 (2021), 104266, §6; see [C02 AP7](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/913aea79be53b53a459a214455b814942051a517/research/additive-period-geometry/04-elliptic-extension-ramification.md)). This does not say all specializations are torsion or all higher regulators vanish. It says that simply taking an algebraic point of the Legendre family on this low-ramification cover does not furnish a nontrivial generic elliptic extension.

The promising next mechanism is a relative cyclic-dilogarithm/Steinberg comparison retaining the nonzero Bloch boundary, with actual integral Frobenius and a filtered regulator connecting to the logarithmic cotangent or Hodge line. It should use the existing q-Witt central correction, not discard its kernel. The cup null-homotopy, the Tate-graded Lie bracket, and the bounded central pairing do not on their own establish the requisite arithmetic degree identity. The cyclic quantum projection already spends linear height. No norm-controlled nonzero map into the AP4 line with independent epsilon-dependent loss is proved. Keep Bright's obstruction to exact logarithmic-height error from A43.

## Verification and references

Run [check_central_tower.py](../computations/check_central_tower.py). Actually executed in Python 3.13 with SymPy: 2,398 exact cyclotomic automorphism identities and 464 tower transition identities in the formal exponent lattice; 22 cyclotomic norm resultants and 72 ghost rank/index cases; 388 exact finite-field quantum-addition basis/projector checks. All passed. SHA256 627d70544ff6666e3132d4157ce2b1091a9a1d04426cb52010160e9fd3f73751. These checks do not compute global discriminants, construct a complete local wild classification, or certify an arithmetic Higgs theorem.

Essential q-Witt input: F. Wagner, *q-Witt vectors and q-Hodge complexes*, October 8, 2025, [PDF](https://guests.mpim-bonn.mpg.de/ferdinand/q-Witt.pdf), §2.15–2.17, §2.23–2.24, Proposition 2.48 and Corollary 2.51, pp.32,34 (the last two checked in page images). The graph/order and periodic Tor results are precisely main Chapter 47. Additional references and their limited roles are specified at use in A48 and A53. The class-two group and local bounds above have explicit proofs. No independent review or Lean verification.

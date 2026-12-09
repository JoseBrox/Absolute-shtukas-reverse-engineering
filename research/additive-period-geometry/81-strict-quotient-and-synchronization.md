# AP140–141. A finite quotient test for the strict 64 lift; general synchronized reductions

## AP140. Exact restricted arithmetic obstruction and a positive unrestricted lift

Retain the actual CB72 curve E_(96/215), T=Sym^4(T_2 E)(1), S={2,3,5,7,17,43,infinity}, and CB77's elliptic image. Set N=32 and let G_N be the 32768 matrices congruent to I mod 2 with lower-right entry 1 mod 4. Use the four generators A=diag(-1,1), B=I+2E12, C=I+2E21, D=diag(5,1) modulo N. The integral monomial representation is rho(g)=det(g) Sym^4(g) in basis m_j.

Form a finite overgroup Q of the actual Galois image by adjoining rational Kummer coordinates k in (Z/32)^7, for -1,2,lambda,mu,5,7,43, where lambda=96/215, mu=119/215. Multiplication is (g,k)(g',k')=(gg',k+det(g)k'). Impose 2k_-1=det(g)-1, k_2 mod 2=chi_2(det g), and k_lambda,k_mu mod 4 equal the actual quartic Kummer characters on E[8]. These constraints are preserved by multiplication. Choose the root of -1 using zeta_64, and the compatible roots of 2 and the other radicands. The actual G_(Q,S) maps to Q; equality of its image with Q is NOT asserted.

The quartic characters are determined exactly: choose an embedding at the split good prime 2857 with lambda=625 and an E[8] frame reducing to A8=(231,2726), B8=(262,2508), with fourfolds (0,0),(1,0). The Weil pairing is not needed to choose the complex fourth root for Kummer ratios: choose i reducing to 896 and a compatible zeta_32. For a root e of the Legendre cubic, f_e(Q)=((x(Q)-e)^2-(e'-e)(e''-e))/(2y(Q)) has square x(2Q)-e by the duplication formula. Consequently f_0(A8),f_1(B8) are fourth roots of lambda,mu (their squares are the CB81 marked square roots). Reduction at the good odd prime identifies the fourth-root ratios without ambiguity because mu_4 is etale. Compute the ratios on all 128 matrices modulo 8, including their 16,384 multiplication identities; lift the global torsion frame and roots compatibly. The fourth-root phase constraints are essential: the unconstrained product of rational Kummer and elliptic images gives a false negative.

For each matrix g choose the section with coordinates ((det(g)-1)/2, chi_2(det g), k4_lambda(g), k4_mu(g),0,0,0) in the indicated residue representatives. The kernel translations have steps (16,2,4,4,1,1,1). The following generator values define a genuine 1-cocycle on Q with values in T/32:

    A: (0,0,4,0,2)
    B: (1,8,0,8,0)
    C: (0,0,4,0,3)
    D: (0,8,0,0,0)
    kernel lambda step4: (0,0,8,0,4)
    kernel mu step4: (4,0,8,0,0)
    all other kernel generators: 0.

Proof/certificate: traverse the 32768-element matrix Cayley graph, keeping a lifted representative k_g and cocycle value v_g along each first path. Check for every generator edge that v_g+rho(g)v_s equals v_(gs) plus the kernel homomorphism applied to k_g+det(g)k_s-k_(gs). Check kernel orders and rho(g)W=det(g)W for each generator. These conditions give the cocycle on every element by extending the section values via the left kernel translations. They imply the rule for all right generators, hence for all products. The companion verifier makes all 131072 edge checks. Its residual on the actual global group is m_0 chi_mu+m_4 chi_lambda, the 714 residual modulo invariant boundaries (CB81). This is an unrestricted global lift to T/32, **not** a strict class at 64 or a fine class of order 32.

More importantly the particular strict generator c of CB81 at level 16 cannot lift on this overgroup. Its formula in these coordinates uses X=c_matrix/2 mod2, Y=b_matrix/2 mod2, h=(d_matrix-1)/4 mod2 and k_3=k_lambda+k_5+k_43-5k_2, k_17=k_mu+k_5+k_43-k_7. The formula is checked mod16 on the same full graph. Its values on the four section generators are (0,0,0,0,2), (11,0,0,8,0), (0,0,8,0,11), (0,8,8,0,12); the kernel lambda value is (0,0,0,0,4). The exact relation in Q is

    CCAD = tau_lambda^6 ACDC

where tau_lambda translates k_lambda by 4. Both matrix parts are (27,0,12,1), and the Kummer coordinates differ by 24 in lambda only. Evaluating with the displayed generator lifts to mod32 gives difference (0,0,16,0,0). Every matrix acts trivially mod2 and the difference in generator counts is even in every position (including six kernel occurrences). Thus arbitrary changes of top binary digits cannot change this defect. A mod16 coboundary lifts to mod32 as a coboundary, so the obstruction applies to the cohomology class on Q. It does NOT prove nonliftability on the true Galois group, nor exclude other strict representatives of the 714 residual. In fact the preceding positive cocycle shows why just lifting that residual is too weak. Exploratory simultaneous local systems with independently variable root phases were overconstrained; no certificate of the full strict test was obtained. The missing step is an actual global strict lift at 64, potentially using further nonabelian radical data beyond Q. The current rank 2–3 and CB86 alternatives survive.

## AP141. Exact synchronized-reduction formula at every precision

Use AP137's notation B=H^2(G_S,L), B_f its fine kernel, D=B_f^vee the discrete primal fine group, S_j the strict finite groups embedded in D, S_0=0, F_n=H^1(G_S,L/2^n). For n>=m>=1 let J_(n,m) be the residual classes admitting one representative in F_n whose entire reduction at modulus 2^m is locally integrally liftable at every place in S. Let delta_(2^a) be the integral boundary and delta_2 the residual boundary. Then exactly

    delta_2(J_(n,m)) = 2^(m-1) (B_f[2^m] intersect 2^(n-m) B).

Proof: for y in F_n its level-m boundary is 2^(n-m)delta_(2^n)(y), and its residual boundary is 2^(n-1)delta_(2^n)(y). Conversely write any element w of the intersection as 2^(n-m)x. Since 2^m w=0, x is killed by 2^n; choose a global preimage by coefficient exactness. Its level-m reduction lifts locally since w is fine. Add an integral global class to attain any specified residual with the same delta_2. This also proves that the kernel of delta_2 on J_(n,m) is the entire integral residual image.

Finite Poitou–Tate identifies B_f intersect 2^j B with the annihilator of S_j in D^vee: reduction into finite H^2 gives the locally trivial class paired with S_j, and exactness identifies the kernel of reduction with 2^j B. In particular the RHS of the formula is the pullback along multiplication by 2^(m-1) of all characters on

    (2^(m-1)D) / (2^m D + (S_(n-m) intersect 2^(m-1)D)).

Indeed such characters extend from the image subgroup in D/(2^m D+S_(n-m)) to the full group, by injectivity of Q_2/Z_2. Thus on the marked fiber the exact dimension of J_(n,m) is 5+r plus the binary dimension of this displayed quotient. This formula includes the possibly divisible part of D and needs no arbitrary simultaneous choice of local representatives. For (n,m)=(5,3),(5,4) recover AP137's synchronized octic and mod16 restrictions. Evaluation on the order-eight fourth root of 119 is independent of root choice since differences lie in D[4], killed by 4B_f[8]. A205–206's new explicit hyperplane is c2=0 in the four residual norm coordinates and the toric bit at 17 is c2. In particular some actual integral class detects a marked digit; no two-exact-zero detector follows. The general formula isolates the unknown long strict exponents rather than claiming their numerical computation.

Dependencies: CB72/77/80/81/86; AP133–137; A205–206. All finite algebraic identities in AP140 are verified by the accompanying checker; actual global strictness is expressly not verified at 64.

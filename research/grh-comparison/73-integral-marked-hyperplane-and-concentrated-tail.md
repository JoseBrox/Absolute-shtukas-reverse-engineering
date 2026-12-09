# CP-067 arithmetic continuation: the strict hyperplane, finite compensation and high-order tail

Base CP-066 e820404a10d9e1662a34999868559e3fcbc56354. A35 pin 11884bd120b623f57d40cb3122562d42f8492775; C27 pin d340a8eb83fe68ee64e425bede4d2173e919942d. No uniform assertion about other Legendre fibers follows from the following fixed-fiber group computation.

## CB88. Incorporation and independent finite audit of A205–206

Keep the actual E_{96/215}, coefficient L=(Sym^4 T_2 E)^*, T=L^*(1), original S, groups F_n,I_n and synchronized-local-integral residuals J_m of CB80–86/AP137. A35 computes a previously unresolved functional: on the four ordered norm residuals
\[
 c_1=(1,-1190),\quad c_2=(-34,1),\quad c_3=(1,-714),\quad c_4=(-510,1)
\]
(use their coordinates modulo the five torsion residuals), the exact synchronized hyperplane at modulus sixteen is c_2=0, and the canonical toric digit at 17 on I_5 is exactly c_2. We incorporate [A205–206](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/11884bd120b623f57d40cb3122562d42f8492775/checkpoints/F0-5c-A35-explicit-119-hyperplane.md) on their actual global norm, local-frame and compact-support pairing inputs.

For an independent check, computations/CP067/check_a205.py implements the literal primitives and quadratic columns in Python, using the given local norm and Tate frame formulas, including the dyadic theta inversion t=1002 mod 1024, log_5(t/2)=85 mod 128. It checks all six finite local primitives, 8192 dyadic cocycle edges and five odd tame relations, rather than reusing A35's modular solver. Finite pairings against the four norm directions are 0101 at 2, 0001 at 3 and 0000 at each of 5,7,17,43. All five global torsion rows have zero total finite pairing, and the two real bits are therefore zero by pairing with the specified torsion classes. The sum is 0100. This verifies the actual displayed local algebra, not a reconstruction of the global norm cocycles or a new compact-support duality theorem.

For clarity, A206 uses a different reciprocity step from A205's connecting pairing. Write the actual global mod-16 norm class beta as in (205.1). On a local place its decomposition is u_v+8q_v with u_v the boundary of the rational vector x_v/16 and q_v the computed binary column. For a global y_32, every order-two integral torsion u_v pairs to zero modulo sixteen by first pairing at modulus 32 and then reducing; this does not assert local integral liftability of y_32. At seventeen the primitive x_v=(3,8,0,0,0) gives an additional unramified toric torsion term with evaluation an odd multiple of the toric inertia digit X_0=8 epsilon_17(c). Ordinary reciprocity of the two actual global mod-16 cocycles then gives epsilon_17(c)=c_2. This audit retains the premise that the table comes from the same globally specified beta; merely choosing six arbitrary compatible-looking local tables would not suffice.

**New unconditional integral consequence (A205).** CB86/AP137 imply that I_infty modulo torsion lies in J_4, with free dimension two or three. On this hyperplane the actual normalized geometric mark digit is (eta,H',Z')/4=(c_4,c_4,c_1) mod 2. Its kernel has dimension one. Hence some genuine integral global dual class has nonzero normalized marked evaluation modulo eight, irrespective of which rank alternative holds. This is stronger than nonvanishing at any finite precision. It neither implies that Z' alone is nonzero nor imposes the two exact zeros.

If rank is three, A205 implies that (eta/4,Z'/4) on the integral free quotient is surjective. A more precise conditional description of the remaining exact-zero test is useful: choose a split basis e_eta,e_Z of lifts of the two standard target vectors and a generator e_0 of their kernel. Write (H'/4)(e_eta,e_Z,e_0)=(a,b,c). The known parity gives a odd and b,c even. The exact ideal of Z' after imposing eta=H'=0 is
\[
 4\{t\in\mathbf Z_2:bt\in c\mathbf Z_2\}.
\]
Thus if c is nonzero the ideal is 4 times 2^{max(0,v_2(c)-v_2(b))} Z_2 (take v_2(0)=infinity); if c=0 and b!=0 it is zero; if b=c=0 it is 4 Z_2. This follows by writing a class with eta=0 as t e_Z+s e_0. Passing to the original Z multiplies the ideal by its specified factor of valuation one. The description isolates the missing integral row, rather than inferring a scalar from the known residual. No determination of b,c, or of the rank alternative, is claimed.

**Next strict division test.** CB86's first strict realization of the order-eight 119 class at 128 and A206's hyperplane agree. The new toric calculation does not identify I_6 or I_7. To test order 32 in the strict T/64 group one must test reduction to the odd-long-part elements of the strict T/32 group, not just one fixed representative without its short-factor corrections. For a specified reduction s represented by a global mod-32 cocycle z and literal local primitives x_v, first find a global lift z~ modulo 64 (or compute its Bockstein obstruction). If it exists, the local differences
\[
   q_v=(\widetilde z_v-d\widetilde x_v)/32
\]
are local binary cocycles. The lift can be made strict if and only if their classes, modulo the local connecting images of H^0(T/32), are in the image of the global H^1(T/2) with the same localization and quotient maps. This follows from the exact coefficient sequence: different lifts differ by an included binary cocycle, and different primitives differ modulo 32 by an invariant. This gives a finite linear test for each reduction, but requires the actual global lift/obstruction rather than arbitrary local lifts. A similar test applies at 128. The order-32 and order-64 divisions of 714 have not been computed here.

## CB89. Stronger lower bound on finite auxiliary compensation

Incorporate [A208](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/11884bd120b623f57d40cb3122562d42f8492775/checkpoints/F0-5c-A35-finite-compensation-conductor.md) at the stated fixed-fiber scope: four good auxiliary primes of log support O(n) suffice at precision 2^n for the indicated scaled rows 2 eta, 4 H', 4 Z', zero at the other original places. The proof uses A193's four seed rows, coefficient exactness (not injectivity of coefficient inclusion), the full finite kernel, finite character extension and Poitou–Tate. Linnik gives log support O(n). A205 yields one such fixed scaled row alpha and a genuine integral dual y for which the marked pairing has valuation m_0 in {3,4}; every finite compensation must cancel that value at auxiliary places.

We sharpen A208's necessary denominator 10 in the conductor lower bound to 6. Let p be an odd good auxiliary prime and write F for the integral elliptic Frobenius on T_2 E. Let its eigenvalues alpha,beta be the two distinct roots of X^2-a_p X+p. They are algebraic integers of complex absolute value sqrt(p); distinct because p is not a square. Over their 2-adic splitting DVR, with valuation normalized by v_2(2)=1, the projectors onto the eigenlines are (F-beta)/(alpha-beta) and (F-alpha)/(beta-alpha). On the ordinary Sym^k lattice the projections onto its k+1 eigenmonomial summands have denominators bounded by (alpha-beta)^k. Indeed use the sum of tensor-product projectors over the subsets with a given number of factors, and pass to the symmetric quotient (no division by k!). This remains true if some eigenvalues of the symmetric power coincide. Hence the largest 2-primary Smith exponent e of 1-Sym^k F satisfies
\[
 e\le \left\lceil k v_2(\alpha-\beta)
       +\max_j v_2(1-\alpha^{k-j}\beta^j)\right\rceil .
\]
To see this, multiply the eigenprojector formula for its inverse by that power of two: it preserves the lattice after extension of scalars, hence the original lattice by faithful flatness. Nonzero denominators follow from the positive complex weights. The same estimate applies to the dual inverse action since F is a 2-adic automorphism.

The discriminant (alpha-beta)^2=a_p^2-4p is a nonzero integer of absolute value <=4p. For each eigenmonomial lambda, the nonzero norm of 1-lambda in the quadratic algebraic number field (or the analogous degree-one case) has absolute value <=(1+p^{k/2})^2. The normalized local valuation of an algebraic integer is bounded by the log-base-two of its nonzero absolute norm. Therefore
\[
       2^e\le 2(4p)^{k/2}(1+p^{k/2})^2 .
\]
At k=4 the right hand side is at most 128 p^6. The integral unramified dual H^1 at p is the Frobenius coinvariant group, since the elliptic representation is unramified and its local rational H^1 vanishes there by the weight and inertia tests (the latter would require an eigenvalue p). Its exponent, rather than its total order, bounds the order of the finite pairing of the reduction of y with *any* auxiliary primal class. Reciprocity with the original pairing 2^{m_0} times a unit forces some auxiliary p to have e>=n-m_0. Otherwise the sum of the auxiliary pairings has too small an order in the cyclic target. Thus
\[
 \max_{p\in P}\log p\ \ge\ (n-m_0-7)\log 2/6,\qquad
 \sum_{p\in P}\log p\ \ge\ (n-m_0-7)\log 2/6 .
\]
For a negative right hand side use the trivial zero bound. This is a fixed-fiber exponent obstruction, not an optimal constant claim. Together with A208 it shows that this auxiliary correction cannot be made at all precisions with one bounded conductor. The stronger coefficient estimate still does not determine the integral two-zero scalar.

We also checked why the preliminary *unscaled* compensation in A35 was withdrawn. The low mod-four eigenquadratic bit equations at F_3 can be tested using the CB76 first Bockstein Hilbert matrix on 49 binary variables (the d_1,d_3,w_0,...,w_4 squareclasses). Even all 32 signatures of primes congruent to -1 mod 8 give, with the Hilbert equations, joint rank 29 (Hilbert rank 23 alone); the row b=v_5(w_0)+v_5(w_4) is not in this span. The independent computation in computations/CP067/check_low_mixed.py gives remainder 0x300 in its specified elimination order. This is a failure of that particular low-bit proof, not a no-go for arbitrary unscaled finite compensations.

## CB90. A209 prime exponent and concentration in the last dyadic factors

Incorporate [A209](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/11884bd120b623f57d40cb3122562d42f8492775/checkpoints/F0-5c-A35-prime-exponent-calibration.md). On CB87's calibrated precursor, choose the odd factor w of u=2^s w to be prime. The modulus for its prescribed residue is 2^{A+3}=O(log H/log log H); the interval in X=H/(2^s h_0) has relative length 1/log H, and X>=H^{3/5-o(1)}. A209 applies Siegel–Walfisz with power saving in log and polylogarithmic modulus; this is sufficient on that interval by subtracting the two prime-count estimates. This incurs the standard possible ineffectivity in onset and no change of the two separate calibrations. Consequently the entire contact mass of all p>z of precursor order at most
\[
 Y(h)=h^{3/5}(\log h)^4/\log\log h
\]
is O(h/log log h), with the original CB87 smaller positive surplus. The higher-order remainder is in the single progression p=1 mod w, with m_p=2^j w and valuation coming from Phi_{2^j w}(c_0,a_0), not from v_p(u).

Here is a further deterministic concentration improvement, with no new prime-distribution input. For any integer J>=0, the contribution of the orders 2^j w with j<=s-J (empty if J>s) is bounded by
\[
 (h_0+\log 2)\sum_{j=0}^{s-J}\varphi(2^j w)
 = (h_0+\log 2)2^{s-J}(w-1)
 \ \le\ 2^{-J}h(1+\log 2/h_0).
\]
The entire power-of-two-only part is o(h) by A209. The precursor collision gap implies h_0 tends to infinity: c_0-a_0>=1 and (c_0-a_0)/c_0<exp(-J_collision/2) imply h_0>J_collision/2. Thus for any fixed tolerance epsilon>0, the high-order contact budget outside the last ceil(log_2(2/epsilon)) dyadic cyclotomic factors is at most epsilon h for sufficiently large h, uniformly over the retained weights and both calibrations. In particular with J tending slowly to infinity we can restrict a possible linear high-order residual to the last J factors. These are explicit:
\[
 \Phi_{2^j w}(c_0,a_0)
 =\frac{c_0^{2^{j-1}w}+a_0^{2^{j-1}w}}
        {c_0^{2^{j-1}}+a_0^{2^{j-1}}}\quad(j\ge1)
\]
and the j=0 expression is (c_0^w-a_0^w)/(c_0-a_0). The identity follows from the factorization of X^w+Y^w for odd prime w (homogenized). This reduces the target to a bounded number of individual actual cyclotomic factors at each fixed tolerance, but it does not bound their distinguished repeated-prime mass.

There is an additional avoidance option when an independently specified sparse set of obstructing primes is known. Keep the precursor and s fixed. The admissible primes w in the calibrated interval number at least a constant times X/(log H)^3 for large H, by the same uniform estimate. For any fixed p not dividing the precursor, its order m_p is independent of w and can be divisible by the odd transfer prime w with m_p|2^s w for at most one such w: its odd part must equal w. Consequently any set of obstructing primes of cardinality less than the number of admissible w can be avoided entirely in the high-order part by choosing another calibrated w. This works even for primes larger than every low-order cutoff and for sets defined using the fixed precursor and the retained common weight-band tests, provided the set is independent of the chosen w. It is not a bound for the actual exceptional-prime set. Neither this avoidance argument nor concentration removes the need to bound the high powers in the remaining factors.

**Verification scope.** The new exact tests cover the local A205 table, low-bit span, the Frobenius exponent estimate on test matrices and the totient identities. They are not a computation of the strict order-32/64 groups, the integral two-zero ideal, the high-order residual, or a proof of a geometric comparison theorem.

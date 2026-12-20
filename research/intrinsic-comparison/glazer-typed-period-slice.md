# A typed periodic slice of the supplied exponential graph

Fix supplied Gaussian integers \(A_j=a_j+ib_j\), a positive integer \(Q\),
and rational period coefficients \(m_j/d_j\). Write
\[
 \theta=2\pi i,\quad D=\operatorname{lcm}_j d_j,\quad
 M_j=Dm_j/d_j,\quad z_j=A_j/Q+(M_j/D)\theta.
\]
Use \(L=\operatorname{lcm}(D,4)\), \(K=\mathbf Q(\zeta_L)\)
and \(O=\mathbf Z[\zeta_L]=\mathbf Z[i,\zeta_D]\), with the indicated
complex embeddings. Put \(X_*=e^{1/Q},Y_*=e^{i/Q}\). The specified
variables are \(W_j=X_*^{a_j}Y_*^{b_j}\zeta_D^{M_j}\).
The note tests polynomials in \(W\) only, allowing Laurent powers; it
does not treat \(z_j\) or \(\theta\) as independent polynomial variables.

## 1. Grouped coefficients and winding

For coefficients in the declared field \(K\) (in particular Gaussian
rationals), clear denominators and group monomials by
\(\beta=\sum_j\nu_j A_j\), with coefficient
\(\sum_{\nu\text{ in that group}}c_\nu\zeta_D^{M\cdot\nu}\) in \(O\).
Compute this coefficient by reduction modulo \(\Phi_L\), taking
\(i=\zeta_L^{L/4}\). Distinct torsion labels are not formal independent
basis elements. If external algebraic coefficients are supplied, first
adjoin their field and include its conjugate for squared tests; the lone
cyclotomic polynomial does not represent that larger field. The [algebraic norm gap](glazer-gaussian-threshold-gap.md)
shows that a true test vanishes exactly when every grouped coefficient
vanishes.

In particular \(W^\nu=1\) iff \(\beta=0\) and
\(M\cdot\nu\equiv0\pmod D\). Then \(\nu\cdot z=v\theta\) for
\(v=(M\cdot\nu)/D\). Reducing the individual \(M_j\) modulo \(D\)
retains \(W\) but can change the integer winding \(v\). The two
equations are both present in Glazer’s [pinned source, lines 270–276](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L270-L276);
only their evaluation on these supplied rows is proved here.

For a finite family take common denominators \(Q',D'\); restriction uses
powers of the two analytic bases and \(\zeta_d\mapsto\zeta_{D'}^{D'/d}\).
The old coefficient order embeds saturatedly in the new one: a new
algebraic integer whose nonzero integer multiple lies in the old field
belongs to that field and is integral there. Thus the whole coefficient
order embeds after every integer prime-power reduction, including
ramified primes. This is different from saturation of a selected span
within one order, considered in §3.

## 2. Bounded surrogate and strict tests

Suppose the grouped frequencies lie in \([-A,A]\times[-B,B]\), and
every conjugate of every grouped integral coefficient has modulus at most
\(C\ge1\). Use the [CP381 Gaussian congruence rounding](gaussian-toric-rational-surrogate.md)
with bases \(r\in\mathbf Q_{>0},s\in\mathbf Q(i)\), \(|s|=1\),
\(v_\pi(r)=k\) and \(v_\pi(s)=(2A+1)k\) at \(\pi=2+i\).
Keep the actual cyclotomic coefficients. At a prime \(P\) of \(K\)
above \(\pi\) with ramification index \(e\) and residue degree \(f\),
\[
 5^{f v_P(c)}\le |N_{K/\mathbf Q(i)}(c)|^2\le C^{2[K:\mathbf Q(i)]}.
\]
Choose \(5^k>C^{2[K:\mathbf Q(i)]/(ef)}\) (using exponent
\(2[K:\mathbf Q(i)]\) also suffices without local information).
For nonzero \(c\) this gives \(0\le v_P(c)<ek\). Distinct labels
give distinct integers \(a+(2A+1)b\), so the substituted grouped
sum has a unique term of least valuation. This proves exact preservation
of every kernel in the finite prescribed box, even if five ramifies.
It is not a reduction of the analytic values.

For a positive rational threshold or a supplied rational exponential
threshold, include its denominator in the common presentation and group
the squared comparison, using \(X\mapsto X,Y\mapsto Y^{-1}\) and
\(\zeta\mapsto\zeta^{-1}\) under complex conjugation. If the cleared
comparison is nonzero, apply CP375's explicit algebraic norm gap with
bounds on the number, numerator radius and conjugate coefficients of the
grouped terms. The two rounded bases can be chosen close enough to make
the total error less than half that gap: on \(1/2\le r\le4\),
\(|s|=1\), every Laurent monomial changes by at most
\(4^A(2A+B)\epsilon\) when both base changes are at most \(\epsilon\).
An identically grouped squared comparison remains equal in the surrogate;
a threshold \(e^t\) uses the matching power of the same radial base.
This gives a common strict-test stage when the numerical error
hypotheses of the [pinned Peano guard](https://github.com/elliotglazer/peano-proofs/blob/4aa5f754bbace47d3ea7793a054ec2d2ddf68df7/releases/v1.28.0/schanuel-isigma1.tex#L370-L409)
are met. Nonzero rational-period shifts are not asserted to lie in its
original Gaussian-rational input domain. We do not select samples or
assert equality to its literal Taylor predicate.

On the [CP376 circuit](gaussian-graph-relation-fibres.md) put
\(U=W_1^3W_2^2,V=W_3^6\), \(h=M\cdot(3,2,-6)\) and
\(t=D/\gcd(D,h)\). The first equality of distinct ordinary monomials
has least maximum degree \(6t\): any exponent difference is a
multiple of \((3,2,-6)\), with phase of order \(t\). Over
\(\mathbf Z\), \(\mathbf Z[i]\) or \(O\), the first polynomial relation
has degree \(6\deg\mu\), where \(\mu\) is the minimal polynomial of
\(\zeta_D^h\) over the fraction field of the chosen coefficient ring.
Indeed the circuit positions in one fibre are consecutive, and a range
of \(r+1\) positions requires degree at least \(6r\) to include the
negative-direction endpoint. A polynomial of degree lower than
\(\deg\mu\) cannot vanish on that phase; \(V^{\deg\mu}\mu(U/V)\)
attains the bound. Phase only on \(W_3\) with denominator 48 gives
\(U/V=\zeta_8^{-1}\) and first degrees 24, 12 and 6 respectively
(the first two relations are \(U^4+V^4\) and \(U^2+iV^2\)).
The first bare monomial equality has degree 48 and direction
\(8(3,2,-6)\) with winding minus one.

Two further controls separate exact comparisons from numerical accuracy.
For \(U/V=\zeta_3\), the three ties
\(|U|=|V|=|U+V|=e^{6/Q}\) already occur at degree six.
No Gaussian-rational replacement can preserve them at one common
positive threshold: \(R'=U'/V'\in\mathbf Q(i)\) would satisfy
\(|R'|=|1+R'|=1\), forcing \((R')^2+R'+1=0\).
The first polynomial relation in that example is instead at degree
twelve over \(\mathbf Q(i)\). This obstruction does not rule out
approximation, nor preservation of strict tests with genuine margins.

For \(U/V=\zeta_D\) (take \(M=(1,-1,0)\)), let
\(P=(U+V)/2\) and \(T=e^{6/Q}\). The gap
\(T-|P|=T(1-\cos(\pi/D))<5T/D^2\) for \(D\ge3\).
If the combined numerical error is below \(2^{-j-1}\), a passing
Peano-style guard with margin \(2^{-j}\) implies
\(T-|P|>2^{-j-1}\). Hence any such passing level satisfies
\(2^j>D^2/(10T)\), even with fixed polynomial support and coefficient heights, bounded
archimedean input size, and fixed threshold. The rational period
denominator is allowed to grow.

## 3. Sharp Gaussian saturation and an integral carry

Keep the coefficient ring \(R=\mathbf Z[i]\) fixed, even when values
lie in \(O\). Every span over \(R\) of a subset of the \(D\)-th
roots is saturated in \(O\) **iff \(D\) has at most two distinct odd
prime divisors**.

For the upper direction split \(D\) into its prime powers, and tensor
the factors with the Gaussian base. This gives \(O\) because the
factor orders generate it and the tensor of their monic bases has the
correct rank. The two-power part has only Gaussian-unit multiples of
monic basis slots. An odd \(p^j\) part splits into blocks by residues
of the exponents modulo \(p^{j-1}\); within each block the \(p\) columns
are the standard basis vectors and their negative sum. For two odd
primes, each tensor block has columns indexed by the edges of a complete
bipartite graph. Its full map sends \((c_{ij})\) to
\((c_{ij}-c_{iq}-c_{pj}+c_{pq})_{i<p,j<q}\); its kernel consists of
\(c_{ij}=\alpha_i+\beta_j\). Thus the cokernel of any selected column
span is the module on the remaining edges modulo the restricted
vertex coboundaries (change the sign on one side). On a spanning forest
these coboundaries are surjective on the forest coordinates, after which
the remaining cycle coordinates are free. The one-factor case follows
by deleting columns of a standard basis and its negative sum.

For distinct odd primes \(p,q,r\), start with the monic product basis
and replace its three singleton columns \(\zeta_p,\zeta_q,\zeta_r\)
by
\[
 \zeta_p^{p-1}\zeta_q^{q-1},\qquad
 \zeta_p^{p-1}\zeta_r^{r-1},\qquad
 \zeta_q^{q-1}\zeta_r^{r-1}.
\]
Modulo the retained basis the three columns are
\((1,1,0),(1,0,1),(0,1,1)\). Their Smith list is \((1,1,2)\).
The first denominator admitting the construction is \(105=3\cdot5\cdot7\).
Embed into any larger cyclotomic order containing these roots; the
old order is saturated, so the defect persists. It occurs at two even
though two does not divide 105. The fixture lies on a genuine single
free-label fibre of degree ten: use \(W_0=X_*\) and
\(W_p=X_*\zeta_p\) for \(p=3,5,7\) and monomials
\(W_0^{10-i-j-k}W_3^iW_5^jW_7^k\) with the selected exponents.
All are ordinary monomials. Enlarging the coefficient ring from \(R\)
to \(O\) changes the spans; each root is then a scalar unit.

For a selected image lattice \(L_S\subset O\), the kernel lost by
replacing actual reduction by ambient image reduction is
\[
 (L_S\cap p^hO)/p^hL_S\simeq (O/L_S)[p^h].
\]
In the full first witness the three distinguished coordinates satisfy
\(x_1+x_2+x_3\in2R\). Record \(y=(x_1+x_2+x_3)/2\) *integrally before
reduction*. Then the other coordinates, \(x_1,x_2,y\) give a free
marked lattice. Ambient reduction at \(2^h\) forgets exactly the top
\(R/(2)\) digit of the carry; one cannot recover it by canceling two in
the finite ring.

The [exact replay](../../computations/check_glazer_typed_period_slice.py)
checks the named cyclotomic matrix and finite carry examples. These are
supplied-input exponential tests and a coefficient transport result,
not a recovery of Glazer's global selection, mixed-polynomial degree,
or correction theorem.

The [pure-period pivot](glazer-native-pure-period-pivot.md) treats the lifted source variable when the Gaussian offset vanishes. It adds a primitive-recursive algebraic-polynomial gap and exact linear rows, but not the full source theorem.

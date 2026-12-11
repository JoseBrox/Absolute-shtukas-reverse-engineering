# CB100–101 — Real Deligne dual readout and a finite stopping trichotomy for the second parity

F0.5c-D/A, CP-077; base CP-076 dd50e4b451912048d4f1bec251647048728e47d7. Use AP70's actual global two-mark mixed extension, AP24's original real regulator, CB40/41/98, and A39/A222–223 on the pinned A39 head 38837cbedbed69f510e20a604a88840901dfed0c. No independent global degree sign, full supported comparison or new canonical scalar digit is inferred.

## CB100. A coefficient-defined real metric on a Deligne dual readout

### 1. Actual mixed coefficient and the point complex

At infinity use AP70d's actual real mixed Hodge extension M of the pure coefficient V=Sym^k H(1) by the two trivial marked tops, corresponding to the original eta and homogeneous relation. Its pure subobject has all Hodge indices <=-1; it has the original polarized Hilbert norm of AP24. Let D=Hom(M,R(1)), with the true Tate twist. The actual dual exact sequence has bottom R(1)^2 and pure quotient V^D. The latter has both Hodge indices nonnegative and inherits its polarized dual metric from the pure geometric Hodge coefficient, with the fixed Tate normalization. This definition uses neither the lattice M of CB41 nor its desired degree.

For any of these real Hodge coefficient spaces N, define the two-term (weight-unrestricted) Deligne point complex

$$
\mathscr D(N)=[N_{\mathbf R}\oplus F^0N_{\mathbf C}
                    \xrightarrow{(u,v)\mapsto u-v} N_{\mathbf C}]
$$

in degrees 0,1. Work with the real-place involution as in AP24, i.e. take invariants for the action induced by the actual real structure on this complex. The underlying vector-space calculation below is equivariant, and taking invariants is exact over R. Use the fixed real untwisting and Tate trace convention of AP24: apply the same imaginary-part identification (including its factor if the difference of conjugates rather than its half is used) on the coefficient and on the target Tate point complex. Thus evaluation agrees with the AP24 untwisted regulator vector. With the half-difference convention the trace sends the imaginary multiple of the fixed unit real Tate generator to 1; with the full-difference convention it sends it to 2. Changing between these fixed conventions changes the comparison by a fixed scalar, never by a scalar chosen from the arithmetic fiber. It is invariant for the real-place involution, since complex conjugation on the scalar and on the Tate generator both change sign. This is the ordinary evaluation/trace on the indicated point complex. It is **not** an asserted comparison of the full global arithmetic compact-support complex with a real point complex.

Because F^0V=0, H¹ of the pure point complex is iV_R, canonically as a real vector space. For the two-mark extension choose real lifts s_j of its top basis; the unique lifts in F^0 M_C are s_j+a_j+i b_j, with a_j,b_j in V_R. Their imaginary difference vectors b_j are the actual regulator extension classes in the fixed comparison convention. Their signs depend only on the convention for the connecting map. In particular the real H¹ of the actual mixed point complex is the quotient of iV_R by the span of i b_1,i b_2. This elementary calculation is independent of the chosen real lifts.

A real functional lambda:M_R->R(1)_R is in H⁰ of the **dual** point complex exactly when its complexification annihilates F^0 M_C. In fact F^0 Hom(M,R(1)) is precisely that annihilator: the target has F^0=0 and F^-1 the whole complex line. Thus the condition is

$$
\lambda_V(b_j)=0,\qquad
\lambda(s_j)=-\lambda_V(a_j)\quad (j=1,2).
$$

The projection to the actual pure quotient V^D is therefore injective on H⁰ and identifies it with the annihilator of the two original real extension vectors. The complex evaluation and the Tate trace give a perfect pairing of H¹(M) and H⁰(D) for these point complexes, with the signs just fixed; it is the ordinary functional pairing on the above quotient. Exact real-place invariants preserve perfection because the two eigenspaces are mutually orthogonal in the invariant pairing. This uses no weight-forgetting identification of an arbitrary MHS morphism with a functional.

### 2. The real metric obtained from the dual coefficient

Define the norm on H⁰ of the dual Deligne point complex by restriction of the actual pure polarized norm of V^D along the above injective projection. This is a coefficient-defined positive norm, not a prescribed transported metric on the rational evaluation line. Restrict its actual functionals to the original indexed regulator quotient U/P. Give the resulting quotient of H⁰ its Hilbert quotient norm. In weight four the real-place invariant pure space has dimension three by AP24, and the three original regulator vectors span it by CB40; thus after killing the two independent marks this real dual space is itself one-dimensional. There is no choice of an auxiliary extension of the functional in this case. At other weights where CB46 gives full rank on the three indexed vectors, the quotient norm gives the same readout. The actual evaluation identifies this real readout with Q^vee_R, in the same rational f-coordinate convention as CB41/98.

The norm can be compared **exactly** with CB98's real dual benchmark, without introducing any optimized scalar. For a real Hilbert space, restriction of functionals on the orthogonal complement of P to U/P gives its dual Hilbert quotient norm; this follows by orthogonal projection (a functional on the subspace has a unique minimal-norm extension). The exterior map x->eta wedge x multiplies the quotient-by-eta norm by ||eta||, and the subsequent quotient by the homogeneous relation gives exactly CB41's metric. Hence, with the fixed Tate trace normalization,

$$
\|\lambda\|_{\rm Deligne}=\|\eta\|\,\|\lambda\|_{\rm CB98,dual}.
$$

In weight four AP24/CB40 give ||eta|| between positive constants times Y³: the untwisted central coordinate contains the two nonzero n=0 unit-lattice terms and is positive, while the other sums satisfy AP24's uniform absolute bounds. The fixed normalization of eta is nonzero. Since pi Y=h_infty+O(1), the logarithmic comparison cost is O(log(2+h_infty)), in both directions. At weight k on the full-rank domain the analogous estimate is O(k log(2+k+Y)) using the fixed normalization and the central untwisted term. Thus at weight four this gives a genuine inexpensive real metric comparison, defined through the original **dual mixed coefficient and its graded polarization** instead of declaring the desired arithmetic line to have unit norm. No real norm is assigned using a finite scalar evaluation of an unknown global cocycle.

Use CB98's actual finite boundary evaluation lattice D_fin (including the prescribed reduced-radical scaling). Combine it with this coefficient-defined real evaluation norm using the common indexed line Q^vee. The exact determinant identity is now

$$
\widehat{\deg}D_{\rm Deligne}
  =\log\operatorname{covol} M-\log I-\log\|\eta\| .
$$

Here M is the modified indexed arithmetic line of CB41 and I is the actual index of the boundary evaluation lattices in its dual. This is a precise finite-real comparison, not a new independent inequality. In fact CB41.4 makes the right side log R_* - h - log I + O(log(2+h)) at weight four. A proof of an independent sublinear lower bound on this actual metrized evaluation line would still solve the same outstanding degree problem. The explicit real norm and its comparison do not make that bound a consequence of ordinary Hilbert duality. In particular the conormal/marked-plane cost has not been deleted. Nor is the chosen real evaluation space identified with a global compact-support motivic realization in degree two by this point calculation; the finite and real evaluations have the same indexed domain, but the required supported comparison of full coefficients remains missing.

### 3. A precise obstruction to the usual absolute-Hodge replacement

The distinction between the Deligne point complex just used and the ordinary weight-respecting MHS morphism group is essential. For k>=2, the positive pure quotient V^D has weight k, and W_0 D is the bottom R(1)^2 of weight -2. Any morphism of mixed Hodge structures R(0)->D lands in W_0 D by weight compatibility. A morphism from R(0) to R(1)^2 is zero (filtration zero of the target is zero). Consequently

$$
\operatorname{Hom}_{\rm MHS_{\mathbf R}}(\mathbf R(0),D)=0 .
$$

This remains true before and after taking real-place invariants. It contrasts with the nonzero weight-unrestricted Deligne dual readout just constructed. One cannot derive the desired nonzero infinity functional by replacing that point complex by an ordinary absolute-Hodge degree-zero morphism of the same dual coefficient. A genuinely different relative/compact-support realization (with its actual degree and weight shifts), or an independent estimate on the above dual evaluation, is required. This is an obstruction to the specified naive realization, not to all derived or motivic duality constructions.

The point-complex and metric calculations are elementary Hodge linear algebra on AP70d and AP24/CB40's actual realizations; ordinary Tate normalization and weight/filtration compatibility are the usual mixed Hodge conventions. We have not invoked a conjectural arithmetic duality theorem at infinity.

## CB101. Second parity as a short exact lifting trichotomy

Use A39/A222–223's genuine mod-four class y_low=e3 kappa_4(mu) in F2 on the fixed fiber, and its integral boundary Delta=delta_4(y_low) in B=H²(G_S,L). Write F_n=H¹(G_S,L/2^n). On the A39 inputs, Delta=delta_2(c) for c the odd residual pair of the difference from an actual shifted integral dual; hence Delta is killed by 2. This equality is a consequence of the actual coefficient sequence and the existence of the integral stable lift (A210/CB93), not a deduction from the necessary five-shadow patterns alone. A222 constructs an actual corrected global F5 lift of y_low, keeping its mod-four class. A223 identifies d mod2 with c1+c2, or equivalently the specified strict boundary pairing. We use these pinned arithmetic results, not an independently constructed higher norm-pair splitting field.

For any class y at precision 2^s and n>=s, the exact obstruction to lifting its class to F_n is the reduction of its integral coefficient boundary modulo 2^{n-s}B. This follows from the exact sequence 0->L/2^{n-s}->L/2^n->L/2^s->0 and naturality of the connecting map. Thus the necessary and sufficient condition is delta_{2^s}(y) in 2^{n-s}B. In the present case A210 computes

$$
B\simeq C_2^{20}\oplus C_4^4\oplus C_8^2\oplus C_{32}\oplus C_{128}.
$$

Since y_low lifts to F5, Delta lies in 8B. Since Delta is killed by two, the invariant factors immediately give B[2] intersect 8B = B[2] intersect 16B. Therefore **there exists an actual F6 lift of y_low**, with its original mod-four class. This is an abstract cohomological existence proof; it does not give the values of a mod64 cocycle or assert that A222's particular corrected mod16 representative lifts unchanged.

A210's stable residual theorem says c in I6 iff c1+c2=0 for c in I5. Equivalently delta_2(c) lies in 32B. Therefore A223's parity formula gives the exact equivalences

$$
d\equiv0\pmod2
 \quad\Longleftrightarrow\quad
 \Delta\in32B
 \quad\Longleftrightarrow\quad
 y_{\rm low}\text{ lifts to }F_7 .
$$

Since B[2] intersect 32B = B[2] intersect 64B, the F7 test is equivalent to F8. Since B[2] intersect 128B=0, lifting to F9 is equivalent to Delta=0 and hence to an integral lift of this specific mod-four class. The exact possible stopping levels for y_low are consequently:

- d odd: maximum precision F6.
- d even and Delta nonzero: maximum precision F8.
- Delta zero: an actual integral lift (d even).

This is a finite stopping criterion for the **prescribed mod-four class**, different from AP156's F9 two-basis minor calculation for subsequent digits of b. It can replace an attempted unrestricted search for a complete integral cocycle by the F7 lifting-existence test for this class. It does not evaluate that test, determine d, prove exact b=0, or assert a lift of the strict primal 714 class to a forbidden precision. The first canonical marked digit is still zero by AP148/CB97. The boundary pairing and subsequent b digits remain actual arithmetic tasks.

Scope of audit: C31/AP156's normalized minor stopping bound is accepted at its stated coefficient-evaluation scope; its enlarged six-character necessary system still leaves both d parities. A39's F5 corrected class and A223 pairing are retained on their actual pinned cochain/field inputs; the full global witness and strict local primitive verification have not been independently replayed here. The new lifting trichotomy is an exact consequence of those results and the verified stable invariant factors of CB93. A225's weaker concentrated dense-prime criterion and C31/AP157's separate original-band centered reciprocal-sum test remain insufficient for asymptotic incidence. No gate changed.

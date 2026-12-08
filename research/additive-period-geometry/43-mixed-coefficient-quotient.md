# AP70 — A common mixed-coefficient realization of the marked quotient

**C-009 / CP-C16.** This is an actual common arithmetic extension-class construction on the original rational fiber. It realizes CB38–41 by a mixed coefficient rather than a quotient of the original pure coefficient. The finite lattice comparison is exact. The construction retains the marked extension data; it does not supply an independent lower bound on the resulting degree or assert a motivic/log-prismatic category over the original marked bad model.

## AP70a. Why a pure coefficient quotient cannot implement the required relation

Use an active Tate completion and the actual pure representation
\[
 V_p=\operatorname{Sym}^k H_q(1)[1/p],\qquad q=t^2,\quad d=v_p(t)>0.
\]
Let \(V_{p,1}\) denote the positive bottom-degree subrepresentation (kernel of its top quotient \(\mathbb Q_p(1)\)). The restriction of the Kummer cocycle of q to the cyclotomic kernel is nonzero: otherwise the rational Kummer class inflates from the cyclotomic character group, whose H^1 with coefficients \(\mathbb Q_p(1)\) vanishes by the central-element argument with a nontrivial character value. This contradicts the nonzero valuation of q. Thus on some element of the cyclotomic kernel the rank-two representation acts by a nontrivial unipotent shear. A Galois-stable subspace containing a vector with nonzero top coordinate must be the whole symmetric power: the iterated differences under powers of the shear, or the finite logarithm of its action, give a triangular generating family with all k+1 leading coefficients nonzero in characteristic zero. In particular every proper stable subspace lies in \(V_{p,1}\). Every nonzero pure coefficient quotient therefore still has the top Tate quotient.

In CB38's marked relation, write \(H=X-rZ\) in the oriented basis of CB39; the rational factor \(r=f_i/(f_j+f_i/2)\) has valuation \(d\) at odd p and \(d+4\) at an active 2. AP35's actual first logarithm (and the even-series first logarithm of AP65, which also follows by the first moment calculation alone) has
\[
 v_p(\log_{\rm Kum}X)=d+v_p(u),\qquad
 v_p(\log_{\rm Kum}Z)=2d+v_p(u)+v_p(3\,2^{k-1}).
\]
Thus \(H\) has nonzero first projected logarithm. Its image in the H^1 of any nonzero quotient of the original \(V_p\) is nonzero, since projection further to the top Tate quotient preserves that logarithm. The marked quotient required by CB38 **cannot be induced by a nonzero quotient of this pure Galois coefficient**. The analogous obstruction holds for a quotient of the actual semistable filtered coefficient, by the equivalence on rational semistable representations. This statement concerns quotients of the indicated pure object; it does not rule out enlarging it by additional extension data.

## AP70b. The actual global mixed extension

Fix a primitive triple with all three channels active and a retained even weight k. Let \(U=U_k\) be the original rational indexed class space, with the three independent actual classes \(g_a,g_b,g_c\) of AP19. Use \(B=\eta\wedge U\), \(\eta=g_a+g_b+g_c\), \(e_i=\eta\wedge\xi_i\), and \(f(e_a)=a,f(e_b)=b,f(e_c)=-c\) as in CB38. Set
\[
 x_K=b\xi_a-a\xi_b,\qquad P=\mathbb Q\eta+\mathbb Q x_K\subset U.
\]
This is a fixed rational plane, defined by the original homogeneous arithmetic relation, not by an optimized local norm. The common quotient \(Q=B/K\) is canonically identified with \(U/P\) by \(\eta\wedge x\mapsto x\bmod P\).

At each coefficient prime ell take the actual pure representation \(V_\ell\) and its integral lattice \(T_\ell=\operatorname{Sym}^k T_\ell E(1)\). Form the simultaneous extension of the two trivial top directions by \(V_\ell\), corresponding to the two global classes \(\eta,x_K\). Concretely, choose integral representatives of \(D_k\eta,D_kx_K\) in \(H^1(\mathbb Q,T_\ell)\) (AP20 clears both since the indexed coefficients of the two vectors are integers). They give an actual extension of integral representations
\[
 0\longrightarrow T_\ell\longrightarrow \mathcal T_\ell
           \longrightarrow \mathbb Z_\ell^2\longrightarrow0.       \tag{70.1}
\]
Rationally this is the simultaneous extension with the marked top basis \(D_k\eta,D_kx_K\); rescaling the two tops rationally gives the unscaled marked basis. No splitting of the extension as a Galois representation is made. For example, form (70.1) from the two actual cocycles by a block triangular action. Choices of integral representative can differ by integral torsion; the assertions about rational-image lattices below hold for every such choice. This constructs an actual compatible indexed family of mixed representations, not an assertion of a general integral motivic category or an automatic compatibility theorem for all their realizations.

The long exact sequence gives
\[
 \ker[H^1(\mathbb Q,V_\ell)\to H^1(\mathbb Q,\mathcal T_\ell[1/\ell])]
       =\mathbb Q_\ell\eta+\mathbb Q_\ell x_K .
\]
Indeed the connecting map from \(H^0(\mathbb Q,\mathbb Q_\ell^2)\) has exactly these two marked classes as its image. Independence follows from AP19. Consequently there is a nonzero common rational indexed map
\[
 Q_{\mathbb Q_\ell}\hookrightarrow H^1(\mathbb Q,\mathcal T_\ell[1/\ell]).
                                                               \tag{70.2}
\]
This is defined at **all coefficient primes**, by the same rational relation. It is not a prime-by-prime choice of a residue row.

The finite integral realization is exact. The inverse image in \(Q_{\mathbb Q_\ell}\) of the rational image of \(H^1(\mathbb Q,\mathcal T_\ell)\) is precisely
\[
 \operatorname{im}(\Lambda_\ell^U\longrightarrow U_{\mathbb Q_\ell}/P_{\mathbb Q_\ell})
                 =Q_\ell^0.                                    \tag{70.3}
\]
To prove the reverse inclusion, lift any rational image point in (70.2) to an integral cohomology class of \(\mathcal T_\ell\). Its projection in \(H^1(\mathbb Q,\mathbb Z_\ell^2)\) is rationally zero, so it is zero integrally: this last group is torsion-free (it is the group of continuous homomorphisms to \(\mathbb Z_\ell^2\)). Hence the class lifts from \(H^1(\mathbb Q,T_\ell)\). Its rational lift differs from the original indexed class by a member of \(P_{\mathbb Q_\ell}\), so lies in the indexed span. This proves (70.3); the forward inclusion follows by functoriality. The exactness argument does not require the entire unrestricted global H^1 to be a finitely generated module. The finite-dimensional indexed lattice is the actual one bounded by AP20/CB41. In particular no new weight denominator, index of an ambient pure enlargement, or ramification factor is charged for (70.3).

## AP70c. Exact active-place realization, with the original marked kernel retained

Restrict the simultaneous extension (70.1) to an active p at coefficient prime p. The actual class of \(\eta\) has nonzero projected Kummer valuation. Thus the rational kernel of the induced local H^1 map intersects the zero-projected-valuation subspace \(H_p\) of CB38 in precisely
\[
 W_p(K_{\mathbb Q_p})=
 \mathbb Q_p\bigl(\operatorname{res}_p x_K
              -\rho_p(x_K)\operatorname{res}_p\eta\bigr).
\]
This is a nonzero line by AP65 (with the rational period proof audited in AP67), or by the first logarithm of \(H=X-rZ\) alone. For any global indexed x the image of its local restriction in \(H^1(\mathbb Q_p,\mathcal T_p[1/p])\) is unchanged upon subtracting \(\rho_p(x)\eta\). Therefore the actual quotient map of CB38 is precisely the restriction of the global map (70.2), with target the indicated image of \(H_p\).

The same integral long exact sequence argument as in (70.3) applies locally. Namely the projection of an integral lift to \(H^1(\mathbb Q_p,\mathbb Z_p^2)\) is zero if its rational image comes from \(V_p\). If its image comes from \(H_p\), an integral lift from \(T_p\) need not itself have projected valuation zero. This last distinction is essential: it can differ rationally by a multiple of the nonzero-valuation class \(\eta\). Thus one obtains the precise comparison
\[
 L_p^{\rm quot}=\operatorname{im}(L_p\to H^1(\mathbb Q_p,\mathcal T_p[1/p]))
 \ \subseteq\
 L_p^{\rm mix}:=\operatorname{im}(H^1(\mathbb Q_p,\mathcal T_p))\cap
                  \operatorname{im}(H_p).
                                                               \tag{70.4}
\]
It is **not** legitimate to claim equality in (70.4) simply by torsion-freeness of H^1 of the trivial tops. There is an explicit bound for this last saturation. For any integral lift \(y\in H^1(\mathbb Q_p,T_p)\), the integer Kummer valuation of its top projection is integral. Write \(d'=v_p(t)>0\) for the value on \(\eta\), so the projected class of \(D_k\eta\) has valuation \(D_kd'\). Then \(D_k d'\,y-v(y)\,D_k\eta\) is an integral lift of \(D_kd'\) times its mixed image and has zero projected valuation. Hence
\[
 L_p^{\rm quot}\subseteq L_p^{\rm mix}
                  \subseteq (D_kd')^{-1} L_p^{\rm quot}.        \tag{70.5}
\]
There is also an exact index description. Write \(\Lambda=\operatorname{im}H^1(\mathbb Q_p,T_p)\) in rational cohomology and \(P_p=\mathbb Q_p\operatorname{res}\eta+\mathbb Q_p\operatorname{res}x_K\). The image of the whole rational cohomology equals the image of the zero-valuation subspace, since \(\eta\) has nonzero valuation. Consequently \(L_p^{\rm mix}=\operatorname{im}\Lambda\) in the mixed cohomology, by integral exactness, whereas \(L_p^{\rm quot}=\operatorname{im}(\ker(v|\Lambda))\). The actual finite correction is
\[
 L_p^{\rm mix}/L_p^{\rm quot}
 \simeq v(\Lambda)/v(\Lambda\cap P_p).
\]
It is cyclic, with exponent the difference of the valuations of the generators of these two rank-one \(\mathbb Z_p\)-ideals in \(\mathbb Q_p\). Here v is the unnormalized integral Kummer valuation. Both ideals are nonzero since they contain \(D_kd'\mathbb Z_p\). This exact index statement follows by the first isomorphism theorem and needs no identification of \(L_p\) with a period-coordinate lattice. At the good-normalization odd primes of CB39 the numerator is \(\mathbb Z_p\) by the integral exact sequence on the top Tate quotient; the denominator is the valuation ideal of the saturated marked plane, not necessarily generated by the chosen integral top representatives. In all cases (70.5) follows. The sum of log-positive **operator** comparison costs over the active places is at most \(\log D_k+\log M'\), where \(M'=\operatorname{lcm}_{p\ {\rm active}}d'_p\) of AP20, with \(\log M'=O(\sqrt{1+h})\). This is an independently bounded globalization loss, valid even with arbitrary contact depth. For direct sums over weights use the maximum of the exponents for operator norms. The summed rank-one costs through cutoff K are bounded by sum_k log D_k + O(K sqrt(1+h)), sublinear at the AP20 cutoff. The cyclic finite correction just computed is also the entire index on the full image of H_p in this construction, not a pure coefficient determinant index.

The marked data in (70.1) preserve the two original connecting classes, not merely their vanished images. In particular the actual primitive residual grade and the two other cusp residues are available in the connecting map of the mixed object. One must retain this exact sequence as part of the target; the bare pushforward forgets the killed plane. No AP36/A90 source ideal has been canceled. The local mixed image lattice is a realization by a genuine coefficient extension with a bounded difference from the original reduced quotient, not an arbitrary placewise rescaling.

Over an active Tate prime the simultaneous extension is semistable by the same negative-weight classification used in AP22. Its local log-prismatic realization over the standard vertical log point follows from the DLMS CDVR equivalence used in AP53. At a potentially good dyadic place the same object becomes crystalline over the actual good field by AP22's good-reduction extension argument. The integral crystalline lattice there has its genuine prismatic coefficient realization. These are fixed-fiber coefficient statements, not descent of a higher horizontal polylogarithm sheaf on the original marked model. The potentially good field is local; no global field extension is introduced.

## AP70d. Real realization and the still-open independent degree

The AP24 actual real regulator classes belong to the Ext^1 of the real Hodge coefficient by \(\mathbb R(0)\). Form the corresponding simultaneous mixed Hodge extension by two trivial top directions, with connecting classes \(\eta,x_K\) in the same normalization as (70.1). This is an actual object in the abelian category of real mixed Hodge structures, obtained by the two prescribed extension classes. The Ext exact sequence identifies the kernel of pushforward with their real span. At weight four the original three regulator vectors are linearly independent by CB40, so its indexed quotient has real rank one. On the quotient of the original polarized regulator space take the actual Hilbert quotient norm, and tensor it with the actual norm of the line \(\mathbb R\eta\). The Euclidean wedge identity
\[
 \|\eta\wedge x\|=\|\eta\|\operatorname{dist}(x,\mathbb R\eta)
\]
and the rule for successive quotients show that this is precisely CB41's metric on \(Q\); no additional normalization depending on the deficit is used. At other weights this statement concerns the corresponding quotient seminorm, with positivity requiring the relevant full real rank theorem.

Together (70.1)–(70.5) give a genuinely global mixed-coefficient realization of the previously indexed class quotient, including actual finite cohomology lattices and the weight-four real mixed extension. The reduced-support lattice is still \(M_\ell=\ell^{\mathbf1_{\ell\rm\ active}}Q_\ell^0\); it has CB41's already proved two-sided comparison from the original exterior. This is a new way to realize that quotient, not an independently chosen arithmetic norm that changes its degree. At weight four its log covolume therefore remains \(\log R_*-h+O(\log(2+h))\). Neither the existence of the mixed coefficient, nor its determinant in a pure-plus-top exact sequence, supplies an independent lower bound on this Ext image. The size of the two marked connecting classes is part of the quotient metric and cannot be ignored. In particular a theorem of nonnegative slope for the pure coefficient does not imply nonnegative slope of this class quotient. The inverse order of the global-to-local quotient comparison is still the separate arithmetic problem of AP66/AP69, with the correction (70.5) when using the full mixed lattice. No all-place independent lower bound, AP4 or RAG-P1 claim is made.

**Dependencies:** AP19–20, AP22, AP24, AP35, AP53, AP65, AP67, CB38–41 (main CP-053), the long exact sequences in actual integral and rational Galois cohomology and in real mixed Hodge structures. The construction of (70.1) and the image-lattice comparison are elementary exact-sequence arguments, not an invoked motivic integral comparison theorem. Independent review pending. 


**Late CP-054 interface.** CB42–43 now establish full real rank with the indicated volume estimate for a cofinite growing set of even weights (\(k/2+1\ge2^{32}\)), in addition to weight four. Applying the same Ext exact sequence and successive quotient metric at these weights gives the actual real mixed realization above on that growing family. The construction of the mixed coefficient and (70.3)–(70.5) did not require a fixed weight. The new real-rank theorem is used at its stated conservative threshold, not re-proved in this note. CB44–45 give the further joint inverse and simultaneous-band budget; combine them with (70.5) and AP69 without treating cyclotomic order mass or all exceptional primes as controlled. No independent degree estimate follows. This construction was obtained before reading the concurrent CP-054, which concerns the indexed quotient and does not by itself construct (70.1).

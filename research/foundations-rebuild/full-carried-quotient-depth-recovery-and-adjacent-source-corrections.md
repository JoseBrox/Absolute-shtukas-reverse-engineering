# AP28J. Higher-depth recovery and the adjacent source corrections for the full carried quotient

On the exact original right EX moving family, AP28G's unprotected carried quotient is the kernel of one ordinary lift obstruction into the selected-hull quotient. Increasing effective depth from \(j\) to \(j+k\) recovers **every** relatively rooted depth-\(j\) class in measured closure, with an explicit all-prime missed-weight bound \(h/(h+k)\) times one fixed selected signed certificate at absolute depths \(h,h+k\). This estimate is independent of the number of genuine interacting steps. It measures the error in replacing carried roots by separately rooted classes of the actual primitive quotient, not the size of those classes. Within AP28C's true wide original image, the same carried part also has an exact test by a coherent list of adjacent ordinary source corrections. Neither result assigns a nonzero native valuation or proves unconditional purity or a uniform bound for the size of the complementary torsion.

## 1. Full observer, actual hull, and one obstruction

Retain exactly the held EX/FG/FQ/FS/FT/FW/FY chart and full three-slot output, with original compensations, first and second totals, terminal guard, literal right fillers, left stack, and actual last-carrier witness for the target \(b\). On genuine contiguous right old steps \(a\le i\le b\) (the second \(b\) here is a step endpoint, not the observed target) use
\[
 \begin{gathered}
 K_i=T_i\cap\ker F_{O_i},\quad O_i=(a_{i+1},b_i],\\
 L_i=(a_i,a_{i+1}],\quad D=\Big(\bigoplus_{a\le i\le b}L_i\Big)\oplus Z,
 \qquad Z=B_R.
 \end{gathered}
\]
Use the entire original right correction read \(B_R\), including every entering strip and the full tail. Let \(F=F_D\), \(E=\sum_i F K_i\), and \(N=E\cap Z\). Let \(E_0\) be FY's true common bulk. For a finite selected list \(\mathcal S\) of actual original steps including \(a,b\), put \(E_{\mathcal S}=\sum_{i\in\mathcal S} FK_i\) and \(P=\widehat{E_{\mathcal S}}\) in this same full \(D\). By AP28G the original \(E_0,N\) lie in \(FK_a\subset E_{\mathcal S}\), so all their ordinary roots lie in pure \(P\). No observation on \(Z\) is replaced by a separately gauged or independently lifted coordinate.

Let \(\pi:D\to D/P\), \(U_F=P/(E\cap P)\) and \(T_F=(D/P)/\pi E\). These are actual ordinary quotients. The underlying exact sequence is
\[
                 0\longrightarrow U_F\longrightarrow D/E
                                  \longrightarrow T_F\longrightarrow 0.
                                                               \tag{1}
\]
For \(q=p^j\), write \(T_F[q]\) for the actual killed-by-\(q\) subgroup. A class \(x\in T_F[q]\) has an ordinary lift \(z\in D/E\), with \(qz\in U_F\). Define its connecting class
\[
                    \partial_{F,j}x=[qz]\in U_F/qU_F .         \tag{2}
\]
This is independent of the whole-observer lift: another differs by an actual \(U_F\)-value, whose \(q\)-multiple is zero in this exact quotient. This class vanishes exactly when a lift can be adjusted by one \(U_F\)-value so its complete \(q\)-multiple is zero in \(D/E\). In the original primitive \(D\), that says that the adjusted representative's whole \(q\)-multiple lies **ordinarily** in \(E\). It does not divide an observation or separately lift terminal and nuisance parts.

Specifically AP28G's rightmost quotient after its true FY bulk and entire nuisance credits is
\[
    C_{F,j}=\pi(E^{\langle j\rangle})/\pi E
           =\operatorname{im}\big((D/E)[q]\longrightarrow T_F[q]\big)
           =\ker \partial_{F,j}.
                                                               \tag{3}
\]
Here \(E^{\langle j\rangle}\) is the intrinsic ordinary preimage of \(E\) under multiplication by \(p^j\) in \(D\). Equation (3) uses (1) on the original \(D\), not the separate FS quotient after applying its \(D_j\). The observed end correction remains attached in its original form; (3) is the compiled carried quantity before that separate observation.

## 2. Uniform all-prime depth recovery in the actual primitive quotient

Take \(j\ge1\) and \(k\ge0\). Regard \(T_F[p^j]\) as a subgroup of \(T_F[p^{j+k}]\) by ordinary inclusion. In the definition (2), use the same whole-observer lift \(z\). On this subgroup
\[
              \partial_{F,j+k}x=[p^k(p^j z)]
                         \in p^kU_F/p^{j+k}U_F .
\]
Taking the kernel at the increased effective depth gives the exact difference and then the estimate
\[
\begin{aligned}
 \ell\!\left(T_F[p^j]/(T_F[p^j]\cap C_{F,j+k})\right)
   &=\ell\big(\operatorname{im}(\partial_{F,j+k}|_{T_F[p^j]})\big)\\
   &\le\ell(p^k U_F/p^{j+k}U_F)\\
   &\le \frac{j}{j+k}\,\ell(U_F/p^{j+k}U_F)\\
   &\le \frac{j}{j+k}\,\delta_{E_{\mathcal S};p,j+k}.
\end{aligned}                                                    \tag{4}
\]
For the middle inequality, successive lengths \(d_s=\ell(p^sU_F/p^{s+1}U_F)\) are nonincreasing: actual multiplication by \(p\) induces a surjection from one such quotient to the next. The last \(j\) among the first \(j+k\) terms have mean at most the mean of the whole list. This does not assume finite exponent in the completed category. For the last line use the ordinary surjection \(P/E_{\mathcal S}\to U_F\), and the purity of \(P\) in the original full \(D\) to identify
\[
 \ell\big(P/(E_{\mathcal S}+p^{j+k}P)\big)
                   =\delta_{E_{\mathcal S};p,j+k}.
\]
It is the **same chosen full-observer** signed compiler as in AP28G, not an additional compiler after throwing away \(B_R\).

At the genuine absolute depth \(h\) use \(j_p=(h-v_p(3))_+\). A zero \(j_p\) has zero old rooted group in (4). Otherwise the effective depth at absolute \(h+k\) is \(j_p+k\), and \(j_p/(j_p+k)\le h/(h+k)\). In the fixed held chart, if \(C_{\mathcal S}\) is the AP28G/FY signed all-prime constant for the original selected list, then
\[
 \sum_p(\log p)\,
  \ell\!\left(T_F[p^{j_p}]/(T_F[p^{j_p}]\cap C_{F,(h+k-v_p(3))_+})\right)
                     \le \frac{h}{h+k}\,C_{\mathcal S}.          \tag{5}
\]
One applies the weighted certificate first on finite prime sets, then takes the supremum. In particular with the AP28G selection of three actual steps (first, last and genuine interior median) on \(n=2t+1\), \(t\to\infty\), the same constant is
\[
 C_{\mathcal S}=\tfrac12\log\big(2^g\,11^2(51g+277)\big)+
                                           \tfrac{25+2g}{2}\log2.
\]
No depth-dependent or moving endpoint refit occurs. Formula (5) is a uniform cross-prime recovery statement on the **whole complementary primitive quotient**. At a fixed prime and depth, the increasing union of these deeper carried intersections has closure equal to the full earlier-depth relative subgroup in the faithful length completion of AP-006.2. Equivalently, all-depth vanishing of the actual carried complement at one prime is equivalent to purity of \(\pi E\) there. Also an all-prime bound for the carried complement that is uniform at every absolute depth is equivalent, with the same bound, to one for the full complementary capped relative roots at every depth: for the nontrivial direction let \(k\) tend to infinity in (5) and compare on each finite prime set. This assertion is about **varying the actual available ordinary depth of the lift**. It does not identify the two groups at the original depth, and it does not supply their presently unknown total bound.

## 3. Integral wide source and the actual adjacent correction sequence

The one wide source of AP28C is \(K_*=T_a\cap\ker F_{O_*}\), \(O_*=(a_{b+1},b_a]\), with \(E_*=F K_*\). Put \(U=\sum_i K_i\) in that original primitive source. The boundary map of FY is \(\Phi:K_*\to Y\) with the two terminal collar grades and the two earlier moving parts in their genuine marked frames. Its masks can be written
\[
 \Phi^{-1}(Y_i)=K_i,\qquad
 Y_i=L_{\le i}^{\partial}\oplus V_{\ge i}^{\partial}
       \quad\text{in }Y=L^\partial\oplus V^\partial .
\]
Here \(L^\partial\) is the left moving part of the earlier boundary, and \(L_{\le i}^{\partial}=F_{(a_{a+1},a_{i+1}]}L^\partial\) increases. Take \(V^\partial\) to be the direct product of the two terminal collars and the right moving earlier part. Its allowed terminal portions \((f_i,f_b]\), \((e_b,e_i]\) and its allowed right portion \((b_i,b_b]\) all decrease. These portions are in their own actual frames, including the actual whole earlier overlap requirement of each step. This is just the FY mask formula, not a simultaneous scalar frame for the terminal and earlier map.

For \(a\le i<b\) let \(J_i=K_i\cap K_{i+1}\) and write \(\Phi_i\) for the original \(\Phi\) followed by the split quotient \(Y/(Y_i\cap Y_{i+1})\). Thus
\[
                  J_i=\ker\Phi_i
                     =T_{i+1}\cap\ker F_{(a_{i+1},b_{i+1}]} .
                                                               \tag{6}
\]
Indeed the \(T\)'s are nested and the old overlaps overlap, with union precisely the shown interval. Both \(J_i\) and \(K_i\) are ordinary primitive in \(K_*\) as preimages of true split masks in the torsion-free \(Y\).

There is an exact ordinary relation sequence
\[
 0\longrightarrow \bigoplus_{a\le i<b}J_i
    \xrightarrow{\mathrm{dif}}\bigoplus_{a\le i\le b}K_i
    \xrightarrow{\mathrm{sum}} U\longrightarrow0 ,             \tag{7}
\]
where the difference in slot \(i\) is \(c_i-c_{i-1}\), with \(c_{a-1}=c_b=0\). For any ordinary relation take its partial sum at edge \(i\). From the earlier terms its \(\Phi\)-read lies in \(L_{\le i}^{\partial}\oplus V^\partial\); as minus the later terms it lies in \(L^\partial\oplus V_{\ge i+1}^{\partial}\). Its actual value is in \(K_*\), so the intersection of these support conditions puts it in the true \(J_i\). Conversely any such partial sums give exactly a relation by adjacent differences. This ordinary statement does not require that a reduction of \(\Phi(K_*)\) be primitive or that ordinary intersection commute with reduction.

At \(q=p^j\) preserve precisely that distinction. Define the actual adjacent correction group
\[
 \mathcal L_i(q)=
   \frac{\{z\in K_*:\ \Phi_i z\in q\big(Y/(Y_i\cap Y_{i+1})\big)\}}
        {J_i+qK_*}.
\]
It is also the capped root quotient of the single actual projected image \(\Phi_i(K_*)\), by \(z\mapsto \Phi_i z/q\) as division in a true ordinary divisible image. The discrete difference induces a well-defined map
\[
 \nabla_q:\bigoplus_{a\le i<b}\mathcal L_i(q)
       \longrightarrow \bigoplus_{a\le i\le b} K_* /(K_i+qK_*),
 \qquad [c_i]_i\longmapsto([c_i-c_{i-1}])_i .
                                                               \tag{8}
\]
Indeed \(J_i\) is contained in both adjacent \(K\)'s. Then there is a canonical exact identification
\[
                         (K_*/U)[q]\simeq\ker\nabla_q .           \tag{9}
\]
For \(qx=\sum_i v_i\) with actual \(v_i\in K_i\), take the partial sums \(c_i=\sum_{h\le i}v_h\). The actual support proof of (7) now works **modulo \(qY\)**, because the total has real \(\Phi\)-read in \(qY\). It gives \(\Phi_i c_i\in q(Y/(Y_i\cap Y_{i+1}))\). Changing the true decomposition subtracts only a relation in (7), and adding a vector of \(U\) to \(x\) changes the partial sums only by \(qK_*\). Thus there is a well-defined map to the kernel. Conversely take representatives of a kernel tuple, with the two endpoints zero. The difference conditions give ordinary \(v_i\in K_i\) with \(v_i\equiv c_i-c_{i-1}\pmod{qK_*}\). Their ordinary sum is \(q x\) for one \(x\in K_*\). If the tuple of a root is zero, choose actual \(J_i\)-representatives of its partial sums modulo \(qK_*\); subtract their adjacent differences from the true inputs \(v_i\). Each remainder is in \(K_i\cap qK_*=qK_i\) by ordinary purity. Summing shows \(x\in U\). These arguments preserve the complete marked source and never infer an original carry from unrelated fresh witnesses. An exact implication is that vanishing of all the real adjacent correction groups makes the wide relative root group zero; more generally **only** their coherent kernel matters.

## 4. Returning to the whole selected complement, with exact scope

The whole \(F\)-null subgroup of \(K_*\) lies in \(K_a\subset U\), since a true null source also has all later \(L_i\) zero and hence all of the actual \(O_a\). This uses the genuine \(K_*\) zero and the *whole* original observer, and makes
\[
                  K_*/U\simeq E_*/E
\]
on the actual ordinary sources before any quotient by \(P\). Let \(U_*=(E_*\cap P)/(E\cap P)\subset U_F\) and \(T_*=E_* /(E+E_*\cap P)\subset T_F\). Alternatively \(T_*\simeq B_{\rm lat}/(A_{\rm lat}+P_{\rm lat})\), where \(A_{\rm lat},B_{\rm lat}\) are the true AP28C later images and \(P_{\rm lat}=B_{\rm lat}\cap\widehat{\operatorname{pr}_{\rm lat}E_{\mathcal S}}\). Indeed the later-projection kernel in \(E_*\) is \(FK_a\subset E_{\mathcal S}\). Its preimage of the displayed later pure hull is pure in \(E_*\); by that exact kernel containment its quotient by \(E_{\mathcal S}\) has generic rank zero. The same holds for \(E_*\cap P\). Both are therefore the least pure hull of \(E_{\mathcal S}\) in \(E_*\) by the faithful generic geometry. This proves the claimed equality also in the measured completion, without assuming that each hull point there has an ordinary finite multiple in the selected image or changing the right observer.

The original inside-wide contribution to (3) is
\[
          C_{*,j}=\operatorname{im}\big((E_*/E)[q]\longrightarrow T_*[q]\big)
                   \simeq (\ker\nabla_q)/U_*[q],
                                                               \tag{10}
\]
with \(U_*[q]\) embedded by actual source lifts. It is also the kernel of (2) for the wide sequence \(0\to U_*\to E_*/E\to T_*\to0\). The estimate (4) holds for this sequence too. With \(m=j+k\), the actual inclusion is \(U_*[p^m]\subseteq U_F[p^m]\), not an asserted embedding into \((P/E_{\mathcal S})[p^m]\). All these torsion measures are finite by the fixed selected certificate and its increasing layer limit in AP-006.2 §5. Additivity for multiplication by \(p^m\) gives \(\ell(U_*/p^mU_*)=\ell(U_*[p^m])\le\ell(U_F[p^m])=\ell(U_F/p^m U_F)\le\delta_{E_{\mathcal S};p,m}\). For actual output control the rest of (3) is bounded by the AP28C wide clipping allowance:
\[
                         \ell(C_{F,j}/C_{*,j})
                                     \le\delta_{E_*;p,j}.
\]
This follows since \((D/E)[q]/(E_*/E)[q]\) embeds into \((D/E_*)[q]\). One must not identify \(C_{*,j}\) with a separately lifted intersection of \(C_{F,j}\) and \(T_*\); a class of the latter may have only an outside-wide lift at the chosen depth. The bound just proved counts that distinction without throwing away the real \(B_R\). No unconditional sharpness of the recovery bound is asserted on the native W chart.

**Replay and provenance.** The checker verifies the exact integer corridor and the depth-lag comparison using independently enumerated congruence relations and integral Smith decompositions on finite fixtures. Its sharp delay examples and the example where forgetting the full outer read creates a false root are **abstract hostile checks**, not measured W torsion. Original pins: AP28G final companion `f3b793d1655fe4cdd67f9aac58e54a739ffb28fbedec22c3791ca3c2e12a93ae` §§1–4; AP28C wide companion `0a9842b0bf28b2121349fef5063277d190d713f303751718d89bdc567d943385` §§1–3; EX `8ef07545265e7de7c00a9a4247fdb729e59cffb6d40d4522f90ae785b4f1ceeb` §§1–4; FY original `8c66c8ec0d624ae3deeab531411cbdce2aa567c2b8c30b44a6b8e9d338ce9d1f` §§1–4 and shared compiler  
`d4a2e9e5ebc0336efca90b9a3dd9d34bc9f41b4c7cb14ebcbeb3698bda087337` §§1–3; FQ `cc967b6a64f7ce3c1a5ec914c78fe7068163f41dd6ca3fb6d00a4ba844863df4` §§1–4; AP-006.2 immutable stock `d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e`, blob `e866031754f1ee54a05b34506185534e38e58f00` §§2–6, for intrinsic ordinary layers, rank completion and the fixed-format weighted budget.

## Editorial scope and navigation

The bound concerns **recovery by a higher ordinary depth** on the exact primitive quotient, not the magnitude of its total capped torsion. It is not a finite-depth equality at the starting depth, and the coherent adjacent-source corrections cannot be counted separately. The inside-wide carried contribution comes from actual inside-wide lifts; it need not equal the intersection of full carried classes with the intrinsic wide subgroup. The entire original right observer remains in the divisibility test. Neither endpoint compression for simultaneous sources nor the separate FS observed comparison settles total carried loss.

- [The actual EX list and same-output splice](one-crossed-pair-compresses-the-actual-moving-terminal-family.md#2-exactly-the-retained-tests-suffice-on-the-same-arbitrary-full-output).
- [The true original observation floor and effective depth](common-integral-section-and-confined-reverse-arithmetic.md#2-consequences-at-the-true-observation-floor).
- [The moving contiguous chain in the same full original return](joint-capped-root-splice-for-moving-successors.md#2-a-moving-contiguous-chain-in-the-same-original-return).
- [The exact bulk and whole-nuisance credit](fixed-bulk-certificate-and-thin-boundary-residue.md#3-exact-bulk-credit-and-the-nuisance-credited-boundary-residue).
- [The shared coefficient bound for a selected donor list](one-shared-output-complement-for-the-moving-carried-roof.md#3-exact-coefficient-determinant-and-the-improved-cost).
- [The protected roots and wide clipping on the marked chart](protected-later-roots-and-the-wide-envelope-clipping-carry.md#3-the-outside-part-is-paid-by-one-fixed-clipping-diagram).
- [The full-right selected primitive-hull comparison](nearest-breakpoints-and-the-full-right-hull-criterion.md#3-finite-selected-primitive-hull-an-all-prime-bound-for-genuine-confined-roots-not-just-exact-selected-witnesses).
- [The distinct simultaneous-source comparison and hostile independent pair case](actual-endpoint-compression-over-the-full-regular-w-drift.md#4-exact-compression-the-surviving-hostile-case-and-the-ap28d-boundary).
- [AP-006.2 §5: successive primitive indices and the weighted all-prime inequality](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/intrinsic-comparison/geometry-from-prime-power-tests.md#5-why-the-single-weighted-image-sees-successive-indices).
- [Companion: one four-strip image and a fixed additive discrepancy](equivalent-four-strip-saturation-test.md).
- Exact replay and scope: `computations/original-w-carried-depth-and-four-strip-saturation/README.md`.

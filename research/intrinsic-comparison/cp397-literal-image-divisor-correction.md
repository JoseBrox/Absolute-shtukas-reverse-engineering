# CP397: exact rational divisor correction on the literal local-volume image

A nonsurjective native observer cannot be substituted into the surjectivity hypothesis of the Gaussian local log-volume theorem. Two things can be done without saturation. First, the source axioms force **an exact finite scalar shift for positive rational-integer divisors** in any one fixed source model. Second, the original CP397 observer and hold rows admit an explicit joint image chart with divisors \(255\) and \(7\). The shift works at staggered depths in that chart. It is not a same-depth decoder or an identification of the original physical metric with a Gaussian profile.

## A bounded calibration from the source axioms

Fix a number field and one of the source's [local log-volume families][defs], not a different family for each power or prime. At a local place write \(B_t=\pi^t o\); its log-volume is \(-t\). Joins denote lattice sums. In the corresponding [lattice realization][realization] the source's \(\operatorname{HasOrderGE}\) gives multiplication by \(s\) taking \(B_t\) into \(B_{t+e}\), where \(s\) is a positive rational integer and \(e=\operatorname{ord}_{\mathfrak p}s\). This only gives an inclusion.

For \(C\ge0\), suppose at one prime there were a strict deficit \(\delta>0\) in
\[
  \operatorname{val}(sB_0+B_{e+C})=-e-\delta .
\]
In the **surjective** bordered row \((s^N,1)\) use zero profiles and shifts \(0,-R\), where \(R=N\max_{\mathfrak q} e_{\mathfrak q}+C\) and the maximum is over the support of \(s\) together with the distinguished prime. By the [log-volume matrix axioms][volume], the shared Gaussian value of this row is zero: restriction to the first nonzero scalar column gives zero over the field, and both column labels are at most zero, so the unit one-row value is an upper bound. The [bordered realization][realization] identifies the local value with \(\operatorname{val}(s^N B_0+B_R)\). At the distinguished prime,
\[
 s^N B_0+B_R\ \subseteq\ \pi^{(N-1)e}(sB_0+B_{e+C}).
\]
Here the first inclusion uses the lower order bound for \(s^{N-1}\), which commutes with the uniformizer action, and the second uses \(R\ge Ne+C\). The local loss is at least \(Ne+\delta\). At the other primes of the finite support it is at least \(Ne_{\mathfrak q}\). The [normalized product formula][weight] and the exact house of the rational integer give
\[
 N\log s+w_{\mathfrak p}\delta\ \le\ \log(s^N+1),
 \qquad
 w_{\mathfrak q}=\frac{\log N\mathfrak q}{[K:\mathbf Q]},
 \qquad
 \sum_{\mathfrak q}w_{\mathfrak q} e_{\mathfrak q}=\log s.
\]
Letting \(N\) grow excludes a positive \(\delta\). Since the two comparable lattices have equal log-volume and the source lattice order has strict log-volume, they are equal. Translating by twists and allowing the trivial case \(n\le t+e\) proves
\[
 sB_t+B_n=B_{\min(t+e,n)} .
\]
This inference uses the global bound, not just \(\operatorname{HasOrderGE}\). It does not assert an unbordered equality for arbitrary algebraic scalars, whose houses need not be tight against the product formula.

For \(n\ge t+e\), [modularity][place] now gives
\[
 \operatorname{val}(B_t\cap s^{-1}B_n)
   =\operatorname{val}(B_t)+\operatorname{val}(B_n)
        -\operatorname{val}(sB_t+B_n)
   =-(n-e).
\]
The lower-order inclusion puts \(B_{n-e}\) inside this preimage, so they are equal. This describes the staggered finite layer \(B_t/B_{n-e}\) corresponding to \(B_{t+e}/B_n\); equivalently it identifies the lattice intervals using image plus \(B_n\), and preimage intersected with \(B_t\). For a diagonal \(D\) with several rational-integer divisors, put \(e_i=\operatorname{ord}_{\mathfrak p}s_i\). If a **labelled bounded** lattice \(X\) satisfies \(B_b^r\subseteq X\subseteq B_t^r\), then for \(n\) large enough, e.g. \(n\ge b+\max_i e_i\), the actual cutoff preimage is \(X\cap D^{-1}B_n^r=\prod_i B_{n-e_i}\). Modularity gives
\[
 \operatorname{val}(DX+B_n^r)=\operatorname{val}(X)-\sum_i e_i.
\]
Unequal depths, not a renormalized common depth, preserve the original layer. On a smaller retained sublattice one must take its **intersection** with the corresponding staggered box: the full divisor contribution need not persist, e.g. a restriction that removes the affected coordinate. This proves the bounded result directly. The controlled border limit below applies it to fixed lists of Gaussian profiles without asserting an unbordered scalar identity.

## The exact joint CP397 image

Keep the old literal order \((a,b,c,d)=(Y_{12},Y_{23},Y_{01},Y_{30})\), the four common tag holds \(B_1,\ldots,B_4\), and either or both [old fifth holds][holds]. The four tag equations are
\[
 B_1=P_0,\quad B_2=P_2+2P_1,\quad
 B_3=5P_1+3P_3,\quad B_4=85P_1-a .
\]
The full literal augmented image is exactly the two conditions
\[
 v=a+B_4+85B_3\in255\mathcal O,\qquad
 \rho=4c-2a+b-d\in7\mathcal O .
\]
Here \(\mathcal O=\mathbf Z\) or \(\mathcal O_K\) with the original integer rows extended over it. In fact \(v=255(2P_1+P_3)\) and \(\rho=7X_0\). Conversely, with \(\tau=v/255\), solve the four pins as
\[
 (P_0,P_1,P_2,P_3)
  =(B_1,\ 3\tau-B_3,\ B_2-6\tau+2B_3,\ 2B_3-5\tau).
\]
With \(X_0=\rho/7\) the remaining aggregate entries follow from the three unit pivots of \(M\), and each site can complete its aggregate on an unheld actual tag. To adjust the expanded fifth hold use the difference of the original free axes with coefficients \(111\) and \(110\). To adjust the strict fifth use the aggregate-zero unit witness
\[
 7(\mathrm{src}_{0132}-\mathrm{src}_{0321})
       -143(\mathrm{src}_{3021}-\mathrm{src}_{3210});
\]
its strict fifth value is \(7\cdot184-143\cdot9=1\). These adjustments are independent and leave all four pins and original readings intact. This proves sufficiency on the same raw coordinates, rather than via an abstract Smith relabelling. The [exact replay][checker] constructs the integer right inverse of this two-divisor chart on each of its ten coordinate vectors, and verifies the held-out caps below. Triangular unimodular output shears expose \(v,\rho\) as coordinates with divisors \(255,7\). Use their inclusion back into the original observer if keeping the old marked caps.

At fixed holds the \(A=(a,b)\) marginal has its divisor \(255\) in the short base; its held hidden image keeps the old \(7\)-constraint. The \(C=(c,d)\) marginal is onto, but its fixed-\(C\) hidden differences \((u,v')=(\Delta a,\Delta b)\) have \(u\in255\mathcal O\) and \(v'-2u\in7\mathcal O\), so **both** divisors are on its hidden side. This distinction is invisible over the protected localizations at 2 and 7 for the \(255\) part; it matters in the global image.

For a concrete second-depth control, take \(X=(-510,1020,-255,510)\) with \(a=1785=7\cdot255\), \(b=c=d=0\), and pins \((0,21,-42,-35)\). Complete each aggregate as above, make both fifth holds zero while keeping those data, and multiply the lift by \(p\in\{3,5,17\}\). Its **original aggregate and observer/hold outputs** are zero modulo \(p^2\), but its intrinsic image chart has \(\tau=7p\not\equiv0\bmod p^2\). More generally scale the same held ray by \(p^{h-1}\): at every \(h\ge1\) its old target vanishes modulo \(p^h\), while its normalized coordinate does not. One extra target depth suffices, and is necessary. For the other divisor use \(X=(1,-2,4,-1)\) with all holds zero by the same lift: only \(b=7\) is nonzero and \(\rho/7=1\). This gives the analogous exact one-digit lag at seven on the same joint carrier. These are not claims that every raw source coordinate is zero at the corresponding depth. With faithful field base change the same distinction holds comparing old depth \(p^2\) at local depth \(2e(\mathfrak p/p)\). Summing over the primes above \(p\) at matching rational depth counts \(\log p\) once, since \(\sum_{\mathfrak p\mid p}e_{\mathfrak p}f_{\mathfrak p}=[K:\mathbf Q]\). At *unchanged numeric depth* the fractions can differ: for the totally ramified cubic \(\mathbf Q(\sqrt[3]3)\) the divisor \(255\) contributes \(2\log 3/3\) at local depth two, not \(\log 3\). The corresponding rational depth \(3^2\) is local depth six. A single scalar renormalization cannot correct all unchanged numeric depths.

The surjective chart can use the source's exact bounded correction with the original inclusion and original column labels retained. Its Hadamard bound uses the **chart row masses**, not the original ambient row masses, and neither of those row-house quantities is the inherited CP397 conditional Euclidean metric. Nor does an existential Gaussian family in one field supply a compatible choice of families in all fields. These are the remaining requirements for transferring the full real/local theorem on the native marked carrier.

## Fixed Gaussian profiles: a controlled border limit

The bounded calculation also transports a **fixed finite list of the source's Gaussian profiles** by taking its actual border limit in the same model. It does not identify a limit in another chosen family. The construction below quantifies the tail error, rather than assuming a nonsurjective unbordered value.

Work at one place, using the lattice metric
\[
 d(U,V)=\operatorname{val}(U\vee V)-\operatorname{val}(U\wedge V).
\]
For a source column label \(a=(\xi,\beta)\) in its own frame, let \(U_a\) be the corresponding lattice. Put \(Q(\xi)=\sum_j \xi_j^2\log q_j\), the variance parameter in the [Gaussian Laplace axiom][laplace], and use the local values of the same family. The function \(H(a,b)=\operatorname{val}(U_a\vee U_b)\) along two labels in one fixed frame is jointly convex. Along the full diagonal line through \((a,a)\) it is exactly \(t\beta\) at \((ta,ta)\), for all real \(t\), because the join is a single lattice. The source's [parallel-line lemma][parallel] gives \(H(a,b)=\beta+H(0,b-a)\). This is used in each column's own frame; distinct columns need not share one. The two balls at zero profile belong to any of these frames.

For a positive integer \(M_0\) the lower and upper clipping errors are therefore bounded by
\[
 \operatorname{val}(U_a+B_{M_0})-\operatorname{val}(U_a)
       \le e^{Q(\xi)/2-M_0-\beta},\qquad
 \operatorname{val}(U_a)-\operatorname{val}(U_a\cap B_{-M_0})
       \le e^{Q(\xi)/2-M_0+\beta}.
\]
For the first inequality compare the pair in the same frame and shift both labels by \(-a\); for the second apply modularity and shift both by the upper ball's label. Each remaining pair with labels \(0,(\pm\xi,\text{shift})\) is the value of the integral surjective row \((1,1)\). The local-to-Gaussian inequality followed by the Laplace axiom bounds it by the displayed exponential. Put \(U_{a,M_0}=(U_a\cap B_{-M_0})+B_{M_0}\). Modularity gives the sum of those two errors as the distance to \(U_a\).

Let \(Y\) be the box of the full fixed input list. Let \(T\) be the actually surjective chart matrix, and \(X\) the [zero-equation output of its PP formula][pplog] for this box, with \(\operatorname{val}X=\Delta(T,\mathbf a)\). In particular \(X+B_{M_0}^r\) is the bordered value \(Y.\operatorname{mapSup}(T,B_{M_0}^r)\); this is the source's substitution identity, not a closed-image assumption about representatives. Let \(Y_{M_0}\) be the box of clipped inputs, and \(X_{M_0}=T Y_{M_0}+B_{M_0}^r\). An integral right inverse for \(T\) sends the input depth box onto the output depth box, so \(X_{M_0}\) lies between \(B_{M_0}^r\) and \(B_{-M_0}^r\).

For every fixed target \(B\), the map \(Y\mapsto TY+B\) is \(1\)-Lipschitz in the lattice metric. For nested inputs this follows by subtracting the modular identities for image and preimage; for arbitrary inputs sandwich them between their meet and join. The same bound applies if the common target varies with \(M_0\). Applying it first with target \(B_{M_0}^r\), then with target \(X\) to \(Y+B_{M_0}^{\rm in}\) and \(Y\), gives
\[
 d(X_{M_0},X)
 \le d(Y_{M_0},Y)+d(Y+B_{M_0}^{\rm in},Y)
 \le E_{M_0}:=\sum_i e^{Q(\xi_i)/2-M_0}
                    (e^{\beta_i}+2e^{-\beta_i}).
\]
Use the bounded divisor shift on \(X_{M_0}\) with \(n\ge M_0+\max_i e_i\). Applying the same \(1\)-Lipschitz argument to \(Z\mapsto DZ+B_n^r\) compares its value at \(X\) to its value at \(X_{M_0}\) with error at most \(E_{M_0}\). The volume of \(X\) and that of \(X_{M_0}\) also differ by at most \(E_{M_0}\). Thus the original bordered volume satisfies
\[
 0\le \operatorname{val}(DX+B_n^r)-
     \bigl(\Delta(T,\mathbf a)-\sum_i e_i\bigr)
     \le 2E_{M_0}\qquad(n\ge M_0+\max_i e_i).
\]
The lower bound follows by the monotone decrease of the bordered volumes to the stated limit. No Cauchy assertion about the balls \(B_n\) themselves is needed. An integral unimodular output shear also preserves each finite bordered value, since \([Uv\mid I]=U[v\mid I]\operatorname{diag}(I,U^{-1})\) and every border column has the same label. The corrected inherited loss is the limit for the original nonsurjective image matrix, not an unrestricted unbordered application of the source theorem. Keeping the original column labels and applying an invertible chart change on the output over the field leaves \(J\) unchanged; the inherited local log-volume loss gains exactly \(\sum_i e_i\) in the limit. The weighted estimate still uses the surjective chart's row masses, plus \(\sum_i\log s_i\) for the rational divisors. This proof controls a fixed list of profiles, not uniformly growing families. It leaves open their identification with one native Euclidean/Gaussian choice across number fields.

[laplace]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/LogVolume/Basic.lean#L134-L147
[parallel]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Convex/Bounded.lean#L57-L61
[pplog]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/RankModule/LogVolume.lean#L211-L226

[defs]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/ProductFormula/Defs.lean#L119-L158
[realization]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/LogVolume/Realization.lean#L129-L132
[place]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/Basic.lean#L45-L56
[holds]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/23ca4cb0f08438560fa3fe8de5e3748e52ddf770/research/intrinsic-comparison/cp397-common-holds-for-complementary-observers.md
[volume]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/RankModule/LogVolume.lean#L150-L156
[weight]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/NumberField/Prime/Weight.lean#L83-L90
[checker]: ../../computations/support/cp397-literal-image-divisor-correction.js

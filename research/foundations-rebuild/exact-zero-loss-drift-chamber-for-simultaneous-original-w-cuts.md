# An exact zero-loss drift chamber for simultaneous original W cuts

**AP27FV.** On the actual moving-terminal EX family compare its retained readings with the vertices of FG's fixed five edges. At every admissible fixed word length there is an interval of strictly positive regular drift, chosen before the number of cuts, on which the two rosters impose **identical left and right cutoffs on every complete original word**. Consequently the whole simultaneous source agrees, not just its marked image. In every common inherited source form the all-competitor least-volume ratio is exactly one, independent of how many cuts overlap. Outside that interval, a bounded number of additional genuine reading vertices recovers the *same* complete source exactly. Its elementary bound is cubic in word length, not in the number of cuts. The numerical interval certificates below cover the entire permitted drift range at three lengths. These are simultaneous-source comparisons, not equivalences for separate witnesses to each pair, and they neither construct a physical W norm nor prove a uniform-in-length chamber.

## 1. The actual left envelope uses three signed occupancies

Use W §1 [W], the DC balance [DC], and the exact EX and FG rosters [EX, FG]. Write \(N\ge20\) for the held word length, \(\sigma>0\) for the original common score scale, \(r=\sigma/(48000\cdot4000)\), and \(0<\omega<r/8\) for the regular drift. Keep DC's admissible \(\eta_N\) and its full exterior when invoking the held-output theorems. There is no optional frequency trim here. The regular cohorts, for \(s_i=i\omega/n\), are
\[
 (a_L(s),t_L(s))=(a_0-5r/2+s,t_0+s/16),\qquad
 (a_R(s),t_R(s))=(a_0+5r/2+s,t_0-s/16).
\]
Here \(a_0,u_0,t_m\) are the W physical center quantiles of masses \(2/3,3/4,5/6\) and \(t_0=t_m-\sigma/96000\). For each pair \((a,t)\) take the *actual* root \(u\) at the one fixed DC value
\[
 \begin{gathered}
 B(a,u,t)=\tfrac13\{g(a)+g(u)+g(t)\}-(1-2/N)u+t/N=B(a_0,u_0,t_0),\\
 g(z)=\mathbb E|Z+z|,\quad Z\sim {\cal N}(0,\sigma^2).
 \end{gathered}
\]
The shared exterior residual is obtained *after* this reading-level equation; the root is not re-solved per exterior total. Use both actual special readings \(L^\uparrow,R^\downarrow\) of EX (1) with their literal left compensations.

For \(n\ge9\), \(1\le t_*<n/2\), write \(l=t_*-1,\ k=n-t_*+1\). The retained full roster \(\mathscr R\) consists of both regular cohorts at \(0,\ldots,l,k,\ldots,n\) and both specials. The comparator roster \(\mathscr C\) of the five FG edges has regular vertices \(L_0,R_0,R_l,L_k,L_n,R_n\) and both specials. Crucially it has both regular endpoints in **each** cohort. We compare one source satisfying every vertex of a roster, not the intersection of its pair images.

For one fixed original complete 24-letter word \(w\), put \(d_j=\#(j,\text{left }4)-\#(j,\text{left }3)\), summing both right signs of pair \(j\). Denote by \(V_j\) the W central left levels. On that word the scalar lower cutoff on its own centered left score in each actual reading differs by a word-dependent, reading-*independent* constant from
\[
                   F_d=\tfrac N6\sum_{j=1}^3 g(V_j)-\sum_{j=1}^3 d_j V_j .                 \tag{1}
\]
Indeed tags 1 and 2 have constant left offsets \(A_j+c_j,-A_3\). Tags 3 and 4 have offsets \(-V_j+c_j,+V_j+c_j\), respectively. Subtracting these offsets from the original summed threshold \(N(\alpha_L-\sigma\eta_N)\) gives the sign in (1), since the only moving term of \(\alpha_L\) is \(\sum_jg(V_j)/6\). The actual varying right-pair incidences of the *word* are not averaged. Words sharing \(d\) need not have the same right profiles, fixed offsets, score frames or coefficient images. We group only the **choice of maximizing reading**; we do not identify their underlying source spaces.

Every realized \(d\) lies in \(\{d\in\mathbb Z^3:|d|_1\le N\}\). Conversely each such triple occurs among pre-score words: choose the indicated number of 4's or 3's on each right pair and fill all other positions by left1. The number of triples is
\[
               B_N=1+\sum_{j=1}^N(4j^2+2)=(4N^3+6N^2+8N+3)/3 .                            \tag{2}
\]
The shell count follows by assigning the nonzero coordinates and their signs. No lower bound on the number *after scoring* is needed.

## 2. A positive drift interval works for arbitrarily many genuine moving cuts

**Theorem.** For every fixed \(N\) in the preceding setup there is \(\delta_N>0\), depending on the fixed normalized W data and not on \(n,t_*\) or any prime, such that for every \(0<\omega<\min(\delta_N,r/8)\)
\[
                     S(\mathscr C)=S(\mathscr R)
\]
on the full original word stack. More precisely both the left and right maximal cutoffs agree on each word, before synthesis. In particular every ordinary image, its ambient prime-depth reductions and the directly imposed same-word fresh source conditions agree in their respective sorts. No fresh image is inferred by commuting an arbitrary intersection with reduction.

**Proof.** Each native level \(V_j(s)\) is real analytic in a neighborhood of \(s=0\) in each cohort. In detail \(g'(z)=2\Phi(z/\sigma)-1\), so \(g\) is real analytic. The genuine DC derivative satisfies \(B_u\le-17/30\) on the true root rectangle. The analytic implicit function theorem supplies the continued actual root. The right masses \(m=(\Phi(a/\sigma),\Phi(u/\sigma),\Phi(t/\sigma))\) are analytic. Subtract the W centers from these to get \(x,y,z\); the genuine W compensation is
\[
 W h=(-2(x-y)/3,\ 8(x-z)/3,\ -2(y-z)/3)^{\mathsf T},\quad
 W=\begin{pmatrix}m_1&1-m_2&0\\1-m_1&0&m_3\\0&m_2&1-m_3\end{pmatrix}.
\]
W has \(-\det W>1/8\), and \(v_j=2/3+h_j\) is strictly inside the central band. Thus \(V_j=\sigma\Phi^{-1}(v_j)\) is analytic as well. These are the prescribed profiles, not freely interpolated thresholds.

For any of the finitely many \(d\) and either cohort, differentiate (1) with respect to the regular path coordinate \(s\). If its derivative is identically zero near zero, the function is constant there. Otherwise its Taylor series at zero has a first nonzero coefficient, and its sign is fixed on a sufficiently small positive interval, even if the derivative *at zero* vanishes. Take a common positive interval for these finitely many classes and both cohorts. On it each regular left maximum is at one of that cohort's two endpoints, regardless of which interior \(s_i\) are tested. Both endpoints and both special readings belong to both rosters. Consequently their exact left cutoffs agree, with no bound on a collar substituted for equality. FP companion §2 independently proves exact right-cutoff equality for these same complete words on the full allowed drift, including the exceptional almost-all-\(2+\) words and the original minus-3 contrast. Hence within every individual word both actual summed restrictions are unchanged. The literal whole source and synthesis agree. This reasoning uses only a word's own unchanged frames, with no simultaneous Hilbert or scalar realization of the different active frames. \(\square\)

The scale order is noncircular. EX §3 chooses the positive \(I\to J\) probe and actual total window \(U\), then \(\lambda<\min(r/128,\mu\sigma/100)\), then \(\eta<\lambda/16\). All original margins are valid for every \(0<\omega<r/8\). Fix the positive \(\omega\) of the theorem before varying \(n,t_*\). The two specials may move their earlier addresses with the grid but are retained in *both* rosters; they need no monotonicity. There remain genuine distinct regular vertices, common positive earlier and terminal overlap, and strictly moving original terminal bands (EX (2)–(5)). For example \(t_*=\lfloor n/3\rfloor\) gives unboundedly many retained outside carriers as \(n\) grows. The EX arithmetic debit for a *different*, unstrengthened pair-list comparison is not being set to zero.

For every faithful finite realization preserving these actual word restrictions and their synthesis, take the same positive-definite ambient source form, restrict it unchanged to both comparisons and use the same held target \(Y\). The FP pulled-back spaces \(U,U'\) are identical, so their two least-lift forms agree on every \(y\in Y\). This is equality on **all competitors**, not just the certified lower lift. In FP's notation \(A=U\ominus U'=0\): the angle determinant is the empty product one and the uncapped log-volume debit is zero. There is no nontrivial singular value being measured in this case. This works for an inherited physical counting form whenever supplied; it neither manufactures that form nor identifies it with W's coefficient Gram. Changing the metric between rosters is outside the statement.

## 3. Full width: exact completion by actual reading vertices

Without restricting the permitted \(\omega\), pick for every \(d\) in (2) one actual vertex of \(\mathscr R\) maximizing (1), breaking ties by the fixed roster ordering. Adjoin these vertices to \(\mathscr C\), discarding duplicates, and call the result \(\mathscr C^+\). Then
\[
              \mathscr C\subseteq\mathscr C^+\subseteq\mathscr R,\qquad
              |\mathscr C^+\setminus\mathscr C|\le B_N,\qquad
              S(\mathscr C^+)=S(\mathscr R).
\]
Every complete word obtains its precise left maximum at its own selected genuine vertex. Its original right maximum was already attained in \(\mathscr C\) by FP and cannot increase past \(\mathscr R\)'s equal maximum. The same full-source, ordinary, fresh and metric consequences follow. This is a sufficient stock of extra **vertices for simultaneous sources**; it need not be minimal and does not supply a list of independent pair witnesses.

In fact the occupancy argument also works for an arbitrary finite collection of original W §1 readings on the same word stack with the same shift conventions, contrasts, coefficient synthesis and no reading-dependent frequency trim. Alongside the left class \(d\), use the separate right signed occupancies \(b_j=\#j+ -\#j-\). For fixed \(b\) the reading-dependent right cutoff is \(N\alpha_R-\sum b_jt_j\); the \(-N\sigma\eta_N\) term is constant. The own centered right contrasts of the word never have to match those of another word with the same \(b\). The admissible \(b\) satisfy \(|b|_1\le N\) with \(N-|b|_1\) even, because each canceled opposite-sign pair uses two slots. Conversely zeros left over after realizing the nonzero coordinates can be filled by such pairs. Summing the shells of that parity (including the origin once for even \(N\)) gives \((2N^3+6N^2+7N+3)/3\) classes. Taking **one maximizer per left class and one per right class**, not a product of the two class counts and not one independent source per class, gives at most \(2N^3+4N^2+5N+2\) original vertices preserving both extrema word by word. A maximal reading for the left cutoff need not maximize the right; the same original full source satisfies them both. The result is exact at fixed \(N\) and independent of the original roster size, not uniform in tensor length. It concerns a fixed W score and column geometry, not an unrestricted gluing theorem on arbitrary charts.

## 4. Certified finite-length full-width tests

The included exact checker strengthens the small-interval claim to the **whole** \(0\le s\le r/8\) on both regular cohorts at \(N=20,32,64\) for the original W/DC score equation. In the following table the lower bounds are on \(|dF_d/ds|\), not a sampled score or an angle.
    
| \(N\) | Class count per cohort | Lower bound, \(L\) | Lower bound, \(R\) |
| --- | ---: | ---: | ---: |
| 20 | 11,521 | 0.002636 | 0.001090 |
| 32 | 45,825 | 0.068004 | 0.008048 |
| 64 | 357,889 | 0.001725 | 0.004147 |

Scale physical coordinates by \(\sigma\), which leaves the derivative of the unnormalized physical cutoff with respect to the physical drift unchanged. For \(a'=1,t'=\pm1/16\), use the exact derivative
\[
 u'=-\frac{(2m_1-1)/3+t'((2m_3-1)/3+1/N)}
                   {(2m_2-1)/3-1+2/N}.
\]
Set \(m'_j=\phi(t_j)t'_j\) in these standardized coordinates, where the three input levels are \(a,u,t\). If \(H\) denotes the linear right-hand-side map in the W equation, then \(h'=W^{-1}(Hm'-W'h)\), \(V'_j=h'_j/\phi(V_j)\), and
\[
                       F'_d=\sum_j\bigl(N(2v_j-1)/6-d_j\bigr)V'_j .
\]
The replay encloses \(a,t\) throughout the full path and uses the proven \(u_0\pm3r\) rectangle for \(u\), not a sampled numerical root. Each matrix division stays in an interval excluding zero. All computations use rational alternating-series bounds for the normal density and distribution, a Machin enclosure of \(\pi\), monotone inversion, and outward fixed-point arithmetic on integer endpoints. The final signs are exhausted over (2); endpoint and occupancy controls separately check the literal roster and the different right/left labels. These examples certify the *cutoffs*, not physical existence of an entire finite Hilbert model or satisfaction of a particular externally fixed \(\eta_N\) tail criterion at a small length. The qualitative theorem holds at every allowed fixed \(N\) even without a computed nonzero derivative. It gives no lower bound for \(\delta_N/\sigma\) uniform as \(N\) increases. Positive cost outside the five-edge chamber is not proved.

**References.** [W] *Ordinary clocks on a nonfactorized prime aperture*, §1, project commit a15c06d1d6b1f96e61b7942ed9d9d34381403875, Git blob 4ec4ba21b29038f0eb9bf2f54962922378587d44. [DC] *Two original active totals and a coupled compensation gate*, §1. [EN] *Strict native insertion with arbitrarily many moving terminal bands*, §§1,3. [EX] *One crossed original pair compresses a genuinely moving-terminal W family*, §§1–3. [FG] *A fixed five-edge comparator on both original EX collars*, §1. [FP] *One exact right-window identity and the real angle of a simultaneous original lift*, §§1–4. The present argument supplies exact left equality in the positive drift chamber and the signed-occupancy completion at full width; FP's prior unconditional right identity, not a new covariance formula, supplies the other half.

## Editorial scope and navigation

At each admissible fixed word length the chamber gives equality of the original simultaneous sources word by word, independently of the number of cuts. It yields equality of all least lifts in any one common supplied faithful form, not a construction of such a form. The full-width certified examples concern the scalar cutoffs at the three tested lengths only. The polynomial stock of sufficient genuine vertices, the small drift width and the conditional companion bound are not uniform in word length. Neither work combines independent pair-image witnesses or evaluates a positive real metric defect outside this chamber.

- [W: original compensated profiles](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md#1-three-moving-original-marks-and-the-compensating-profiles).
- [DC: the actual compensated family](two-original-active-totals-and-a-coupled-compensation-gate.md#1-two-original-right-slots-one-fixed-compensated-family).
- [EN: genuine old moving terminal bands](strict-native-insertion-with-arbitrarily-many-moving-terminal-bands.md#1-one-fixed-exterior-and-strictly-nested-genuine-old-terminal-bands).
- [EX: exact retained tests on the same full output](one-crossed-pair-compresses-the-actual-moving-terminal-family.md#2-exactly-the-retained-tests-suffice-on-the-same-arbitrary-full-output).
- [FG: the fixed five-edge comparator](bilateral-five-edge-comparator-and-directional-native-debits.md#1-five-actual-edges-with-the-old-extrema-and-one-unchanged-output).
- [FP: prior right-window identity word by word](identical-right-source-and-the-simultaneous-full-lift-angle.md#2-exact-equality-of-the-right-restriction-on-every-full-word).
- [FV companion: an outer retraction with a conditional fixed-length angle floor](fixed-outer-retraction-and-conditional-kernel-angle-floor.md#3-numerical-control-in-one-supplied-form).

The exact computation README and replay inputs are staged under `computations/original-w-simultaneous-drift-and-kernel-angle/`.

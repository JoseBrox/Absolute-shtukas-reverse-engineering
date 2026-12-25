# The hidden marked delay when the switch prime is a nonunit prime

**Abstract.** On the very same marked diagram switched to \(p=2\) or \(7\), the actual first-tag measurement \(m=q_1 A_0\) has genuine chain-length-dependent delay. The protected quantity is the measured return coordinate \(m\), not the unnamed gauge \(A_0\) or a saturation of it. With \(r\ge3\), the measured directly fresh and actual raw reports differ after the first gap at \(H=r+1\) and first re-agree at \(H=n+2r-1+v_p(q_4)\). The original observation slack links this measured coordinate to the outside input exactly; it does not make the earlier outside loss chain-dependent. Artuskg's original draft remains external and unmerged, and the proof does not assume its general recovery results.

In Artuskg's unmerged proposal [#79](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/79), keep the actual signed entry-11 carrier, labels \(1,4\), fixed observation and sharp-delay wiring of §8. Change the **switch prime** to \(p=2\) or \(7\) both in the switch and in all of that diagram's optional exponents. The outside input then loses a digit at a depth independent of the number of stages, as the primary explains. Nevertheless the diagram's **already present first-tag measurement** can retain a genuine stage-dependent raw/fresh delay. We give its exact joint report with the outside input, from a complete local lift calculation on the original raw slots. This is a consequence of the draft, not an attribution of this extra calculation to the draft, an adoption of its general claims, or an alteration of the wiring.

## 1. What is read on the physical carrier

Use the actual fixed entry-11 signed form \(H_{\rm fix}\) on \(181=3\cdot25+6\cdot16+5\cdot2\) stable readers, with the original opposite arrows \(-N^{\mathsf T}\), and use the stated old zero probes. In particular at 2 those two probes remove their two extra top-bit testers by the original \(-I_2\) pairing; the stable reads \(a,b\) are the supplied integral split reads and are not halves taken in a residue ring. The original weights here are
\[
 q_1=126,\qquad q_4=-98,\qquad
 v_p(q_1)=1,\quad b=v_p(q_4)=
              \begin{cases}1 &(p=2),\\2 &(p=7).\end{cases}
\]
Write \(b\) only for this valuation in the formulas below. A zero-terminal gauge \(g=(g_1,g_2)\) has, on each tag, the actual reads \(\delta a=7g\), \(\delta f_i=q_i g\), independently of the unobserved stable \(b\)-reading in the source stock. We work relative to the zero terminal \(O\). In the current notation \(\alpha(g)=g_1,\ \beta(g)=g_1+p^r g_2\), with integer \(r\ge1\). The actual \(j=1\) \(\alpha\)-terminal of the first row is \(A_0\); the last \(\alpha\)-signal \(A_n\) is the copy of the relative origin, hence zero. The first-tag measurement vertex sharing 1 with the terminal of \(A_0\) and 0 with \(O\) reads
\[
                     m=q_1 A_0 .
\tag{1}
\]
Indeed the actual port is \(x_1=f_1-18a\), and \(18\cdot7=q_1\). Equality is literal also modulo each prime power. At finite depth an underlying zero gauge may not be unique. Our supplementary reported quantity \(m\) is the actual already-present return read, **not** that gauge and not a division of (1). The actual fixed outside rows remain \(p^r x=m+p^{r+1}t,\ y=x\).

We recall why the finite analysis below really is on the raw vector equations, rather than a scalar proxy. The ordinary supplied kernel lift at each receiver reads (1) of #79, and the same lift plus the unit Smith profiles gives the zero-return marks modulo each depth. At a positive receiver one may choose the physical stable reader \(q_i g\,D_4\) on each tag. The original \(D_4\) has \(f=1\), both probes zero, and actual raw coordinates
\[
             D_4=-e_{19}+e_{26}+e_{28}+e_{29}-e_{35}
                       +e_{42}+e_{46}+e_{47}.
\tag{2}
\]
Adjusting to this choice is a supported radical difference with zero \(f_i\), and therefore does not change the return. At 0 use the original kernel lift and a single common 0-reader per terminal, with an independent adjustment of the unused \(b\)-reading if necessary. At an unrestricted optional or measurement vertex, choose the literally matching full readers at 1 and 0; its intended return is then the original difference of their marked \(f_1,a\) and its private optional slacks can be set independently. Conversely any actual solution gives the marked equations by applying the fixed \(f\) and the given original split reads. Therefore the following scalar **equations** are necessary on the native words and also sufficient after putting each tested positive reader on the same literal \(D_4\) and attaching the original other slots. All 64 rows of a switch relation are satisfied, not only their \(f\)-readouts. This reduction neither reconstructs the native lattice nor presupposes any result about arbitrary joint operations.

## 2. Exact finite lift on every cell

Fix \(p\in\{2,7\}\), absolute depth \(H\ge1\), and \(E_H=\mathbb Z/p^H\). Write \(p^0E_H=E_H\), \(p^HE_H=0\). For the \(k\)-th row of the staircase (\(0\le k<n\)), the actual signals are
\[
 a_{k,0}=0,\quad a_{k,1}=A_k,\quad a_{k,p}=A_{k+1},\qquad D_k .
\]
Each index \(j=0,\ldots,p-1\) has fresh zero terminals \(U,V\), with \(\beta U\) compared to zero, \(\beta V\) to \(D_k\), \(\alpha U,\alpha V\) compared to \(a_{k,j},a_{k,j+1}\) and the original optional \(q_1(V-U)\in p^{k+r}E_H^2\). Explicitly the comparison equalities from the original (19) are
\[
\begin{gathered}
 q_\ell(U_1-a_{k,j})=q_\ell(V_1-a_{k,j+1})=0\quad(\ell=1,4),\\
 q_1q_4(U_1+p^r U_2)=0,\qquad
 q_1q_4(V_1+p^r V_2-D_k)=0 .
\end{gathered}                                                     \tag{3}
\]
For \(\alpha\) use the original \((G,H;H,G)\) wiring: the two \(\beta\) rows identify repetitions of the same signal. For \(\beta\) use \((G,H;G,H)\): the individually automatic \(\alpha\) equalities and both \(\beta\) rows give exactly the product weight. Thus (3) retains both nonunit factors before *taking their annihilator ideals*. It does not divide a modular equation by \(126\) or \(-98\). The optional test is exactly the original two tag rows with private slacks.

Define
\[
 \begin{gathered}
 A=(H-1)_+,\quad B=(H-1-b)_+,\quad
 L_k=(\min(H,k+r)-1)_+,\\
 C=\min(B,r),\quad W_k=\min(B,r+L_k),\quad
 S_k=\max(L_k,C),\quad T_k=\max(L_k,W_k).
 \end{gathered}                                                     \tag{4}
\]
The two \(\alpha\) rows require equality modulo \(p^A E_H\) since the smaller valuation is 1, the \(\beta\) rows impose equality modulo \(p^B E_H\), and both coordinates of the optional difference must belong to \(p^{L_k}E_H\). These are ideals of the *given* ring, also at depth one, not normalized rational equations substituted for (3).

For a prescribed intermediate step \(\Delta=a_{k,j+1}-a_{k,j}\), the exact cell test is
\[
 a_{k,j}\in p^C E_H,\qquad
 \Delta\in p^{L_k}E_H,\qquad D_k-\Delta\in p^{W_k}E_H .
\tag{5}
\]
For proof \(A\ge B,L_k\), so the first coordinates can be replaced by their prescribed signal values, without changing either test. Necessity of \(a_{k,j}\in p^C E_H\) follows from the first \(\beta\)-row. Subtract the \(\beta\)-rows modulo \(p^B\) and use the allowed second-coordinate difference to obtain \(D_k-\Delta\in p^{W_k}E_H\). Conversely choose \(U_2\) with \(p^r U_2\equiv-a_{k,j}\) modulo \(p^B\), and choose \(\omega\in p^{L_k}E_H\) with \(p^r\omega\equiv D_k-\Delta\) modulo \(p^B\). Both choices exist by the two actual ideal conditions in (5), even when their right sides are zero forced by a shallow depth. Set \(V_2=U_2+\omega\). Then (3) and both optional coordinates hold, and §1 gives the native vector witnesses. There is no prescribed extra \(\beta\) value on the final endpoint beyond the actual last \(V\)-comparison.

Consequently the exact \(k\)-stage projection retaining \(A_k,D_k,A_{k+1}\) is
\[
 A_k\in p^{S_k}E_H,\qquad
 D_k-A_k\in p^{W_k}E_H,\qquad
 A_{k+1}-p A_k\in p^{T_k}E_H .
\tag{6}
\]
The first step is \(\Delta=A_k\); the \(j=1\) cell exists even when \(p=2\) and forces \(A_k\in p^C\). Every step must be congruent to \(D_k\) mod \(p^{W_k}\) and divisible by \(p^{L_k}\), giving the final condition after summing all \(p\). Conversely take the first \(p-1\) increments equal to \(A_k\) and use the last increment for the indicated endpoint correction. The corrections in (6) make that last step have the same \(p^{L_k},p^{W_k}\) residues; every initial met signal lies in \(p^C\) because \(W_k\ge C\). So (5) holds in every original cell. The \(\alpha\) and \(\beta\) signal terminals can be lifted separately as \((a,0)\), \((D_k,0)\), respectively, since each named signal terminal is compared only on its indicated channel. Reusing the same terminal in every comparison preserves its full raw vectors from §1.

## 3. Exact repetition and two different depth thresholds

Temporarily denote the endpoint of the ladder by \(A_n\); below it is fixed zero as in the draft. The sequences \(S_k,T_k\) are nondecreasing and can increase by at most one per stage, by (4). Dropping the \(D_k\)'s existentially, the exact endpoint conditions from (6) are
\[
       A_0\in p^{S_0}E_H,\qquad
       A_n-p^n A_0\in p^{T_{n-1}}E_H .                             \tag{7}
\]
Necessity follows on telescoping the actual stage differences since \(T_k+n-1-k\ge T_{n-1}\). For sufficiency take \(A_k=p^k A_0\) for \(k<n\), so each satisfies its first condition by \(S_k\le S_0+k\), and use the entire last endpoint correction in the last row. Choose \(D_k=A_k\) at each row and apply the actual lift just proved. No changes were made to the count of comparisons, the terminal \(A_n=0\), or the existing observation. Equivalently a directly backwards elimination has \(d_n=H\) and \(d_k=\max(S_k,\min(T_k,d_{k+1})-1,0)\): solvability for the next endpoint requires precisely \(pA_k\in p^{\min(T_k,d_{k+1})}E_H\). Equations (7)–(8) evaluate that recurrence rather than assuming any graph invertibility.

Thus for \(A_n=0\) the exact feasible first \(\alpha\)-signal is the ideal \(p^{d(H)}E_H\) where
\[
 \boxed{\quad
 d(H)=\max\!\left\{\,0,\ \min(H,r)-1,\ \min(B,r),\
                     \min(B,n+2r-2)-n\,\right\}. \quad}            \tag{8}
\]
Indeed \(A_0\) must meet \(S_0\) and \((T_{n-1}-n)_+\); \(L_{n-1}-n\) is dominated by \(L_0=\min(H,r)-1\), and \(W_{n-1}=\min(B,n+2r-2)\) since \(B\le H+r-1\). All statements are about existence of native witnesses, not equality of chosen gauges.

Ordinarily the nonzero integer weights in (3) enforce the corresponding exact \(\alpha,\beta\) comparisons in the torsion-free lattice. The same divisibility calculation for the optional test gives \(L_k=k+r-1\), \(C=r\), \(W_k=r+L_k\) without the depth cap. This is a divisibility test at \(p\) on whole integer witnesses, not cancellation of any modular equation. Equations (5)–(7) with these ideals in \(\mathbb Z\) give the full ordinary first signal ideal \(p^D\mathbb Z\) for
\[
                          D=\max(r,2r-2).
\tag{9}
\]
For example, the last endpoint \(0\) subtracts \(p^n A_0\), which is divisible by \(p^{n+2r-2}\) exactly when required by (9). The same explicit step fillings can all be made integral: second coordinates are the exact integer quotients of differences already divisible by \(p^r\), and the native full-reader lift preserves all original marked rows. The already present measured return is \(m=q_1A_0\), hence its ordinary ideal is \(q_1p^D\mathbb Z\), not the unnamed gauge ideal or its saturation.

The complete fresh projection **retaining the existing first-tag read** alongside the outside \(x,y\) is consequently
\[
  y=x,\qquad m\in p^{\min(H,1+d(H))}E_H,\qquad
                m\equiv p^r x\pmod{p^{\min(H,r+1)}E_H}.            \tag{10}
\]
The last congruence is just existence of the original observation slack. In particular it never removes any marginal value of \(m\), since \(1+d(H)\ge \min(H,r)\). Conversely all three conditions lift by (7) and the given observation row. The ordinary joint report has \(x\in p\mathbb Z,\ m\in q_1p^D\mathbb Z,\ y=x\) independently, because \(1+D\ge r+1\); its raw reduction at the switched prime is the corresponding product with \(m\in p^{\min(H,1+D)}E_H\). At another residue prime \(\ell\ne p\), each optional \(p^{k+r}\) and the factor \(p^r\) in the channel definition are units. Thus arbitrary \(\alpha\) and \(\beta\) readings in each cell can be matched exactly before multiplying by \(q_1,q_4\), even if those **weights** remain nonunits at \(\ell\). The observation slack is also freely solvable. Both raw and fresh joint reports there are \(x\) arbitrary, \(m\in q_1 E_H^{(\ell)}\), \(y=x\), with no division by a nonunit. The real report is the scalar extension of the ordinary joint report.

Here is the remaining genuine delay. The outside \(x\)-projection of (10) is full exactly through \(H=r+b\) and then is \(pE_H\), as in the primary. For the **measured** \(m\), fresh and raw are both zero through depth \(r\). At \(H=r+1\) the fresh first nonzero \(p^r\) digit is absent from raw. At \(r+b+1\), \(d(H)\) becomes at least \(r\). For \(r=1,2\), this is \(D\), so the measured reports then re-agree. But for \(r\ge3\), \(D=2r-2>r\); (8) reaches \(D\) exactly when \(B\ge n+2r-2\). For \(H\ge r+1\) and \(d(H)<D\), the fresh nonzero exponent \(1+d(H)<H\) and smaller raw ideal are genuinely distinct in the **actual measured port**. Thus, for \(r\ge3\),
\[
 \boxed{\qquad
 \text{first subsequent raw/fresh re-agreement for }m\text{: }\quad
                    H=n+2r-1+b ,
 \qquad}                                                          \tag{11}
\]
and (10) gives joint re-agreement then too. This is an \(n\)-dependent internal measured delay on the same truly switched diagram, even though its outside input loss is detected immediately by a fixed first cell. It is not a failure of recovery for the outside \(x\) sequence at the switched primes and does not change the prime in the draft's other-prime controls retroactively.

**Exact provenance and controls.** Artuskg (AI-assisted research), unmerged draft #79, published proposal commit `6b239be28246718557a2a0408387d77dbec36344`, article `research/foundations-rebuild/recovery-under-joint-receiver-equations.md` blob `f5a6f3da81fee2931474d181de460d744211cfea` §§1, 8 (19)–(21), 10; draft checker blob `df9c641df5788d0b0ef1b5bbbfce57016ef56da0`, lines 207–289. §8's marked sharp-delay diagram selects **5 or 11**, and §10's 2/7 tests reduce those same already selected diagrams at other primes. This is a genuine change of their selected \(p\), not a rerun of those tests. Native sources at `d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e`: signed repair blob `7ca1355e6543cf04abcc4a24c619c9ab99dcb376`; overlapping marked receivers blob `44492ef842b47e5fdaaaeabf69c32f60d2f75934` §§1–3; differing overlaps and signed kernel blob `1ef45d2bd90def6142dd174dc1e9191a8501db21` §§1,3; partition test blob `911806e7c0ff4b4040068329bd81ecd99b0d2e10` §1. The actual committed origin of the signed repair data is `c0f393b98f966e9a48aa042d21852684ad008264` (there: note blob `32c9ca52e242797a9fba00cfbda7fa2f2bc97f8d`, native checker blob `984bad3db25c0fa9158bcd861f72a9f73ff74a09`), not another pole or unsigned model. The replay starts from these reviewed stable reads and the exact literal equations: it checks projected finite joint rows and literal replacement of scalar reads by the actual 64-coordinate direction, not a reconstruction of \(H_{\rm fix}\) or evidence of any general recovery test.

## Navigation and verification

- [Artuskg's fixed draft §8](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6b239be28246718557a2a0408387d77dbec36344/research/foundations-rebuild/recovery-under-joint-receiver-equations.md#L466-L522) uses the switch prime 5 or 11 for its boundary; the current result keeps its original wiring but switches the chosen prime to 2 or 7.
- The signed stocks are the [original signed repair](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/intrinsic-comparison/sixteen-letter-max11-k-prime-seven-four-copy-repair.md), [native cycle §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/different-receiver-overlaps-and-the-cycle-obstruction.md), and [stock native cycle checker](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/check-actual-cyclic-native-overlap.js).
- [Primary: the outside-input delay](first-nonunit-switch-failure-on-the-original-entry11-receivers.md).
- [Exact replay README](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-entry11-nonunit-switch/README.md); the companion checks the actual measured report, not a purported finite construction of a different carrier.

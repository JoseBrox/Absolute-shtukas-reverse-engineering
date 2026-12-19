# Which matrices act on every pasted slot section?

Use the [actual CP-375 chart orders and 96 setwise arrows](projected-read-pasting.md). Over a \(T\)-algebra \(R\), write \(I_k=U^kR\), \(J_k=2I_{2k}+I_{k+7}\), \(A_k=\operatorname{Ann}(I_k)\), \(B_k=\operatorname{Ann}(J_k)\), \(T=\mathbb Z[\zeta_{15}][U]/(U^7-6)\). Let \(E\) be the original linear equalizer (a shared total \(B\in I_7\)), and \(F\) the globally generated algebra (totals \(B+j_m\) with \(j_m\in J_m\) as in [CP-373](slot-product-and-marked-pasting.md)). The six physical first coordinates are independently \(I_m\). We classify a single constant \(R\)-linear matrix on the four slots at every chart, requiring fixed literal output agreement and membership in the corresponding \(E\) or \(F\). A raw overlap test without membership is a different condition.

## Exact matrix tests

Reorder into pair blocks \((00,11),(01,10)\). For target weight \(m\), other weight \(n\), write the own block \(P=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\), cross block \(Q=\left(\begin{smallmatrix}e&f\\g&h\end{smallmatrix}\right)\), and let
\[
 \rho=a-b+c-d,\quad \gamma=b+f-c-h,\quad \epsilon=(e-f,g-h),\quad t=b+d+f+h .
\]
For \(E\), the criterion is \(\epsilon\in A_n^2,\ \rho\in A_m,\ \gamma\in A_7\) on each block and \(t_4-t_5\in A_7\). For \(F\), add \(f,h\in B_n,\ b-c\in B_m\), and replace the total condition by \(t_4-t_5\in C_R=(J_4:U^7)\).

On any shared pair the two charts have different other-pair names. Vary that other component's signed input independently at one end; equality forces \(\epsilon\) to kill \(I_n\), and in \(F\) independently vary its correction to force \(f,h\) to kill \(J_n\). On a reversing arrow, keep the same physical first value \(x\) and its total \(B+j_m\). The two formulas read \((a-b)x+(b+f)B+bj_m\) and \((d-c)x+(c+h)B+cj_m\). The three conditions on \(\rho,\gamma,b-c\) are necessary by independent variation and sufficient for both words, as \(I_7,J_m\subseteq I_m\). Examples of the needed arrows are `0123 -> 0213`, `0213 -> 0312` (pointwise), and `0123 -> 1302`, `0213 -> 2130` (reversal). With overlap conditions alone, weighted coordinate ideals hold automatically. The new totals are \(t_mB+(b+d)j_m\); requiring the equal totals in \(E\), or the appropriate residues in \(F\) with common reference \(t_5 B\), gives exactly the last test. In particular the absolute long tag in \(I_7/J_5\) is carried to \(t_5\) times itself; equality to the old tag is not assumed.

Over \(T\) the annihilators vanish. For \(E\), use \(u=a-b,\ v=b+f\) and write
\[
 P=u\,\mathrm{Id}+(b,c)^{\mathsf T}(1,1),\qquad Q=(v-b,v-c)^{\mathsf T}(1,1).
\]
The shared total multipliers are \(t=u+2v\), and the algebra is a free rank-seven module of matrices. Each physical coordinate transforms by \(x\mapsto ux+vB\); some different matrices have the same action. For \(F\) the cross blocks vanish and the own blocks are \(u\,\mathrm{Id}+v\,\mathbf 1\) (where \(\mathbf 1\) is the all-ones matrix), with \(t_4-t_5\in(2U,U^4)\). This is a rank-four matrix algebra. For integer entries the condition is \(t_4\equiv t_5\pmod{6}\), from the constant Apéry slot of the ideal. Requiring both \(E\) and \(F\) retains the \(F\) block form and imposes exact equality of the two totals. These weighted classes are algebras under composition; raw agreement alone is only a comparison module in general.

## Fresh finite matrices versus actual actions

Set \(u=a-b,\ v=b+f\), so \(t\equiv u+2v\bmod A_7\). In \(E\) take three free coordinates for the four values \(u,v\), with their trace mismatch in \(A_7\), and the other independent coordinates \(\rho,\gamma,\epsilon\). This gives \(R^7\oplus A_4^3\oplus A_5^3\oplus A_7^3\); the last summands are the quotient by the integral matrix image. For \(F\), put \(\Delta=b-c\), so \(\gamma=\Delta+f-h\). Since \(A_7\subseteq B_4\subseteq B_5\), the remaining independent coordinates use \(\Delta\in B_4\) on both blocks, \(f\in B_n\), and \(\gamma\in A_7\). The resulting module is
\[
 R^3\oplus C_R\oplus A_4^3\oplus A_5^3\oplus A_7^2\oplus B_4^3\oplus B_5.
\]
Only \(R^3\oplus C_{\mathrm{im}}\), \(C_{\mathrm{im}}=(2U,U^4)R\), comes from integral \(F\) matrices. These are module parameterizations, not product formulas for the summands.

At bad integer depth \(h\ge2\) the fresh condition \(C_R\) equals \(C_{\mathrm{im}}\) (\(I_4\) at 2, \(I_1\) at 3); at depth one \(C_R=R\). In monic coefficient layers the quotient of fresh by integral-image matrices has length 48 for \(E\) at either bad prime. For \(F\) the lengths are 73/86 at 2 and 70/75 at 3, at depths \(1\) and \(\ge2\), respectively. These follow from the independent parameters, using \(U^7=6\) in each of the seven slots of every free coefficient lane. The \(A_k\) terms vanish on reduction by one integer depth; the \(B_k\) terms vanish after at most two. The extra depth-one \(C_R/C_{\mathrm{im}}\) has no incoming image modulo integral matrices. Good primes have no quotient.

The quotient of **actions on sections** can be smaller. In \(E\) changes to \(u_m\) in \(A_m\) and to \(v_m\) in \(A_7\), and only these, are invisible. Thus the trace mismatch is adjustable by \(A_5+2A_7\), giving the effective quotient \(A_7/(A_5+2A_7)\): two dyadic slots at each positive depth and zero elsewhere. The short scalar \(6^{h-1}\), long zero, is an actual nonlifting dyadic action. In \(F\) the physical formula is \(u_m x+v_m(B+j_m)-f_m j_m\). The test for matching on \(E\) still forces changes to \(u,v\) in those same annihilators, which also kill \(j_m\). The \(f\) term is invisible on long pairs while on short pairs it gives \(B_5/B_4\). This is independent of the effective trace mismatch, so the exact action quotient is
\[
 (B_5/B_4)\ \oplus\ C_R/(C_{\mathrm{im}}+A_5+2A_7).
\]
At depth one it has two dyadic slots \(R/I_2\), zero triadic slots; at higher depths it has one dyadic and two triadic slots from \(B_5/B_4\). For a sharp active \(F\) operator take both short outputs \(f(T_{\rm long}-T_{\rm short})\) and long output zero; here \(T_{\rm short},T_{\rm long}\) are the chart's two totals and \(f=6^{h-2}U^2\) at 2 or \(6^{h-2}U^4\) at 3. It kills \(E\), but a single short correction \(U^{11}\) or \(U^8\), respectively, yields a nonzero output. Every integral-image operator killing \(E\) kills \(F\), by the block-diagonal form and the identical possible inputs on an individual pair. The new effective modes vanish after one reduction, unlike the physical product gap.

## Pointwise, transported, and bit-cut controls

For fixed \(E\) input, imposing only pointwise literal tests with weighted local \(E\) re-entry drops the \(\gamma\) condition; integrally the module has rank nine. For instance, placing the common total as \((B,0)\) on each ordered pair preserves pointwise agreement and agrees if output slots are transported with the ordered charts, but fails fixed physical agreement on a reversal. Comparing transported outputs on the *same* stationary input is not the co-transported ordered input complex. In particular the identity map passes the fixed test but fails the former transported comparison on a short anti-pair at triadic depth one.

At a fixed one-bit cut, precisely one word of every complementary pair is visible (at a weight where it occurs). This time the output must be independent of hidden input, not simply agree on an overlap. By using sections with all visible words zero, vary \(B\) and the independent \(j_m\) in the hidden coordinates. On a retained word the invisible part is \(v_mB\) for \(E\), and \(v_mB+(v_m-f_m)j_m\) for \(F\). The exact cut conditions are \(v_m I_7=0\) and, for \(F\), \((v_m-f_m)J_m=0\) as well. If these hold the retained action is the typewise scalar \(u_m\); it descends to every literal coordinate drop. Integrally this gives a common scalar action in \(E\), and typewise scalars congruent by \((2U,U^4)\) in \(F\). Pair-sum-and-duplicate is stationary in both full diagrams but fails this descent: identical visible words with different hidden totals give different visible outputs. This is descent to the projected image, not ambient commutation with zero fill.

**Reproduction.** [The checker](../../computations/check_stationary_slot_operator_algebra.py) uses the 96 actual arrows, all old and generated input generators, and matrix and effective-action constraints at \(2,3,5,7\) and depths 1–4 (112 monic lanes). This is the stationary algebra for declared physical slot operations, not a reconstruction of weighted tensor multiplication or arbitrary alphabet change.

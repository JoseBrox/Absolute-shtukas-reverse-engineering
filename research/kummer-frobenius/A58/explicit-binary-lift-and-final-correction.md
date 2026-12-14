# A291–294 — Both binary mixed-primal layers, explicit final-stage correction, and the remaining order-four Artin sum

A-048, F0.5c-A; [CP-A58 and pins](../../../checkpoints/CP-A58-explicit-binary-lift-and-final-correction.md). All arithmetic is on the actual AT-1 fiber, CB77 marked image, A210 case W[3], IR2/IR16 marked roots and A286–290 lattices. No new assumption of a free arithmetic Galois image.

## A291. Actual explicit simultaneous binary lift

Keep the A289 mixed coordinates \((x_0,x_1,x_1+x_2,x_3+4x_4,x_4)\), their moduli
\[
 Q_h:(16,32,64,256,32),\quad Q_1:(16,32,64,64,32),\quad
 Q_0:(16,32,32,32,32).
\]
Here \(Q_1\) is the simultaneous first binary quotient of A290, not its one-coordinate projection. The kernel \(Q_h\to Q_0\) is \(2J=(A,C)\in\mathbf Z/8\oplus\mathbf Z/2\), represented by \(32m_3 A+32m_2 C\), with action (289.1). Write \(c_0=32m_2\), \(a_0=32m_3\) for the two fixed binary elements of \(Q_1\). These are genuine mixed lattice classes. The corrected lower cochain is exactly A289's
\[
 \bar\beta'=\beta+16(m_2\chi_{43}+m_3\chi_2+m_4\chi_7)\quad\text{in }Q_0.
\]

**Theorem on the pinned arithmetic inputs.** Both first binary coordinates lift simultaneously by an explicit arithmetic cochain. The companion inconsistency of A290 is a finite modulus-32 artifact for this stage; one needs the actual mod-64 elliptic refinement.

Use the actual map of \(G_{\mathbf Q,S}\) to the finite overgroup \(\mathcal E_{64}\) of the CB77 mod-64 elliptic image and six rational Kummer coordinates modulo 64, in order \((2,\lambda^{-1},\mu,3,5,7)\). The congruence steps are \((2,8,8,1,1,1)\); the two octic residues are the actual A57 marked phases, and the first step is the actual square-root-of-two bit. Multiplication is \((g,k)(h,l)=(gh,k+\det(g)l)\). The actual map exists by the indicated Kummer laws and marked roots; surjectivity is neither assumed nor needed.

The two ordered binary cup defects are
\[
\begin{split}
 C_C&=\chi_{-1}\cup\chi_2+\chi_\lambda\cup\chi_\mu+
       \chi_\mu\cup\chi_3+\chi_\mu\cup\chi_7,\\
 C_A&=\chi_{-1}\cup\chi_2+\chi_2\cup\chi_\lambda+
       \chi_2\cup\chi_\mu+\chi_\lambda\cup\chi_\mu+
       \chi_\lambda\cup\chi_3+\chi_\lambda\cup\chi_7 .
\end{split}
\]
They are cups of the seven actual rational quadratic characters. Form the associative twisted law
\[
 R(gh)=R(g)+\rho(g)R(h)+c_0 C_C(g,h)+a_0 C_A(g,h).
\]
Here and below the notation on the finite overgroup includes its Kummer coordinates. The two central elements have order two. On the six translation generators and the five elliptic-section generators in the A290 order, start with the least ordinary coordinate representatives of \(\beta'\), encoded into the mixed coordinates. For the companion coordinate make no generator corrections; for the A coordinate add one to the second and third translation generators, just as in A290. The exact combined masks (first eleven generator bits, then cups indexed by \(0\le i\le j<7\) in lexicographic order) are
\[
  \texttt{0x142001000}\quad(C),\qquad \texttt{0x16181006}\quad(A).
\]
The necessary power/exchange systems at modulus 32, 64, 128 have respectively \(794,3194,12986\) relations and rank 24; the counts of inconsistent rows are \(328,0,0\). These tests alone do not prove a section. In particular no extension to modulus 128 is claimed merely from that necessary test.

For modulus 64 a separate C++ exhaustive checker constructs the unique Gauss normal words (lower unipotent, sign, first 5 diagonal, second 5 diagonal, upper unipotent, followed by the rational translations). It checks all 524288 marked elliptic matrices, all 13107200 coordinate-action quotient divisibilities, all 2621440 right section-generator edges, all six translation orders, the fifteen translation commutations, and sixty left/right translation/section identities. It also checks the lower reference at every section vertex against the original W[3] formula and (289.2). These checks establish the twisted section on the entire finite overgroup: translations commute, are normalized by the sections, and the checked right section edges reduce each word to its unique normal form; the twisted law is associative since the two defects are scalar cups and the two binary kernel elements are fixed. The cochain is thus defined on the actual arithmetic group by pullback. This is a new nontrivial stage, not a purported full lift by increasing rational radical precision.

**Actual arithmetic removal of the defects.** As an ordered rational squareclass tensor the companion defect equals
\[
 C_C=\chi_{-1}\cup\chi_2+\chi_\lambda\cup\chi_\mu+\chi_{25585}\cup\chi_{21}.
\]
The first two norm identities are in A290; the new one is
\[
 161^2-25585=21\cdot4^2.
\]
Use the six norm pairs in the following table, with entries \((u,v,x,y,z)\) satisfying \(x^2-uy^2=vz^2\):
\[
\begin{array}{c|rrrrr}
j&u&v&x&y&z\\ \hline
1&-1&2&1&1&1\\
2&\lambda&\mu&1&1&1\\
3&2&2&2&1&1\\
4&2&17&5&2&1\\
5&645&21&27&1&2\\
6&25585&21&161&1&4
\end{array}
\]
For each choose \(r_0^2=x+y\sqrt u\) and \(r_1=z\sqrt v/r_0\); the latter squares to the conjugate factor. All radicals are unramified outside \(S\): the paired elements are integral away from \(S\) and their product is a unit there. The target-indexed sign \(f_j(g)\) defined by \(g(r_{\chi_u(g)})/r_0=(-1)^{f_j(g)}\) satisfies \(df_j=\chi_u\cup\chi_v\) by composition and the prescribed product. Simultaneous sign changes of both \(r_i\) leave this binary cochain unchanged.

Fix the rational square-root conventions, with \(\sqrt\lambda=\Lambda_8^{-4}\), \(\sqrt\mu=M_8^4\), \(\sqrt2=\zeta_8+\zeta_8^{-1}\), \(i=\zeta_4\), and \(\sqrt3,\sqrt7\) the reductions of their compatible Kummer roots:
\[
 \sqrt{21}=\sqrt3\sqrt7,\quad
 \sqrt{17}=\frac{215}{4}\frac{\sqrt\lambda\sqrt\mu}{\sqrt2\sqrt{21}},
 \quad \sqrt{645}=\frac{215}{8}\sqrt2\sqrt\lambda,\quad
 \sqrt{25585}=215\sqrt\mu .
\]
Then the A290 tensor identity and the new companion identity show
\[
 f_C=f_1+f_2+f_6,\qquad f_A=f_1+f_2+f_3+f_4+f_5,
 \qquad
 \boxed{B_1=R+c_0 f_C+a_0 f_A\in Z^1(G,Q_1).}
\]
This explicit *simultaneous* global cocycle reduces pointwise to the actual corrected A289 witness. In particular it uses actual quadratic-field norm factors, not merely the rational-radical enlarged division field. The higher nonabelian obstruction A287 is still compulsory at the full precision; the new binary stage does not yet retain its nonzero value.

## A292. Exact local obstruction and explicit rational correction for the final central layer

The exact sequence \(0\to K_4\to Q_h\to Q_1\to0\) has constant kernel \(K_4=\langle64m_3\rangle\simeq\mathbf Z/4\). We compute the obstruction of the specified \(B_1\), not merely the existence of some earlier lift.

At odd \(p\), evaluate the actual \(B_1\) on the normalized toric-first tame generators \(F,I\) using A210's two marked frame scales and true linked root phases. In \(Q_h\), choose the least mixed-coordinate lifts \(v_F,v_I\) of those readings. Put
\[
 d=(1-\rho(I)^p)v_F+
     \left(\rho(F)-\sum_{j=0}^{p-1}\rho(I)^j\right)v_I.
\]
The cocycle law for \(FI=I^pF\) implies \(d=64m_3 r_p\), verified in all five coordinates. Varying the lifted generator values in the constant kernel changes \(r_p\) by \((1-p)\mathbf Z/4\). Hence the local lift condition is \(r_p=0\) in \(\mathbf Z/4/(1-p)\). This is sufficient as well as necessary: the tame pro-2 Galois group has the indicated single Frobenius/inertia relation, and wild inertia at odd \(p\) acts trivially on these finite 2-primary data. The relation is tested at the full coefficient precision 256, not at the smaller binary level. At infinity use \((1+\rho(c))v_c\) and reduce the corresponding \(r_\infty\) modulo two.

Here are the arithmetic details ensuring actual phases rather than independently chosen signs. For odd \(p\) use the normalized half-nome of IR3; in the residue group use a primitive \(H\) of \(\mathbf F_{p^2}^\times\) with \(H^{p+1}=G_p\). Represent a leading term by \((\alpha,\ell)\) for \(t^\alpha H^\ell\), with exact rational exponents and \(\ell\) modulo \(p^2-1\). Frobenius multiplies the residue exponent by \(p\), inertia adds \((p^2-1)\alpha\). For the six norm pairs form the leading terms of the two factors, using their product to recover a cancelling factor, then take half exponents and the prescribed product of roots. This calculates their target-indexed signs exactly; roots of principal units of two-power order are unique in odd residual characteristic. In the rational inverse-lambda coordinate both leading exponents are negated from lambda, not independently reduced before extracting roots. The linked eighth-root **values**, not merely ratios on \(F,I\), are imposed using the IR17 leading formulas at \(5,7,17,43\); this retains the extra sign beyond the old reduced offsets. At \(3\) we use the following new explicit calculation.

### The lambda cusp at 3

Use \(q=t^2\), \(A_4,A_8,A_{16}\) at \(t^{1/2},t^{1/4},t^{1/8}\), and \(B_8,B_{16}\) at the toric parameters \(\omega_8^{s_f},\omega_{16}^{s_f}\) with \(s_f=1,3\). The marked cusp has \(\lambda\sim16t\). On the toric points
\[
 x\sim-4\frac{w}{(1-w)^2},\qquad
 y\sim \epsilon\,4i_t\frac{w(1+w)}{(1-w)^3},\quad i_t=\omega_4 .
\]
The first follows from the Tate x-coordinate denominator \(-1/4\); the second follows either from the invariant derivative or by squaring, since \(x-1\sim-(1+w)^2/(1-w)^2\); the common scale sign \(\epsilon\) is the same at the nontoric points, where \(x\sim-4w,\ y\sim\epsilon4i_tw\). At \(B_8\) the exact sign \(c=f_\lambda(B_8)/(f_0(B_8)f_1(B_8))=1\) follows from A246's sign identity and its value at the fixed marked reduction \(2857\). Since \(f_\lambda(B_8)\sim f_0(B_8)\) here, this forces \(f_1(B_8)\sim1\), determining \(\epsilon\). Use A246's formula
\[
 M_8=\frac{\sqrt2\, f_1(B_{16})}{f_1(B_8)+f_0(B_8)+1}.
\]
It agrees in sign with IR2's actual chain formula at the marked good reduction (both square to the same actual \(f_1(B_8)\)); hence equality in characteristic zero. The denominator is a unit at 3: its leading value is \(2+U\) with \(U^2=2\) in the residue field. The residue computation can be made in \(\mathbf F_{3^4}=\mathbf F_9[\sqrt H]\), with the specified compatible \(\omega_{16}\). For the A-chain, \(r\sim-4t^{1/2}\), \(X_1(A_8)\sim4t^{1/4}\), \(X_1(A_{16})\sim4t^{1/8}\) in IR16's signed chain, and \(b_1\sim16t^{1/2}\). In the numerator for its second-root parameter the unique lowest term is \(X_1(A_{16})\), so \(v\sim2t^{1/8}\). Also \(f_1(A_8)\sim1/(\epsilon i_t)\). Thus the actual
\[
 \Lambda_8\sim\frac{\zeta_8^3\sqrt2\,i}{2t^{1/8}\epsilon i_t}.
\]
All asserted leading values and signs are checked in the exact residue-field calculation. In particular this removes the former sign ambiguity at 3 without assigning arbitrary higher roots.

### Local tables and the real orientation

Enumerate the two frame scales, all odd orientations modulo 64 and root offsets modulo \((2,8,8,2,2,2)\); require the exact actual octic ratios and the linked leading values just described. This exhausts the needed alternatives. Indeed shifting any offset by its indicated modulus is an even translation in the strengthened finite overgroup (permitted by its steps); it has all seven binary characters zero. Conjugation of the twisted section by such a translation changes the restriction by a coefficient coboundary, since its cup defects vanish on that translation. The norm signs are unchanged (the square-root signs are unchanged). Thus the local lifting obstruction is unaffected. No claim is made that every remaining choice of local offsets is globally realizable. All results within each retained Weil label coincide.

The exact replay gives 128 configurations at each of the five odd places, with the following obstruction values in their cyclic local quotients, in the two possible local Weil labels \(s_f o\bmod16\):
\[
\begin{array}{c|cc}
p & \text{label and }r_p&\text{label and }r_p\\\hline
3 &7:0&15:0\\
5 &7:0&15:2\\
7 &1:1&9:0\\
17&1:0&9:0\\
43&7:1&15:0
\end{array}
\]
The determinant of the frame change gives the same labels at 3,5,43 and their negatives at 7,17, exactly as in A255/IR17; the true labels, not independent ones, must be used. The two global possibilities are therefore the column pattern for label 7 at 5 (label 9 at 7,17) and for label 15 at 5 (label 1 at 7,17). The sum of the local indicators below must not be evaluated with unrelated orientations.

At infinity we determine the actual marked phases, rather than take all sign choices independently. The rational fourth-division signs are \(y(A_4)=i\,r(1-r)\), \(y(B_4)=s(1+s)\), verified by the pinned split reduction. Choose the real embedding with \(\zeta_8=\exp(\pi i/4)\) and marked conjugation diagonal \((-1,1)\). Take \(r=-\sqrt\lambda,\ s=\sqrt\mu\) and the displayed signs. In the actual halving formula from A246 (the three roots of \(x-e\), with product \(-y\), \(x'=x+\sum r_i r_j,\ y'=-y-(\sum r_i)(\sum r_i r_j)\)) take sign triples \((-1,1,1),(1,1,1)\) for \(A_8,A_{16}\), and \((1,-1,1),(1,1,1)\) for \(B_8,B_{16}\). The A points have negative real x and purely imaginary y, and the B points have x>1 and real y. These points double to the required original points and have the specified diagonal conjugation.

We certify that this is a realization of the **actual** marked orbit. The finite-field Miller calculation at 2857 gives \(e_8(A_8,B_8)=1133=\zeta_8\) (using the divisor pairing with auxiliary point \((2,449)\)). The real candidate has exactly the same exponent 1, certified by 144-bit outward-rounded dyadic interval arithmetic applied to the halving formulas and the same divisor pairing with auxiliary \(x=2,\ y=\sqrt{2(2-\lambda)}\). The alternative B8 sign triple \((-1,-1,-1)\) gives exponent 5. The transition from the actual marked basis to this candidate fixes the two-division points and has lower-right entry 1 modulo 4: the rational sign \(y(B_4)/(s x(B_4))=1\) distinguishes that condition (translation by the first two-division point preserves this sign, negation reverses it). The actual CB77 image is the full inverse image of this mod-four group; the pairing match at level eight imposes determinant 1 modulo eight and hence preserves the chosen \(\zeta_8\). The real halves extend it to an allowable mod-16 basis; conjugation by an actual Galois element does not change the local obstruction. This justifies using the candidate without independently selecting real signs. The interval calculation identifies \(\Lambda_8\) of argument \(3\pi/4\) and \(M_8<0\), i.e. offsets \(3,4\bmod8\) relative to positive real roots, with \(\sqrt2>0\). At this place the only possibly nonzero norm sign among the six is the first one (the other five pairs have both real factors positive); the first one equals the sign bit of the prescribed \(\sqrt2\). The exact real generator computation on the indicated offsets gives \(r_\infty=0\bmod2\). The 64 broad offset cases split 32/32; the actual interval/Weil orientation is essential. No unverified decimal equality is used: the divisor pairing is a root of unity and the certified intervals isolate its unique possible value.

### Global correction

By local duality \(H^2(G_w,\mathbf Z/4)\) is dual to \(\mu_4(G_w)\). At \(p=5,17\) its order-four value is as in the table; at \(2,3,7,43,\infty\) the order-two component pairs with the global invariant \(-1\). At \(2\) the unknown local class is uniquely determined by the global reciprocity sum against this invariant. In both allowed orientation patterns exactly one odd non-i place has the nonzero bit (43 for label 7, or 7 for label 15), and the real bit is zero. At 5 the possible order-two value of the order-four group pairs trivially with \(-1\). Thus the local dyadic obstruction bit is 1 in both patterns, without evaluating unrelated dyadic norm signs.

To change \(B_1\) by the two actual global rational characters \(a_0\chi_A+c_0\chi_C\), use the local connecting map for
\[
 0\longrightarrow K_4\longrightarrow 2J\longrightarrow(\mathbf Z/2)^2\longrightarrow0.
\]
Its finite Tate dual is \(V'\) of A288 with action \((a,c)\mapsto(\chi a,c+\chi_\lambda a)\). The connecting of the invariant generator \(a=2\) over fields not containing \(i\) gives \(\chi_{-1}\) in the A slot and zero in C; that of \(a=1\) over fields containing \(i\) gives \(\chi_2\) in A and \(\chi_\lambda\) in C. (The first coordinate connecting is respectively \((\chi-1)/2\) and \((\chi-1)/4\) modulo two.) By local Tate duality the change in normalized local obstruction bit is
\[
 \begin{cases}
 (A,-1)_w,&w=2,3,7,43,\infty,\\
 (A,2)_w+(C,\lambda)_w,&w=5,17 .
 \end{cases}
\]
At 5,17 this measures the order-two subgroup by pairing with \(i\); the sign of a connecting map is immaterial here. The exact Hilbert-symbol calculation gives the following literal choices in the two compatible global orientations:
\[
 \boxed{
 \begin{array}{c|cc}
 \text{label at 5}& A&C\\\hline
 7&43&1\\
 15&7&2
 \end{array}}
\]
The normalized local bits in order \(2,3,5,7,17,43,\infty\) are respectively \((1,0,0,0,0,1,0)\), \((1,0,1,1,0,0,0)\), exactly the obstruction vectors above. The choice of \(\zeta_{16}\) extending the fixed \(\zeta_8\) can be used to select label 7 (the other sign switches both labels), or simply retain both alternatives with their appropriate correction.

**Consequently the explicit specified**
\[
 B_1^\#=B_1+a_0\chi_{43}\quad\text{(label 7)}
\]
**admits a full global \(Q_h\) lift**, preserving all lower and first binary coordinates of this corrected cochain. For label 15 use \(B_1^\#=B_1+a_0\chi_7+c_0\chi_2\). The local obstructions vanish everywhere. Finite Poitou–Tate gives injectivity of localization on \(H^2(G,\mathbf Z/4)\), since the dual strict group for \(\mu_4\) vanishes: a rational \(S\)-unit class modulo fourth powers which is a fourth power at every place in \(S\) has all valuations divisible by four and positive sign, hence is a rational fourth power. Thus the global obstruction is zero. This is strictly more than A288/289's abstract existence: the explicit simultaneous first binary cochain and its required next correction are now determined. We have **not** constructed the final central order-four scalar primitive.

## A293. The new required quartic arithmetic layer

Let \(K_R\) be A285's entire rational-Kummer enlarged division tower, and let \(K_R^{(2)}\) be its maximal elementary abelian two-extension inside the relevant unramified-outside-\(S\) extension (equivalently, take the fixed field of the intersection of kernels of continuous binary characters of \(H_R\)). A287's actual word \(\eta\in H_R\) satisfies
\[
  \langle e_3+4e_4,B_h(\eta)\rangle=64\bmod128
\]
for every half-lift \(B_h\) of the original \(\beta\bmod16\). Since \(H_R\) acts trivially on \(Q_h\), restriction of \(B_h\) there is a homomorphism, and \(\eta^2\) lies in the kernel of every binary character of \(H_R\). But
\[
 \langle e_3+4e_4,B_h(\eta^2)\rangle=128\bmod256\ne0.
\]
Thus no full half-lift factors through \(K_R^{(2)}\), regardless of the number of quadratic radicals of \(K_R\) used. The required arithmetic restriction has an element of order four in its last coordinate. In particular the field generated by the six binary norm-sign pairs of A291 cannot alone supply the last lift: over \(K_R\) their extensions are elementary abelian. This is a genuine sharpened necessary arithmetic layer, not a claim that arbitrary fourth roots of these six factors suffice.

## A294. The remaining scalar primitive is tested by four actual Artin arguments

Take the pointwise least mixed-coordinate section \(R_\#\) of the explicit \(B_1^\#\) into \(Q_h\). Its boundary divided by \(64m_3\) is an actual scalar 2-cocycle \(c_\#\) valued in the constant \(\mathbf Z/4\). The preceding proof establishes that \(c_\#\) is a global coboundary. To construct the actual full half-lift it remains to exhibit \(f\) with \(df=-c_\#\), then \(B_h=R_\#+64m_3 f\). The freedom in \(f\) is a global ordinary character, not an arbitrary independent local choice.

At each place choose a genuine local primitive \(f_w\) of the same scalar defect, so \(B_{h,w}=R_\#+64m_3 f_w\) is a local half-lift. Retain the original strict primitive \(v_w\) modulo32 from A286. Put \(q_w^{\rm loc}=(2B_{h,w}-d\widetilde v_w)/32\in J\). Then the exact compact-support trace in A286.3 becomes
\[
 \mathcal A_{16}=-2\sum_w\operatorname{inv}_{16}(y|_w\cup q_w^{\rm loc})
 -8\sum_w\operatorname{inv}_4(\kappa_4(\mu)|_w\cup(f-f_w)|_w)\pmod {32}.
\]
Indeed \(q_w-q_w^{\rm loc}=4m_3(f-f_w)\) in \(J\), and \(Y_3^\#\bmod4=\kappa_4(\mu)\) pointwise by IR16, so compatibility of coefficient inclusion gives the factor 4 inside the local invariant. The second sum is the actual ordinary character evaluation on \(\mu\) by local reciprocity, with the same cup convention. It is independent of adding a global character to \(f\) by global reciprocity on this rational \(S\)-unit. It is supported only at \(5,7,17,43\): \(\mu\equiv1\bmod32\) at 2 is a fourth power, it is a principal unit at 3, and positive at infinity. In the exact IR3 normalized tame word convention the four Artin arguments have the following words:
\[
\begin{array}{c|c}
5& F^{-1}I^{-4}\\
7&FI\\
17&F\\
43&F^{-1}I^{-60}.
\end{array}
\]
The exponent pairs were checked by the actual cusp-normalized residue logarithms, not by using \(p\) in place of the half-nome. This identifies the last scalar readout after the new explicit binary lift; neither the first displayed local sum nor the four scalar readings have yet been evaluated. The actual scalar \(d/4\bmod2=\mathcal A_{16}/16\bmod2\) and \(\epsilon=1+d/4\bmod2\) therefore remain open. The independent strict119 generator is not identified with this strict714 calculation.

## Verification and next task

The scripts under computations/CP-A58 were executed locally, with Python 3 and NumPy 2.3.5 and g++ C++17. The source blobs for the executed scripts are retained, and the marked phase table is byte-identical to A57 apart from its first comment line. Reproduction commands and output follow in the companion computation directory. All finite arithmetic and interval endpoints are exact. The proof uses the pinned actual arithmetic CB77, W[3], IR2/IR3/IR16/IR17 local Tate coordinates and local/global Poitou–Tate; it is not an independent full Galois-theoretic or Lean certification. No new number-field class-group certification is claimed.

1. Highest: construct \(f\) for the now explicitly specified central cocycle \(c_\#\), preserving A293's genuinely order-four arithmetic restriction, or evaluate its four actual Artin readings by a different direct primitive; then compute the first local sum and the numerical strict714 pairing. Keep strict119 separate.
2. No new unrestricted concentrated weighted residual beyond A284; preserve the actual precursor, valuation, LTE and calibration charges and C's distinct original logistic pool.
3. No new original higher supported comparison, independent degree, or qualifying breakthrough alert.

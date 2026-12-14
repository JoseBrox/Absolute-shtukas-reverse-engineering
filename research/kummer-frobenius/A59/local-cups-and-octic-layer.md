# A295–298 — All local cups of the reduced strict-714 pairing, and the necessary octic layer

A-048, F0.5c-A; [CP-A59](../../../checkpoints/CP-A59-local-cups-and-octic-layer.md). Work with the actual A255 reference \(y=y_{16}^{\#}\), A286 mixed coefficient, and A291–294 corrected explicit binary lift \(B_1^\#\). The global order-four central primitive \(f\) is not constructed here. The following calculations evaluate the other summands of A294 and isolate precisely its remaining scalar reading.

## A295. Actual odd-place cups with the full original strict primitive

Keep the mixed coordinates, basis-change matrix \(P_1\) of A58, \(Q_h=T/(256P^\dagger)\), \(Q=T/(512P^\dagger)\), and \(J\). Their coordinate moduli are respectively \((16,32,64,256,32)\), twice these moduli, and \((1,2,4,16,2)\). The pairing \(V\times J\to\mu_{16}\) is the original dot product after decoding the primal mixed coordinates. In particular it is not the dot product of two independently chosen projected rows.

At odd \(p\) use the actual linked Tate generators \(F,I\) of A58 and the tame relation \(FI=I^pF\). Choose the least mixed representatives of \(B_1^\#(F),B_1^\#(I)\). As in A292, the relation defect in \(Q_h\) is \(64m_3r_p\). Add \(64m_3 k_p\) to the inertia reading, with \(k_p\) the least integer in \([0,3]\) satisfying \(r_p+(1-p)k_p=0\bmod4\). This defines a genuine local half-lift: the relation holds at full precision, and the tame pro-two presentation suffices (wild inertia has no contribution). Solve the original full strict primitive equation \(X=(\rho-1)v_p\bmod32\) on both generators. For each of them form
\[
 q_p(g)=\bigl(2B_{h,p}(g)-(\rho(g)-1)v_p\bigr)/32\in J.
\]
Use the original ordinary vector \(v_p\), not a primitive in a quotient. Compute its coboundary at precision512 before dividing.

Here is the explicit finite reference calculation. Use the actual linked eighth roots \(L_8=\Lambda_8,M_8\) in A58. Write \(x=L_8^{-2}\), \(h_-=i f_1(A_8)\), and choose \(\sqrt{h_-}\) and its target partner \(M_8^2/\sqrt{h_-}\). At \(7,17\) its leading term is \(h_-=i x(\omega_8+\omega_8^{-1})\); at \(5,43\) it is \(ix\). At 3 the A292 leading formula gives \(h_-=L_8(2t^{1/8})/(\zeta_8^3\sqrt2)\). Use exact tame monomials as in A58. The target-indexed quartic Kummer exponent \(J\) of the pair at \(1-r\), and \(m=\kappa_{16}(\mu)\) from \(\sqrt{M_8}\), are independent of simultaneous sign choices of these square roots at their respective precisions. Impose \(J\bmod2=j\) and the actual octic reduction of \(m\).

The remaining \(S_8\bmod4\) is recovered on the full marked mod16 image from the IR16.14 generator values \(0,0,1,0,3\) and the Steinberg law
\[
 S_8(gh)-S_8(g)-S_8(h)=-\chi(g)\ell(g)m(h)\pmod4.
\]
All 10240 generator edges are checked. Take \(\sqrt{30}=\sqrt2\sqrt3\sqrt5\), with the compatible global square-root convention, and let \(K=\kappa_4(30)\). This is an allowed linked IR16/A255 convention; it is not an independently chosen local fourth-root sign. From IR16.5/12/15 and the A255 corrections the actual reference is
\[
\begin{split}
 y_0&=0,\quad y_1=-4J+8\chi_3,\quad y_3=m+4K+8jB+8\chi_{14},\\
 y_4&=-4m^2,\qquad
 6y_2=8((3m^2-m)/2+S_8)-y_4-4y_1-4y_3\pmod{32}.
\end{split}
\]
The coordinates are reduced modulo16 only after the indicated calculation modulo32. Multiplication by six from \(\mathbf Z/16\) to the even residues modulo32 is bijective. These values lie in the actual \(V=P/16L\).

For clarity, the local invariant formula used in the checker does not require an assumed perfect finite quotient duality. Given crossed cocycles \(y,q\) of the tame group and \(c(g,h)=\langle y(g),\rho(g)q(h)\rangle\), multiply in the extension by \(\mu_{16}\) with action \(\chi\) and cup cocycle \(c\). Lift \(F,I\) with zero extension coordinate. If \(z_{FI}\) and \(z_{I^pF}\) are the two scalar coordinates of the resulting words, put \(D=z_{FI}-z_{I^pF}\). The base words agree, and changing either generator lift in \(\mu_{16}\) changes their scalar coordinates equally: inertia acts trivially, Frobenius by \(p\). Consequently the defect gives a homomorphism on \(H^2(G_p,\mu_{16})\). Tame local duality identifies this latter group with \(\mathbf Z/16\). For \(\kappa_{16}(t)\) paired with an ordinary unramified character of value one on \(F\), the defect is \(-po\), where \(\omega_{16}=\zeta_{16}^{o}\) is the local orientation. Its local invariant is one in the A294 reciprocity convention. Since \(po\) is odd, this calibrates the invariant homomorphism on the entire group:
\[
 D_p=\operatorname{inv}_{16}(y\cup q_p)=-D(po)^{-1}\pmod{16}.
\]
Both the dual and primal tame cocycle relations are checked. As a separate calibration, for every local ordinary order-four-valued character \(\psi\) (specified by \(F,I\), with \((p-1)\psi(I)=0\bmod4\)) verify
\[
 \operatorname{inv}_{16}(y\cup(q_p+4m_3\psi))-D_p
       =4\psi(\operatorname{rec}_p(\mu)).
\]
This simultaneously checks the coefficient inclusion, sign and orientation in the actual four Artin words of A294.

The exact replay uses 128 linked alternatives at each of the five odd places, including both marked frame scales and full phase/offset alternatives of A292. No independent realizability of local choices is claimed. In the following table the label is the *global* label at 5, so the local label at \(7,17\) is its negative mod16:
\[
\begin{array}{c|l|l}
p&D_p\text{ for label }7&D_p\text{ for label }15\\\hline
3&8&8\\
5&3,7,11,15&3,7,11,15\\
7&8,12&0,4\\
17&0&2\\
43&1,5,9,13&3,7,11,15
\end{array}
\]
The multiple values are expected because local half-lifts were prescribed by least representatives, not by an invariant choice of a global central primitive. The archived output contains the joint counts with \(k_p\), and explicit example configurations. There are 640 local configurations, 7168 independent character-shift calibrations, and exact original primitive equations on all of them.

## A296. Dyadic evaluation through the actual unramified quartic norm comparison

At two \(j=B=0,\ m=0\bmod8,\ S_8=0\bmod4\), and \(J\) is even by IR17's dyadic readout. Its two possible \(J/2\) characters are \(\chi_{-1}\) and \(\chi_\lambda\): the linked sign switch of \(h_-\) changes it by \(\chi_{-1}+\chi_\lambda\). The root \(M=M_8\) is rational locally and has squareclass \(5\) or \(-5\). The preceding reference thus specializes to
\[
 y=8e_1(J/2+\chi_3)+8e_2\chi_{30}
        +4e_3\bigl(\kappa_4(30)+2\chi_M+2\chi_{14}\bigr).
\]
Here \(8e_i\) is fixed and \(4e_3\) has cyclotomic action modulo16 on this actual lower-triangular dyadic frame (expand the inverse symmetric-power action, using \(b=0,c\) even). Therefore the third ordinary coordinate \(\psi=q_{2,3}\bmod4\) of the actual local primal cocycle is an ordinary \(\mathbf Z/4\) character. The other coordinates needed are just binary characters \(q_{2,1},q_{2,2}\). In this formula the unknown final central correction to \(B_h\) is killed: it changes \(q\) by \(4m_3\) times a local function and \(y_3\) is divisible by four. Thus \(B_1^\#\) suffices for the entire dyadic contribution. Use \(\mu\) a fourth power locally, as in A294.

The actual Kummer class in the third term is
\[
 30M^2 14^2=-200\bmod\mathbf Q_2^{\times4}.
\]
Indeed \(30/(-2)=-15\in1+16\mathbf Z_2\) is a fourth power, \(M^2\) has class25 mod fourth powers, and \(14^2\) has class4. The value in the A295 convention is consequently
\[
 D_2=8\{(J/2+\chi_3,q_{2,1})_2+(\chi_{30},q_{2,2})_2\}
                    +4\psi(\operatorname{rec}_2(-200))\pmod{16}.
\]
The rational character symbols here denote the additive quadratic Hilbert symbol; the first coordinate character has squareclass 5 or 30, and \(\chi_{30}\) has class \(-2\) locally.

We make the actual order-four reading explicit, rather than replace \(\psi\) by its parity. Let \(\theta:G_{\mathbf Q_2}\to\mathbf Z/4\) be the unramified character taking arithmetic Frobenius to one. In the A291 norm pairs, \(f_2=0\) on this group by \(j=B=0\). For \(f_1\) take the linked roots \(\zeta_{16}\sqrt[4]2,\zeta_{16}^{-1}\sqrt[4]2\); for \(f_3\) take \(\zeta_{16}+\zeta_{16}^{-1},\zeta_{16}^3+\zeta_{16}^{-3}\). Their target-indexed signs are explicit from \(\chi\bmod16,\kappa_4(2)\), preserving the marked \(\sqrt2\). For \(f_4\), write \(T=\sqrt{17}\in\mathbf Q_2\) in the actual linked convention. The identity
\[
 (5+2\sqrt2+T)^2=(5+2\sqrt2)(10+2T)
\]
and its conjugate, with product of the two square roots \(T\), give \(f_4=\chi_{10+2T}\).

For \(f_5\), choose the local base square root \(s=\sqrt5=1+2(\zeta_5+\zeta_5^{-1})\), with \(\zeta_5\) a primitive fifth root chosen to match that base sign. The unramified quadratic field is \(\mathbf Q_2(s)\), the unramified quartic field is \(\mathbf Q_2(\zeta_5)\). Put
\[
 r_0=\zeta_5-\zeta_5^{-1},\quad r_1=-(\zeta_5^2-\zeta_5^{-2}).
\]
Their squares are the conjugates of \(\alpha_0=(-5-s)/2\), their product is \(s\), and the target-indexed sign is \(\lfloor\theta/2\rfloor\) (check the four powers of \(\zeta_5\mapsto\zeta_5^2\)). Write the actual linked roots \(\sqrt{645}=C_us,\sqrt{21}=C_vs\), so \(C_u^2=129,C_v^2=21/5\) in \(\mathbf Q_2\). For \(\delta=(27+C_us)/\alpha_0\) the norm is \((2C_v)^2\) and the trace is \(C_u-27\). As in the previous norm identity,
\[
 (\delta+2C_v)^2=\delta (C_u-27+4C_v).
\]
With the prescribed product \(2\sqrt{21}\) of the A291 square roots, division by the displayed unramified pair gives exactly
\[
 f_5=\lfloor\theta/2\rfloor+\chi_{C_u-27+4C_v}.
\]
The norm factors do not vanish; the identities determine both target-indexed signs, not just their squares.

Consequently \(\psi_0=\psi-\theta\) is an ordinary order-four-valued character factoring through the local rational Kummer/elliptic quotient of A146. Indeed in the explicit formula from \(B_1^\#\) the contribution \(2f_5-\theta\) becomes \(-\chi_5+2\chi_{C_u-27+4C_v}\). All remaining terms are rational Kummer or cyclotomic data, the two rational squareclasses above, and the fixed original strict primitive. In particular this expression determines \(\psi_0\) on the four actual A146 generators \(g_1=(-1,0,0),g_2=(5,1,0),g_3=(1,2,0),g_4=(1,0,1)\). It is crucial not to treat an arbitrary unramified quartic reading as determined by their binary Kummer residues. Here that quartic character has been *explicitly removed*. Conjugation by the determinant-\(-1\) generator inverts the pure rational Kummer translation \(g_4\); hence \(\psi_0(g_4)\) is even. By local reciprocity, \(g_4\) has trivial cyclotomic action and odd unramified exponent (it moves \(\sqrt5\)), so \(\psi_0\) kills even unramified powers. The determinants of \(g_1,g_2\) are \(-1,5\) and their unramified parities zero. Thus, for the unit \(-25\) and uniformizer part \(2^3\) of \(-200\),
\[
 \psi(\operatorname{rec}_2(-200))
       =3+\psi_0(g_1)+2\psi_0(g_2)+\psi_0(g_4)\pmod4.
\]
The inverse action convention for units does not change the displayed coefficient 2 modulo4.

The checker evaluates the actual \(B_1^\#\) with the linked phase data of A58 and solves the original strict equations. It uses \((\chi,c_2,c_5)\), the half-nome \(t/2\equiv5^{85}\bmod512\), and actual dyadic frame scales. The common Weil pairing orientation is the same at 2 as at the odd cusps with frame determinant \(-s_f\); this follows from the same Tate pairing on the toric generator and compatible \(q\)-root, unchanged by the central quadratic twist. Thus retain \(s_fo\bmod16=7,15\) and use the matching A292 correction. No independent phase choices between places are used. Rational local roots are represented by their signs in the basis \(i,\sqrt2,\sqrt5\) and a rational unit factor: decompose \(a=(-1)^s2^v5^j z\), with \(j\bmod64,z\equiv1\bmod256\), and choose the unique square root of \(z\) in \(1+4\mathbf Z_2\). The checker lifts the root congruences to 64 bits, checks the three rational square relations for \(T,C_u,C_v\), and verifies squareclass stability with a valuation margin greater than eight bits. Retain all six offset signs and actual linked octic residues, and match the actual \(\sqrt2=\zeta_8+\zeta_8^{-1}\). This includes all true choices; no assertion of arithmetic realizability of every alternative is made.

There are 512 retained configurations, each tested with both \(h_-\) phases. The two pairs of norm squareclasses are \((-2,2),(-1,10)\); the possible \(\psi_0\) readings are exactly \((0\text{ or }2,1\text{ or }3,0,0\text{ or }2)\). The additional checks \(\psi_0(g_3)=0\), even \(\psi_0(g_1),\psi_0(g_4)\), and the binary Hilbert reading of \(\psi(-200)\) all pass. For label7, the pair (order-four reading, binary summand) is \((1,0)\) or \((3,1)\); for label15 it is \((1,1)\) or \((3,0)\). Hence
\[
 \boxed{D_2=4\bmod16\quad(\text{label }7),\qquad
        D_2=12\bmod16\quad(\text{label }15).}
\]
This is independent of the retained \(h_-\) phase and of the unknown global \(f\).

At the real place the reference is locally integrally liftable by A254–255. In the actual diagonal conjugation frame its even coordinates therefore vanish, and the two odd coordinates are multiples of eight by the linked real reference (IR16 and A292). Such a vector is a coboundary already in \(V\): take \(v_1\) divisible4, \(v_2=v_1\bmod8\), \(v_3\) divisible4, and \(v_4=0\); the action difference is \(-2\) on the odd coordinates and zero on the others. Therefore \(D_\infty=0\).

## A297. Normalize all local cups: the remaining single global reading

At each of \(5,7,43\) the valuation \(v_p(\mu)\) is \( -1,1,-1\). Change the preceding local half-lift by \(64m_3\nu_p\) times the unramified character of value one on \(F\), where \(\nu_p=(D_p^{\rm norm}-D_p)/(4v_p(\mu))\bmod4\). This is a genuine change of the local central primitive; the A295 calibration proves that it gives the following normalized table, with all other places unchanged:
\[
\begin{array}{c|rrrrrrr|r}
 &2&3&5&7&17&43&\infty&\sum D_p^{\rm norm}\bmod16\\\hline
7&4&8&3&0&0&1&0&0\\
15&12&8&3&0&2&3&0&12
\end{array}
\]
In particular this normalization does not require a separate selection of local configurations attaining a given entry.

Let \(f_p\) be the associated local central primitive relative to the least pointwise section \(R_\#\) of A294. Its generator values are \(f_p(F)=\nu_p,\ f_p(I)=k_p\), with zero \(\nu_p\) at \(3,17\). The four original Artin words now give the actual remaining scalar reading
\[
 \mathcal S=-[f(F_5)-\nu_5]+[f(F_7)-\nu_7]+[f(I_7)-k_7]
       +f(F_{17})-[f(F_{43})-\nu_{43}]\pmod4 .
\]
This notation means evaluations in the actual local embeddings of the *one* global primitive of the specified central defect. It is valid because \(f-f_p\) is an ordinary character locally, not because \(f\) itself is a character. The inertia coefficients at 5 and 43 are multiples of four and vanish. Global character freedom in \(f\) cancels by rational S-unit reciprocity, as in A294.

It follows from A286.3/A294 and the exact local sum that
\[
 \boxed{\quad
 \mathcal A_{16}=
 \begin{cases}-8\mathcal S\bmod32&(\text{label }7),\\
 -8(\mathcal S+3)\bmod32&(\text{label }15).
 \end{cases}\quad}
\]
Since the original fine trace is known to have order dividing two, \(\mathcal S\) is even for label7 and odd for label15. The desired bit is respectively \(\mathcal S/2\) or \((\mathcal S+3)/2\bmod2\). This finishes the local cup calculation for strict714, but **does not evaluate the remaining global Artin reading**. In particular a choice of independently local lifts cannot be promoted to a value of that bit. The strict119 pairing remains separate.

## A298. An octic, not merely quartic, arithmetic layer is compulsory

Strengthen A293 on the actual elliptic kernel. By CB77 the full marked two-adic elliptic image has four topological generators. Its binary character space is spanned by the four independent \(\chi_{-1},\chi_\lambda,\chi_\mu,\chi_2\), all factoring through the division tower. The rational character \(\chi_{21}\) is independent of these (compare valuations at 17 and 7: \(\mu\) must have coefficient zero by 17, then no other generator contains 7). Thus choose an actual \(\tau\) in the kernel of the entire elliptic tower with \(\chi_{21}(\tau)=1\). The actual octic phases give \(k_\lambda,k_\mu=0\bmod8\) and \(k_2=0\bmod2\) there. The A210 W[3] elliptic-identity translation table, with steps \((2,4,4,1,1,1)\), yields
\[
 \beta_0(\tau)=0\bmod4,\quad
 \beta_1(\tau)=0\bmod16,\quad
 \beta_2(\tau)=8(k_\lambda/4+k_\mu/4+k_3+k_7)=8\bmod16,\quad
 \beta_3(\tau)=0\bmod16.
\]
Choose an actual lift \(l\) of \(V_l=(1,0;2,1)\), determinant one. Then \(\eta_*=[l,\tau]\in H_R\), because the elliptic action is trivial and conjugation by \(l\) preserves the scalar Kummer coordinates of \(\tau\) at every precision. For every actual \(Q_h\) half-lift of the original \(\beta\bmod16\),
\[
 B_h(\eta_*)=(\rho(V_l)-1)B_h(\tau).
\]
The exact ordinary monomial row for \(p_3=e_3+4e_4\) is
\[
 p_3^t(\rho(V_l)-1)=(96,44,20,8,0).
\]
Its entries are divisible by four, so reduction of the contraction modulo64 depends only on the indicated original mod16 cocycle. It gives
\[
 \langle p_3,B_h(\eta_*)\rangle=32\bmod64.
\]
Thus the actual restriction to \(H_R\), on which the coefficient action is trivial, has an order-eight value in this mod256 coordinate, and \(\langle p_3,B_h(\eta_*^4)\rangle=128\bmod256\ne0\). No full half-lift factors through any Galois extension of \(K_R\) of group exponent dividing four, in particular not the compositum of quadratic and quartic Kummer radical extensions of \(K_R\). This is an exact arithmetic obstruction to those proposals, not a claim of sufficiency of octic radicals. It applies to the actual inhomogeneous lift independently of the remaining scalar digit.

## Verification and next task

The new checkers \(\texttt{computations/CP-A59/odd_cups.py}\) and \(\texttt{dyadic_cups.py}\) were actually executed on read-only GitHub Actions runners because local git/network access was unavailable. Archived mathematical output records the precise successful runs, source commits and Python/NumPy versions; the first dyadic attempt failed only on a missing cache import and the corrected replay passed. Both scripts reuse the pinned A57/A58 arithmetic implementation and independently evaluate the new cup expressions. No new class-group certification or independent reproof of CB77/A210, IR16 local Tate inputs or Poitou–Tate is claimed. The A298 row is the direct symmetric monomial expansion; its arithmetic argument is independent of the numerical cups.

1. Highest: construct the global order-four primitive for the specified corrected B1 cochain, or compute just the five generator readings in \(\mathcal S\) by an actual nonabelian arithmetic construction. A298 requires the octic layer on the rational-Kummer enlarged division field. Keep strict119 separate.
2. All local cup summands are now evaluated, but the strict714 bit \(d/4\bmod2\) and \(\epsilon=1+d/4\bmod2\) remain unknown until that single global Artin bit is settled.
3. No new concentrated weighted-tail bound beyond A284. Preserve the actual precursor, valuation, LTE and calibration charges and C's distinct original logistic pool. No central comparison/independent degree promotion or qualifying breakthrough alert.

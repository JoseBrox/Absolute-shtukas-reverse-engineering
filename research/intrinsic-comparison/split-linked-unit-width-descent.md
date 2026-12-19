# Higher coefficient descent and the hidden linked-width unit defect

A primitive-27 split triple can descend on the full common mod-\(2\) chart without descending as a repaired mod-\(4\) unit, and a repaired triple can genuinely descend without coming from linked raw units. Both gaps have exact additive coordinates. Descent itself commutes with the image of linked raw units; the failure is replacing that image or that descent test by one on the reduced common chart.

## 1. The actual designs and widths

Keep the actual two branches \(\xi_a^9=\zeta^a\), \(a=1,2\), of [CP-370](higher-orbit-norm-descent-marks.md), with \(\mu^3=\zeta,\ \xi_a^3=\mu^a\), and the fixed coefficient enlargement \(O_2=\mathbb Z_2[\zeta]\subset O_6=O_2[\mu]\). Put \(D_a=O_2[\xi_a]\), \(E_\pm=S_\pm\otimes_{O_2}D_a\), and \(E_0=S_0\otimes_{O_2}D_a\). The coefficients are the actual \(J_s=(4,W_2,R-sq)\) signs and their full common \(S_0=B/(2,W_2,R-q)\), not closed residue fields and not mod-\(8\) signs.

At widths \(v=22,21\) use the [CP-371](raw-and-repaired-width-norm-guards.md) raw widths \(L_{22}=E[U]/U^4,L_{21}=E[U]/U^3\) and inherited abstract \(P_{22}=E[C,N]/(C^2,N^2),P_{21}=P_{22}/(D)\), \(D=CN\). These \(D\)'s denote the repaired jet monomial, not the coefficient order \(D_a\). Write \(I_v(E)\) for the actual raw image in \(P_v(E)\) under \(U\mapsto W=C+N\). At width \(22\) its units have unique form
\[
           a(1+bW+eD),\qquad a\in E^\times,\ b\in E,\ e\in2E.
\]
At width \(21\) omit \(eD\). The width cut on these units forgets \(eD\). In the common ring \(E_0\) the image in either width is the dual-number unit group \(Q_0^\times=(E_0[W]/W^2)^\times\). The symbol \(W\) here represents the common raw image of \(C+N\); it does not identify the inherited abstract \(P_v\) with the separated receiver.

Let \(Z_v\) be the naive matching group of individually accessible repaired **raw images**,
\[
 Z_v=I_v(E_+)^\times\times_{Q_0^\times}I_v(E_-)^\times,\qquad
 \rho:Z_v\longrightarrow Q_0^\times .
\]
Let \(Y_v\subseteq Z_v\) be the actual image of the **linked raw** units \(L_v(E_+\times_{E_0}E_-)^\times\). At width \(22\), write \(e_s=2c_s\) and \(c_s^*=\bar c_s\in E_0\); this divided coefficient is independent of the lift since each sign is free modulo \(4\). Then
\[
          \Delta:Z_{22}\longrightarrow E_0,\qquad
          \Delta(v)=c_+^*-c_-^*,\qquad Y_{22}=\ker\Delta .
\]
Indeed matching common images equates \(\bar a,\bar b\), and a linked raw lift also needs a common quadratic coefficient. The divided half specifies exactly its required residue; one can choose zero cubic coefficient for existence. This is additive on \(Z_{22}\): the normalized product has divided coefficient \(c^*+c'^*+\bar b\bar b'\), and the mixed term cancels between signs. It is onto, using \(1+2D c\) on one sign only. At width \(21\) put \(Y_{21}=Z_{21}\), since any matching repaired pair can take the same raw quadratic lift modulo the common ring. All objects in these statements are unit groups, not the CP-362 additive charge \(H\).

## 2. Exactly what reduction can erase

Both \(\rho\) and \(\rho|_{Y_v}\) are onto: lift the constant and first coefficient on both signs and take zero divided halves. Above the identity of \(Q_0^\times\), a unit at either sign has unique even-half coordinates
\[
     (a-1)/2,\quad b/2,\quad e/2 \quad\text{in }E_0
\]
at width \(22\), omitting the last at width \(21\). These are additive: multiplication is square-zero on this even ideal. Thus, writing \(K_v=\ker\rho\),
\[
 K_{22}=E_0^6,\quad K_{21}=E_0^4,\qquad
 K_{22}\cap Y_{22}=E_0^5,\quad K_{21}\cap Y_{21}=E_0^4 .
\]
The condition reducing six to five is equality of the two divided halves, not a closed-field test. Reduction of either repaired matching group to \(Q_0^\times\) forgets this condition entirely.

In the split coefficient chart use the actual CRT map \(z\otimes b\mapsto(\tau^i(z)b)_i\), with \(\tau(\xi_a)=\xi_a^4,\ \sigma=\tau^3\). On triples the old pure coefficient action is the twisted cycle
\(\mathcal T(v)=(v_1,v_2,\sigma(v_0))\), while \(D_\tau\) acts componentwise and semilinearly. These act on **all coefficients** with the geometry and formal jets fixed. They are not relative \(A_4,A_{64}\), which erase a first-jet read here. After putting \(u_i=\tau^{-i}v_i\), the actual descent condition \(\mathcal Tv=D_\tau v\) is \(u_0=u_1=u_2\). Equivalently, two typed swaps act on the triple:
\[
 \iota_{01}(v)=(\tau^{-1}v_1,\tau v_0,v_2),\qquad
 \iota_{12}(v)=(v_0,\tau^{-1}v_2,\tau v_1).
\]
In the aligned coordinates these are ordinary adjacent transpositions. The simultaneous fixed locus is precisely descent; either swap alone misses an independent hidden even-half difference at the other edge. Their composition \(\iota_{12}\iota_{01}=D_\tau^{-1}\mathcal T\) has order three. The two ideal widths, sign reductions, and raw image maps commute with these named coefficient actions. Flatness of the coefficient split respects the linked fibre product.

**Descent commutes with the actual linked raw image.** A descended tuple in \((Y_v)^3\) comes from a descended tuple of linked raw units: take any linked raw lift at child \(0\) and use its two prescribed conjugates. Conversely a descended linked raw tuple maps to such a tuple. This says nothing about descent of independently *chosen* raw lifts of a repaired tuple, which can differ invisibly in the cubic subject of CP-371. On a genuinely descended tuple of \(Z_v\), the remaining repaired-to-linked defect is one \(E_0\) at width \(22\), tested at any one anchored component by \(\Delta\), and zero at width \(21\).

More generally suppose only the *common* triple descends, as tested on \(Q_0^\times\) by [CP-370](higher-orbit-norm-descent-marks.md). For \(i=1,2\) put \(k_i=u_i/u_0\in K_v\). The exact extra obstruction to a descended linked raw lift is
\[
 \begin{array}{c|c|c}
  \text{given} & v=22 & v=21\\\hline
  \rho(v)\text{ descends, } v_i\in Z_v
        & (k_1,k_2,\Delta(u_0))\in E_0^{13}
        & (k_1,k_2)\in E_0^8\\
  \rho(v)\text{ descends, each }v_i\in Y_v
        & (k_1,k_2)\in E_0^{10}
        & (k_1,k_2)\in E_0^8 .
 \end{array}
\]
These are quotients by the descended linked raw image, not just upper bounds. The variables are independent: choose an anchor with the specified \(\Delta\) in the first case, or in \(Y_v\) in the second, and multiply its two aligned descendants by arbitrary allowable identity-kernel units. The resulting comparison map is a homomorphism, and its kernel is exactly the required image. Width lowering is onto on both rows: in the first it loses the four divided \(D\) halves in the two comparisons and \(\Delta(u_0)\), and in the second it loses one shared divided half in each comparison. This distinguishes reducing before testing descent from reducing a genuinely descended or linked lift.

## 3. Total norm and cross-deck detect the hidden lanes

Once common descent holds, put \(w=\mathcal T(v)/D_\tau(v)\); all its components are in \(K_v\). On any even-half lane of \(w\), or on the divided \(\Delta\) lane of the split tuple, the total determinant norm reads the sum of the three child traces, and the cross-deck ratio reads \((\mathcal T-1)x\). For the even lanes this is determinant linearization in the actual square-zero even ideal. For the \(\Delta\) lane, apply the divided difference to the normalized \(D\)-coefficients of the two norms or cocycles: the common first-coefficient terms match and cancel, and the additive divided sign defect intertwines the pure deck. Taking the norm here means the coefficient determinant norm, never a norm along width change.

These tests jointly recover each hidden triple \(x\) on the full common algebra. If \(t\) is its sum of child traces, then \(\sum_{j=0}^8\mathcal T^j x=\operatorname{diag}(t)\). Writing \(d=(\mathcal T-1)x\), the cyclic identity gives
\[
          9x=\operatorname{diag}(t)+\sum_{j=0}^8 j\,\mathcal T^j d .
\]
Here \(9\) is a unit. Thus \(w\) can be tested by total norm and cross-deck, followed by the divided \(\Delta\) condition; when that condition is checked on a truly descended tuple, its total trace is the old degree-nine trace of the anchor. No multiplicative closed phase label is needed for these additive hidden lanes. The hidden observables can also be formed from the inherited signed total norm \(n=N_{\mathcal T}(v)\) and cross ratio \(c=\mathcal T(v)/v\): the corresponding reads on \(w\) are \(n/D_\tau n\) and \(\mathcal T(c)/D_\tau c\). This uses commutation of the two named coefficient actions. The closed label in the CP-370 test of **arbitrary common units** is still needed.

The two read types are distinct even before adding the divided sign condition. For example, take just the plus sign triple diagonal \(1+2\mu\) in its constant coordinate (minus sign all ones). Its common reduction is the identity. Its \(w\) is a nontrivial diagonal fixed by the child deck, so only the total norm of \(w\), not the cross-deck, sees this failure. Instead take plus triple \((1,1+2,1)\). Its \(w\) has even-half entries \((1,1,0)\), missed by the total norm and all separate child deck reads, but not by the full cross-deck. Both controls work at either width. For \(\Delta\) on truly descended repaired tuples, use a plus anchor \(1+2D\) or \(1+2D\xi_a\), minus anchor \(1\), and their conjugates. The first is a pure trace obstruction and the second a trace-zero obstruction with nontrivial deck comparison; the literal lower width erases both.

An actual physical control on the full common algebra starts with the linked raw pair \(1+t_s\xi_a U^2\), transports one sign by the CP-368 physical hand, and keeps the prescribed conjugates across the three children. The repaired tuples genuinely descend and have equal common repaired image, but their divided defect is \((1-\bar i)t_X\xi_a\ne0\) up to sign. It is invisible to the scalar trace and to closed reduction, not to the named cross-deck. Simultaneous physical transport preserves linking. These are pre-return unit controls, not an extension of the relative operation to the incompatible unmodified raw quotient.

**Reproduction.** Run [check_higher_unit_width_descent.py](../../computations/check_higher_unit_width_descent.py) beside the CP-370 and CP-368 checkers. It tests both marked branches, true and only-common descent, hidden even-half norm and deck probes, the exact cyclic inverse, and the linked divided-sign and physical controls.


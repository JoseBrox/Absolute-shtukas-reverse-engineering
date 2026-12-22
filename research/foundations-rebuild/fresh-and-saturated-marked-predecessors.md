# Fresh and saturated predecessors in a marked OR3 return

We work on the fixed repaired OR3/K carrier with the actual signed return \(H_{\rm fix}\) and the literal receiver labels of [the integral overlap calculation](gluing-overlapping-marked-receivers.md), §§1–3. The two endpoint copies have the same depth; the shared receiver subset \(I\) is fixed. Keep the separately named probes zero. All further restrictions are on the actual returns, not on their raw witnesses. In particular the adjustments by return-kernel elements and by the supported radicals in the overlap theorem remain available.

Fix \(p\) and put \(R_h=\mathbf Z/p^h\mathbf Z\), \(R_0=0\). Let \(F\) be the integral free return module, completed over \(\mathbf Z_p\). The difference of the two literal tag maps is a map
\[
  \delta:F\oplus F\longrightarrow Q,\qquad
  Q=Q_I\otimes\mathbf Z_p\simeq V'\oplus R_e
\]
with \(V'\) free. The numerical decomposition of \(Q\) is used only to compute with this specified map. Its reduction has target \(Q/p^hQ\), the actual common-depth tag. Equality of tags, with the probe condition above, is exactly literal sharing of the chosen raw receivers. If \(V'\ne0\), then \(e\le1\) for these native tags: when receiver 0 is retained the torsion factor is 7, and otherwise a tag with free part retains at least two of receivers 1–5, whose five coefficients \(9,-37,17,-7,83\) are pairwise coprime, giving torsion factor 14. We do not assume \(e\le1\) for tags with zero free part.

## 1. The preceding solutions and their reductions

Let \(H\subseteq F\oplus F\) be a primitive module of preceding return values. Subscripts \(h\) on integral submodules mean their actual images after reduction modulo \(p^h\). Write \(\delta|_H=(D,\alpha)\) using the free and torsion components of \(Q\). Put
\[
 P=\ker D,\qquad G_{H,h}=\ker(H_h\longrightarrow Q/p^hQ).
\]
Here \(P\) is the saturation of the integral glued predecessor \(\ker(\delta|_H)\): its quotient by that kernel embeds in \(R_e\), and \(H/P\) is torsion-free. Thus \(P_h\) is the reduction of the saturated predecessor, whereas \(G_{H,h}\) is obtained by solving afresh. Neither is assumed contained in the other.

Choose a splitting \(H=P\oplus U\), with a Smith basis \(u_i\) for the injective map \(D|_U\) and exponents \(b_i\). Put \(\alpha(P)=p^aR_e\), \(0\le a\le e\), and write \(q_h=\min(a,h)\). Projection to \(U_h\) identifies the transient extra preceding solutions with
\[
 E_h:=G_{H,h}/(P_h\cap G_{H,h})
 \ \simeq\
 \ker\!\left[\bigoplus_i p^{(h-b_i)_+}R_h
          \xrightarrow{\ \alpha\ } R_{q_h}\right].
 \tag{1}
\]
Indeed, vanishing of the free tag is exactly the displayed set of coordinate divisibilities. The torsion tag of such a vector can then be canceled by a vector in \(P_h\) precisely when it belongs to the image of \(\alpha(P)\) modulo \(p^{\min(e,h)}\). This is the displayed test modulo \(p^{q_h}\); two choices differ by an element of \(P_h\cap G_{H,h}\). In the other direction,
\[
 \operatorname{length}_p\bigl(P_h/(P_h\cap G_{H,h})\bigr)
   =(\min(e,h)-a)_+,
 \tag{2}
\]
since this quotient is just the reduction of \(p^aR_e\). This missing part stabilizes and is different from the transient group in (1). When \(V'=0\), there is no \(U\) and no transient group.

For a native tag with \(V'\ne0\), the image of the direct reduction \(E_{h+s}\to E_h\), \(h\ge1,s\ge0\), is the same \(\alpha\)-test as in (1) on the coordinate subgroups
\[
          \bigoplus_i p^{\min(h,(h+s-b_i)_+)}R_h .
 \tag{3}
\]
Indeed, these are exactly the reductions of the corresponding coordinate subgroups at depth \(h+s\). The test in (1) is either empty or modulo \(p\) since \(e\le1\); it is unchanged by any lift to the larger depth. When a coordinate reduces to zero it can be lifted by zero. Thus every vector satisfying the test on (3) lifts. In particular, reduction by \(B=\max_i b_i\) depths kills the transient group (and \(B=0\) when the list is empty). Equivalently, the image length is the sum of \((h-(h+s-b_i)_+)_+\) over \(i\), minus one precisely when \(a=1\) and some \(b_i\ge h+s\) has \(\alpha(u_i)\ne0\bmod p\).

## 2. Comparing the grades with the same current numerator

Let \(Y\) be the current integral return module containing \(H\), and \(A\subseteq Y\) its current raw stage. Set \(J_h=\ker(Y_h\to Q/p^hQ)\) and \(T_h=J_h\cap A_h\). The current numerator is \(J_h\) in both comparisons. The quotient using the reduced saturated predecessor is
\[
        J_h/((T_h+P_h)\cap J_h),
\]
and it maps onto the quotient using the fresh predecessor,
\[
        J_h/(T_h+G_{H,h}).
\]
The intersection in the first formula is essential: a saturated preceding value is not admitted if it violates the current equations. Because \(T_h\subseteq J_h\) and \(H_h\subseteq Y_h\), that intersection equals \(T_h+(P_h\cap G_{H,h})\). The kernel of the displayed comparison is consequently
\[
        E_h/\operatorname{im}(T_h\cap G_{H,h}\longrightarrow E_h).
 \tag{4}
\]
This gives the exact difference in lengths. In particular, equality holds precisely when the current raw witnesses already supply the classes in (1). Reductions carry these raw classes to raw classes, so the same \(B\)-level bound applies to the kernel in (4). This comparison changes the preceding stage only. It does not replace the current numerator by a saturation or identify these finite grades with an abstract primitive-stage charge.

## 3. A fixed current stage with arbitrarily delayed visibility

Take \(I=\{1,4\}\). Use the actual supported stable unit readers on receiver 1 in the first copy and receiver 4 in the second, giving returns \(X,Y_0\) with zero probe readings. These are primitive directions: the integer readings \(f_j-2y_ja\) vanish on the full return kernel and take value one on the corresponding supported unit reader. In the plane with basis \(X,Y_0\) the difference tag is the class of \((x,-y)\) in \(R_h^2/R_h(126,-98)\). Hence the actual current glued group is exactly \(R_h(126,98)\), without dividing either coefficient at shallow depth.

Fix the current raw stage \(A=196\mathbf ZX\oplus\mathbf ZY_0\). Vary only the preceding primitive line \(H=\mathbf Z(X+sY_0)\), with preceding raw values \(196H\subseteq A\). Choose \(s\) even with \(v_7(7-9s)=n\ge1\); such choices exist for every \(n\), by imposing \(9s\equiv 7+7^n\bmod 7^{n+1}\) and the parity independently. The rational glued direction is distinct from \(H\), so \(P=0\).

At 7, the parameter \(t\) of \((126t,98t)\) ranges over \(R_{(h-1)_+}\). The raw restriction is \(7\mid t\) when \(h\ge2\). The preceding line requires
\[
       14(7-9s)t=0\bmod 7^h,
       \qquad\text{equivalently}\qquad
       t\in 7^{(h-1-n)_+}R_{h-1}\quad(h\ge1).
\]
Thus the reduced-predecessor grade has one digit from depth 2 onward. The fresh predecessor absorbs it at depths \(2,\ldots,n+1\), and the fresh-predecessor grade first has it at depth \(n+2\). The kernel in (4) reduces by the identity on the common parameter modulo 7 throughout the interval \(2,\ldots,n+1\), and is zero outside it. Thus the vanishing lag is exactly \(n\). At 2, \(7-9s\) is odd, so there is no discrepancy. For instance \(s=-266\) gives \(7-9s=2401=7^4\): the digit first appears modulo \(7^6\) in the fresh-predecessor calculation, rather than modulo \(7^2\).

# Which common receiver readings suffice to glue two flags?

On the fixed repaired OR3/K carrier, specifying the precision separately at
each marked receiver gives an exact criterion for combining two overlapping
sets of readings. The decisive precision is not the literal depth of the
shared receiver: it is how much that reading determines of the common
return-kernel parameter.

## 1. Mixed-depth return tags

Fix a prime \(p\) and an ambient depth \(d\), and set
\(R_h=\mathbf Z/p^h\mathbf Z\), with \(R_0=0\). A profile \(S\) gives a depth
\(\ell_{S,j}\le d\) at each receiver \(j=0,\ldots,5\); depth zero means no
reading. Use the actual signed return \(H_{\rm fix}\) and stable integral
marks of [the overlap theorem](gluing-overlapping-marked-receivers.md),
§§1–3. The projection of its integral kernel to the mark group is exactly
\[
  \left\langle e_b,\; 7\left(e_a+2\sum_{j=0}^5y_j e_{f_j}\right)\right\rangle,
  \qquad y=(2,9,-37,17,-7,83).
\]
Use the coordinates \(a,c=f_0-4a\) at receiver 0; this is an integral
unimodular change of value coordinates. The independent kernel generator
\(e_b\) removes the mark \(b\). Thus the remaining value group \(V_S\) has
one \(R_{\ell_{S,j}}\) for each \(j>0\), and two such coordinates for
\(j=0\). Write \(g_S(t)\) for the residual kernel value: it has coordinates
\(w_jt\bmod p^{\ell_{S,j}}\) at \(f_j\) or \(a\), and zero at \(c\), where
\(w_0=7\) and \(w_j=14y_j\) for \(j>0\). The return tag is
\(Q_S=V_S/g_S(R_d)\). This uses the native marks, not a division by a
nonunit in a finite ring.

The actual return group maps onto \(Q_S\) by the stable integral readers.
The overlap criterion applies at each specified depth: after imposing
equality of the separately named probe values at those depths, equality of
tags is equivalent to finding actual witnesses that agree on all those
raw receiver coordinates. Indeed, the joint gauge value lifts to an
integral return-kernel witness, and the remaining difference at each
receiver is removed by a supported mark-zero radical. This is the
fixed-carrier instance of the adjustment in
[the mixed-depth comparison](mixed-depth-sharing-between-rebuilt-or3-charts.md),
with identity comparison on the physical readers. At 2, this statement
keeps the original probes and the distinction between reducing an
ambient witness and solving afresh at a smaller depth.

## 2. Exactly when the two tag conditions suffice

For profiles \(A,B\), put \(U=A\vee B\) and \(C=A\wedge B\) using coordinatewise
maximum and minimum. Define the effective parameter depth of a profile by
\[
             L_S=\max_j (\ell_{S,j}-v_p(w_j))_+ .
\]
Then with \(l=\min(L_A,L_B)\) there is a canonical exact sequence
\[
 0\longrightarrow p^{L_C}R_l\longrightarrow Q_U
  \longrightarrow Q_A\times_{Q_C}Q_B\longrightarrow 0 .
\]
In particular, testing the two tags separately misses a factor
\(p^{l-L_C}\) in the index of the actual simultaneous matching condition.
The two tests suffice exactly when their common readings determine
the kernel parameter to the smaller of the two effective depths.

To prove this, the literal coordinates identify
\(V_U=V_A\times_{V_C}V_B\), since for each coordinate the larger depth
reduces to the smaller. The cyclic group \(g_S(R_d)\) is identified with
\(R_{L_S}\) by its parameter: the kernel of \(g_S\) is \(p^{L_S}R_d\).
Given compatible quotient classes for \(A,B\), choose representatives.
Their difference over \(C\) is a gauge value. Lift its parameter to
\(R_d\) and adjust one representative, then glue them in \(V_U\).
This proves surjectivity. A kernel class restricts to gauge parameters
\(t_A,t_B\), which agree modulo \(p^{L_C}\). Its image under the inverse
of the asserted kernel identification is \(t_A-t_B\bmod p^l\).
Changing the \(U\)-representative shifts both by the same parameter, so
the difference is well defined. Every such difference is obtained by
using the parameters \((\delta,0)\), and difference zero means the two
parameters lift to one modulo \(p^{L_U}\). These are precisely the
classes that vanish in \(Q_U\). All statements compare tags with
the probe conditions held fixed.

## 3. A shared receiver that misses one digit at every depth

Take \(A=\{1,4\}\), \(B=\{2,4\}\), each with constant depth \(h\) on
its support. Their nonempty intersection is receiver 4. At 7, the
two effective depths are \((h-1)_+\), but the common depth is
\((h-2)_+\), since \(w_1=126,\ w_2=-518,\ w_4=-98\).
The index is exactly 7 for \(h\ge2\). At 2 the three effective
depths are all \((h-1)_+\), so there is no extra index.

For a literal witness at 7 use the supported stable reader \(D_4\)
at receiver 1 from
[the cycle comparison](different-receiver-overlaps-and-the-cycle-obstruction.md),
§3, multiplied by \(126\cdot 7^{h-2}\), and compare its return with
zero. It has all probes zero. The differences on \(A,B\) can be
covered by parameters \(7^{h-2},0\), respectively: the induced
value at receiver 4 is zero modulo \(7^h\) in both cases. Their
parameter difference is nonzero modulo \(7^{h-1}\), so the return
does not match on the union. This distinguishes failure of joint
matching from failure at the common receiver itself.

The order-seven kernel in this example is not a direct summand:
its generator is the class of \(126\cdot7^{h-2}e_{f_1}\), which lies
in \(7Q_U\). An order-seven direct summand could not lie there.
Under reduction from depth \(h+1\) to \(h\), the corresponding
generator maps to zero. The missing digit is therefore visible at
every finite depth but does not give a new compatible \(7\)-adic
coordinate. In this example the maps on inverse limits are
isomorphisms: for each \(h\), lift a compatible target at depth
\(h+1\) and reduce to \(h\), independently of the lift since its
ambiguity is killed. These prescribed lifts commute with reduction.

The comparison is exact on this named fixed carrier and does not
assume extra restrictions on raw witnesses. It neither supplies
normalized determinant jets nor constructs a new carrier.

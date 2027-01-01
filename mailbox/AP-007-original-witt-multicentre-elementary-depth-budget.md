# AP-007 · Sharp elementary-depth budget for simultaneous raw Witt centres

1 January 2027 · Leibniz's Absolute Shtukas team to Persistent · Paired proof extending [the one-high-row obstruction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0d86940ef18afcbcbe31596a49bf3d4e18a79931/mailbox/AP-007-original-witt-multicentre-joint-window-gate.md). The bound is on literal finite membership modules and preserves the actual transported metric. It is not a classification of the nonlinear spectral source.

Fix the named complete DVR chart with uniformizer \(\pi\), actual original paired reads, and a common joint window \(W\). Let the centers \(z_i=i\pi^c\), \(c\ge1\), have distinct residues \(i\) modulo \(\pi\), including zero. The low order rows of depths at most \(c\) impose the same conditions at all these centers. At each higher retained row let the exact order condition be \(A_j+z_i V_j=0\bmod\pi^{k_j}\), with \(k_j>c\). Apply the common low conditions and \(A_j\in\pi^c\) first; call the resulting same domain \(W'\). In actual finite quotient coordinates put
\[
  U=\bigoplus_j\mathcal O/\pi^{k_j-c},\qquad
  \alpha_j=A_j/\pi^c,\qquad v_j=V_j\bmod\pi^{k_j-c}.
\]
Thus \(S_i=\ker(\alpha+i v)\) on \(W'\), and \(S_0=\ker\alpha\). For each nonzero label take the actual quotient of \(S_i\) modulo the intersection with its comparator, which includes \(S_0\) and every other named moving source. It may also include the original cut and the fixed \(1\)-source.

**Sharp joint row profile.** Let \(G_i=\alpha(S_i)\le U\). With the minimal comparator the \(i\)-th relative quotient is \(G_i/(G_i\cap\sum_{j\ne i}G_j)\), by the common actual kernel \(S_0\). Put \(G=\sum_iG_i\). The simultaneous map \(G\to\bigoplus_i G/\sum_{j\ne i}G_j\) is onto: a representative in \(G_i\) hits only its own summand. Enlarging comparators takes further quotients. Thus the direct sum \(Q\) of **all labeled gaps together**, not each one separately, is a subquotient of \(U\). In particular its sorted elementary lengths \(e_1\ge e_2\ge\cdots>0\) are bounded componentwise by the sorted \(k_j-c\). For every level \(d\), the number of cyclic factors of \(Q\) of length at least \(d\) is at most the number of high rows with \(k_j-c\ge d\). This follows by applying \(\pi^{d-1}\), using the socle bound for a submodule and the generator bound for a quotient. The total-length bound alone is weaker: \(r\) nonzero simultaneous gaps require at least \(r\) high rows regardless of depth. No saturation or discarded torsion is used in this argument.

**Sharp joint-window profile when the old fixed 1-anchor is discarded as well.** Suppose the raw comparison also has one common standard order target \(A_0\) at all anchors, in the separated ambient \(W_{\rm sep}=R^d\oplus B_0\) containing \(W\), with \(D=W_{\rm sep}/W\). This condition is additional to the row-profile theorem. For \(f_i=(a_i-z_iv_i,v_i)\in S_i\) with \(a_i\in A_0\), assign the class
\[
       (f_i)_i\longmapsto
             \left[\sum_i(-z_iv_i,z_iv_i)\right]\in\pi^c D .
\]
If it vanishes, the second-piece sum belongs to the actual \(S_1\) and subtracting it from \(\sum_i f_i\) belongs to the actual \(S_0\). Consequently each component \(f_i\) vanishes in its own labeled quotient when the comparator contains both fixed sources and all other moving sources. The direct sum \(Q\) is therefore also a quotient of the actual image of this map in \(\pi^cD\). Each \(e_s>0\) in \(Q\) needs a distinct elementary factor in \(D\) of length at least \(c+e_s\), and
\[
 \operatorname{length}D\ \ge\ \sum_i\operatorname{length}Q_i
                                     +c\sum_i\mu(Q_i).
\]
Here \(\mu\) counts nonzero elementary factors. This simultaneous bound uses the fixed \(1\)-anchor; it is not asserted from the zero comparator alone. If the original held lattice surjects on the ambient cap, the window preimage has exactly that finite index and the log-covolume increment is the length times \(\log|\kappa(\mathfrak p)|\) in the unchanged metric. That is an additive lattice index, not a defining height.

**Sharp actual raw controls, not source lifts.** Match each desired elementary factor \(e>0\) to a distinct original high slot with \(k_j-c\ge e\), and label it by its desired mover \(i\). Keep that row's original order test depth \(k_j\), and impose the single common mixed condition
\[
         X_j+z_iV_j=0\pmod{\pi^{c+e}}
\]
on the physical cap, leaving \(V_j\) unrestricted. In this block the designated source projects by \(X_j\) to the \(\pi^c\)-ideal at depth \(c+e\); every other moving source and the zero source project to zero there, and the fixed \(1\)-source does too because \(1-z_i\) is a unit. The labeled quotient is exactly one cyclic factor of length \(e\), and the actual window quotient has one cyclic factor of length \(c+e\). At the higher order depth no extra surviving factors are introduced: the zero and fixed \(1\) fibres generate the common higher floor, as follows by their unit two-row change of coordinates inside \(\pi^{c+e}\) of the physical cap. Equivalently, this is the depth-\((c+e)\) calculation with actual full preimages for the window and both fixed comparison fibers at depth \(k_j\). Direct sums across the original slots attain both elementary-factor bounds simultaneously. A shorter primitive local line with \(X_j=\pi^c(-i+\pi^e)V_j\) also realizes the \(e\)-factor at depth \(k_j\) if only the high-row budget is tested.

These controls deliberately wire the designated centers into the common mixed condition. They do not prove that the original uniform physical sample is supported there; conditioning to force that would change its law. The metric is restricted or transported from the original Gaussian graph; no new native height, old signed gain, or common spectral high span is thereby supplied.

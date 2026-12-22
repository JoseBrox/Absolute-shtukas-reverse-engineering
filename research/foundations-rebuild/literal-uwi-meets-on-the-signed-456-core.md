# The \(U,W,I\) comparisons on the signed 456-core

**AP-007.26q.1a.** The integral comparison on the primary signed 456-core preserves the meet of the two **transported source cuts**. That meet is not the literal target meet: it has a free cokernel of rank \(26\) inside it. The two cuts play different roles. Every vector of the literal target meet has a \(W\)-marked preimage, but the \(U\) mark does not pull back on those \(26\) free directions. This distinction persists for ordinary images modulo every prime power.

## 1. The released marks and comparison

Work on the original paired lattice \(\Lambda=\mathbf Z^{912}\), with source \(P=P_3\) and target \(X=X_2\), each of rank \(456\). Let \(A_\ell\) denote the literal marks in this lattice. For a set \(S\) of marks put
\[
 P_S=P\cap\bigcap_{\ell\in S}A_\ell,\qquad
 X_S=X\cap\bigcap_{\ell\in S}A_\ell.
\]
Use \(U=\{1,5,13\}\), \(W=\{4,9,12\}\), and \(I=U\cup W\). These are intersections of the original marks, not independently chosen cuts on a replacement chart.

The [signed core comparison](../intrinsic-comparison/sixteen-letter-fixed-UW-integral-signed-second-head.md) and its [independent integral reconstruction (UW32)](an-independent-determinant-one-comparison-fixing-u-w-and-i.md) supply a marked, determinant-\(+1\) integral comparison \(F=Q_2|_P:P\to X\) agreeing with the original prescribed output rows. We use that unit as an input, not a result of the present calculation. The ranks are the prior [literal core census (CORE30)](one-literal-signed-bridge-to-the-456-core.md):

| Cut \(S\) | \(\operatorname{rk}P_S\) | \(\operatorname{rk}X_S\) |
|:---:|---:|---:|
| \(U\) | \(90\) | \(128\) |
| \(W\) | \(162\) | \(168\) |
| \(I\) | \(40\) | \(66\) |

Write \(J_S=F(P_S)\) for the actual transported image. The marked condition gives \(J_S\subseteq X_S\). In particular, the \(J_S\) are specified by the frozen rows, regardless of which supplied unit is used away from those rows.

## 2. The two different meets

The meet squares on the source, transported images, and literal target are
\[
 \begin{array}{ccc}
 P_I&\longrightarrow&P_W\\
 \downarrow&&\downarrow\\
 P_U&\longrightarrow&P
 \end{array}
 \quad\xrightarrow{F}\quad
 \begin{array}{ccc}
 J_I&\longrightarrow&J_W\\
 \downarrow&&\downarrow\\
 J_U&\longrightarrow&X
 \end{array}
 \quad\hookrightarrow\quad
 \begin{array}{ccc}
 X_I&\longrightarrow&X_W\\
 \downarrow&&\downarrow\\
 X_U&\longrightarrow&X .
 \end{array}
\]
The first arrow is an integral isomorphism of squares: injectivity of \(F\) gives \(J_U\cap J_W=F(P_U\cap P_W)=J_I\). The right-hand square has \(X_U\cap X_W=X_I\). It does not identify the transported domain with the full literal receiving cut.

Every \(P_S\) and \(X_S\) is primitive in its endpoint. Indeed, it is the kernel of the integral homomorphism obtained by stacking the opposite-mark evaluations for \(S\). Those evaluations are the original annihilator equations in the actual signed slots, including the scalar and graph marks. A kernel inside a map to a free lattice is primitive. Because \(F\) is an integral unit, \(J_S\) is primitive in \(X\) and hence in \(X_S\). Thus the defects are free:
\[
 X_U/J_U\simeq\mathbf Z^{38},\qquad
 X_W/J_W\simeq\mathbf Z^{6},\qquad
 X_I/J_I\simeq\mathbf Z^{26}.
\]
In this setting the exact condition for a pullback along \(F\) is \(F^{-1}(X_S)=P_S\). Since both lattices are primitive, equality of their rational spans would already suffice. The released ranks rule it out for all three cuts. In particular no finite-index change of \(J_I\) in its rational span can reach \(X_I\).

At a prime \(p\) and depth \(h\ge1\) the ordinary relative loss on the named receiving lattice is therefore
\[
 \log_p\left|X_S/(J_S+p^hX_S)\right|
 =h\,\operatorname{rk}(X_S/J_S).
\]
This is a loss of rational directions and has no depth-independent finite-index bound. It is not a real determinant comparison. On the transported square alone there is no additional ordinary overlap loss.

## 3. The asymmetric mixed meets

**Theorem.** On the same marked core,
\[
 J_U\cap X_W=J_I,\qquad J_W\cap X_U=X_I .
\]
Both \(J_U+X_W\) and \(J_W+X_U\) are primitive in \(X\). These two meet equalities also hold for the ordinary images modulo \(p^h\) in \(X/p^hX\), for every prime \(p\) and \(h\ge1\).

**Proof.** Write \(\Phi_S:X\to E_S\) for the original opposite-mark evaluation map defining \(X_S\), with \(E_S\) the free coordinate module of the stacked equations. The following finite checks use the frozen output rows, converted to the original \(X\)-basis. All ranks are computed over \(\mathbf Q\), and all the displayed minors are integer determinants.

| Restricted evaluation | Rank | Full-rank minors |
|:---|---:|:---|
| \(\Phi_W|_{J_U}\) | \(50\) | \(-3,-4\) |
| \(\Phi_U|_{J_W}\) | \(96\) | \(-25,25,4\) |

The kernels therefore have ranks \(90-50=40\) and \(162-96=66\). The first contains \(J_I\), which is primitive and has rank \(40\), so it equals \(J_I\). The second is contained in \(X_I\), since \(J_W\subset X_W\). It is primitive as an intersection of primitive sublattices of \(X\), and has the same rank \(66\) as \(X_I\), so it equals \(X_I\).

In each row of the table the gcd of the listed minors is one. The gcd of all full-rank minors is the index of the image in its saturation, so these two restriction images are primitive in \(E_W\) and \(E_U\), respectively. Their preimages under \(\Phi_W\) and \(\Phi_U\) are precisely \(J_U+X_W\) and \(J_W+X_U\); a preimage of a primitive subgroup is primitive.

For a pair of primitive sublattices \(A,B\subset X\) with primitive sum, the exact sequence
\[
 0\longrightarrow A\cap B\longrightarrow A\oplus B
 \longrightarrow A+B\longrightarrow0
\]
remains exact under reduction, because \(A+B\) is free. The reduced sum still embeds in \(X/p^hX\) by primitivity. Hence the reduced kernel is the intersection of the ordinary reduced images. Apply this to both mixed pairs. \(\square\)

Thus the \(W\) condition is automatic on the unique \(F\)-preimage of any vector of \(X_I\). The \(U\)-marked preimages of vectors of \(X_I\) give just \(J_I\), with the free rank-\(26\) deficit above.

## 4. The defect sequence is free

The two addition sequences for \(J_U,J_W\) and \(X_U,X_W\) give the exact sequence
\[
 0\longrightarrow X_I/J_I
 \xrightarrow{\ x\mapsto([x],[-x])\ }
 X_U/J_U\oplus X_W/J_W
 \longrightarrow (X_U+X_W)/(J_U+J_W)\longrightarrow0 .
\]
The \(W\) component of the first map vanishes because \(X_I\subseteq J_W\). Moreover
\[
 J_U+X_I=(J_U+X_W)\cap X_U
\]
because \(J_U\subset X_U\). This is primitive in \(X_U\) by the mixed-sum theorem. Consequently the last quotient is
\[
 (X_U+X_W)/(J_U+J_W)
 \simeq X_U/(J_U+X_I)\oplus X_W/J_W
 \simeq \mathbf Z^{12}\oplus\mathbf Z^6 .
\]
In particular there is no hidden torsion in this sequence. The rank-\(26\) meet defect lies entirely in the \(U\) factor of the middle term.

## 5. Exact replay and scope

The verifier (`computations/native-456-uwi-gate/verify.js`) runs with Node.js and built-in modules only. Give it a checkout of this repository:

    node computations/native-456-uwi-gate/verify.js .

It checks the Git blob hashes of the five static inputs of UW32 and its named-row extractor before use. It reconstructs the local cuts as kernels of the original opposite-mark matrices and checks them by mutual integral containment against the benchmark port bases in all signed slots. All \(292\) prescribed source rows and their transported outputs are checked in the actual endpoint coordinates. The replay also checks the primitive sums \(P_U+P_W\) and \(X_U+X_W\), of ranks \(212\) and \(230\), and the primitivity of the images of the stacked equations. The latter ensures that in this calculation the literal cut kernels also commute with reduction. The ranks in §3 are exact; modular pivot selection only locates candidate minors, whose determinants are evaluated over \(\mathbf Z\). The expected output (`computations/native-456-uwi-gate/expected.json`) includes a raw witness \(-2200e_{21}^{[0]}-161e_{21}^{[1]}\in X_I\) in zero-based coordinates, and an integral functional in the reconstructed \(X_I\) basis that vanishes on \(J_I\) and takes value one on this witness. The replay uses the prescribed rows of the earlier comparison, not a new solve for the signed unit.

This calculation concerns the primary signed 456-core only. It does not identify a real metric or price filtration with the marked integral diagram, derive the original incidence marks, or establish a transition to a different chart.

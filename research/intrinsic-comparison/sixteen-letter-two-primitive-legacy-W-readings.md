# Two independent readings in the old \(W\) quotient

**Result (outstanding, scoped).** The signed integral \(686\)-dimensional comparison can realize two independent primitive readings in the old \(W\) quotient \(\mathbb Z^6\). The [first attachment](sixteen-letter-or3-legacy-receiver-on-the-signed-unit.md) uses the same legacy covector at every selected receiver and so has rank at most one. A second lawful covector on the **same** physical OR3-positive donor gives the missing direction without adding new raw stock or changing historical marked reads. Rank two is exact for this donor class, not a bound for other chart attachments.

## The exact donor over any coefficient ring

Use the original OR3-positive chart \(F=(8,9,2,4)\), the eight-element tensor factor with basis \(e_0,\dots,e_7\), and row-major coordinates \(8i+j\). The pullbacks of marks \(3,4,12\) to the factor are the parity cuts \(1,2,6\). Mark \(9\) has OR submodule \(d\otimes V+V\otimes d\), with
\[
 d=e_0-e_4-e_5-e_6-e_7 .
\]
An element of the \(P_3\) and \(W\) donor is therefore \(M=d a^\top+b d^\top\). The cut at the \(00\) coordinate forces \(a_0+b_0=0\). Since \(d_0=1\), one can uniquely gauge \(a_0=b_0=0\), after which row zero is \(a^\top\) and column zero is \(b\). Each surviving input index \(i\) must give odd parity against \(1,2,6\); only \(i=3\) does. Conversely the two resulting products satisfy all marks because the index \(3\) itself survives every parity cut. Thus the donor has a primitive basis
\[
 w_1=e_3\otimes d,\qquad w_2=d\otimes e_3 .
\]
The gauge uses only integral unit pivots and also proves the same statement after arbitrary base change.

The old functional is \(\phi=-e_{12}^*-e_{20}^*+e_{28}^*\) in raw coordinates. Let \(\tau\) transpose the tensor factors of this chart. Define
\[
 \psi=-\phi\circ\tau=e_{33}^*+e_{34}^*-e_{35}^* .
\]
This is a new lawful arrow, not an already-installed historical arrow. The characteristic vectors and complementary OR marks are unchanged by \(\tau\); the heads on this tensor chart have the form \(1-B_h\otimes B_h\), so \(\tau\) commutes with them. Thus \(\psi\) inherits the same companion eigenvalues and vanishing tests as \(\phi\). Transpose is used to obtain a covector on an unchanged labelled chart, not to change the physical labels. On \((w_1,w_2)\) the two reads have matrix \(\operatorname{diag}(-1,1)\). A distinct covector with coincident readings need not be lawful: \(-e_{35}^*\) gives the same readings as \(\psi\) on this pair but violates two raw companion equations.

## Attach to the same receivers

To receiver \(j\) in the same list \(4,5,6,7,10,11\), use the original \(v_j=e_1+e_5+e_9+e_{13}\) multiplied by \(a_j\phi+b_j\psi\); include its forced negative mate. The carry tests are linear, and all pairings in the two-off-diagonal Schur product still vanish by the same self-annihilating fourth-head image as in the one-functional attachment. Thus the original determinant \(+1\) and the true signed law survive for arbitrary \(a,b\in\mathbb Z^6\). The projected rows in the **old** \(W\) quotient are \((-a,b)\); in particular \(a=e_4^\vee,b=e_5^\vee\) in the indexed receiver list give two primitive directions, and \(b=2e_5^\vee+4e_{10}^\vee\) retains the full determinant but gives projected Smith factors \(1,2\). The literal enlarged \(W\) comparison is still \(203\to209\), with primitive cokernel \(\mathbb Z^6\); the construction does not add \(W\) sources or shrink that cokernel.

The higher-coordinate changes on unrestricted old inputs are not claimed zero. The same 140/201/78 labelled \(U,W,I\) rows, historical W5 reads and four receiver axes stay unchanged, as do the existing 594 residual OR3 and 52 fresh OR1 chart portions at the prior calibration.

## Exact replay

The [new checker](sixteen-letter-two-primitive-legacy-W-readings.js) takes the [pinned one-covector checker](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/253d70011595002ab9343ede81836b12ce2a5f00/research/intrinsic-comparison/sixteen-letter-or3-legacy-receiver-on-the-signed-unit.js) as its first argument, followed by that checker's unchanged three source paths and input directory. It verifies all source pins. Exact elimination confirms the rank-two donor, the rank-21 annihilator of the displayed head and missing-carry constraints, and all three whole-matrix determinants. The raw replay checks 1,372 basis rows, 4,116 strict relations, 2,744 companion relations, 38,280 carry products and 23,104 signed equations. A hostile same-sign mate still has determinant one but fails the signed law.

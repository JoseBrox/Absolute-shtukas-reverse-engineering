# CP-397: an orthogonal integral split of a mixed word

This is the mixed-word companion to the [determinant-seven square](cp397-orthogonal-seven-local-split.md) in the same fixed-diagram comparison. It uses the [original projected word chart](global-projected-word-metric.md), [actual common-grade selectors](tag-mixed-global-grade-record.md), and [ordinary second-cap connection](cp397-marked-connection-read.md). The physical metric is the declared orthonormal metric on the same 168 original coefficient axes, not a new metric on the observed word-sum coordinates.

## A split by an actual orthogonal source block

Let the integral source have a primitive orthogonal splitting \(S=S_0\oplus F\) for its supplied real form. Suppose the long observer has the form
\[
  M(s,f)=(As,Bs+Cf),
\]
and the short observer forgets the second read. For the fixed source projection \(a(s,f)=(s,0)\), an integral linear target section \(b(y)=(y,Ly)\) gives \(Ma=b\circ M_{\rm short}\) exactly when \(B=LA\) for an integral map \(L\) on the held target lattice. This is a test of the actual tied read, not of its rank. When it holds, the inherited real quotient forms satisfy
\[
 Q_{\rm long}(y,h)=Q_{\rm short}(y)+Q_C(h-Ly)
\]
on their real images: minimize independently in the orthogonal variables \(s,f\). In particular the **same** section is isometric for the real quotient forms. If \(C\) is split surjective, the fixed integral shear \((y,h)\mapsto(y,h-Ly)\) gives the product of the actual short image and the full omitted target over every coefficient ring. Consequently the short and long first and second cap tests of the kept mark agree, with the same induced named cokernel; this is not a saturation assertion.

## The original mixed pair word

Fix the published dyadic cycle shape with edge reads in order \(01,12,23,30\),
\[
 (2X_0+X_1,\ 2X_1+X_2,\ 2X_2+X_3,\ 2X_3).
\]
Here \(X_s\) is the sum of the six ordered source tags at \(s\). Besides the original cycle pins, apply the one actual positive CP-396 selector at origin \(3\), neighbor \(1\), side \(0\) (the selector is \(\operatorname{probe}(3,1,0,+1)\) in the published check). It ties precisely that one axis on each of the six \(3\)-origin tags and leaves the other noncycle axes free. This is a fixed additional selective stage on the original raw chart, not a previously published comparison graph.

The short observer is the union of the four two-positive cycle cuts and the literal singleton \(\{3\}\), selected by \(---+\). Denote its singleton read by \(J=X_3\) and its full ordered target by \(Y=(Y_{01},Y_{12},Y_{23},Y_{30},J)\). The long observer adds only the two-positive word \(13\). Its read \(H\) is mixed: the six newly tied axes give \(J\), and the remaining eighteen \(13\) axes are free (both sides at origin \(1\), one side at origin \(3\), six tags each). Thus \(H=J+T\), where \(T\) is the sum of those eighteen independent raw coordinates. The actual held stage has \(24\) source, \(72\) tied, \(42\) free and \(30\) killed axes, all in the original 168. Since the \(18\) specified free coordinates split orthogonally and primitively, the actual map \(a\) zeros just those coordinates and leaves every other allowed coordinate unchanged. Its corresponding section is exactly
\[
 b(Y)=(Y,J).
\]
The word \(13\) shares the carried \(X_3\) with kept words \(23,30\) and also has an actual free residual. It is not a free leaf or an independent added row. Because one free axis carries every value of \(T\) integrally, this is a simultaneous split on the ordinary marked lattices at all caps.

The per-tag full raw weights are \((3,4,4,5)\); equal splitting among six tags gives aggregate weights \((3,4,4,5)/6\). For any fixed \(Y\) in the real image, minimizing the sum of squares on the eighteen omitted free axes at prescribed \(H-J\) gives the exact difference
\[
    Q_{\rm long}(Y,H)-Q_{\rm short}(Y)=\frac{(H-J)^2}{18}.
\]
Thus the same primitive integral map is a real quotient isometry on its section, including on the fixed held mark. The statement is not that an equal-tag minimizing raw vector is integral.

## Held arithmetic test and omission control

The actual ordinary short membership conditions over any coefficient ring \(R\) are
\[
   Y_{30}=2J,\qquad
   \Gamma=Y_{23}-J-2Y_{12}+4Y_{01}\in 8R.
\]
Indeed \(X_3=J\), the first two rows solve for \(X_1,X_2\) given \(X_0\), and the remaining paired read is equivalent to \(8X_0=\Gamma\). In the integral coordinate order \((Y_{01},Y_{12},J,\Gamma,Y_{30}-2J)\), the actual short image is \(\mathbf Z^3\oplus 8\mathbf Z\oplus 0\); the extra \(H-J\) is a full primitive row. This distinguishes the free exact-relation obstruction from the nontrivial torsion on the marked chart.

At \(2\) the first cokernel is read by the two literal expressions \(Y_{30}\) and \(Y_{23}-J\) modulo \(2\). The first aggregate kernel is the \(X_0\)-line, whose divided image is the \(01\)-row and is zero in this cokernel. Hence \(\beta=0\). In both observers, after first-cap passage the class is
\[
    \delta(Y)=
    \bigl((Y_{30}-2J)/2,\ (Y_{23}-J-2Y_{12})/2\bigr)\pmod 2.
\]
The frozen marks in the specified order are \(Y=(0,1,3,2,1)\) and \(Y'=(0,1,1,2,1)\), with \(H=1\) for the section in each case. Their full labelled first-cap data agree, while their second classes are \((0,0)\) and \((0,1)\). This tests that the simultaneous split does not erase the actual torsion digit. These are not equal-norm marks.

The carried singleton in the factor \(L(Y)=J\) is essential for the stated all-cap descent. As a control, retain only the four cycle reads from the same fixed source stage. The original source aggregates \((1,-2,4,-8)\) and \(0\) then give identical short observations modulo \(16\), but the same source projection makes the hidden \(13\) output \(8\) and \(0\), respectively. In this changed observer the fixed projection therefore cannot descend to the actual capped short image. No claim is made against other sections or other stages.

The [exact replay](../../computations/support/cp397-orthogonal-free-word-split.js) reconstructs the literal 168-axis grammar, checks the same commuting section on each live source generator, tests the full/short images at caps \(2,3,4,8,16\), and verifies every compatible first lift at the second dyadic cap. The [receipt](../../computations/support/cp397-orthogonal-free-word-split-output.txt) records the \(256\) first-cap-compatible short targets, \(64\) actual second-cap lifts and \(512\) divided-read checks. These are limited native data; there is no intrinsic universal metric, cross-frame comparison, or Lean identification here.

# CP397: the simultaneous graph can fix the literal shear plane

The [rank-one correction](cp397-shared-primitive-graph.md) gives a single primitive marked lift and the correct hidden lines after the prescribed saturation. It generally resynthesizes, rather than fixes, the original raw shear vectors. Here is a different graph on the same strict five-hold lattice. It fixes both original physical basis vectors of the [moving shear](cp397-moving-cap-exact-source-pairing.md) pointwise, retains both original short crosses and the cap arrows, and retains exact short least sections at 2 and 7. The cost is large changes to the short diagonal entries. The graphs and their real metrics are not interchangeable.

## Literal columns and available physical axes

Use the original \(U,V\) from the [moving-graph replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1b632c8ba2a715368a97f61763927a0f1a6338e9/computations/support/cp397-growing-graph-pairing.js#L6-L13). Their aggregates \((1,-2,4,-8)\) and \((0,1,-2,4)\) are a basis of the actual integral \(A\)-kernel, with named \(C\) columns \((0,-7)\), \((1,4)\). They retain original physical coefficients, including the two opposite-site free coordinates \(0123/2/0,0123/2/1\). Their raw Gram is
\[
 K=\begin{pmatrix}19898&-960\\-960&5123047750\end{pmatrix}.
\]
Adjoin the two original strict \(A\)-least raw columns, with aggregate projections \(D_A(a),D_A(b)\) from the companion. These are orthogonal to the actual held \(A\)-kernel and have free coordinates zero. Their first two \(A\) reads are the standard basis vectors. Consequently the aggregates of the resulting four columns give a basis over \(R=\mathbf Z_{(2)}\cap\mathbf Z_{(7)}\) of the original full aggregate lattice.

Add \(10000\) on original axis \(0213/2/0\) to the first \(A\)-column, and add respectively
\[
 \frac{2,\ 198,\ 33281671518221347462818139474,\ 6285941140220154378359929656}
 {1776259310165279811021665}
\]
on original axes \(0213/2/1,0231/2/0,3012/1/0,3021/1/0\) to the second. Each is a distinct original opposite-site unit axis, free by the [raw carrier compiler](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1b632c8ba2a715368a97f61763927a0f1a6338e9/computations/support/cp397-orthogonal-seven-local-split.js#L4-L23). They have zero aggregate and zero strict holds; they are disjoint from the free supports of the original \(U,V\) and orthogonal to all four starting columns. The numerator-square sum of the second modification is \(645841915366711674675640058695468\) times the displayed denominator. Hence the actual four-column Gram is
\[
 (Q_A+\operatorname{diag}(10^8,\beta))\oplus K,\qquad
 \beta=\frac{645841915366711674675640058695468}{1776259310165279811021665},
\]
where \(Q_A\) is the original strict short form in the companion. Every new coefficient is integral at 2 and 7.

In this basis the **literal** \(A\) read is \([I_2\ \ 0]\), and the \(C\) read is
\[
 M_C=\begin{pmatrix}
 14554/31603&-3/17&0&1\\
 -3919/31603&5/17&-7&4
 \end{pmatrix}.
\]
The graph is the split image of the aggregate lattice; the unmodified last two columns mean it fixes \(KU+YV\) for every integer \(K,Y\) (using \(K\) here as the original shear integer, not the Gram above). It does not merely reconstruct the two named values on that sample. This includes the literal \(Y=X+p^m K\) shear packet on the old plane, without any new statement equating native Gram with the source digit-point metric. The original actor still satisfies both old sets of holds; the theorem concerns the whole new graph on the **strict five** slice, not the expanded five everywhere.

## Short forms and actual local arrows

The real least \(A\) section is the first coordinate injection in this graph basis, so its original cross is \(-1/17\). If \(G\) denotes the displayed graph Gram, direct inversion gives
\[
 (M_CG^{-1}M_C^{\mathsf T})^{-1}=
 \begin{pmatrix}
 861122554962660247646856855906194/2068146707720341772453627 & -4/23\\
 -4/23 &258270400399931474115276292205298/636006889473328577342629760839
 \end{pmatrix}.
\]
The two denominators of the graph-coordinate least \(C\) columns are respectively \(2068146707720341772453627\) and \(636006889473328577342629760839\), both units at 2 and 7. Composing with the actual raw graph columns is therefore again place-integral. The joint read is exactly the old one applied to the aggregate basis, so both least projections and all literal cap arrows descend at both primes.

Both projection defects are the identity modulo 2. At 7, in the original orders, the defects on \(A,C\) are respectively
\[
 \begin{pmatrix}4&2\\1&4\end{pmatrix},\qquad
 \begin{pmatrix}3&3\\5&5\end{pmatrix}.
\]
Both determinants equal \(4648041725785173727328792608499324971308000534530701/57189371937031295287656091390944434903908981618613611\), of valuation 0 at 2 and 2 at 7. The images modulo 7 are exactly \(2u-v=0\) on \(A\) and \(u-2v=0\) on \(C\). Just as in the alternative graph, at seven the unsaturated defects still miss one digit; adjoining \(7R_7^2\) recovers the actual hidden lattices. This uses the genuine named arrows rather than matching Smith factors across two unrelated graphs.

The actual short transfer \(A D_C\) is zero modulo 2 in this graph, so the two projections are not an inverse exchange. Even the literal output swap \((a,b)\leftrightarrow(c,d)\) fails the original coupled seven condition \(4c-2a+b-d=0\bmod7\): the actual \(e_0\) read has \(A=0,C=(2,1)\); swapping gives a left side of \(-3\). A stronger marked exchange would require a different admissible map. Likewise fixing the two raw vectors pointwise in the graph does not make the shear itself an isometry: \(U\mapsto U+sV\) changes the inherited cross by \(s\|V\|^2\).

The rank-four section has a denominator divisible by 11, and the recomputed least sections are asserted only at 2 and 7. The literal integral \(U,V\) plane itself is unchanged at other places, which is not an all-place comparison of the larger graph.

This is a finite native comparison on the original raw plane plus two active directions, not an isometry of the entire original raw metric, an all-prime graph, a fixed cofinal source point, or a proof of the mixed determinant sign. The large added active diagonal is explicit and is not claimed optimal. Independently checked by constructive and hostile lanes and by rational replay. No Lean compilation is claimed.

Replay with `node computations/support/cp397-literal-shear-primitive-graph.js`.

A third construction in the [exact place-boundary note](cp397-literal-shear-place-boundary.md) keeps the same original plane, splits the full graph at all five tested places, and realizes both real least arrows at 2,7,11,19. At 23 it has the original full cap but an optimal index-23 integral domain for the real least C arrow.

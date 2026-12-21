# The two literal binary fibres cannot be exchanged in the raw receiver

Use the relative 469-row [CHAIN45](a-native-column-chain-for-the-Alpoge-comparison45.md) chart, not the separate 456 core. Keep the actual [CUT46](first-nonconstant-native-Alpoge-column-cut46.md) rows and the [original shifted e127 comparison](one-original-row-detects-the-missing-real-correlation.md) unchanged. In each relevant summand use the actual unsaturated 113-row receiver predicate $L$: the transpose of the second positive head, the fourth-head annihilator, and the original opposite closure. These are the equations in [the pinned routing41 extraction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3c61e01311753c71923a0c88da06ee4d4ec3a7b5/research/foundations-rebuild/rebuild-or3-routing41.js#L336-L366).

Let $X_b$ be the coordinate summand on the 32 word pairs whose first word has value $b$ at the literal bit-2 reading; the second word is unrestricted. For a coefficient ring $R$ set $V_b(R)=\ker(L|_{X_b(R)})$. These are the solutions **supported in** a single fibre, not the image of the whole solution set under projection. In the pole-8 chart the literal $e_{132}$, $e_{319}$, and $e_{127}$ addresses have first word 5, in bit 1. No mark or downstream comparison quotient is changed here.

## Exact restricted row lattices

The same table holds on each of the four actual charts, with the named bit carried by the physical word transport.

| Supported fibre | Nonzero Smith factors of the raw restriction | Rational kernel rank | Named probe image over $\mathbf Z/p^h$ |
|---|---|---:|---|
| bit 0 | $1^{26},2$ | 5 | $T_h\times\{0\}$ at $p=2$, zero at odd primes |
| bit 1 | $1^{23}$ | 9 | zero |

Here $T_h=2^{h-1}(\mathbf Z/2^h)$ in the dyadic row of the table. The [exact extraction checker](check-native-binary-fibre-exchange.js) verifies the restricted Smith factors by integral operations and checks the actual row-span memberships: on bit 0, the restricted rows contain $2P_1$ and $P_2$, but not $P_1$; on bit 1, they contain both probes. Thus these vanishings are identities of the literal integral row spans, not numerical ranks after saturation. On bit 0 the original-coordinate vector $w=e_{26}+e_{27}+e_{28}+e_{29}$ has even raw evaluations and reads $(-1,0)$ on the two probes. The vectors $2^{h-1}w$ certify the full nonzero top-digit image at every dyadic depth.

The solution sets over $\mathbf Z/p^h$ have cardinalities $p^{5h+[p=2]}$ and $p^{9h}$. Hence they cannot be in bijection at any positive depth, even when comparing two different verified charts. The rational ranks alone also differ. A finite-index alteration of the equation row lattice, including saturation, can alter torsion but cannot repair the rational rank mismatch.

## The landing read is a second obstruction

In the original chart the actual read is $f_3=-e_{10}-e_{34}+e_{42}$ as a covector. Its bit-0 restriction is $-e_{10}$, the negative of literal row 42 of the transpose of the positive second head. Therefore $f_3$ vanishes on $V_0(R)$ over any coefficient ring. The original stable vector $d=-e_{40}+e_{42}+e_{43}+e_{44}+e_{45}$ is supported in bit 1, annihilated by all 113 raw rows and both probes, and satisfies $f_3(d)=1$. On a nonzero ring there cannot even be a total map from $V_1(R)$ to $V_0(R)$ preserving this read. The physical transports preserve the actual unsaturated spans in both directions and the named probe and landing rows, so the two witnesses travel with the chart.

## Consequence for the proposed recognition

The pinned source allows the binary letters of a singleton to be exchanged while fixing its complement. That preserves the singleton partition and cuts on disjoint sites; see [the renaming definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64137.lean#L41-L44) and [the disjoint renaming rule](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M85227.lean#L71-L77). A recognizer that implements that operation by **literally exchanging the physical coordinate fibres of the unchanged raw predicate** would induce the impossible bijection above, even before imposing the shifted e127 quotient. The source product does not by itself require such a lift. This leaves asymmetric marked factors, changes of raw predicate, and comparisons that forget the literal fibres outside the obstruction. It does not choose between the two known source prices.

The source-pinned checker verifies four raw presentations, six chart edges, 576 integral row inclusions, 12 named probe rows and six landing rows. A separate modular replay checked 720 restricted cases at primes 2, 3, 5, 7 and 11 through depth 6. The proof at all depths follows from the Smith factors and integral memberships, not extrapolation.

# G2990: the prime-pairing class forgets a marked Witt flag

On a single literal CP397 residue actor, two shears have exactly the same **right** prime-pairing class at \(7\), but their distinguished individual depth-two Witt character graphs differ. This is a fixed-prime, fixed-band non-factorization, not a difference of the aggregate Witt target.

## The unchanged native actor

In the [original based chart](cp397-marked-spectral-slope.md), write its two original columns as \(B_y,B_k\). Use the sample of actual integer columns \(aB_y+cB_k\), with \(a\in\{0,\ldots,48\}\), \(c\in\{1,\ldots,49\}\), uniform and independent. The literal reads are
\[
  \kappa=a,\qquad d=4c-7a .
\]
They are jointly uniform modulo \(49\): the read matrix on \((a,c)\) has determinant \(4\), a unit at \(7\). No coordinate or distribution changes between the two shears. Work on one rational sheet over \(\mathbf Q\), with \(X=\kappa\), \(V=d\), \(\chi=0\) or \(-7\).

## The right prime class is equal

Use the band \(U=(2,3]\), \(\gamma(\mu)=\mu\,1_U(\mu)\), profile \(A=(\gamma,\gamma,0,\ldots)\) and \(B=(\gamma,0,\ldots)\). The [source shear theorem](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Shear.lean#L252-L274) applies with prime \(7\), depth \(2\), parameter \(1\), and the actual jointly uniform residue actor. The band lies inside the one-period range \((1,7]\), the interlacing holds, and each required gap is at most \(\mu_+\). It gives, for every generic left test \(L\),
\[
 \beta_7\bigl(L,\zeta_A(X-7V)\mathbin{\dot+}\zeta_B(V)\bigr)
 =
 \beta_7\bigl(L,\zeta_A(X)\mathbin{\dot+}\zeta_B(V)\bigr).
\]
This is a fixed-prime equality of right-pairing classes. It makes no claim of left-pairing, generic-point or other-prime equality.

## The designated depth-two flag is different

On the fixed source spectral/character fibre at unit \(1\), \(\gamma\) is full or zero. The [source Witt graph law](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Orbit/Scalars.lean#L156-L179) and [ordinary integer slope law](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/WittAction/DigitExtension.lean#L118-L140) give the designated first graph \(G_\chi=\{(X,\chi X):X\in Z_2\}\) in the two supported depth-two legs (the same graph has dual read \(\kappa+\chi d\)). This is the actual graph on this fixed-band source character object. The residue \(42\) gives the same slope as \(-7\) at depth two. The two graphs meet in the parameters killed by \(7\), namely \(Z_1\) by [spectral kernel compatibility](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Defs.lean#L154-L168). The mass of a single digit is \(\int_U\gamma(\mu)\,d\mu/\mu=1\), so the graph valuations are \(2,2\), their intersection valuation is \(1\), and their join valuation is \(3\). Their **lattice** distance is \(2\), not an ambient cone distance. The aggregate target does not separate them: adjoining the vertical \(Z_1\) identifies the two sums because \(7Z_2\subseteq Z_1\).

The arithmetic witness on the original integer sample is \((a,c)=(0,1)\), hence \((\kappa,d)=(0,4)\). Its first depth-two read changes from \(0\) to \(21\) modulo \(49\), while its first digit does not change. Exact enumeration of the \(49^2\) original integer samples gives \(2{,}058\) changed first depth-two reads, no changed first digits, and the same \(343\) aggregate classes of size \(7\) for the read \((d\bmod49,(\kappa+\chi d)\bmod7)\).

Thus the map from this fixed shear menu to the designated Witt graph cannot factor through its right \(\beta_7\)-equivalence class. An interface intended to recover that flag must retain more than the prime-pairing class, for example the marked shear or the ordered depth-two relation. This does **not** identify reduction of the generic centered point with the fixed-band Witt graph; those are the two assignments compared on the same actor and shear menu. It does not show failure of the aggregate Witt construction, the Witt jet margin, or the common native centered/height/cofinal bridge. Independent mathematical and exact finite checks; no new Lean formalization.

Exact finite replay (Python 3):

```python
from collections import Counter
rows = [(a, 4*c-7*a) for a in range(49) for c in range(1, 50)]
assert len({(a, d % 49) for a, d in rows}) == 2401
assert sum((a-7*d) % 49 != a for a, d in rows) == 2058
def classes(chi):
    return Counter((d % 49, (a+chi*d) % 7) for a, d in rows)
assert classes(0) == classes(-7)
assert len(classes(0)) == 343 and set(classes(0).values()) == {7}
assert sum((7*d) % 49 == 0 for d in range(49)) == 7
```

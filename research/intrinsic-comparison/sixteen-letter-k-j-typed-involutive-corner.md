# An actual involutive K–J corner after restoring one J packet

**Result (substantial, scoped).** The \((23)\) swap now transports the whole specified two-source, two-target K₀/K₂-to-J corner using one genuine additional signed J packet. This preserves the two old arrows and their mates on the old carrier and adds both required arrows to J′. It does **not** make the old K rows invariant under all outputs or repair the full marked return: the newly restored landing directions contribute zero to the isolated return.

## The physical involution

Start with the exact native [K–J support obstruction](sixteen-letter-k-j-typed-graph-support-closure.md) and its pinned four-copy carrier. In quarter zero the swap interchanges charged K₀ and K₂. It takes the installed J packet with representative \((3,4,9,5)\) to the genuine packet J′ with representative \((5,2,9,3)\), using 24 unused graph chart IDs per sign. The physical vertex permutation swaps axes 2 and 3 inside each chart; call its 96-coordinate permutation \(P\). The raw natural positive and opposite marks and their first, second and fourth heads are carried by that actual coordinate map.

Let \(C_0,C_2\) be the actual normalized signed K-to-J blocks from seeds 1040770205 and 4223375785, recovered as negative transposes of their true mates. In normalized gauges keep the J column and complete the two-column block with rows \((C_0,C_2),(C_2,C_0)\), columns \((J,J')\). In physical bases the old arrows are \(C_0,PC_2\); the new arrows are \(PC_0P^{-1}\) from K₂ and \(C_2P^{-1}\) from K₀ (here \(P=P^{-1}\)). Both new arrows carry the seven designated labels, intertwine both companions, and are strict for the second-head source and target. Install the two negative transposes on the true opposite signed slots.

More explicitly take the old second head plus the transported natural heads on J′ and its mate as the diagonal extension \(E\). The added off-diagonal term \(N\) has \(EN=0,\ NE=N,\ N^2=0\) in row convention and \(N^*=-N\). Thus \(E+N\) is again an idempotent complementary second head with the literal image unchanged on each designated old/new mark. Its old-to-old raw block is unchanged, so both old wedge entries and their old read flags stay as before. This does not claim that the *full* old K rows have no new components. Omitting either copied arrow does not give the involution with both old arrows fixed: the copy of the K₂ arrow already requires coefficient \(-1\) at zero-based new coordinate 14. This is nonzero modulo 2 and 7.

## A split landing and its exact limitation

On the actual two-axis stable domain in each K block the axis \(e_{67}\) is killed by these J blocks. On \(x e_{83}\) in K₀ and \(y e_{83}\) in K₂ the joint landing is
\[
  (x v_0+y v_2,\ P(y v_0+x v_2)),
\]
using zero-based raw J coordinates
\[
 v_0=e_{25}+e_{27}+e_{77}+e_{79},\qquad
 v_2=-e_{13}-e_{15}-e_{25}-e_{27}-e_{77}-e_{79}+e_{89}+e_{91}.
\]
Coordinates 13 and 25 on old J have a unit minor, so this is a split primitive rank-two landing over every base change. Both vectors are in the literal negative \(P_3\cap X_2\) of J, fixed by the first and second heads and killed by the fourth. The old 456 inverse really fixes each isolated old landed vector. The corresponding span on J′ is a primitive section under its natural second head, not an inverse for the whole enlarged comparison, whose invertibility is not claimed.

Both landed vectors annihilate the true opposite \(P_3\) and \(X_2\) in the signed pairing. The same holds on J′ by transport. Consequently the entire restored tagged corner contributes zero to the isolated stable return on these directions. The original full-return coefficient \(194\), nonzero mod 7, is not removed by this local repair. Resetting the vertex coordinates rather than carrying them fails even modulo 2. Thus support, a lawful local corner, and full-return equivariance remain distinct tests.

Run [the replay](sixteen-letter-k-j-typed-involutive-corner.js) with the [pinned four-copy checker](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0f393b98f966e9a48aa042d21852684ad008264/research/intrinsic-comparison/sixteen-letter-max11-k-prime-seven-four-copy-repair.js) and its original inputs directory. The wrapper verifies the old checker and runs its original certificate plus 26,112 new exact carry tests for the four labelled arrows and their mates.

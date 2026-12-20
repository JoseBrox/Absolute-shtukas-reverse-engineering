# An integral marked isomorphism with entries bounded by nine

**Result.** On the same [original eight-donor allocation](sixteen-letter-eight-donor-integral-isomorphism.md), there is an integral marked isomorphism whose full second projection has maximum absolute entry 9 in the original normalized raw basis. Signed coordinate permutations give the same bound on the actual physical charts. No marked lattice, fixed projection, or physical allocation is changed. The bound is not claimed optimal.

## Same physical unit, short exact coefficients

Use the same [integral starting map](sixteen-letter-eight-donor-local-integral-comparison.md) at seed 2195225099, all 210 strict seed arrows, actual normalized raw modules, all original labels, fixed companions, four physical quarter allocations, common identity sublattices, and initial 90×90 fourth-head quotient matrices. Adjust only the admissible target vectors of its four rank-one pencils; their source functionals, exact eigensectors, and admissibility rules are unchanged. The old search first chose a Bézout vector of slope g and multiplied it by (g−det)/g. Instead, solve the exact single integer equation for the complete desired slope g−det directly in the same admissible target-generator lattice. For certification no coefficient search or lattice reduction is needed: the sparse target integral combinations are supplied in the checked JSON.

For a sector's initial square M, write d=det M, and let the two rank-one adjustments be u_i w_i in row-matrix convention, with u_i columns and w_i rows. The determinant of the final comparison is
`[(d+w_1 adj(M)u_1)(d+w_2 adj(M)u_2)−(w_1 adj(M)u_2)(w_2 adj(M)u_1)]/d`.
The actual exact values from the new sparse vectors are:

| q4 sector | d | g1 | g2 | actual diagonal slopes g1−d, g2−d |
|:--:|--:|--:|--:|:--|
| 0 | 535720389489175595 | 10135 | 52858449875597 | −535720389489165460, −535667531039299998 |
| 1 | −39162565623879974937 | 57777 | 677822760335081 | 39162565623880032714, 39163243446640310018 |

The second pencil's cross slope in sector zero and the first pencil's cross slope in sector one vanish exactly, so the determinant is g1g2/d, equal to +1 and −1 respectively. The independent replay also recomputes the two final 90×90 determinants by a separate direct fraction-free Bareiss algorithm rather than relying on this formula or on the original final determinant implementation. The actual combined 14 raw correction blocks are each checked over the integers for `e2 H=0, H e2=H` (row action), commutation with q1/q4, and all original seven K2 carry constraints (41,618 paired row checks). The unchanged base passes its original 904,430 checks. Since all variations land in the old X2 and kill it as input, their sum gives an exact integral retraction. The actual four disjoint quarters and their original chart/tag transports are unchanged.

## Entry-by-entry exact comparison, same raw bases

Here H denotes the complete seed-and-pencil homogeneous variation, so q2=e2+H. Entry norm is the maximum absolute integer entry, not a basis-invariant norm. Both comparisons use the same normalized raw basis, and actual physical transports are signed coordinate permutations (including the verified marked diagonal signs on exceptional coordinates), so these maxima are unchanged by transport to the actual physical packets. The overall 4-quarter direct sum keeps the same maximum.

| Matrix | Earlier integral unit | New integral unit |
|--|--:|--:|
| Unchanged seed variation | 9 | 9 |
| Aggregate four-pencil addition | 3911960971612000841833720535650388118840 | 4 |
| Complete H | 3911960971612000841833720535650388118841 | 9 |
| Complete q2 | 3911960971612000841833720535650388118841 | 9 |

The old complete maximum is attained in quarter node0→4, raw row17,column24, with negative sign. New complete maximum is attained at quarter node3→11, raw row34,column0, with positive sign. New aggregate pencil addition attains −4 in node0→6, raw row24,column37. The replacement uses 14 directed correction blocks instead of five, trading a small increase in support for the coefficient bound. No claim that nine is optimal, that the full unit has all entries ±1, or that its larger main-goal ingredients follow.

## Complementary-transpose scope

The previous CP409 unit demonstrably fails the stronger optional global identity, not merely by lack of a proof. In a normalized quarter its edge node0→14, raw row8,column74, has seed coefficient 1 and pencil correction −10134. Its paired transpose node15→4, raw row74,column8, has seed 1 and correction 0. Their sum −10132 violates H+H*=0 in the hyperbolic pairing, where * transposes across the two physical signs. This does not invalidate either unit for the actual caller. The optional self-complement problem can be studied separately using the alternating residual formulation.


## Exact replay

The [sparse correction data](sixteen-letter-eight-donor-small-integral-isomorphism.json) specify the actual coefficients. The [independent raw replay](sixteen-letter-eight-donor-small-integral-isomorphism.js) checks the marked equations before taking quotients, directly computes both unit determinants, verifies the full entry maximum, and checks all four original transports. From this directory use Node 18 or later:

```sh
E=sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js
D=sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js
node sixteen-letter-eight-donor-small-integral-isomorphism.js "$E" "$D" sixteen-letter-eight-donor-small-integral-isomorphism.json
```

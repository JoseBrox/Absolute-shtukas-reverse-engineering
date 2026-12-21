# The 7-adic half-cut uses separate tags

Use [CHAIN45](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a7fbbf632c3bba25f33c612c535ecc971883da22/research/foundations-rebuild/a-native-column-chain-for-the-Alpoge-comparison45.md) and the literal [CUT46](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/84eb831aaa249f7d17cda9df602e5deaee08c0c3/research/foundations-rebuild/first-nonconstant-native-Alpoge-column-cut46.md) row $r319$ (receiver 3, word 42). This is the 469-row compiled chain, not the separate 456 core. In the fixed frame set $(x,y,z)=(f_{301}(w),f_{302}(w),f_{303}(w))$. The actual read pair is $(y,z)$. The added row is $f_{156}+f_{162}+x+7ay+7bz$ with $a\equiv9$, $b\equiv145\bmod343$; in particular $b$ is a 7-adic unit. The only old nonunit 7-scales are 7 on the $y,z$ columns.

## The branch defects

Write $R_h=\mathbf Z/7^h$ and $T_h=7^{h-1}R_h$. A prefix $i$ imposes columns $0,\ldots,i-1$ at depth $h$. The cut branch also imposes $r319$ at clock $0\le k\le h$; $k=0$ means it is absent. Its primitive reference uses the primitive old axes at clock $h$ and the remaining primitive $r319$ tail at clock $k$ when it is present. The reference for the uncut branch uses only the primitive old axes. These are separate subgroup references, not a rule for saturating after forming a shared receiver. The defect is the base-7 log of the cardinality ratio of actual kernel to reference kernel.

At $i=301,302,303,304$, the uncut defects are $(0,0,1,2)$. The cut defects for every $k\ge1$ are $(0,1,2,2)$. At $i\le301$ the coefficient of the still-free $x$ is one, so the extra constraint is primitive at its own clock. At $i=302$ the constraint $7(ay+bz)=0$ costs one less digit than its primitive version because $b$ is a unit. At $i=303$, $7y=0$ at depth $h$ makes the first term vanish modulo $7^k$, and the remaining $z$ constraint again costs one less digit, in addition to the old excess on $y$. At $i\ge304$ the row is redundant even on the actual kernel. The actual terminal groups of both branches are the same named $T_h^2$ on the two old directions, not merely groups with the same cardinality.

## Sharing the actual readings

Use two tagged branches with depths $h_0,h_1\ge1$, one uncut and one cut. Put $u=\min(h_0,h_1)$, and compare the actual reads of $y,z$ at arbitrary respective clocks $\ell_y,\ell_z\le u$, with zero clock meaning no restriction. Let $G_i$ be the resulting subgroup; its primitive reference imposes the same equalities on the two primitive kernels. In each case the kernel of the difference of the two reduced outputs is the glued group, and its image is the sum of the two reduced read images. At equal branch depth the cut image is contained in the old one in each comparison; at unequal depths the sum is essential.

On any column not yet paid, the old branch supplies the full reduced coordinate freely, separately from any paid coordinate, in both images. On a paid column both primitive readings are zero. The actual readings are top digits, and both actual branches supply their named terminal top digits independently because the terminal kernel lies in every prefix. Consequently the image index is one digit for each paid coordinate whose comparison clock equals $u$, and zero for the others. Dividing the two short exact cardinality identities gives
\[
 \varepsilon(G_i)=\varepsilon(\mathrm{old}_i)+\varepsilon(\mathrm{cut}_i)
   -\#\{j\in\{302,303\}:j<i,\ \ell_j=u\}.
\]
This describes genuine terminal groups, too. At a smaller clock the corresponding two bits remain independent. At full clock and equal branch depths the equation gives their diagonal. At full clock and unequal depths the deeper top digit vanishes on reduction and the shallower top digit must vanish. With equal depths and two full comparisons the terminal group is the actual $T_h^2$ diagonal; with two strict clocks it is all $T_h^4$.

At equal depths and positive cut clock the split cumulative defects are $(0,1,3,4)$: divide by two copies to recover the given source increments $(1/2,1,1/2)$. The genuinely shared pair instead gives $(0,1,2,2)$, with normalized terminal defect one, not two. A shallow comparison can retain the split profile only because it does not share either live digit. This reproduces the prescribed half-fraction on actual tagged branches; it does not select that fraction or recover a real metric.

For a marked control, take $h_0=h_1=k=2$, compare $y$ at full clock and $z$ at clock one. Replacing the first read by $y+z$ keeps cumulative terminal defect three, but makes the preceding cumulative defect three rather than two: the still-free $z$ absorbs the rotated equality. Even the terminal subgroups differ: the read pairs $(0,0),(-7,7)$ satisfy the rotated equality but not the original. The terminal count alone cannot identify the marked operation.

## Replay

Run [the source-pinned checker](check-native-auxiliary-half-cuts.js) from this directory. The first argument is the prime (2 or 7), followed by the CUT46 checker, the CHAIN45 checker, the ROBUST42 and ASSIGN41 scripts, and the original intrinsic-comparison data directory. The file header gives the full command. It adds checks to the exact released CHAIN45/CUT46 extraction without altering the marked data. The all-depth claims are proved above, not inferred from the finite checks.
The native 7-adic run checked 824 shared and unequal-clock cases and 12 direct, uncollapsed counts, after extracting the exact physical row. The terminal rotation control keeps the final count but changes a preceding defect.

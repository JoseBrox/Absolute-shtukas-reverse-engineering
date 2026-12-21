# The named dyadic half-cut on a finite auxiliary carrier

Use the original 469-coordinate chart of [CHAIN45](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a7fbbf632c3bba25f33c612c535ecc971883da22/research/foundations-rebuild/a-native-column-chain-for-the-Alpoge-comparison45.md) and write its columns as $v_i=d_i f_i$ in the tracked unimodular frame. [CUT46](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/84eb831aaa249f7d17cda9df602e5deaee08c0c3/research/foundations-rebuild/first-nonconstant-native-Alpoge-column-cut46.md) fixes the physical row $e=e_{132}$, receiver 0 word 47 $(5,7)$:
\[
 e=-f_0+f_2+f_{12}-f_{14}+f_{37}+f_{363}+f_{372}-2f_{374}.
\]
It evaluates to one on the actual named tester $Z_{0,1}$ and zero on the other eleven dyadic and both 7-adic testers. Tensor the compiled presentation with a free auxiliary lattice of arity $m$ and retain all $m$ labels. This is not a map on the separate original 456-dimensional core.

## Primitive prefix intervals

Let $C\subseteq\mathbf Z^m$ have rank $b$, let $O=\mathbf Z_{(p)}$, $E=O^{469}\otimes O^m$, and put $P=p^h E$, $h\ge1$. Define
\[
 W_i=(\langle f_j:j<i\rangle_{\mathbf Q}\otimes\mathbf Q^m)+(e\otimes C_{\mathbf Q}),
 \quad A_i=W_i\cap E,\quad
 I_i=[A_{i+1}+P:A_i+(d_i f_i\otimes O^m)+P].
\]
The two interval members use the same floor. These are separately prescribed primitive prefix representatives, not an assertion that [AP18a](integral-comparison-before-choosing-a-volume.md) permits replacing a raw cut by its saturation. For explicit generators, choose a split basis for $C^{\rm sat}$ and a complement. If $a_j$ are the coefficients of $e$, put $g_i=\gcd_{j\ge i}a_j$ until the last occupied index $t=374$. The new generator for each active auxiliary axis is the primitive tail $\widehat e_i=(\sum_{j\ge i} a_j f_j)/g_i$ in addition to the earlier axes. After $t$ there is no tail. Thus all representative modifications can be specified by integral generators and the common floor.

Projection removes earlier axes. An inactive auxiliary axis gives the old interval. On an active axis at $i<t$, the two lower columns in the frame $(f_i,\widehat e_{i+1})$ are $(d_i,0)$ and $(a_i/g_i,g_{i+1}/g_i)$. A determinant-one integer change sends the primitive last column to $(1,0)$. Projection to the other coordinate, with equal kernels, leaves the single index $|d_i g_{i+1}/g_i|$. With the same floor this is $\min(h,\nu_p(d_i g_{i+1}/g_i))[O:pO]$. One clips the combined factor, not its parts. At $t$ no new active unit is added and $d_t=1$. The only nonunit tail ratio is 2 at $i=372$, where $d_{372}=1$. All nonunit old factors have valuation one. The exact ordered interval classes are therefore
\[
 I_i=\big(m\nu_p(d_i)+b\,1_{(p,i)=(2,372)}\big)[O:pO].
\]
These are identities by splitting, integral equivalence and cutting, not just numerical equalities. Ordinary lattice length gives a normalized volume on these full modifications, with the disjoint product rule by freeness of its other factor. It was not required to derive the identities.

Per copy the initial rational dimension is $b/m$; the increments are 1 except at the last tail index, where the increment is $1-b/m$. Thus $b/m=1/2$ reproduces the specified ordered CUT profile. Within this selector family even $m$ is necessary and $m=2$ suffices. This gives neither a single tester nor the source Gaussian law at other thresholds.

## Raw probe groups and mixed clocks

Do not saturate $C$ in the literal raw kernel. Read all old equations at clock $k$, $1\le k\le h$, in ambient depth $h$, and impose the new equations $e\otimes C$ at depth $h$. The $m$ original labelled $e$-values of the old pullback have image exactly $(2^{k-1}O/2^h)^m$: the old columns and the displayed expansion give the upper inclusion (only $f_0$ has a dyadic scale in that support), and $2^{k-1}Z_{0,1}$ in each copy attains it. The two vertical kernels when projecting onto these values coincide, so AP18a projection splitting identifies the lost interval with the image of the actual generator matrix of $C$ on $(O/2^s)^m$, $s=h-k+1$. If $c_j$ are its nonzero Smith factors, the loss is
\[
 \sum_j(s-\nu_2(c_j))_+[O:2O].
\]
In the fixed auxiliary labels, the selected shallow probe group is the mod-2 reduction of the kernel of that generator matrix modulo $2^s$. The other eleven shallow probes can independently be set by their original testers, on which $e$ vanishes. At equal clocks the selected group is exactly $((C+2\mathbf Z^m)/2\mathbf Z^m)^\perp$ inside the fixed binary auxiliary coordinates. Both old 7-adic testers are unchanged.

For $m=2$, $C=\mathbf Z e_2$ and $C=\mathbf Z(e_1+e_2)$ give the same half-profile but different named surviving probes (an axis and a diagonal). $C=2\mathbf Z e_2$ has the same separately prescribed primitive half-profile and no raw loss at equal clocks; it loses one digit already at $h=k+1$. In particular the interval identities cannot license saturating the literal equations or identifying the two copied observations. The auxiliary construction specifies the supplied fraction, not a way to force it on one physical receiver.

## Replay

Run [the source-pinned checker](check-native-auxiliary-half-cuts.js) from this directory. The first argument is the prime (2 or 7), followed by the CUT46 checker, the CHAIN45 checker, the ROBUST42 and ASSIGN41 scripts, and the original intrinsic-comparison data directory. The file header gives the full command. It adds checks to the exact released CHAIN45/CUT46 extraction without altering the marked data. The all-depth claims are proved above, not inferred from the finite checks.
The native dyadic run checked 10 prime/depth ordered profiles, 28 finite two-coordinate images, 112 raw cap cases, and 336 original named witness/clock cases. The raw controls include the doubled selector at equal and unequal clocks.

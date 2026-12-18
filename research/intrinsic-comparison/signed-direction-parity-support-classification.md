# Which standalone parity support graphs are attainable in the signed-direction atlas?

Within the signed-direction even incidence family of the [sharp maximum-three theorem](signed-direction-max-three-parities.md), the full support classification up to physical site relabeling is: empty, one edge, two adjacent edges, two disjoint edges, and a triangle. A three-edge path and a three-edge star are **not** attainable. A triangle is realized by the [210-mark reversed construction](full-six-overlapping-parity-triangle.md), two adjacent by taking a subset of it, and disjoint two by the [209/224 matching constructions](full-six-two-disjoint-standalone-parities.md). Every larger support is excluded already. The classification is about named **standalone** parities on one geometry at a time, not about adding products or combining the realizations.

Use the same scope and conclusions as the maximum-three theorem: actual old literal flags and full-six singleton pairings; upward source-to-low and reverse-dual high-to-source moves; disjoint even packets with magnitude-2 incidence support and compensated Gram; arbitrary site masses, signed/zero amplitudes and mixed targets allowed. This does not classify geometries that abandon those spectral/incidence hypotheses.

## The shared finite problem

A connected parity support on all four sites forces common \(q\) by the majority-median argument, allowing unequal site masses. At each nonzero signed amplitude write \(n_i(w)\) for the packet mass targeting word \(w\). This obeys mixed-swap invariance at each tested edge \(ij\) and the equal-corner source balance
\[
 n_i(w_+)-n_j(w_+)=n_i(w_-)-n_j(w_-)
\]
at each spectator word (with both tested signs plus or both minus accordingly). These are exact joint \(E,D\)-spectrum consequences of all four required own singleton comparisons, not a guessed statistical symmetry. Word capacity is \(\sum_i n_i(w)\le1/32\) after summing over amplitudes, and \(\mu_i\le3/128\) by the incidence Gram. The common centering equals the directional first moment, averaged over sites. Any bound \(q^2\le\bar D\,\gamma\) gives the average loss cap divided by \(p^2\)
\[
 4M+\frac{(12-32M)^2}{4(15/\gamma-16-64M)},\qquad M=3/128,
\]
by the same exact even-grade contraction inequalities, maximized at \(\bar\mu=M\). It must be at least \(2\Delta/p^2\). We now give different precise ways to bound \(\gamma\) in the two connected three-edge shapes.

## Path: a small exact linear dual

Take supports \(01,02,13\). For mover \(i\), its target population is constant on each orbit of a fixed outside word and fixed plus count in its closed neighborhood \(C_i\); orbit size is \(d_o\), and its literal phase average is \(r_o\). The equal-corner source balances define a \(12\)-row rational matrix \(A\) in these orbit variables. Write \(D=\operatorname{diag}(d_o)\). If \(N\) is a basis for \(\ker A\), the phase gauge
\[
             g=N(N^\top DN)^{-1}N^\top Dr
\]
has identical directional functional to \(r\) on each allowed population. This projection is exact finite algebra; here it is also the simple expression \(g_i(w)=(2/5)\sum_{j\in C_i} B_j(w)\), because directional sums agree along every parity edge. Therefore Cauchy bounds \(\gamma\) by one fourth of the total quadratic cost with coefficients \(d_o g_o^2\).

The solver-free checker supplies a nonnegative word/site capacity dual together with signed multipliers of the equal-corner source equations. Its only nonzero word charges are \(12/25\) on each globally extreme word; the two internal sites are charged \(12/25\), the two leaves \(16/25\). With the indicated source multipliers it majorizes every orbit cost exactly. Its objective divided by four is \(33/1600\). The resulting loss cap is \(48/347\), smaller than \(2\Delta/p^2\) by an absolute normalized gap \(>.00011\).

## Star: 31 elementary source rays

Take center 0 and leaves 1,2,3. At a nonzero amplitude the center's word population is \(c_h\) for full Hamming weight \(h\in\{0,1,2,3,4\}\), by mixed-swap symmetry. Fix a leaf and the other two signs, whose plus count is \(s\). The equal-corner identity says the leaf's target populations at center-and-leaf both plus and both minus differ by \(c_{s+2}-c_s\). Their minimum nonnegative stock is therefore the positive and negative parts of this difference. Any extra paired common stock in the two states is direction-neutral. Its own mixed center/leaf population is also direction-neutral by mixed-swap equality.

Decompose \(c_h=\int_0^\infty\mathbf1_{\{c_h>\lambda\}}\,d\lambda\). The sign of the difference between two threshold indicators is always that of the original corresponding difference or zero. Hence the minimum leaf stocks decompose **exactly** into the minimum stocks of the 31 nonempty indicator profiles on \(\{0,\ldots,4\}\). The remainder consists only of the neutral rays just described. For each active indicator ray let \(m\) be its total mass over the four sites and all words, and \(b\) its unnormalized directional phase \(\sum_{i,w}B_i(w)n_i(w)\). Use phase \(b/m\) on this ray and zero on the neutral rays. Cauchy then bounds \(q^2/\bar D\) by one fourth of the summed costs \(b^2/m\) times the active ray multiplicities.

All 31 ray costs are exactly majorized by \(3/5\) times their total mass in the two globally extreme words plus \(8/5\) times their center-mover mass. This is an integer check of five-bit masks, with the minimum leaf stocks constructed as above. After applying capacities and dividing by four one gets \(\gamma\le3/160\) and loss cap \(42/313\), strictly below the needed value. No assumption of a common centre and leaf distribution, signs, or amplitudes entered this ray split.

The only three-edge graphs on four sites are a star, a path and a triangle. Every support with four or more edges contains one of the first two (equivalently, use the separate solved four-edge graph cap). These quantitative exclusions therefore complete the stated support classification within the template.

Run `python computations/check_signed_direction_parity_support_shapes.py` for the exact path gauge/dual, all 31 star ray inequalities and the certified entropy gaps. The checker has no optimization-solver dependency.


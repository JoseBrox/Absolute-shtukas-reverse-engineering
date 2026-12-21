# The marked native tests do not decide a full Witt relation

At either $p=2$ or $7$, the same named integer presentation of [CHAIN45](a-native-column-chain-for-the-Alpoge-comparison45.md) has ordinary valued-lattice extensions with injective and noninjective Fontaine maps. Injective examples realize arbitrarily long genuine root prefixes and the corresponding finite Witt equalities. This preserves the integer maps and normalized relative lengths **by scalar extension**, not the equality of extended raw finite sets with the original finite sets.

## The same labelled integral packet under extension

Choose coherent roots $\pi_0=p$, $\pi_{j+1}^p=\pi_j$ and use $D_N=\mathbf Q(\pi_N)$ and $D_\infty=\bigcup_N D_N$, embedded in a valued algebraic closure, with $v(p)=1$. Set $e_N=p^N$. In the Eisenstein basis of $D_N$ the valuations of the terms $q_i\pi_N^i$ have distinct fractional parts. Thus $O_N=\mathbf Z_{(p)}[\pi_N]$ is its valuation ring, its value group is $e_N^{-1}\mathbf Z$, and
\[
 O_N/p^h=(\mathbf Z/p^h)[T]/(T^{e_N}-p).
\]
Use the ordinary countable full-lattice diagrams of [AP19c §2](the-exact-precision-of-polynomial-maps-on-graphs.md#2-a-sharp-universal-bound-on-ordinary-lifts), and the corresponding diagram over the valuation ring in $D_\infty$. These all have the normalized determinant volume. Faithful flatness over the original DVR preserves the actual labelled integer maps, kernels, intersections, constrained outputs and finite congruence relations by base change. Products and literal signed identities commute with extension. The capped normalized length of each original $p^a$ factor is still $\min(a,h)$; this is valuation length, not unnormalized cardinality.

In particular the twelve named dyadic and two named 7-primary axes of CHAIN45 retain their original signed reads. Their raw kernels at depth $h$ are spanned by $p^{h-1}Z_j$ with coefficients in the new $O_N/p$, with the same probe names. The old $p$-member output on a single primitive detector embeds, but when $N\ge1$ the same original axis also supplies $p^{h-1}\pi_N$, nonzero at depth $h$ and outside that old set. This is not a silent identification of the extended test with the old finite set, nor a saturation of either raw mate.

## Injectivity even in the full auxiliary scalar geometry

An empty-support one-row auxiliary test $(H,D)$ in $b$ rows over $O_N$ diagonalizes in an $H$-basis with relative heights $a_i$ in $\Gamma_N=e_N^{-1}\mathbf Z$. Its mean is $c=b^{-1}\sum_i a_i$ and its fresh-copy diagonal error is exactly $b^{-2}\sum_{i,j}|a_i-a_j|$ by diagonalizing the two tensor factors. By Jensen this error bounds $b^{-1}\sum_i|a_i-c|$ and hence the distance from $c$ to $\Gamma_N$. The full [AP18d](integral-relations-over-the-space-of-components.md) Cauchy construction requires the fresh-copy error to vanish. Consequently its closed scalar shift group is still $\Gamma_N$, since principal shifts attain all those values. By [AP19a](the-valued-field-of-scalar-graphs.md) the values of the full graph field lie in this group; the actual multiplication graphs of $\pi_N$ give equality.

Every nonzero tilt value is divisible by all powers of $p$ in that value group, by the compatible tails, so it is zero. In a nonzero Witt sum the nonzero terms $p^i[x_i]$ therefore have distinct image valuations $i$ and cannot cancel at their minimum. Thus the full Fontaine map is injective, whether or not one invokes the discrete full-window matrix classification of [AP19h §3](wild-ramification-and-scalar-graph-descent.md#3-what-the-completion-retains).

## Arbitrarily long exact prefixes and the missing comparison

Actual multiplication by $a\in O_N$ gives the graph $y-ax\in p^hO_N$ at every $h$, and genuinely different ordinary coefficients at a depth have positive graph distance there. With $z_j=\pi_j\bmod p$ for $j\le N$, the relations $z_{j+1}^p=z_j$ hold. The finite Teichmüller evaluations in [AP19d](witt-operations-and-the-tilt-of-the-coefficient-field.md#2-the-first-window), using these actual lifts, are $\pi_j^{p^j}=p$ at each available depth $j+1$. Thus the prospective difference with $p$ vanishes through depth $N+1$. For $N\ge1$ the last $z_N$ has first-window value $p^{-N}$; an additional root anywhere in the full first graph window would have value $p^{-N-1}$, impossible by the truncated product rule and $\Gamma_N$.

Over $D_\infty$ all these actual ordinary multiplication graphs coexist, giving a nonzero infinite string $\rho=(z_j)$ and $\theta([\rho])=p$. The Witt expression $[\rho]-p$ is nonzero modulo $p$ on the Witt side. This proof uses only the actual multiplication graphs and does not assume that they exhaust the scalar maps in the infinite diagram.

A single sufficient comparison in the other direction would faithfully realize the liftable first scalar ring $R/pR$ as additive endomorphisms of the actual cyclic $p$-member probe, with its named detector and its literal $p^{h-1}$ shift identification. A faithful unital action there embeds $R/pR$ in $\mathbf F_p$ and hence forces $R/pR=\mathbf F_p$. Then $S=\mathbf F_p$ and the Fontaine map is injective. Merely embedding the old marked probe as a subset supplies no such action. The theorem does not decide the graph field of the chosen full AP rebuild; it identifies what the native integer rows and normalized lengths alone do not decide.

## Exact checks

Run [the pinned checker](check-marked-witt-prefixes.js) with the existing native checker and dependencies listed in its header. The full pinned native run checked 48 ramification/depth fixtures, 2,916 named detector basis values, 78 adjacent root equations and 21 finite Witt evaluations. The entire inverse-limit conclusion follows from the proof, not from running these finite tests.

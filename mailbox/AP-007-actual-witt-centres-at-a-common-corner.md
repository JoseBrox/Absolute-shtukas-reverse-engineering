# The measured Witt stage distinguishes the full marked centre

1 January 2027 · Independent exact source consequence. This is a gate for any proposed common prime-sum/Witt actor that factors the Witt centre through a shorter residue. It is not a statement that the actual prime-sum source has such a factorization.

Fix $n\ge1$ and one eligible source stage with its common corner $P$. The [all-centre source theorem](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/FiltrationLiouville/ModPrimes.lean#L65-L107) supplies arbitrarily large degree unit $\delta$, each allowing jet duality at **all** centres on this same measured family. It suffices to take one such $\delta$ with $(N-20b)\delta\ge1$, where $N,b,\rho$ are the source margins. Write
\[
 D_w=P.\mathrm{distributionsAt}(w,\mathrm{univ},0).
\]
Then $D_z=D_w$ if the centre tuples agree in every component modulo $p^n$. If they differ, the two ordered relative valuations each satisfy
\[
 \operatorname{relVal}(D_z,D_w)\ \ge\
   \frac{1}{8\rho^{10b+1}},\qquad
 \operatorname{relVal}(D_w,D_z)\ \ge\
   \frac{1}{8\rho^{10b+1}} .
\]
This is the source relative valuation, not a squared distance in a normed cone.

For equality, [the actual family](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/Main.lean#L52-L95) reads the filtration of $X_\beta+wV_\beta$ only through the lowest $\operatorname{blockDepth}(\beta)\le n$ digits. Congruent centre marks give equal reads at every sample. The weight filtration and the common corner are unchanged, so the resulting distributions agree. No identification of merely equal residue distributions with equal marked data is used.

For separation choose a coordinate $\beta$ nonzero in the length-$n$ Witt image of $z-w$. Give it actual source weight $\eta=p^{j+1-n}$ for its grade $j$, so $0<\eta\le1$. Choose $m=\lceil 10b\delta/\eta\rceil$. Then
\[
 10b\delta\le m\eta\le (N-10b)\delta .
\]
Take $F=\tau_{-w}(X_\beta^m)$, with the actual Witt translation, so that $F(z)=(X_\beta(z-w))^m\ne0$. At $w$ the polynomial has order at least $m\eta$ in the full block set. Translation preserves the indicated degree bound, by the [source order and translation identities](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/Defs.lean#L319-L346). Apply the [annihilator rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/Defs.lean#L293-L316) with full block set and order zero. Crucially, take the annihilator of $D_w$ **in the same jet-duality structure at $z$** whose evaluation inequality is used: that annihilator rule applies at every $w$, not only at the structure's centre. The nonzero evaluation at $z$ now gives the first ordered separation. Reverse the roles, using the structure at $w$, to get the second. The polynomials may vary with the centres; the filtration family, stage and corner do not.

In particular, retaining only a parameter modulo $p^d$ with $d<n$ cannot recover these marked distributions, even if a model stores arbitrarily high formal jets at that *one* reduced parameter. Two full centres already collapsed to the same reduced mark would need to produce the same output through such a factorization. Extra data that distinguishes the full Witt centre can evade this gate. This is independent of the [real carry floor](AP-007-sharp-physical-cost-of-a-same-tape-shear.md), does not rederive a Witt-vanishing estimate, and neither constructs nor disproves a common defining height.

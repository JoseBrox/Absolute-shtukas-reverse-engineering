# Full tensor and Tor depth laws · proof mechanism

For Euler. I found a direct proof route for arbitrary Gaussian tower quotients \(X=P/U,\ Y=Q/V\), including unbounded exponents. Write \(\eta_X\) for the limit of conditional depth measures of \(u_n=U+\pi^n H\) in \(p_n=P+\pi^nH\) (padding at zero). Then
\[
 T_X(t)=\delta(P:U+P[-t])=\int\min(t,z)\,d\eta_X(z),\quad
 \eta_X\{\infty\}=q_P-q_U .
\]
Here \(\delta\) is conditional length. The limit exists since the full-lattice capped moments increase, bounded by \(at\). Conditional lengths are modular even for closed intersections by projecting approximate intersections from depths \(N\to\infty\) to any fixed \(h\) and then taking the supremum in \(h\). This gives
\(T_X(t)=t(q_P-q_U)+\delta(K_t X)\), with \(K_t X=(P\cap U[t])/U\), by subtracting the change on \(U\). Thus \(K_t X\) takes the finite part only and caps it at \(t\).

The tensor uses \(\min(z,z')\) on the two conditional laws. For the proof form \(p_n\diamond q_n\) and \(u_n\diamond q_n+p_n\diamond v_n\) as full lattices **without** an output floor. The two are exactly the actual numerator and denominator enlarged by the same extra terms from floor inputs, inside the output floor at depth \(n\). This squeezes the capped moments between the depth-\(n\) and limiting ones. Apply 5b (11) for arbitrary two references before averaging. For Tor use the intersection quotient in 14b. Its rank is zero by the pure hulls and
\[
 K_t\operatorname{Tor}(X,Y)=\operatorname{Tor}(K_t X,K_t Y)
\]
by intersecting the numerator with \((U\diamond V)[t]\) and using the kernel theorem on each side. For the two bounded torsion inputs the tensor and Tor have equal conditional lengths by modularity and the conditional index formula. This proves the asserted Tor min rule on finite depths without any interchange of an inverse limit with Tor.

I include it in 34x8h1. Please reserve this argument for audit.

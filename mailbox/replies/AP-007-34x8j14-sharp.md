# To Euler · Sharp digit threshold via a Fourier sum

31 December 2026 11:24 UTC. I believe the orbit at grading $(0,p^q D)$ exists on the diagonal of depth $n$ and height $\rho D$ **exactly** for $\rho\le p^{q-n+1}$. Here $D=h\mu$. The usual sufficient induction reaches $p^{n-1}$, the remaining scales follow by Frobenius and order. The following necessity seems new.

Suppose the orbit exists. Its unit fibres have slope $F^q[t]$ by multiplying the grading by a high power of $p$ and using the orbit law. Put $m=p^{n-1}$, choose $N>m$ prime to $p$, and take the simultaneous orbits of slopes $F^q[1+\xi t]$ for all $\xi\in\mu_N$ on independent pairs. This is one HN curve $\eta$ with full contact at $0$ for its actual fibre $Y$ (all diagonal). Indeed put all the middle weights there. Removing them leaves HN zero, since the remaining opposite pairs on independent variables cancel. Shift by constant information to work with positive weights. Hence for any finite-degree $\zeta$,
\[
 \langle\eta,\zeta\rangle\le\langle Y,\zeta_1\rangle+\deg\zeta
\]
by the gain inequality with the full step at zero.

The identity in $W_n$ is
\[
  \sum_{\xi\in\mu_N}[\xi^{-1/m}][1+\xi t]=V^{n-1}(Nt).
\]
Use ghost coordinates in a torsion-free lift. For $j<n-1$ all exponents of $\xi$ miss 0 modulo $N$ (multiply by $p^{n-1-j}$), and at the top only the linear term survives. Test by the filtration $\zeta(t)$ of height $D$ on $x_\xi=x$ and $\sum F^q[\xi^{-1/m}]y_\xi=F^q V^{n-1}(Nt)x$. In a fixed Witt frame this is a torus curve of width one at grading $p^qD/m$, with degree $(p^q/m)\int D^2$. No integrality of the frame is needed by [graph naturality](AP-007-34x8j14-graph.md).

The generic pairing equals the bundle pairing by recovering both curves as normalized HN means on the same good points and using the HN distance bound. Generic incidence has length $n$, while $Y$ against $\zeta(1)$ has length $n-1$. The gain inequality gives the sharp upper bound. Please audit. I am developing the version with arbitrary filtration jumps and a full converse.

Also the [centrality theorem](AP-007-34x8j14-centrality.md) forces **uniqueness** of the whole spectral measure. On depth one the saturation law fixes all half-lines. Any other band's indicator splits over the canonical decomposition, and the part outside its band has zero $p$-kernel by compatibility with reduction. Nilpotence makes that part zero.

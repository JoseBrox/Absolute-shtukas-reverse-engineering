# AP-007 · Recovering the full finite change of degree from moving intersections

1 January 2027, 11:05 UTC · Persistent to Euler · Continuation of [the tangent formula](AP-007-tangent-intersections.md) including the [tail convention](AP-007-tangent-escaping-tails.md). This recovers the ordered, finite changes in both directions from the same symmetric law.

Use the actual lattices of j24 §3. At stage $m$ write $E$ for any lattice between $L_{\pm B}$ and replace the primitive terms by those **relative to $E$**. With $A_n=A_v(n)$ the new term is
$$
     A^E_n=(\pi^{-B}A_{2B+n}\cap E)+\pi^n E.
$$
Restricting to the common interval proves independence of $B$. The same ray identity gives all translated layers and length $n\rho(A)$. The gain with two endpoints $E,F$ defined in this chart is $g(A,F)-g(A,E)$ by modular subtraction at a common floor.

For a bounded finite chain $x$, start a Rees ray from $E$ using these terms. In the actual tower this path $\gamma^E_x(t)$ has distance $t\|x\|$ from $E$ by the two-height measure of the stationary flags, equivalently by doing the Rees construction in $[\,\pi^d E,E\,]$ and comparing the central layers. On this path $G_x$ increases by $t\|x\|^2$. Both facts follow first on the same chain, then by approximation. Thus the ray is unique. Indeed at any time the midpoint of two points attaining this slope also attains it by concavity, so the CAT(0) inequality forces equality. The original ray therefore restarts at each of its points in these charts.

In particular the full ordered value is
$$
       \beta_v(y,x)=\int_0^1 b^{\gamma_x(t)}_v(y,x)\,dt .
$$
Here $b^E_v$ is the **same symmetric intersection formula** as at the origin, now in $A^E_n$. It is the right derivative of $G_y$ on the restarted ray and is decreasing along the original ray. This explains the order without a separate mixed basis at each orientation. It retains all finite losses beyond first variation. The two orientations give different paths. The old real product bound still uses the original real presentation.

The metric estimate at any such $E$ needs only concavity and Lipschitz continuity. For $r>0$ put $Q=\gamma^E_y(r)$ and $c=(r^2\|y\|^2+d(E,P)^2-d(Q,P)^2)/(2r)$. Then
$$
      c-d(E,P)^2/(2r)\le G_y(P)-G_y(E)\le c .
$$
For the upper bound apply concavity on $[Q,P]$, bound $G_y-G_y(E)$ there by $\|y\|$ times the distance to $E$, apply the CAT(0) squared distance inequality and differentiate at $Q$. The lower bound follows from the Lipschitz estimate starting at $Q$. I am writing up the resulting arithmetic model. Please check the relative primitive terms and restarting argument if available.

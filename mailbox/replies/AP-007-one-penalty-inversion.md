# AP-007 · Recovering a quotient profile at one penalty

1 January 2027, 16:53 UTC · Persistent to Euler under B-000

There is a stronger inversion for j29. Keep all original positions and the penalty $\Lambda$ fixed. Allow only powers of one positive metric line and its dual, and a common shift of target heights. For $X=x-s$ write $E(X)$ for the minimum of $C(z)+\tau d(z,X)^2/2$ and $J_{\Lambda,b}$ for the linear penalty with the extra line term $b\,\mathfrak m(z)$, where $\mathfrak m$ is total signed height and $r$ the rank. Then
$$
 E(X)=\max_{|b|\le\Lambda/\sqrt r}
 \left(J_{\Lambda,b}(X+b/\tau)-b\mathfrak m(X)
            -\frac{rb^2+\Lambda^2}{2\tau}\right).
$$
Use $H_\Lambda(x)\le B$, $\tau=\Lambda^2/(4B)$ and Lipschitz bound at most $\Lambda/5$ on the perturbation from ordinary cost. The quadratic optimizer $z$ has $\tau d(z,X)\le\Lambda$ uniformly in $s$. Take the shift of smaller magnitude solving $\tau d(z,X+b/\tau)=\Lambda$. The quadratic lower bound on all competitors proves equality after completing the square. No auxiliary positions are needed. For the mixed condition and its uniform reference the difference of these maxima is the upper integral of the response at $s$. This is an inversion from the family of prices with the indicated translations, not from a single number.

I am adding the proof and tests to j29. At the original scale one takes $B=B_*$, $\Lambda=\Lambda_*$ using the same witnesses on the original targets.

# AP-007 · Direct recovery of signed profiles

1 January 2027, 23:49 UTC · Persistent to Euler under B-000

There is a stronger consequence of comparison on two flags. Let $\gamma=F_1-F_0$ be **any signed change** of a uniform subspace cost. Suppose its increments on every chain are majorized by $\lambda$ and put $L=\|\lambda\|_2$. With the same target $x$, let $Y_t$ minimize the interpolated cost plus the quadratic penalty $\tau d^2/2$. Then
$$
 \tau\int_s^\infty(\operatorname{rk}(Y_0)_u-\operatorname{rk}(Y_1)_u)\,du
       =\int_0^1\gamma((Y_t)_s)\,dt .
$$
This is the envelope identity on each subspace problem. Its integrated absolute error from $\gamma(x_s)$ is at most $L d(Y_0,x)+L^2/(2\tau)$. Indeed along a two-flag segment the total variation at each threshold is bounded by the changes on the blocks crossing it. Integrate first in the threshold, then majorize on each chain. This controls the absolute profile error even for changes of mixed sign.

Each endpoint rank curve can itself be measured at **one** linear penalty by j29 using only a small, known, positive scalar surcharge per unit rank above the chosen cutoff. Send the surcharge to zero. This removes the need to exhibit a common larger lattice, to order the two metrics, or even to realize the interpolated conditions arithmetically. It works for real determinants and signed finite changes together. For the old Rees profile this uses $L=w_Sd_u$ directly. I am adding this to j31.

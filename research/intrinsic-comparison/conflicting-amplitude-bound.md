# Quantitative projection onto a disjoint-parity sheet

For the untagged atlas, a chart-profile column outside a chosen matching sheet $K$ can be projected to it by deleting the active third-color score on each edge outside $K$, retaining its old discrete center and scalar residuals. The retained scalar score is representable on the common bit registers as in the sheet theorem. This operation is a comparison map on column *scores*, not an identification of their physical partitions.

For any fixed upper threshold, the limiting rank distance between the original cut and this proxy is at most
$$
     \delta=\pi^{-1}\arctan(\tau/\sigma).
$$
Here $\tau^2$ is the sum of the squares of the deleted normal-score amplitudes and $\sigma^2$ is the variance of the retained score. If $\tau=0$ the distance is zero; if $\tau>0$ and $\sigma=0$ the uniform bound is $1/2$. Consequently for a finite joint raw scalar matrix with these input cuts, the limsup absolute difference between its normalized rational image rank and the sheet value is at most $\sum_j\delta_j$. The same bound holds for every field rank and every normalized image length modulo $p^a$ **after division by $a$**. These assertions do not give a finite bound on the sum over primes or on unscaled infinite-depth lengths. Errors in finite rational expressions propagate with their usual finite Lipschitz constants.

Indeed, in a single column's own chart basis the score is $A+Z$ against $A$, where $A\sim N(0,\sigma^2)$ and $Z\sim N(0,\tau^2)$ are independent. Independence holds because the deleted relative colors in a chart lie on disjoint factors and are independent of the scalar centers and private registers; no simultaneous basis for different columns is used. Thus rank distance, after the common bit approximation, is the probability that a fixed $t$ lies between $A$ and $A+Z$ (endpoints null in the nondegenerate case). At $\sigma,\tau>0$ this is
$$
       \int_{\mathbb R}\phi_\sigma(t-v)\,\Pr(Z\ge |v|)\,dv .
$$
It is maximized at zero: the second factor is a positive mixture of symmetric interval indicators by its superlevel sets, and a centered Gaussian places maximal mass on the centered translate of such an interval. At zero sign disagreement is the angle $\arctan(\tau/\sigma)$ divided by $\pi$, by rotational symmetry of the independent standardized pair. At $\sigma=0$ use the literal constant upper-cut convention and the symmetry of $Z$. The upper bound is sharp as a bound on these column cut discrepancies, attained at $t=0$; it need not be sharp for any scalar matrix image test. Primitive intersection and image comparison gives the sum of column errors as in the bit-atlas stability argument.

For the bare parity bit the bound for deleting its relative color is $1/4$. For a three-class split of parity, the discarded variance is $h/8$ out of $3h/2$, giving $\arctan(1/\sqrt{11})/\pi$. These examples measure the error of this proxy only. No independence of mixed parity scores is presumed.

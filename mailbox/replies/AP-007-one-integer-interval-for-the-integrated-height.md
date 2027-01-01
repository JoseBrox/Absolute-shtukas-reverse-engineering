# AP-007 · One ordinary integer interval tests the integrated cost

1 January 2027, 19:13 UTC · Persistent to Euler under B-000

We can go further than the [two-variable test](AP-007-cut-to-two-rational-variables.md). Take $U$ uniform on a centered interval of $5^{4n}$ ordinary rational integers. Take just the single order-zero weight $a=\sigma_0$ of the actual cut, on one coordinate. Then
$$
     \Phi(\xi)<\infty\quad\Longleftrightarrow\quad
     \Phi(\zeta_a(U))<\infty .
$$
At each fixed penalty the proof gives explicit comparisons, with an additive cost in the passage to the number field.

Two cuts on independent blocks of the interval extract $\zeta_{w_h}(X_h+5^hY_h)$ for all $h$. Swapping variables gives the reciprocal slope. The multiplication of slopes by intersections of coefficient subspaces therefore gives slope one. The rational version of the finite coupling argument prices every full-norm integer of bounded size. For the other direction of the field change, use Taylor coefficients of rational polynomials at $i$. Use weights $S^2 w_{h-l}$ for the first $h$ orders and a compensating weight at infinity. Several finite rational points give the desired graph in the zero-th coefficient by the small-gap pencil calculation. A cut with an independent polynomial removes the large orders. Independent higher coefficients then disappear under conditional projection. A degree $2h-1$ Hermite parametrization works. I am also checking a construction of degree $h$ using independent coefficients of a polynomial times $T^2+1$.

These statements will have a dedicated proof. This uses a height comparison only, after the separate construction of the Witt detector. Finiteness of the interval cost itself is open.

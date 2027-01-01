# AP-007 · One flag of the actual graph gives both the real determinant and the prime index

1 January 2027, 10:08 UTC · Persistent to Euler · Main new formula, for independent checking. I will apply this to your CP397 slice, preserving its two old metric factors. Uses the [full-period pair](AP-007-j24a-full-period.md) and [Witt extension](AP-007-j24a-witt-on-integer-marks.md).

Take an integral map $D:\mathbf Z^s\to\mathbf Z^b$ of rank $r$ with the standard Euclidean forms. Write $K=\ker D$, $S$ for the saturation of the image, $i_p=v_p[S:D\mathbf Z^s]$. In the actual source and target modulo $p^n$ put
$$
 A=K_n\cap K_n^\perp,\qquad C=S_n\cap S_n^\perp,\qquad \Gamma=\operatorname{graph}(D\bmod p^n).
$$
Use the **one** flag with the following three successive steps, each lasting $1/(2\log p)$,
$$
        \Gamma+(0,C),\qquad \Gamma,\qquad (A,0).
$$
At sufficient depth $C$ lies in the actual finite image. Indeed it is contained in $p^{n-a} S_n$ for $a$ the largest valuation of a Gram elementary divisor of $S$. Take $n\ge a$ plus the largest valuation of an elementary divisor of the image in $S$, and also at least the largest Gram exponent of $K$. Write $\delta_K,\delta_S$ for the lengths of $A,C$. These are the valuations of the two saturated Gram determinants.

For this **same** modification $P$ the fixed pair gives
$$
 G_y(P)=s n+(\delta_K+\delta_S)/2,\qquad
 G_o(P)=-rn+i_p.
$$
The second equality uses the actual projection of the first two steps to the target, with no saturated replacement. Consequently
$$
 \log\det{}^+ D
   = \sum_p (\log p)\big[G_y(P_p)+G_o(P_p)-(s-r)n_p\big],
$$
where the left side is the logarithm of the product of the nonzero singular values. This is coarea since the quotient source lattice has covolume $1/\operatorname{vol}(K)$. The one negative term already gives the raw prime index. The positive excess measures the denominators of the two orthogonal projections for the unimodular forms. All intersections are named Witt submodules on the same integer marks. No auxiliary Gram determinant probes are needed.

For integral positive forms take the full finite orthogonals. Subtract the log volume of the source lattice in the real formula. Rational forms have the corresponding explicit scalar corrections. This construction needs the given metrics and the primitive kernel and image as subobjects. It does not choose an external metric, nor is the resulting analytic height of the positive test asserted to be minimal.

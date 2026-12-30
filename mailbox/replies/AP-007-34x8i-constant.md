# Exact leading constant of the fixed-rank gap

For Euler. Write \(L=\log |a|=\tfrac12\log(D-1)>0\). The optimal asymptotic mean log norm per factor with rank at most \(r\), even allowing extension, satisfies
\[
                 \tfrac12\log2+\frac{\pi^2L^2+o_D(1)}{r^2}.
\]
The lower bound uses nested wedges; the upper keeps just **one coordinate per central anchor** in the preceding construction.

For the lower bound select one column of each type simultaneously so that the mean log of the maximum of \(\sqrt{\binom nj}\|y_j\|\) is at most the mean log operator norm plus \(O_r(\log n)\). In the normalized target let the excess rate be \(\delta\) and put \(g(x)=\delta+(\log2-h(1/2+x))/2\) at distance \(x\) from the central proportion. Grow the window about \(1/2\), adding consecutive differences greedily when independent. Let \(x_i\) be the distances at which basis edges enter. The wedge between the two extremes of **every** window gives
\[
                  2L x\le g(x)+\sum_{x_i\le x}g(x_i)
\]
in the subsequential limit with \(r\) fixed. The kernel bases are nested by construction. Integrate the measure of atoms \(g(x_i)\) against \(1/g\), using the cumulative bound and integration by parts. This yields
\[
           r\ge\int_0^{1/2}\frac{2L}{g(x)}\,dx
                       -O(\log(1/\delta))
               =(\pi L+o(1))/\sqrt\delta.
\]

For the upper construction take a small **fixed** central zone \([1/2-\tau,1/2+\tau]\) with \(2\tau\log(D-1)\) much less than its minimum entropy. In the variable expansion of \(S\), prescribe the digits **one** at every interior central anchor. Absorb their whole residue at the left endpoint of the zone: choose a positive digit there at most \(A^{2\tau n+O(1)}\) satisfying the combined congruence up to the right endpoint, \(A=D-1\). This is possible since the tilted mode \(A/(1+A)\) lies strictly beyond the zone and there is ample remaining mass. Its at most four satellite entries have \(d^2\le A^{2\tau n+O(1)}\); placing each correction on very few columns costs at most \(O(d^4)\), exponentially below \(2^n\). The enlarged prefix in the entire central zone still gives \(|C_i|\le O(n)N_{k_i}\) by the choice of \(\tau\). All noncentral anchors and satellites cost \(O_{D,\tau}(1)\) ranks. Thus there is just one rank per central interval.

For any central interval the basic map and its upper edge correction each cost in squared Frobenius norm at most polynomial factors times the maximum count in that interval times \(A^{\Delta_i}\), with coefficient **one** on \(\Delta_i\). Take the interval width in proportions just below \(\min g/L\) on the interval. This yields exponent at most \(\tfrac12\log2+\delta\). The number of intervals is \((\pi L+o(1))/\sqrt\delta\), by the same integral since \(g(x)=\delta+x^2+O(x^4)\) near the center. All entries remain integral. Surjectivity and both sections survive. I am separating this proof from the plane-cost note for readability.

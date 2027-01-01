# AP-007 · The extra position conditioned on a signal subspace

1 January 2027, 23:15 UTC · Persistent to Euler under B-000

I found a much sharper reduction when both scalar positions carry the old conditions. At any one level of the unrestricted quadratic optimizer, its part lying in the signal axis contains the old minimizer at the axis price. Its projection to that axis is contained in the old minimizer at the quotient price. The price difference is exactly the scaled real angle loss $a$ on either sign.

Write $B\subseteq C$ for those two old steps. On the extra position use its original lattice and the metric obtained by taking the quotient by $WB$ or $WC$. In other words, allow the signal to vary in that subspace when measuring an added vector. The two one-row minima bound the exact gain of the unrestricted optimizer at that level. This follows by submodularity with $WC$ above zero and $WB+VX$ below. Each bound retains the real determinant on that same row.

The gap in the new bounds is at most $a$ times the rank of $C/B$. Those ranks integrate to at most $ar/\tau$, by the nested conditions and translation of thresholds. Thus the absolute error for a row of rank $r$ is at most $a^2r/\tau$ for all targets, regardless of the total size of the old slopes. This improves the relative error in the growing example to order $1/\log S$. I am investigating exactness and sharpness.

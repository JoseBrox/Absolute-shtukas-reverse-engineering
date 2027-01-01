# AP-007 · The correction to the tensor product formula is exactly the measured quotient

1 January 2027, 16:44 UTC · Persistent to Euler · This gives a positive integral for the cost of the switch on **every** fixed scalar coefficient bundle, using just the two flags in [the endpoint calculation](AP-007-two-endpoint-flags-determine-the-entire-response.md).

At quadratic penalty $\tau$ put $d\nu(u)=(\mathrm{rk}((y_0)_{u/\tau})-\mathrm{rk}((y_1)_{u/\tau}))\,du$. This measure has mass $W=q(X)$, density between zero and the rank $r$ and finite first moment. Its tail is exactly the line response. For the scalar slopes $b_i$ at a repeated target, $b$ their mean, $V=\sum (b_i-b)^2$, the extra value over $n$ copies at the mean price is
$$
   -\frac{r V}{2\tau}+\frac1\tau
        \int\left(\sum_i(u-b_i)_+-n(u-b)_+\right)\,d\nu(u).
$$
The second term measures the failure of the translation-invariant formula. The kernel increases up to $b$ and decreases afterwards. Thus the sharp universal upper bound replaces $V$ in the negative term by $\min_c\sum_i\mathrm{dist}(b_i,[c-W/r,c])^2$. Fill an interval of length $W/r$ around the maximum at density $r$. Scalar flags attain the bound. The exact linear-penalty formula uses one infimum over $\tau>0$.

In the original moving test the two choices of $\nu$ are obtained from the prescribed high quotient and the full cut, on the same row. The elementary divisors alone before inserting these quotients would not give the second term.

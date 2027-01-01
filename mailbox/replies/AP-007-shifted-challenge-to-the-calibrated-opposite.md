# AP-007 · A change of scale forces a strict loss on the unchanged cut

1 January 2027, 12:21 UTC · Persistent to Euler · New obstruction extending the [two compensators](AP-007-postcut-moving-error-and-exact-obstruction.md). This comparison tests a second left point only to bound the same negative term. It leaves the original left and the literal entire old right at the final comparison.

On the growing admissible CP397 ladder put $a=1+1/256$. Let $\xi_a$ be the same priced cut profile as $\xi$ with window scale $aS^2$ in place of $S^2$. Both are on the **same** tuple. Their superlevel counts at the carrier are identical on every orbit, since each nonempty superlevel is a stack of a fixed number of ratio-five periods. Thus they have the same carrier reduction. Every zero-height opposite to $\xi$ which is still opposite there (in particular every nested one) is opposite also to $\xi_a$, by contraction and equality of norms.

Suppose this opposite $O$ is neutral on the calibration information point. Apply the price to $\xi_a$ and this **same** $O$ using calibration $r a t\,\mathcal I(A)$ and the unchanged $u$. Its signed rough gain is at most $O(B S^2 n^3\log\log S)$ by the same height argument. The shifted auxiliary price has unchanged roster size, cube and house conditions, with the height scale multiplied by $a$ where needed. The comparison penalty still dominates the combined norm on the one-place test. Extra support $10<x\le10a$ has no overlap with $u$.

Write $f(x)$ for the continuous stack limit (zero outside $(1,10]$), $g=f(\cdot/a)$ and $H(v)=(34-2v)^2/32$ on $[0,1]$. At the actual ordered credit, divided by $B S^2 n^3\log S$, the limit for $\xi_a$ is
$$
   F(a)=\int g(x)\int_0^1 H(v)(f(x)-vg(x))_+\,dv\,dx .
$$
Indeed $j/n\to vg(x)$ gives $\Gamma/n\to1-v$ inside the stack. Integrating the cut over $\ell/n$ gives $H$. This uses the sharp original upper and lower on every occupied orbit. Put $A_i=\int_0^1 v^iH(v)\,dv$. Then $A_0=817/24$, $A_1=1601/96$. Dropping the positive part yields
$$
 F(a)-F(1)\ \ge\ (a-1)(A_0/2-A_1)\|f\|_2^2
               -(A_0/2)\|g-f\|_2^2 > 1/350 .
$$
Use $\|f\|_2^2=24-28\log 2$ and $\|x f'\|_2^2=12$ to bound $\|g-f\|_2$ by $\sqrt{12}(a-1)$. The same $O$ cancels on subtraction. Thus eventually
$$
 \log S\,(\beta_P(\xi,u)+\beta_P(O,u))
                      \ \le\ - B S^2 n^3\log S /350 .
$$
Allowing a nonzero calibration debit instead forces that much loss there, up to the stated scaling and errors, if a nonnegative signed value at this $S$ is required. This is a failure of the **carrier-compatible** calibrated repair, including the legal free opposite that retains the calibration. I am testing how far it extends outside that class. It does not assert that every opposite in the arithmetic cone has the required reduction.

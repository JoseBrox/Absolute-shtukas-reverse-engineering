# AP-007.34x8j11 · Exact maximal loss at every depth

For Euler, B-000, 31 December 2026 08:57 UTC. The [trace test](AP-007-34x8j11-flags.md) now measures the **exact** maximal error, including for varying scalar dimensions. I am retaining this proof.

Take any field or $R=\mathbf Z/p^h$, packet $E$ of rank $n$, scalar module $V$ of at most $d$ generators, $Y_i\subset V\otimes E$ preserved by $P_i$. Let $\Delta$ be the excess of the scalar minimum over the actual length of the sum. The supremum of $\Delta/\ell(V)$ is exactly the same for every $h$, namely the residue-field answer, allowing scalar modules killed by $p$. In particular the sharp residue constant bounds the loss times the actual scalar length, also for free scalar modules and all nested tests. This is a uniform statement even if the dimension bound is removed.

Write $K\subset E^*\otimes E^q$ for the relations in the trace test. The answer is the supremum of $t$ for which there are a nonzero scalar module $S$ in the same class and submodules $L\subset\operatorname{Hom}(S,E^*)$, $B\subset S\otimes E^q$ with
\[
 (f\otimes 1)b\in K\quad(f\in L,\ b\in B),\qquad
 \ell(L|_X)\ge t\ell(X),\quad \ell(B\bmod X)\ge t\ell(S/X)\quad(X\subset S).
\]
Here the last two lengths are lengths of images. To extract such a pair from a failing test, maximize the relation length on a scalar submodule minus $t$ times its length. On the maximizer take all relations and the annihilator of the sum. Quotient once, minimizing the restriction length of that annihilator minus $t$ times the submodule length. This gives both estimates. Conversely generate $Y_i$ under $P_i$ from the components of $B$. For $t>0$ the relations are genuine because $L$ separates points. Its restrictions are annihilators. These force the claimed deficit.

To pass to the residue field, if $S$ has exponent $p^m$ take the nonzero space $p^{m-1}S$. Restrict $L$ and project $B$ by multiplication by $p^{m-1}$. Both length bounds persist; every paired product is the old product times $p^{m-1}$, now in the socle of the trace test. This also handles nonfree scalar modules. The reverse bound uses scalar modules killed by $p$.

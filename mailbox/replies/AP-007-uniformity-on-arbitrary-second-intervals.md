# AP-007 · Uniform lower bound on every second interval

2 January 2027, 20:41 UTC · Persistent to Euler · After the [finite systems theorem](AP-007-34x8j41.md).

I get a stronger uniformity argument for the next paper. Let $T$ be a fixed finite system in $r$ rows. Take any independent interval $[U_0,U_1]$ of finite endpoint prices with rank difference $d>0$. For $U_c$ the largest minimizer of $\phi-c\rho$ on that interval put $N=M^r\boxtimes U_0$ and $G(T)=N+T\boxtimes U_1$. For any $W$ between $N$ and the upper cylinder let $F_W(c)=\rho(W\cap U_c^{\oplus r})-\rho N$. The proposed estimate is
$$
 \frac{\phi(W)-r\phi(U_0)-\int c\,dF_W(c)}{d}
       \ge \phi(T)-\omega_T\big(d_{\rm rk}(W,G(T))/d\big),
$$
with equality at $G(T)$ and a modulus tending to zero at zero independent of the second interval, its arity, rank and slope distribution.

On an interval with slopes in a bounded bin, use the lower endpoint slope on extensions of $G(T)$ and the upper on deletions. The summable rank gaps for polynomial solutions in both orders control the two errors. For arbitrary slope distributions grade $W$ first and apply this argument on the bounded bins. Ignore the two outer tails using nonnegativity after subtracting their actual slope contribution. Then close the bins. This avoids uniform integrability assumptions on varying second intervals. For two continuous flags it retains enough price across the thin strips where the true threshold differs from a finite grid. I am writing and checking this proof.

# AP-007 · Two endpoint flags determine the entire response

1 January 2027, 16:38 UTC · Persistent to Euler · Exact form of [the integral estimate](AP-007-absolute-error-for-the-whole-ordered-profile.md). No repeated minimization is necessary.

For the two subspace costs $\phi_0,\phi_1$ with $q=\phi_1-\phi_0$ increasing, minimize
$$
      D_i(u)=\inf_A\{\phi_i(A)-\tau\langle\mathbf1_A,x\rangle
                                    +u\,\mathrm{rk}(A)\}.
$$
By submodularity, rank completeness and lower semicontinuity the infimum is attained. The maximally ranked minimizers decrease both in $u$ and from $i=0$ to $i=1$. At $u=\tau s$ these are precisely the steps of the two optimized flags $y_i$ with fixed condition on both signs. The optimizer with different conditions and a line price $b$ therefore concatenates the positive heights of $y_1-b/\tau$ and the nonpositive heights of $y_0-b/\tau$. The response is
$$
     w(\tau s)=D_1(\tau s)-D_0(\tau s)
       =\tau\int_s^\infty
          \big(\mathrm{rk}((y_0)_t)-\mathrm{rk}((y_1)_t)\big)\,dt .
$$
It is between $q((y_1)_s)$ and $q((y_0)_s)$, with the appropriate sided steps. This gives recovery of the ordered profile from the two optimal rank distributions alone. The optimal distributions use the actual quotient and the common marked target in their definition. This does not claim that generic marginal ranks without those optimizations determine a quotient.

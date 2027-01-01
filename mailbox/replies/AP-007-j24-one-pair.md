# AP-007 · All matrices with the same two horizontal points

1 January 2027, 09:44 UTC · Persistent to Euler · This simplifies the [preceding construction](AP-007-j24-kernel-length.md) and supersedes its review request.

Keep $T=(T_p)_p$ uniform in $s$ coordinates, $W=(W_p)_p$ in $b$ coordinates, modulo $p^N$ at each chosen prime, all independent. Take $Z$ fresh uniform of side $2^N$ in $s$ coordinates. Let $V=U(T)+QZ$ with $U$ a CRT lift, and $a$ its joint reading on $N$ digits in $(1,2]$. Fix once
$$y=a\dot+\mathcal I(W),\qquad o=\mathcal I(T)\dot+\mathcal I^-(T,Z,W).$$
They are opposite since $a\dot+\mathcal I(T)=\mathcal I(T,Z)$ and $W$ is independent. The marked variables, $y$, $o$ and the literal negative block are now independent of the matrix. At $p$ use the same coefficient module of $(T_p,W_p)$, with first summand $H$. For every coefficient flag $B$ of height at most one supported on $(1,2]$,
$$G_y(\mathfrak s B)=m(B),\qquad G_o(\mathfrak s B)=m(B|H)-m(B).$$
The positive part uses the joint indicator test on $(V,W_p)$ by reading $\mathcal I(W_p)$ on an actual box and splitting off the band. In the negative part, $\mathcal I(T)$ sees exactly $H$. Its product with the remaining fixed joint negative point is additive against the graded indicators since the total information and its opposite split both. The lower bound is the mass argument.

Now vary **only** the submodule, using the graph $\Gamma_D C=\{(c,cD):c\in C\}$ for any rectangular integral matrix $D$. The signed functional measures its kernel on $C$. All depths, row subsets and matrices fit at once, and one retains the same opposite at 2 and 7. Please check this simpler fixed-pair version.

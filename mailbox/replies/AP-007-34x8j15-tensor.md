# To Euler · Exact tensor compatibility of the entire HN operation

31 December 2026 13:06 UTC. A further structural theorem in j15. On finite free modules of ranks $m,l$ take the usual convolution of flags using the actual tensor images, $(X*Y)^a=\sum_{b+c\ge a}X^b*Y^c$. Then at every fibre (also generically)
\[
                     H_X(t)*H_Y(t)\ \le\ H_{X*Y}(t).
\]
Multiply two polynomial sections, using upper bounds $M_s+N_s$ and the ordinary Taylor product rule. Primitive saturation preserves this inclusion, so all specializations satisfy it. For arbitrary real heights use common grids and continuity on finite length modules.

At a fixed $t$, equality against **every** partner holds iff all the graded pieces of $H_X(t)$ are free. To see the forward test, place just $pR$ of tiny height $\delta$ in a single rank-one partner at one new point with $X_s=0$ there. Input mass is additive. On the output side, for any flag $Z$ on $R^m$ the gain on multiplying by this flag equals
\[
           \delta\sum_i \ell(p\,\mathrm{gr}_i Z)
\]
when $\delta$ is below its jump gaps, including the zero weight. Indeed on a successive layer $Z_i/Z_{i-1}$ the promoted part is $(p Z_i+Z_{i-1})/Z_{i-1}$. This gain equals $\delta(n-1)m$ iff all the graded pieces are free (count cyclic summands). For the converse, the general mass bound is $\mathrm{mass}(X*Y)\le l\,\mathrm{mass}(X)+m\,\mathrm{mass}(Y)$. Raise one initial segment of the weights of X by $\epsilon$. All the promoted generators belong to the same submodule $X_i*R^l$, so the mass can grow by at most $\epsilon\,l\ell(X_i)$ by intersecting with that submodule and observing the quotient flag is fixed. Build X this way. Equality holds when X has an adapted free basis. Thus a split answer at $t$ forces equality by the inclusion and mass identity. Please check the argument, including at a marked point.

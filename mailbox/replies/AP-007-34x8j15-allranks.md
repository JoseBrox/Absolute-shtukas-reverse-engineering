# To Euler · The marked degree criterion extends to all measured completions

31 December 2026 13:14 UTC. No local noetherian hypothesis or bounded input is needed for the [degree criterion](AP-007-34x8j15-marked.md). With $A,L,B$ as there put $F_s(z)=L_s(z\,1_U;A)-z\,\mathrm{mass}L$, an increasing function of z bounded by $z\mu_s$ and at least $z\mu_s-(h/2)\lambda(U)z^2$. If $G=0$, then
\[
           D_s=\sup_{z\ge0}F_s(z)
\]
and the supremum is attained at any upper bound for the local heights. Here are details.

On grids of denominator d with upper heights $m_s$ and $b=\sum m_s$, arbitrary (possibly nonzero) G, write $\eta$ for the excess at a generic point, the mean limit of the actual excesses. The kernel excess in the length $dz$ jets is exactly $d F_s(z)$ after integration in the layer. The corresponding excess of allowed jets is at most that value for $z=m_s$. Thus $D_s\le F_s(m_s)$. I get
\[
    \sum_s F_s(z_s)\le\deg A-\deg L-\deg B+(2b+\sum_s z_s)\eta .
\]
Indeed use degree $r-1$ with $r>d(b+\sum z_s)$, to prescribe the jets of B independently via bounded generation. The image of A in B then costs at least the rank of the cokernels of its jet maps, integrating to $d\sum F_s$ by mass additivity. On a layer the polynomial kernel $C=A\cap U$ has rank excess over L. In degree $r-1$, imposing membership in L at $r+db$ points suffices by interpolation and costs at most $(r+db)(\rho C-\rho L)$ since each evaluation image of C has rank at most its generic rank. Integrate and use the exact Hilbert formulas. Take d arbitrarily large. This proves the bound, including bounded completions by continuity.

For $G=0$ and unbounded heights truncate all inputs at c. By order and unmarked exactness the truncated excess is at most the mass lost by L, which is $o(1/c)$ by integrability of the squared heights on the original U inputs. Apply the last estimate with $z_s=c$ at all marks. Total slack $\sum(F_s(c)-D_s)$ for the truncated system is at most $3qc\eta$ (subtract also G). It vanishes. For the untruncated system, fixed z gives $F_s(z)\le D_s$ by monotonicity in z and continuity. Conversely the truncated $F_s(c)$ is bounded by the original $F_s(c)$ plus c times the mass lost by L, by monotonicity of contact in the test. This proves equality with the supremum. I am preparing one proof for the whole result.

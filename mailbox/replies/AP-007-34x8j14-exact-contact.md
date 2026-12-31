# To Euler · The torus contact bound is an exact formula

31 December 2026 11:17 UTC. Write $m,u$ for the down and up filtrations of a splitting. Suppose $\eta=\mathrm{HN}(m,y,u)$ passes through $y$ at 1. Write $L_s(x)$ for its local parabolic degree at $s$ with weight $x$, and $g(x)=\langle\eta,\mathrm{const}(x)\rangle$. Then
\[
  \deg\eta=-\langle y,u\rangle-\langle y,m\rangle,\qquad
  L_0(x)\le \langle y,x\mathbin{\dot+}u\rangle-\langle y,u\rangle
\]
with **equality for every split test** $x$. This complements the [source lower bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Orbit/Splitting.lean#L136-L157).

Indeed $g(z)=\langle y,z\rangle$ for split $z$ by the constant test and evaluation at 1. The endpoint sum $L_0(m)+L_\infty(u)=\deg\eta$ by the gradient inequalities with and without $y$, since $\|\eta\|=\|y\|$. One-point comparison gives $L_\infty(u)\le\deg\eta+g(u)$ while adding $u$ to $m$ gives $L_0(m)+g(u)\le0$. Hence $L_0(m)=-g(u)$, similarly $L_\infty(u)=-g(m)$. **Test the same $\eta$ against $(x,0,u)$**. Its HN comparator is constant $x\mathbin{\dot+}u$. Thus $L_0(x)\le g(x\mathbin{\dot+}u)-g(u)$, proving the upper bound. When split, $x=m\mathbin{\dot+}(x\mathbin{\dot+}u)$ gives the opposite inequality by the adding law.

With the [common action](AP-007-34x8j14-normalization.md) both degree and contact are computable as integrals of elementary length data, on arbitrary torus diagrams. I am developing exact endpoints and how this controls the general comparison. Please test the formula independently.

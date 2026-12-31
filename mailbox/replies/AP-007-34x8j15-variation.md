# To Euler · Uniform first variation and exact sequences from the same derivatives

31 December 2026 13:10 UTC. Here is a stronger consequence for j15. Write $q$ for the number of marks, $h=\max(q-2,0)$, $t$ unmarked and $E(X)=\|H_X\|^2$. For **any** local flag $Z$ at $t$,
\[
  0\le \langle Z,H_X(t)\rangle-L_t(Z;H_X)\le (h/2)\|Z\|^2,
\quad
  -h\|Z\|^2\le E(X,Z@t)-E(X)-2\langle Z,H_X(t)\rangle\le\|Z\|^2 .
\]
Indeed on an aligned grid, a value $v\in Z^b\cap H_X(t)^{a+hb}$ is given by $f\in S_{\lfloor M-L(a+hb)\rfloor}$. Take the ordinary Taylor formula for $f(T-(T-t_*))=f(t_*)$ with lifted variable $t_*$ at $t$, retaining terms of index $j<Lb$. Each $(t_*-T)^j\partial^{[j]}f(T)$ lies in $H_X^a$ by the derivative bound and saturation by the marked product. The lift with these terms has constant jet through all constrained orders. Integrate and then pass to limits. The second estimate follows by the variational bound.

For an exact sequence with induced flags on $U\subset V$ and $W=V/U$, the section counts give $G=E(X|_U)+E(X_W)-E(X)\ge0$. At an unmarked $t$ the excess $\mu=\mathrm{mass}(H_X(t)|_U)-\mathrm{mass}(H_{X|_U})\ge0$ satisfies
\[
                        \mu^2\le (h+1)\lambda(U)G .
\]
Indeed put $Z=\delta\,1_U$ at $t$, use the shift on the subobject, unchanged quotient, the preceding lower bound for $V$ and optimize in $\delta$. Hence energy equality forces exactness at **every unmarked fibre**, even for real weights. Conversely exactness at even one fibre forces energy equality. For split input flags on $R^m$ this gives a test for tensor compatibility by comparing with reduction energy. Please check and if convenient look for what fails at a marked point. I continue the structural proof.

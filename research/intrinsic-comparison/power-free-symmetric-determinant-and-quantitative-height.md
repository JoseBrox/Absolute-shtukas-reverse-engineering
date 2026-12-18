# A nonlinear power-free box benchmark with a quantitative marked height obstruction

**Status.** For the primitive irreducible three-parameter determinant \(Q(x,y,z)=xy-z^2\), compute all prime-power root counts intrinsically and prove elementary finite density bounds for sufficiently large boxes. Verify an exact squarefree count in a box of 134,479,359 labelled triples. Then construct equal-height homogeneous primitive irreducible shears agreeing on any specified finite marked jets and having isomorphic root systems at every modulus, but with counts differing by a positive fraction; control the necessary dependence on coefficient height quantitatively. This is a restricted direct benchmark of [PowerFreeValuesBoxes](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/statements/PowerFreeValuesBoxes.lean), not a new verification or Lean replay of that general theorem.

## 1. Integral determinant system and the p-power recursion

Use the labelled symmetric integral matrix \(\begin{pmatrix}x&z\\ z&y\end{pmatrix}\). The truncated Smith lengths over \(\mathbf Z/p^k\) have sum at least \(k\) exactly when its determinant is divisible by \(p^k\), allowing a length \(k\) for the zero invariant. This is the literal source predicate counted over the entire affine residue box, including nonunits. The construction and the distinction between a primitive rank-one matrix modulo \(p\) and a \(p\)-divisible matrix commute with integral reductions. The primitive quadratic \(Q\) is irreducible over \(\mathbf Q\): viewed in \(y\) its coefficients \(x\) and \(-z^2\) are coprime in \(\mathbf Q[x,z]\), and it is linear over \(\mathbf Q(x,z)\).

Write \(R_k(p)\) for the number of roots modulo \(p^k\), with \(R_0=1\). Modulo \(p\), if \(x\ne0\) then \(y=z^2/x\) is unique, and if \(x=0\) one has \(z=0\) and arbitrary \(y\). Thus \(R_1=p^2\). The origin is the only singular point **at every prime**, including 2: for a nonzero root, one of \(x,y\) is nonzero and the opposite partial derivative is a unit. Every nonzero root lifts with \(p^2\) choices per step. On the singular branch, all entries have a factor \(p\); divide the matrix by \(p\), and use \(Q(p\mathbf v)=p^2 Q(\mathbf v)\), which reduces the equation to level \(k-2\). The reduced coordinates are still read modulo \(p^{k-1}\), giving multiplicity \(p^3\). Consequently
\[
 R_k=(p^2-1)p^{2k-2}+p^3R_{k-2}\qquad(k\ge2).
\tag{1}
\]
With \(b_{p,k}=R_k/p^{3k}\), this is \(b_{p,k}=(1-p^{-2})p^{-k}+p^{-3}b_{p,k-2}\); in particular \(b_{p,k}\le2p^{-k}\) by induction. The literal source density is the positive product \(\delta_k=\prod_p(1-b_{p,k})\), equal to the infimum of finite partial products. Positivity uses convergence of \(\sum_p b_{p,k}\) and the existence, at each prime, of tuples such as \((1,1,0)\) with unit value. For squares,
\[
 R_2=p^4+p^3-p^2,\qquad
 \delta_2=\prod_p(1-p^{-2}-p^{-3}+p^{-4}).
\]
At \(p=2\) the working factor is \(11/16\), not the \(3/4\) obtained by treating every mod-2 root as smooth. Even the **global** smooth-only extrapolation would give \(6/\pi^2\), which differs substantially from the certified density near \(0.535896\). Thus the genuine primitive determinant records a singular prime-jet contribution not recoverable from the mod-\(p\) count alone by uniform smooth lifting.

## 2. A direct finite inequality in labelled boxes

Let \(I_1,I_2,I_3\) be closed integral intervals in \([-X,X]\), with positive cardinalities \(L_1,L_2,L_3\), and \(k\ge2,\ X\ge2\). Let \(A\) count their triples with \(Q\ne0\) and \(k\)-free. For integer \(z_0\ge2\) put \(M=\prod_{p\le z_0}p^k\), \(P=\lfloor(2X^2)^{1/k}\rfloor\), \(\Pi=\#\{p:z_0<p\le P\}\), and \(S_j(U,V)=\sum_{U<p\le V}p^{-j}\) with prime indexing. Then
\[
\begin{split}
\left|\frac{A}{L_1L_2L_3}-\delta_k\right|
\ \le\ &\sum_{i=1}^3\frac M{4L_i}
  +2S_k(z_0,\infty)+S_3(z_0,\infty)\\
 &+\Pi\left(L_1^{-1}+L_2^{-1}+(L_1L_2L_3)^{-1}\right)
 +S_2(z_0,P)\sum_i L_i^{-1}
 +S_1(z_0,P)\sum_{i<j}(L_iL_j)^{-1}.
\end{split}
\tag{2}
\]
The normalized finite sieve through \(z_0\) differs from its CRT product by at most \(\sum_i M/(4L_i)\). Indeed the counts in any interval modulo \(M\) are \(\lfloor L_i/M\rfloor\) and this plus one, and their exact total variation distance from uniform is \(r_i(M-r_i)/(ML_i)\) where \(r_i=L_i\bmod M\). Use a product coupling for the three coordinate measures. This initial sieve already excludes zero values, so the discarded tail only concerns nonzero \(Q\), with \(p^k\le2X^2\).

For an omitted prime at which \(x\) is a unit, fixing \(x,z\) gives one class of \(y\bmod p^k\), costing relative density at most \(p^{-k}+L_2^{-1}\); if instead \(y\) is a unit use \(p^{-k}+L_1^{-1}\). If both are multiples of \(p\), the determinant equation forces \(p\mid z\) even at 2; bound this singular case by \(\prod_i(p^{-1}+L_i^{-1})\). Sum these upper bounds, and expand the last product. The expected density tail is separately at most \(2S_k(z_0,\infty)\) by (1). Both tails are nonnegative deletions from their respective finite sieves, so the difference of the tails is at most the larger of their two upper bounds; (2) uses the displayed combined upper bound, not a tacit identification of those deletions.

In particular (2) tends to zero for \(k=2\) if every side cardinality is \(\gg X\). More generally when \(k\ge3\) it gives convergence for every box with \(L_i\ge X^{2/k+\epsilon}\) for a fixed positive \(\epsilon\), where such widths exist. For both, take \(z_0\) a sufficiently small multiple of \(\log \min_i L_i\) so \(M\le(\min_i L_i)^{1/2}\). The elementary estimates \(\sum_{p\le u}\log p\ll u\), \(\pi(u)\ll u/\log u\), and \(S_1(0,P)\le1+\log P\) suffice. For completeness, the first follows by bounding each dyadic product of primes \(n<p\le2n\) by \(\binom{2n}{n}\le4^n\); the second follows by splitting primes at \(\sqrt u\). This gives \(O(1/\log X)\) in the comparable squarefree regime and \(O((\log X)^{-2})\) in the indicated thinner \(k\ge3\) regimes, with constants allowed to depend on the fixed parameters. This neither asserts all short widths of the Alpöge result nor identifies the entire project tensor-frame geometry with this determinant model.

**Independent exact count.** In \([512,1024]^2\times[1,511]\), every \(Q\) is positive. Write \(w(n)=\#\{x,y\in[512,1024]:xy=n\}\); the exact count is \(\sum_{z=1}^{511}\sum_n w(n)\mu^2(n-z^2)\). The checker constructs \(w\) by finite multiplication and the squarefree mask by a sieve, compares this formula independently to direct triple tests on five smaller boxes, and obtains **72,080,150** squarefree values among **134,479,359** triples (ordered tuples, not distinct values). It bounds the product by directed integers through \(10^6\) and tail at most \(1/10^6+1/(2\cdot10^{12})\), using \(\sum_{p>u} b_{p,2}\le\sum_{n>u}(n^{-2}+n^{-3})\). The observed fraction exceeds \(\delta_2\) by **between 97 and 99 per million**, strictly below \(1/10000\). This directly certifies the shape of the source inequality with \(b=9999\) on this modest specific box; it does not assert the source's general threshold applies at \(X=1024\). The checker separately tests (1) at 22 prime-level pairs, using the independent solution count for \(xy=z^2-cx^2\bmod p^k\) in \(y\): precisely \(\gcd(x,p^k)\) or zero.

## 3. Quantitative necessary scale, even for equal-height homogeneous shears

Fix \(k\ge2\) and a fixed prescribed finite collection of marked reduction moduli, combined in an integer \(M_0\). For any large integer \(B\) put \(\mathcal B=[B,2B]^2\times[1,B-1]\), \(N=\#\mathcal B\), so \(0<Q(\mathbf v)<4B^2\) there. Consider
\[
 Q_\pm(x,y,z)=xy\pm c x^2-z^2.
\]
These are primitive irreducible quadratics of the same height \(H=c\) when \(c\ge1\), and their compatible entire root systems at every modulus are related to that of \(Q\) by the unimodular shears \(y\mapsto y\pm cx\). For \(c\equiv0\bmod M_0\) the marked reductions themselves agree, with no coordinate relabelling on those levels. These maps do not preserve the globally sampled labelled box.

Put \(R=\max(4B^2,\lceil(8N/(k-1))^{1/(k-1)}\rceil,2)\). Impose \(c\equiv0\bmod\operatorname{lcm}(M_0,\prod_{p\le R}p^k)\). For every labelled tuple \(\mathbf u=(x_u,y_u,z_u)\) choose a different forcing prime \(p_{\mathbf u}>\max(32B^4,R)\), prime to \(M_0\), and set
\[
 c\equiv-Q(\mathbf u)x_u^{-2}\pmod{p_{\mathbf u}^k}.
\]
These finite congruences define a class \(c=c_0+Pt\), \(0\le c_0<P\), where \(P\) is the lcm above times the product of forcing prime powers. They kill **every** \(Q_+\) tuple in the box. In contrast every forcing prime is safe for \(Q_-\) at every tuple \(\mathbf v\), since modulo that prime
\[
 x_u^2 Q_-(\mathbf v)
      =x_u^2 Q(\mathbf v)+x_v^2 Q(\mathbf u)\pmod{p_{\mathbf u}},
\]
whose right-hand integer is strictly between 0 and \(32B^4\). Small primes in the period agree with the original \(Q\) modulo the requisite \(p^k\); any other prime dividing \(M_0\) is bigger than \(R\ge4B^2\) and cannot divide the original determinants. Every initially bad tuple stays bad on the minus side because its offending prime is at most \(R\).

For \(1\le t\le T\), all \(Q_-(\mathbf v)\ne0\) and \(|Q_-(\mathbf v)|\le12 B^2 P T\). For each initially good tuple, each possible new prime \(p\nmid P\) is \(>R\) and gives at most one class of \(t\bmod p^k\), since \(P x^2\) is a unit. If one occurs then \(p\le(12B^2PT)^{1/k}\). The number of \(t\)'s spoiling at least one originally good tuple is consequently at most
\[
 \frac{N T}{(k-1)R^{k-1}}+N(12B^2P T)^{1/k}\le T/4
 \quad\text{for}\quad
 T\ge(8N)^{k/(k-1)}(12B^2P)^{1/(k-1)} .
\]
Choose the integer ceiling on the right. Thus some \(c\le P(T+1)\) has **exactly** the original good \(Q\) pattern on the minus side and zero good values on the plus side. This is a uniform finite union bound on the explicit progression; there is no non-effective squarefree existence theorem hiding in that estimate. The checker verifies a smaller box with 32 different assigned high primes, the actual CRT representative, all plus failures and minus safety on their designated local levels (as well as the arithmetic threshold inequality). It does not factor that large representative's minus values: global minus survival is the proven progression argument.

For fixed \(k,M_0\), there are enough forcing primes \(\le B^5\) for all sufficiently large \(B\). Indeed \(\binom{2n}{n}\ge 4^n/(2n+1)\), and \(v_p\binom{2n}{n}\le\lfloor\log_p(2n)\rfloor\) by the factorial floors, so \(\pi(2n)\gg n/\log n\). Subtracting even the trivial upper bound \(32B^4+O_k(B^3)\) below the forcing range leaves more than \(N=O(B^3)\) primes. As \(R=O_k(B^3)\), the dyadic bound on \(\sum_{p\le R}\log p\) and the explicit \(T\) give
\[
 \log P=O_{k,M_0}(B^3\log B),\qquad \log H=\log c=O_{k,M_0}(B^3\log B).
\]
Thus the data permit an equal-height discrepancy of \((\delta_k+o(1))N\) in actual boxes of width \(B+O(1)\). More sharply, **no uniform source-shape threshold \(X_0(H)=o((\log H/\log\log H)^{1/3})\)** can guarantee the \(b=1,a=1\) relative error in this family, even with degree fixed at 2 and \(k,M_0\) fixed. Along the constructed sequence \(H\to\infty\), monotonicity of \(u/\log u\) for large \(u\) gives \(B\gg (\log H/\log\log H)^{1/3}\). The boxes qualify at \(X=2B\) for that hypothetical threshold and have widths at least \(\sqrt{2B}\), yet the plus relative discrepancy is exactly \(\delta_k\ge\delta_2>1/2\). This is a necessary lower-scale obstruction, not a sharp threshold conjecture, not a same-fixed-polynomial failure, and not a contradiction to the pinned source's coefficient-height-dependent bound.

[Exact checker](../../computations/check-power-free-symmetric-determinant.py).

# An exact normal-crossing slice of Alpöge's power-free box inequality

**Status.** Recover the literal source density and count for \(F(x,y)=xy\) through a labelled integral Smith model, give an elementary explicit power-saving bound on suitable boxes and a fully rational numerical benchmark, then prove a marked equal-height obstruction to recovering arbitrary finite box counts from local root data alone. This is a restricted elementary theorem, not a reconstruction of the source's uniform multivariate result or a Lean replay.

## 1. Pin, hypotheses, and precise transfer

The [pinned standalone statement](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/statements/PowerFreeValuesBoxes.lean) names the source result \(\texttt{Arithmetic.AckermannBounds.PowerFreeBoxes.powerFreeValues_boxDensity}\) in project 05. [Sutherland's verification record](https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html#powerfreevaluesboxes) reports the independent checks; the present note inspects the proposition and verifies the specialization and obstruction below, not the general source proof. The actual statement assumes \(F\) squarefree over \(\mathbf Q\), separate natural numbers \(e,H\) bounding total degree and absolute coefficients, \(k\ge2\), and \(X\ge X_0(n,e,H,k,a,b)\). For a closed integral box \(I=\prod[\ell_i,r_i]\) in \([-X,X]^n\) with \(r_i-\ell_i\ge X^{1/(a+1)}\), it bounds the difference between the count of **nonzero** \(k\)-free values and \(\delta\,\# I\) by \(\# I/(b+1)\). Here the real density is the infimum over cutoffs of the finite products of \(1-\rho_F(p^k)/p^{kn}\), where roots are counted on the full product of residue rings (not only unit points). Width in that hypothesis is endpoint difference, not integer cardinality.

For \(F=xy\), work with the marked integral square presentation \(\operatorname{diag}(x,y)\). At each prime \(p\), evaluate on \((\bar x,\bar y)\in(\mathbf Z/p^k)^2\); the truncated local Smith lengths are \(\min(k,v_p(x))\) and \(\min(k,v_p(y))\), in increasing order and with \(v_p(0)=\infty\). Their sum being at least \(k\) is exactly the source divisibility predicate \(p^k\mid xy\). Equivalently this is the length cutoff for the cokernel of the reduced diagonal endomorphism. The presentation, determinant, and reduction form an integral commuting diagram at every prime and level. The position of the sampled integral box is additional marked, nonlocal data.

The root count in the full \(p^k\)-jet box is
\[
 \rho_{xy}(p^k)=p^k+\sum_{i=0}^{k-1}(p^{k-i}-p^{k-i-1})p^i
             =(k+1)p^k-kp^{k-1}.
\]
The first term includes \(\bar x=0\) with arbitrary \(\bar y\); for \(v_p(\bar x)=i<k\), \(\bar y\) has \(p^i\) allowed residues. Thus the literal source density is the positive product
\[
 \delta_k=\prod_p (1-(k+1)p^{-k}+kp^{-k-1}).
\]
Each factor is at least the probability of both entries being units and the sum of removed fractions converges; the decreasing positive partial products tend to the source infimum. For \(k=2\), the local factor is \(1-3p^{-2}+2p^{-3}\). If \(\delta_{k,z}\) is the product over \(p\le z\), with integer \(z\ge2\), then
\[
 0\le \delta_{k,z}-\delta_k\le(k+1)\sum_{p>z}p^{-k}
                  \le\frac{k+1}{(k-1)z^{k-1}} .
\tag{1}
\]
This is the union bound on the omitted independent local conditions and the decreasing-series integral test.

## 2. An explicit two-variable finite inequality

Write \(L_i\) for the actual integer cardinalities of two nonempty intervals \(I_i\), and let \(A_k(I_1,I_2)\) be the number of ordered pairs in the box for which \(xy\ne0\) is \(k\)-free. For \(1/k<\alpha<1\), put
\[
 C_{k,\alpha}=\exp\left(\frac{k+1}{k\alpha-1}+
                             \frac{k}{(k+1)\alpha-1}\right).
\]
For positive anchored intervals \([1,L_1],[1,L_2]\) there is the **uniform direct power saving**
\[
 \left|\frac{A_k}{L_1L_2}-\delta_k\right|
    \le C_{k,\alpha}\big(L_1^{\alpha-1}+L_2^{\alpha-1}\big).
\tag{2}
\]
For shifted or signed intervals \(I_i\subseteq[-X,X]\), \(X\ge1\), including those crossing zero, one has
\[
 \left|\frac{A_k}{L_1L_2}-\delta_k\right|
 \le C_{k,\alpha}
  \left(\frac{2X^\alpha}{L_1}+\frac{2X^\alpha}{L_2}
       +\frac{4X^{2\alpha}}{L_1L_2}+2X^{\alpha-1}\right).
\tag{3}
\]
The factors 2,2,4 can be 1,1,1 when neither interval contains zero. In particular (3) gives a power saving for \(L_i\ge X^{1/k+\epsilon}\) by taking \(1/k<\alpha<1/k+\epsilon\), with \(\alpha<1\). This only supplies the source's shape of inequality in that regime, or in the anchored case, without reproducing the source's full arbitrarily short-box assertion. It is a useful exact normal-crossing benchmark at explicit small \(e=2,H=1\).

**Proof.** In two dividend variables \(u,v\) define the local coefficient polynomial
\[
 (1-u)(1-v)\sum_{i+j<k}u^iv^j
 =1-\sum_{i+j=k}u^iv^j+\!\sum_{\substack{i+j=k+1\\i,j\ge1}}\!u^iv^j .
\tag{4}
\]
The identity follows coefficientwise by the two coordinate finite differences. Let \(h(d,e)\) be the corresponding multiplicative coefficient tensor, using each prime's pair of exponents as the indices of (4). Then for nonzero integers \(x,y\), \(\sum_{d\mid x,e\mid y}h(d,e)\) is their \(k\)-free product indicator. Indeed its \(p\)-component is the sum of coefficients in the exponent rectangle \(i\le v_p(x),j\le v_p(y)\), equal to 1 precisely if the sum of those valuations is \(<k\). Negative \(x,y\) are interpreted via absolute divisibility. Put \(M_d(I)=\#\{m\in I:m\ne0,\ d\mid m\}\). The finite count is exactly \(\sum h(d,e)M_d(I_1)M_e(I_2)\), and its reference density is \(\sum h(d,e)/(de)=\delta_k\) by (4) and absolute convergence. In fact
\[
 \sum_{d,e}\frac{|h(d,e)|}{d^\alpha e^\alpha}
   =\prod_p\big(1+(k+1)p^{-k\alpha}+kp^{-(k+1)\alpha}\big)\le C_{k,\alpha},
\]
using \(\log(1+t)\le t\) and the standard decreasing-series integrals from 1. This bounds all errors in applying the joint convolution; treating the two variables' squarefree tests independently would miss the mixed local term \(-uv\) at \(k=2\).

On a positive anchored interval \(M_d=\lfloor L/d\rfloor\) and \(0\le1/d-M_d/L\le d^{-1}\min(1,d/L)\). Bound \(\min(1,d/L)\le(d/L)^{1-\alpha}\) and telescope the product of the two decreasing factors to get (2). For arbitrary intervals, \(M_d=0\) when \(d>X\) and \(|M_d-L/d|\le2\) otherwise: counting all multiples introduces at most one unit error and discarding zero introduces at most one more. Expand the two errors for \(d,e\le X\) and bound each by the weighted absolute sum times the appropriate \(X^\alpha\) factors. The omitted density tail has \(d>X\) or \(e>X\); each such sum is at most \(C_{k,\alpha}X^{\alpha-1}\). This proves (3) with the actual closed-box cardinalities and zero exclusion. No prime-orbit asymptotic or abc input is used.

## 3. Exact small numerical benchmark

For \(k=2\) an efficient independent count on positive rectangles is
\[
 A_2([1,L_1],[1,L_2])=
 \sum_{d\le\min(L_1,L_2)}\!\!\mu(d)
 \left(\sum_{\substack{m\le L_1\\d\mid m}}\mu^2(m)\right)
 \left(\sum_{\substack{n\le L_2\\d\mid n}}\mu^2(n)\right).
\]
This is exact because a squarefree product requires both factors squarefree and their gcd equal to 1. The checker verifies the separate \(h\)-tensor formula against direct counting for 48 small signed/zero-boundary rectangles, checks 36 \(p^k\)-jet root counts under shears, and agrees with direct counting and this faster contraction on the \(128^2\) box. On the rectangle \([1,4096]\times[1,6144]\), the contraction yields **7,217,385 squarefree products**, counting ordered pairs, not distinct values. The finite prime product through \(500{,}000\), computed with directed integer bounds plus (1), gives
\[
 0.2867415<\delta_2<0.2867476,\qquad
 45\cdot10^{-6}<\frac{7217385}{4096\cdot6144}-\delta_2
                    <52\cdot10^{-6}<1/19001 .
\]
This is a finite directly certified instance of the source **form** of inequality with \(b=19000\) (and e.g. the source width condition with \(X=6144,a=1\)). It does not assert this small \(X\) satisfies the general source threshold. Density was not fitted to the observed count.

## 4. Genuine limits of forgetting height and marked box position

Fix \(B\ge2,k\ge2\), any finite collection of marked reduction moduli, and thus their common multiple \(M\). Consider genuine homogeneous degree-two polynomials
\[
 F_+(x,y)=x(y+cx),\qquad F_-(x,y)=x(y-cx),\qquad c>0.
\]
Both are squarefree over \(\mathbf Q\), and both have identical exact coefficient height \(c\) (or 1 if \(c=1\)). The integral shears \(S_\pm(x,y)=(x,y\pm cx)\) are unimodular, so \(F_\pm=xy\circ S_\pm\); the entire local root systems at **every modulus**, not just the numerical densities, are isomorphic by natural maps commuting with reduction. If \(c\equiv0\bmod M\), on each prescribed marked level the map itself is the identity and the labelled evaluation presentations agree. But these transformations do not preserve the fixed labelled box \([1,B]^2\).

Choose \(c\equiv0\) modulo the lcm of \(M\) and all \(p^k\) with \(p\le 2 B^2\). For each primitive positive slope \((a,b)\) represented in the box, choose a distinct prime \(p_{a,b}>2B^2\) coprime to this common modulus, and impose \(c\equiv-b a^{-1}\bmod p_{a,b}^k\). CRT is applicable. Each labelled \((x,y)=g(a,b)\) has \(p_{a,b}^k\mid y+cx\), so the entire \(F_+\) count is zero. For \(F_-\), the same forcing primes divide none of \(y-cx\), because \(a(y-cx)\equiv ay+bx\) with \(0<ay+bx\le2B^2<p_{a,b}\). The already bad \(xy\) entries remain bad on the minus side by the small-prime congruences. This proves an obstruction even without arranging the survivors: any universal source-shape accuracy at fixed \(b=3\) for squarefree values, degree two and wide boxes, **independent of coefficient-height scale**, would be false. Arbitrarily large \(B\) satisfy the width hypothesis with \(X=B,a=1\); the density is \(\delta_2>1/4\). It does not contradict the source, which explicitly has \(H\) in the threshold.

**Equal-height strengthening.** In fact infinitely many positive \(c\) in the precise CRT progression give every originally good \(xy\) entry good on the minus side. Let \(c=c_0+Pt\) denote that progression. For a fixed finite set of original good pairs, all already prescribed primes are safe for \(F_-\). At a new prime \(p\nmid P\), \(p>2B^2\), and each such pair forbids at most one residue of \(t\bmod p^k\), because \(xP\) is a unit. The union has fewer than \(p^k\) forbidden residues at each prime, and the sum of its local proportions converges, so the finite admissible densities are uniformly bounded below by a positive constant. For \(1\le t\le Z\), a new bad prime \(p>R\) satisfies \(p\ll_{B,P,c_0} Z^{1/k}\) since it divides \(y-cx\) to order \(k\) and that factor is nonzero for \(c>B\). The number of \(t\)'s with such a prime for any good pair is
\[
 \ll_{B,P,c_0} Z\sum_{p>R}p^{-k}+Z^{1/k}.
\]
The first sum can be made smaller than half the positive density constant by choosing \(R\); the finite-prime CRT count has only \(O_R(1)\) error. This gives infinitely many \(c\), with no appeal to a general polynomial-value theorem. For them \(A_k(F_+)=0\), \(A_k(F_-)=A_k(xy)\) on the same marked box, hence the separation is \(\delta_k B^2+O_{k,\alpha}(B^{1+\alpha})\) by (2). Equal height and compatible all-prime local root geometry do not determine exact finite discrepancy; one needs their relation to the actual sampled labelled box and a scale bound. This is not a same-fixed-polynomial counterexample.

The checker verifies a \(12\times12\) homogeneous shear with 91 distinct labelled prime-square slope witnesses, zero good values, and unchanged labelled jets modulo 54,432,000. It also verifies the especially small equal-height example \(B=2\), \(c=34{,}068{,}043{,}800\equiv0\bmod44100\), with respective counts 0 and 3. The latter squarefreeness is directly checked by exact finite prime-square division, not by the existence argument.

[Exact checker](../../computations/check-power-free-xy-boxes.py).

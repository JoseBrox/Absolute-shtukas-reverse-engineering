# A nested native refinement with bounded price and escaping primes

There is a compatible tower of actual finite CP086-G root diagrams of fixed generic rank with the same generic marked maps and metric, agreeing exactly on every inherited integral grade, whose relative primitive prices converge to zero at each fixed prime but whose all-prime summed price converges to a positive constant. The same phenomenon occurs at base DVR depth one only. Compared with the independent moving-prime examples, this retains all previous prime charts as the root diagram grows.

## 1. One active grade, preserved under restriction and diluted under refinement

At a prime \(p\) use the actual ring \(R_N=\mathbf Z_p[z]/(z^N-p)\), with \(N\ge2\), and choose \(1\le u<N\). Use two rank-one graded free modules, a source with homogeneous generator \(x\) of degree \(u+1\bmod N\) and a target with generator \(y\) of degree \(u\). Define the genuine graded-linear arrow \(\phi(x)=zy\).

In the invariant generic coordinate choose the coarse source and target frames \(z^{N-u-1}x\) and \(z^{N-u}y\), identifying each with the same vector \(1\). The coarse arrow and the generic arrow are then the identity. In the corresponding periodic chains the target lattice jumps from \(\mathbf Z_p\) to \(p^{-1}\mathbf Z_p\) at integer grade \(u\), the source at grade \(u+1\); a source jump \(u+1=N\) is just its first periodic jump. Hence the only charged grade in \(0,\ldots,N-1\) is grade \(u\), where the map is inclusion \(\mathbf Z_p\subset p^{-1}\mathbf Z_p\) and its charge is \(\mathbf Z/p\). Equivalently, the native cokernel is exactly \(R_N/(z)\) with generator in degree \(u\). Its whole **base** layer profile is one factor at \(p\), depth one, divided by \(N\) when averaging grades. The price is \((\log p)/N\) per unit common generic rank.

Now take a genuine chart refinement \(N\to mN\), but extend with target jump \(mu\) and source jump \(mu+1\), using the same displayed local arrow \(x'\mapsto z' y'\). Concretely the native restriction is the exact sum of components in degrees divisible by \(m\), viewed over \(R_N\) through \(z_N=z'^m\) and with degrees divided by \(m\). Its source and target have generators \(z'^{m-1}x'\) and \(y'\); the restricted arrow literally sends the first to \(z'^m y'=z_N y'\). Checking the inherited grades \(mj\) shows that the target and source lattices there are literally the preceding lattices, and the maps are the same in their common invariant generic coordinate. The single charged grade is now \(mu\). This extension is **not** strict flat pullback of the old arrow, which would have used \(z'^m\) and charged \(m\) consecutive grades. Here the old price decreases by factor \(m\), with no change whatever to any inherited grade or any generic map. In particular a marked formerly charged grade does not vanish on restriction; only its weight in the averaged prime price shrinks.

It is also a primitive output with a nontrivial unit constraint: take two copies of the source line and set \(A(s,t)=s\), \(P(s,t)=\phi(s+t)\). Integer kernels give \(P\ker A=\phi(R_N x)\) before any reduction. Subtract the \(\phi A\) block from the bordered map to obtain the direct sum of the identity and \(\phi\); the relative projection quotient is zero, so bordered and primitive charges are exactly the same. In the common generic or real spaces these maps and their chosen metrics do not change under extension.

## 2. A coherent tower and a missing unit of summed price

Choose distinct increasing primes \(p_n\to\infty\), e.g. any such sequence. At stage \(n\), introduce the actual new prime chart of order \(N_{n,n}=\max(2,\lceil\log p_n\rceil)\) and active grade \(u_{n,n}=N_{n,n}-1\). At every old prime \(p_j\), \(j<n\), refine its chart by a positive integer factor \(m_{j,n}\) and make the inherited-grade extension of §1, putting
\[
  N_{j,n}=m_{j,n}N_{j,n-1},\qquad u_{j,n}=m_{j,n}u_{j,n-1}.
\]
Choose the integer multipliers sufficiently large that \(\sum_{j<n}\log p_j/N_{j,n}\le2^{-n}\); there are only finitely many old places at this stage. Away from the active primes the lattices and the map are the fixed ordinary identity. The diagrams exist globally on the corresponding finite root charts: locally use the displayed graded free lines, and glue away from the support by their grade-zero frames, which trivialize the lines after the corresponding root and prime are units. Equivalently one can use CP086-G §G4 with these finite local chains in the common rational line. All arrows glue since their common generic coordinate maps are precisely the rational identity; the unit constraint uses the same source line. At each old prime the chart orders divide at the next stage and all old lattice structures restrict identically. At newly marked primes the restriction to order one gives the old ordinary lattice and identity. These transition agreements compose throughout the tower.

Use the same Archimedean norm \(\lVert1\rVert=1\) on the generic line throughout. With its rank-one normalization, the exact primitive summed price at stage \(n\) lies in
\[
 \left[\frac{\log p_n}{\max(2,\lceil\log p_n\rceil)},\
       \frac{\log p_n}{\max(2,\lceil\log p_n\rceil)}+2^{-n}\right]
                      \longrightarrow 1 .
\]
For each fixed prime its own normalized cost tends to zero from the bound on old places (or is always zero at an unused prime). All other depths are identically zero. Thus every finite prime-depth rectangle converges to zero, while the actual summed primitive price has a unit defect. Real metrics are not changing and cannot explain the defect. One can append the branch to the fixed six-edge parity-sheet presentation by giving the unchanged channels their trivial-degree pullback at these places. With the larger but fixed common generic ambient normalization the added limit is a correspondingly smaller positive constant, without affecting the genuine interactions already present in those channels.

This establishes that literal compatibility on inherited native grades, even with compatible diagrams across a **single tower**, fixed rank, fixed real data and bounded prices, does not imply all-prime tightness. It does not contradict either strict-pullback invariance or the fixed-finite-support theorem. The exact age criterion identifies the eventual fresh contribution in this example; no unbounded depths or auxiliary primes inserted into ordinary presentations are used.

**Verification.** The [exact checker](../../computations/nested_native_prime_escape.py) checks the actual marked integral order-graded matrices and restrictions before and after refinement, including the terminal and nonterminal active grades. For one explicit finite series it verifies the logarithmic cutoff using rational intervals rather than floats. The infinite construction follows from the inequalities above.

[Exact checker](../../computations/nested_native_prime_escape.py).

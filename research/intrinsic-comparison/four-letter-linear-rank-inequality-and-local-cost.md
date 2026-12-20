# A four-letter linear rank inequality and the cost of local lifts

**AP-006.12b.** There is an explicit linear inequality on thirteen arbitrary flags over a field of characteristic zero. It also holds for projections in any finite von Neumann algebra. On fixed chains of cuts it is a rational linear inequality in normalized ranks of single cuts and intersections of pairs. **49 cuts per flag** on the four-letter readings violate it with a uniform margin.

This gives a local obstruction even without prescribing the rational ranks. For any lift of a sufficiently accurate depth-$n$ diagram to a mixed-characteristic discrete valuation ring, some pair of cuts in a fixed list has at least $10^{-5}n$ layers of index per ambient rank. Over the integers the logarithmic costs add, with one pair detecting the mean bound across any finite collection of primes. We also obtain a lower bound on dimensions for direct local models which pass at depth one and at depth $n$.

## 1. The inequality

Use $S=\{t\in\{1,-1\}^3:t_1t_2t_3=1\}$. Take arbitrary flags $X_i,Y_{i,+},Y_{i,-}$ for $1\le i\le3$, and $U_t$ for $t\in S$, in one of the two settings above. Use the mixed moment $c$ of the two-flag rank law, $d$ its score distance and $\|F\|^2=c(F,F)$. Then
$$
\begin{aligned}
 \mathcal L={}&\sum_t\|U_t\|^2+10\sum_i\|X_i\|^2
                         +5\sum_{i,\sigma}\|Y_{i,\sigma}\|^2\\
   &+6\sum_{i<j}c(X_i,X_j)+6\sum_i c(Y_{i,+},Y_{i,-})\\
   &-8\sum_{i,\sigma}c(X_i,Y_{i,\sigma})
                     -2\sum_{t,i}c(U_t,Y_{i,t_i})\ \ge\ 0.             \tag{1}
\end{aligned}
$$
In particular there are no assumptions about opposite pairs, Gaussian laws, actions, integral volume or degrees in (1).

**Proof.** Let $T_i=Y_{i,+}*Y_{i,-}$, where $*$ adds scores on a two-flag splitting. Write
$$
  \beta_i=d(T_i,X_i),\qquad \alpha_{ij}=\|X_i*X_j\|.
$$
Take the simultaneous Hilbert vectors from [AP-006.11b §2](four-letter-characteristic-zero-obstruction.md#2-a-simultaneous-trace-bound) or [AP-006.12a](trace-balancing-and-the-original-flags.md) for the list of six $Y$ flags. The additional tests include the four $U$ flags. The sum vector of the list has norm $h$ equal to the supremum of $\sum c(Z,Y_{i,\sigma})$ for $\|Z\|\le1$. By superadditivity and the pairing bound there,
$$
 h\le\sum_i\beta_i+\tfrac12\sum_{i<j}\alpha_{ij},\qquad
                  h^2\le4\sum_i\beta_i^2+3\sum_{i<j}\alpha_{ij}^2 .
$$
For the first inequality replace each complementary sum by $X_i$ at cost $\beta_i$ and then use the three pairs. The second is weighted Cauchy–Schwarz with $3/4+3/12=1$.

The total squared norm of the four sums of vectors selected by $t$ is $h^2$ plus the sum of the three squared vector differences within pairs, by orthogonality of the sign columns. The latter terms are bounded above by the original squared distances. Pair with the four $U$ vectors and use twice the inner product bounded by the sum of the squared norms. This gives
$$
  2\sum_{t,i}c(U_t,Y_{i,t_i})\le
     \sum_t\|U_t\|^2+4\sum_i\beta_i^2+3\sum_{i<j}\alpha_{ij}^2
                                     +\sum_i d(Y_{i,+},Y_{i,-})^2.
$$
Now $c(X_i,T_i)\ge\sum_\sigma c(X_i,Y_{i,\sigma})$. Expanding gives (1).

## 2. A fixed rational rank test

Take the thirteen [signed four-letter scores](four-letter-characteristic-zero-obstruction.md#4-a-finite-rank-test-with-an-error-margin) after subtracting their full-score components. Standardize their separate Gaussian laws to variance one. In order $XX$ for distinct bits, $YY$ for a complementary pair, $XY$ for the same $i$, and $UY$ for an incident pair, their required correlations are
$$
       -1,\qquad -1/3,\qquad 1/\sqrt3,\qquad
       r=\frac{s}{4\sqrt{3q/8}},\qquad
       s=2-\tfrac34\log_2 3,\qquad q=s-s^2/2 .                         \tag{2}
$$
Only these 24 pairs enter. Take the 49 upper cuts on each flag at
$$
                           j/8,\qquad -24\le j\le24 .
$$
The required normalized ranks are the ordinary one- and two-variable Gaussian upper tails. For a test with given nested cuts, put the score $f$ equal to the midpoint on each interior interval and $\pm3$ on the two tails, using the cut convention at endpoints. Assign these bin scores with multipliers
$$
                  X: 1,\qquad Y:7/8,\qquad U:5/4 .
$$
All jumps are positive. Expanding upper cuts gives a rational linear test. Specifically for bottom scores $b,b'$ and jumps $a_i,a'_j$ on steps $P_i,Q_j$, use
$$
 c(F,G)=bb'+b'\sum_i a_i r(P_i)+b\sum_j a'_j r(Q_j)
                            +\sum_{i,j}a_i a'_j r(P_i\cap Q_j),       \tag{3}
$$
with $r$ here denoting normalized rank. Self-pairs use nesting. The constant term can equally be written as its coefficient times the rank of the full space.

**Margin.** On the target ranks $\mathcal L<-0.045$. On any array within $10^{-6}$ of each tested rank, using the nested self-pairs, $\mathcal L<-0.025$.

The [exact replay](../../computations/check_four_letter_linear_rank.py) checks the coefficients and margins. Here are bounds avoiding numerical integration. Write $Z$ for a standard normal, $\phi$ for its density and $v=\mathbb E f(Z)^2$. The squared approximation error is at most
$$
 \frac{(1/8)^2}{12}\big(1+2\phi(0)/8\big)+4\phi(3)/27
                                <e_0=0.00209 .
$$
For the interior intervals bound density by its supremum on each. The corresponding upper Riemann sum is at most the integral plus the mesh times total variation. On the tails use $\phi(3+w)\le\phi(3)\exp(-3w)$. In particular $v\ge(1-\sqrt{e_0})^2>0.91$. The squared coefficient of the linear term in the orthonormal Hermite expansion of $f/\sqrt v$ is at least $1-e_0$, since regression of $Z$ on $f(Z)$ has error at most $e_0$.

For a standard normal pair of correlation $\rho$, the pairing after this unit normalization is $\sum_{k\ \mathrm{odd}} a_k^2\rho^k$ for Hermite coefficients $a_k$. This follows by expanding the two exponential generating functions and passing in $L^2$. Oddness leaves only odd degrees. Thus for $\rho\ge0$ the pairing lies between $(1-e_0)\rho$ and $\rho$, with reversed bounds for negative $\rho$. At $-1$ it is exact.

Put $y=7/8,\ u=5/4$. In (1) group the terms as in the proof before expanding, using for $\beta_i^2$ its upper expression $\|T_i\|^2+\|X_i\|^2-2\sum_\sigma c(X_i,Y_{i,\sigma})$ in terms of pairs. Each such expression divided by $v$ is at most
$$
       b=1+2y^2-\tfrac23(1-e_0)y^2-4y(1-e_0)/\sqrt3<0.0054 .
$$
The $\alpha$ terms vanish. Consequently
$$
              \mathcal L/v \le 4u^2+8y^2+12 b-24uyr(1-e_0)<-0.053 ,
$$
using $r>0.47695$ and $1/\sqrt3>0.57735$. These are evaluations of a linear form on the target array. They do not presuppose realization by any flags. Finally the error coefficient per pairing in (3) is at most $8(3\cdot5/4)^2=112.5$, since the total jumps are twice the maximum absolute score. The sum of absolute coefficients in (1) is 172. This proves both margins.

## 3. Linear loss on every lift

Let $R$ be a discrete valuation ring of mixed characteristic with uniformizer $\pi$. Take thirteen chains of primitive submodules of $R^D$. At level $n$ use the actual reductions in $(R/\pi^n)^D$ and normalize length by $nD$. Suppose the single and pair ranks of §2 at this level have error at most $10^{-6}$. The chains can also be given first as direct summands at that finite depth. Each chain separately lifts to primitive submodules by choosing an adapted basis and lifting its invertible matrix.

For cuts $A,B$ in two chains let $J_n(A,B)$ be the sum of $\min(n,\nu)$ over the valuations $\nu$ of the **nonzero** Smith entries of the map $A\oplus B\to R^D$ by addition. Then
$$
     r_n(A_n\cap B_n)-r_{\rm gen}(A\cap B)
                               =J_n(A,B)/(nD).                        \tag{4}
$$
This is rank-nullity using the actual image of the sum in the depth ambient. In particular every discrepancy has the same sign. The single ranks are unchanged.

Apply (1) on the fraction field, and (3) at both levels. Write $\Delta(F,G)$ for the sum of $a_i a'_j J_n(P_i,Q_j)$ on that pair of flags, with the assigned jumps of §2. By (4) the positive cross terms of (1) can only increase at depth $n$. Thus the negative cross terms alone must pay at least
$$
       8\sum_{i,\sigma}\Delta(X_i,Y_{i,\sigma})+
       2\sum_{t,i}\Delta(U_t,Y_{i,t_i})\ >\ 0.025\, nD.                 \tag{5}
$$
The sum of the weights on the left is
$8\cdot6\cdot36\cdot(7/8)+2\cdot12\cdot36\cdot(5/4)(7/8)=2457$.
For **every** lift some one of the $18\cdot49^2$ indicated pairs therefore satisfies
$$
                      J_n(A,B)/D>10^{-5} n.                          \tag{6}
$$
In particular at least $10^{-5}D$ Smith entries have positive valuation. More generally, if $0<c<10^{-5}$, more than $(10^{-5}-c)D$ entries have valuation greater than $cn$, by counting the two parts of the sum.

For one set of integral flags over $\mathbf Z$, suppose the tests pass at depths $n_p$ for a finite set of primes. Multiply (5) by $\log p$ and add before taking an average over the same list. There is a **single pair** with
$$
           \frac1D\sum_p J_{p,n_p}(A,B)\log p
                                >10^{-5}\sum_p n_p\log p .
$$
The full saturation index dominates this truncated price. In particular no bounded arithmetic allowance even on this fixed list can coexist with these finite lifts at unbounded total depth. This deduction places no advance requirements on the rational pair table.

## 4. A dimension bound using two depths

Suppose now that the direct summand chains over $R/\pi^n$ pass the ranks of §2 with errors at most $10^{-8}$ both at $n$ and after reduction to level one. Let $p$ be the residue characteristic and $e=v_\pi(p)$. Then with an absolute constant,
$$
                     \log(2+(n/e)\log p)\ \ll\ D^2 .                 \tag{7}
$$
For the field case use $n=e=1$, including for extensions of $\mathbf F_p$.

Here is the algebraic proof. Set $m=\lceil n/2\rceil$. For each pair sum matrix let $r_0$ count unit Smith entries and $r_1$ count those of valuation below $m$. In this paragraph these are **integer** ranks. Then
$$
                  0\le r_1-r_0\le4\cdot10^{-8}D .
$$
Indeed the normalized image length at $n$ exceeds its value at level one by at most $2\cdot10^{-8}$ since the input ranks are unchanged. Each entry counted in the difference contributes more than $1/(2D)$ to this excess.

Use a separate $D$-square invertible matrix for each flag, with initial segments of the prescribed integer sizes giving all its steps. Require invertibility by a matrix inverse equation. For each pair sum matrix $B$ require
$$
                      LBH=I_{r_0},\qquad B=VW
$$
with new rectangular variables, the second factorization through $r_1$ columns. These are polynomial equations of degree at most three and coefficient sizes bounded independently of $D$. The numbers of variables and equations are both $O(D^2)$ since the list is fixed. They are solvable over the depth-$m$ ring by Smith form and reduction. They have no complex solution. Indeed over $\mathbf C$ all the image ranks would lie between the two bounds, and the resulting intersection ranks would differ from their targets by at most $5\cdot10^{-8}$, contrary to §2.

For clarity, the standard arithmetic Nullstellensatz used here is the fixed-degree consequence of Krick, Pardo and Sombra, *Sharp estimates for the arithmetic Nullstellensatz*, Duke Math. J. 109 (2001), Theorem 1. For bounded degree, bounded coefficient heights, $O(D^2)$ variables and $O(D^2)$ equations with empty complex zero set, their ideal over $\mathbf Z$ contains a nonzero integer $a$ with $\log |a|\le\exp(O(D^2))$. Evaluating at the solution modulo $\pi^m$ gives $e v_p(a)\ge m$, so $\log |a|\ge(m/e)\log p$. This proves (7). For a solution over a field of characteristic $p$, simply use $p\mid a$.

The lower bound grows slowly. It does not exclude arbitrary growth of dimension with the depth or characteristic. Nor does (6) preclude the use of unrelated local models with no bounded-price global lift. Neither argument rules out the abstract [system of equation weights](geometry-from-prime-power-tests.md).

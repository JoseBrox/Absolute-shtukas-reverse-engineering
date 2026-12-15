# CP105-P. A strict regularized counterexample on every convex quadrilateral

[Checkpoint](../../checkpoints/CP-105-star-saving-and-crossing-obstruction.md) · [Earlier square calculation](planar-and-completed-tests.md) · [Cost being tested](intrinsic-cut-cost.md)

**Answer to the lower-bound problem.** The proposed planar extension of CP103-C fails the product rule already for the two binary diagonal wires on the unit square. This is a strict exponential failure after regularization, over every field and at every precision of the integral model. It does not refute an external Euclidean spectral theorem. It refutes our proposed formula for such a theorem.

**Intellectual provenance.** The decisive input idea is Cristian Bulgaru, [*Rank Costs of the Tensor Swap and Its Secant Loci*, v2](https://hexagonmath.org/pdf/2612.00814v2), Section 12, especially equations (45)–(49). That preprint gives an integral bosonic sum across the two matrix cuts with exponent $\sqrt2$. We give a direct version on the symmetric-function coefficient lattice of [Chapter 65](../../manuscript/65-witt-frobenius.md). It uses opposite insertions and two fractional-linear substitutions to obtain the Cauchy kernel directly. No use of the stated asymptotic swap theorem or its lower bounds is needed. The consequences for the proposed weighted regularization and the obstruction for other rank bounds are derived here. This is a source-informed development. No priority claim is made.

## 1. Statement

Let $A,B,C,D$ be cyclic vertices of a strictly convex quadrilateral, $a_i$ the four singleton masses and $b,c$ the masses of $AB|CD,AD|BC$, respectively, using CP104-P's invariant line measure. Both are positive by strict separation of opposite edges. Write $a=\sum_i a_i$, $W=a+b+c$. On four copies of the alphabet of size $N$ put
$$
      T_N(i,j,k,l)=\delta_{ik}\delta_{jl}.
$$
Each individual wire has CP103-C regularized price its length times $\log N$, by the two-site calculation with ambient padding. Their product must therefore cost $(a+2b+2c)\log N$ if the product rule holds. For every $Q\ge2$ the actual regularization satisfies
$$
 W\log Q\ \le\ \mathcal P(T_Q)\
    \le \left(a+2\sqrt{b^2+c^2}\right)\log Q
    < (a+2b+2c)\log Q.                                           \tag{1}
$$
In particular on the unit square,
$$
        2\log Q\le\mathcal P(T_Q)
             \le (8-4\sqrt2)\log Q < 2\sqrt2\log Q.
$$
This resolves the requested **equality test** in the negative. The precise numerical infimum in the remaining interval is not determined.

**Lower bound.** For a field decomposition assign each summand to a cut with smallest rank, expanding it into that many rank-one terms across its cut. Fewer than $N$ terms are impossible. Choose a nonzero dual vector at $A$ annihilating the terms isolating $A$, and one at $C$ annihilating those isolating $C$, with their natural pairing nonzero. This is possible since the two dual subspaces have dimensions summing to more than $N$. After contraction the target on $BD$ has rank $N$ and every remaining term has rank at most one. This proves $\sum_j\min_C r_C(Z_j)\ge N$ (here $C$ indexes cuts). The weighted geometric mean dominates the minimum. At any positive precision reduce first modulo the uniformizer, discarding zero terms. All survivors have zero valuation and generator counts at least the reduced ranks. Apply to $N=Q^m$ and divide by $m$.

## 2. A two-insertion calculation over the integers

Use the polynomial ring $\Lambda=\mathbb Z[h_1,h_2,\ldots]$, $\deg h_i=i$, and the universal series $H(u)=1+\sum_{i\ge1}h_i u^i$. Write $\Lambda_n$ for its weight-$n$ piece of rank $p(n)$, the partition number. The monomials $h_\lambda$ form the integral basis. Put $p(j)=0$ for $j<0$. These are the complete symmetric functions with their usual Witt series. We use **linear operators on the finite weight pieces**, without claiming they are all Hopf homomorphisms.

For a finite variable list $t$ and sign $\varepsilon=\pm1$ define the operator
$$
 Y_\varepsilon(z,t)F=
  \left(\prod_i\frac{H(z+t_i)}{H(z)}\right)^\varepsilon
  \Psi_\varepsilon(z,t)F,\qquad
 \Psi_\varepsilon(z,t)H(u)
    =H(u)\prod_i\left(\frac{1-u/(z+t_i)}{1-u/z}\right)^\varepsilon .
$$
The second rule defines an algebra homomorphism by extraction in $u$ on the free generators. All inverse series have unit constant term in the expanding variables. At fixed auxiliary degrees and fixed input and output weights the entries are integral Laurent monomials or zero. More exactly the transition from weight $l$ to $k$ at total $t$-degree $r$ carries $z^{k-l-r}$. This follows by assigning $h_m$ weight $m$ and $z,t_i,u$ weight $-1$. Finiteness also follows directly since the substitution can only lower input weight and each creation term has nonnegative weight.

Consider $Y_-(z,t)Y_+(w,u)$ with the negative insertion on the left. When the substitution passes through the other multiplication factor it produces, writing $d=z-w$, the scalar
$$
 \prod_{i,j}
  \left(\frac{d(d+t_i-u_j)}{(d-u_j)(d+t_i)}\right)^{-1}
       =\prod_{i,j}\left(1+\frac{t_i u_j}{(d+t_i)(d-u_j)}\right)^{-1}.
$$
Indeed evaluate the quotient in the substitution at $w+u_j$ and at $w$, then divide. In the reverse order replacing $d$ by $-d$ and exchanging the two auxiliary lists gives the identical rational expression. The two substitutions commute since they multiply the generating series by scalar series. After both multiplication factors are placed on the left the remaining operator is the same in both orders.

These are identities of rational coefficients. To justify the expansions, on weight-$n$ input and output, at fixed auxiliary degrees before any change of variables, an intermediate weight $l$ in the first order contributes a fixed Laurent monomial times $(w/z)^l$. Thus each Laurent coefficient has finite content in the expansion at $w/z=0$. Reversing the order gives the expansion at $z/w=0$. After the scalar is removed, the two substitutions lower the input weight and the two creation factors restore at most $n$ units. The resulting normally ordered block is a finite Laurent polynomial in $z,w$ at each auxiliary coefficient. This explains why the interchange is legitimate without summing at $z=w$.

Now make the substitutions
$$
       t_i=-\frac{d x_i}{1+x_i},\qquad
       u_j=\frac{d y_j}{1+y_j}.
$$
Then $t_i/(d+t_i)=-x_i$ and $u_j/(d-u_j)=y_j$. The scalar is precisely $\prod_{i,j}(1-x_i y_j)^{-1}$. On fixed auxiliary degrees all substitution sums are finite. The only other denominators in $z,w$ are powers of the individual variables, so set $w=1$. At $z=1$ the normally ordered part is the identity since both lists are zero there. This evaluation is made **after** the pole cancellation.

Take $n$ variables per list, pad partitions with zeros and extract $x^\lambda y^\mu$ for partitions of $n$. On weight $n$ this gives a matrix of integral Laurent polynomials indexed by $\lambda,\mu$, each entry an endomorphism. Its value at one is $G_{\lambda\mu}$ times the identity, where
$$
 G_{\lambda\mu}=[x^\lambda y^\mu]\prod_{i,j}(1-x_i y_j)^{-1}.
$$
This matrix is unimodular. Indeed expanding first in $y$ gives $h_\mu(x)$, and extraction in $x$ gives its coordinates in the monomial symmetric basis. Both bases are integral bases in degree $n$ on $n$ variables (use the elementary symmetric generators and triangular inversion). Hence change one partition leg by $G^{-1}$ over $\mathbb Z$. Denote the resulting $z^s$-coefficient tensor by $X_s$, using legs in the order first partition, input, second partition, output.

## 3. Both integral rank factorizations

A term of pre-substitution auxiliary degrees $r,t$ in the two lists has $0\le r,t\le n$. The new factor $(z-1)^{r+t}$ has powers $z^h$, $0\le h\le r+t$. When the negative insertion is first applied to the input, the exponent is $s=l-n-r+h$ for intermediate weight $l$. Thus $l\le2n+s$. When it is last applied, the exponent is $s=n-l-r+h$ and $l\le2n-s$. With $r,t,h,l$ fixed the coefficients of the variable substitutions separate by the two lists and the binomial coefficient is an integer. In each order this is a matrix product through the free module $\Lambda_l$ on the corresponding cut. The basis change on the partition leg preserves both factorizations. Consequently, with $M_n=(n+1)^2(2n+1)$,
$$
 \sum_{s=-2n}^{2n}X_s=T_{p(n)},\quad
 r_{AB|CD}(X_s)\le M_n\,p(2n+s),\quad
 r_{AD|BC}(X_s)\le M_n\,p(2n-s).                              \tag{2}
$$
Here each $l$ is determined by $s,r,t,h$. Outside this range one order has no possible intermediate weight. In the two Laurent expansions one obtains the coefficients of the same Laurent polynomial, so both bounds apply to **the very same summands**. As the matrices factor integrally, (2) also bounds image generator counts at every local precision, by the submodule property over a principal local quotient. This avoids any dependence of the precision on $n$.

## 4. A strict gap under regularization

Choose the smallest $n$ with $p(n)\ge N$ and restrict paired legs to their first $N$ coordinates. Every singleton rank is at most $N$. Write $C_0=\pi\sqrt{2/3}$. The classical partition asymptotic $\log p(l)=C_0\sqrt l+O(\log(l+2))$ (or the elementary estimates of Bulgaru Section 12.5) gives $C_0\sqrt n=\log N+O(\log(n+2))$. For each term,
$$
 b\log r_{AB|CD}+c\log r_{AD|BC}
 \le C_0\left(b\sqrt{2n+s}+c\sqrt{2n-s}\right)+O(\log(n+2))
 \le 2\sqrt{b^2+c^2}\,\log N+O(\log(n+2)).
$$
The valuation penalty only decreases costs. The number of terms is at most $4n+1$, so the outer log-sum costs at most $W\log(4n+1)$ beyond this bound and $a\log N$. For $N=Q^m$ the combined error is $O(\log(m+1))$. This proves (1).

## 5. A restriction on any replacement

Suppose a functional is monotone, additive on products, has the desired pair prices and the full block rule, so that a sum of $k$ tensors costs at most their maximum plus $W\log k$ by folding the blocks. It cannot be bounded on arbitrary inputs by **any coordinatewise nondecreasing function of just the six planar ranks that is exact on products of unweighted pair labels**, even up to $o(\log N)$ on these inputs.

Here is a direct proof. At $s/n=z\in[-2,2]$ put $x=\sqrt{2+z}$ and $y=\sqrt{2-z}$. Thus $x+y\ge2$, $x,y\le2$. Build a product with each diagonal carrying exponent $t=(x+y)/2-1$, each edge $AB,CD$ carrying $h=1-x/2$, and each edge $AD,BC$ carrying $v=1-y/2$. Exponent $e$ means an alphabet of size $\lceil N^e\rceil$. The singleton log ranks divided by $\log N$ are one up to rounding. On the two adjacent cuts they are $2(t+v)=x$ and $2(t+h)=y$ up to rounding. Pad the alphabets by factors polynomial in $n+2$ to dominate the rank bounds (2) including every subleading factor. The product price by hypothesis is at most
$$
             (a+bx+cy)\log N+O(\log(n+2)).
$$
A monotone exact upper envelope in these ranks would bound the price of $X_s$ by this number to lower order. Taking the maximum and folding (2) contradicts the required price of $T_N$ by the strict gap in (1). The uniform little-oh qualification means an error sublinear in $\log N$ along every such sequence of inputs. This test already applies over a field with trivial valuation. It does not rule out using other invariants, the nonplanar flattening, or information on how the image subspaces are situated.

**Implication for the foundation.** The same coefficient lattice that provided exact recovery on stars exhibits why scalar cut ranks on the plane are insufficient. Retain the Witt laws and the star calculation. Withdraw the six-rank regularization as a universal candidate. An independent construction of the correct square functional for arbitrary tensors is still missing.

## 6. Exact elimination of the singleton prices under regularization

There is a converse reduction as well. It identifies exactly what is unknown in (1). For a nonzero summand $Z$ put
$$
 u(Z)=\prod_i r_i(Z)^{a_i/a},\qquad
 v(Z)=(r(Z)^b s(Z)^c\exp(-\lambda\,\nu(Z)))^{1/(b+c)},\qquad
 \theta=(b+c)/W ,
$$
where $r,s$ are the two adjacent planar ranks, $\nu$ is the nonnegative minimum entry valuation in CP103-C units (zero over a field), and $r_i$ are singleton ranks. Here $a>0$, $0<\theta<1$. Write
$$
 D_k(N)=\inf_{T_N=\sum Z}\sum v(Z),\qquad
 F_k(N)=\inf_{T_N=\sum Z}\sum u(Z)^{1-\theta}v(Z)^\theta .
$$
Thus the full cost is $W\log F_k(N)$. For a field with $b=c$, $D$ is exactly the two-rank cost of Bulgaru Theorem 1.1. In general it is the asymmetric, possibly valued two-rank problem. The parameter $\lambda$ is unchanged in the numerator. For all $N\ge2$,
$$
 c_0 N^{1-\theta}D_k(N)^\theta
 \le F_k(N)\le
 C_0' (1+\log N)^{2(1-\theta)} N^{1-\theta}D_k(N)^\theta .             \tag{3}
$$
The positive constants are independent of $k$ at a fixed place and scale. For a field or trivial valuation the power $2(1-\theta)$ can be replaced by $1-\theta$.

**Lower bound.** Both costs are monotone in $N$ and submultiplicative under multiplication of alphabet sizes by restriction and tensoring. In particular with $M=\lceil N/2\rceil$, $D_k(N)\le4D_k(M)$ by using one term on two letters. The argument of Section 1 with just the two cuts gives $D_k(M)\ge M$. Put $L=D_k(M)/N$. In any decomposition of full unlogged cost $S$, the terms with $v>Lu$ have sum of $u$ at most $S/L^\theta$. If $S\ge NL^\theta/2$ we are done. Otherwise this sum is less than $N/2$.

Assign each such term to its least singleton rank, at most its $u$. At each vertex annihilate all the assigned terms by a common quotient of that leg losing at most the sum of those ranks. Over a local principal quotient the summed image is contained in a free summand of that size by Smith form, so this is a split quotient as well. The two diagonal identity tensors after projection each have residue rank at least $M$, since a quotient of codimension loss $d$ decreases matrix rank by at most $d$. Both can be restricted further to $M$-letter identities using unit minors. This leaves an exact $T_M$ from only the remaining terms, with $v$ nonincreasing under the restrictions. Since on those terms $v\le L^{1-\theta} u^{1-\theta}v^\theta$, we obtain
$$
                   D_k(M)\le L^{1-\theta}S,\qquad S\ge NL^\theta ,
$$
a contradiction. This proves the lower bound with $c_0=4^{-\theta}/2$.

**Upper bound.** Start with a two-rank decomposition. Group summands by the dyadic range of $r/s$ and by the integer part of $\lambda\nu/(b+c)$. First collect everything with $\lambda\nu/(b+c)\ge 2\log N$ into a single extra sum, which has $v\le1$ if nonzero. There are $O((1+\log N)^2)$ groups since $1\le r,s\le N^2$. Over a field only the ratio ranges are needed. Replace each group by its sum, deleting zeros. Its two ranks are at most the respective sums and its valuation at least the minimum. On a group with $R\le r/s<2R$, each geometric mean is at least $R^{b/(b+c)}s$ while the mean of the sums is at most $(2R)^{b/(b+c)}\sum s$. The valuation factors differ by at most $e$. Thus the total grouped $v$ is at most $2e$ times the original total plus one. For each new term $u\le N$. Concavity of $x^\theta$ now gives the upper estimate, since $D_k(N)\ge N$.

**Exact consequence.** Write $D_*(N)=\sup_k D_k(N)$ in the integral problem, or simply $D(N)$ over a field. The exponent
$$
                  \delta=\lim_{N\to\infty}\frac{\log D_*(N)}{\log N}
                         =\inf_{n\ge2}\frac{\log D_*(n)}{\log n}
$$
exists. Indeed compare $N$ with $n^{\lceil\log_n N\rceil}$ by monotonicity and submultiplicativity. Taking the supremum in (3) and then powers gives
$$
             \boxed{\mathcal P(T_Q)=\big(a+(b+c)\delta\big)\log Q}.
$$
The same conclusion holds at each fixed precision with its own exponent. In particular the unknown square constant is **exactly** the unknown asymptotic symmetric two-rank exponent up to this affine change. Equation (2) gives $\delta\le 2\sqrt{b^2+c^2}/(b+c)$. In the symmetric case the [uniform lower bound, Bulgaru Theorem 1.1](https://hexagonmath.org/pdf/2612.00814v2#page=1) gives $D_k(N)\gg N\log N$ by residue reduction, hence $F_k(N)\gg N(\log N)^\theta$. This last finite-size refinement uses the cited lower theorem as an external input. The strict regularized gap and (3) do not require it.

## 7. A finite certificate on binary wires

At $n=10000$ take $N=2^{353}\le p(n)$ in (2). The [exact check](../../computations/CP-105/check.py) computes $p$ through $4n$ by the pentagonal recurrence, with a second coin-change calculation through 200. It verifies
$$
          (4n+1)^5 M_n^2\max_{|s|\le2n}p(2n+s)p(2n-s)< N^4 .
$$
For the unit square $b=c=\sqrt2-1>2/5$, $W=2$. Thus $(4n+1)^2$ times the $b$th power of $M_n^2\max_s p(2n+s)p(2n-s)/N^4$ is less than one. By (2) this gives a strict loss on the 353rd power even before taking the limit. The calculation checks the size inequality, without materializing matrices of size $N$. Separately the code expands the two insertion orders over the integers at weights 1 through 3. It compares all Laurent coefficients within the predicted support and checks the value at one against a direct contingency-table count, including unimodularity.

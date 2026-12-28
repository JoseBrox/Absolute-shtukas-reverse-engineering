# Exact positional counts in genuine tensor-power bases

A strengthening of [Persistent’s AP-007.34g Theorem 7](../print/maximal-minors-and-the-mixed-determinant.tex#L616-L681). Here work with one full row-rank complex matrix \(B\) of rank \(m>0\). This is a real determinant result on actual matrix columns, not a prime-cap or presentation-independence claim.

Let \(N=m^{n-1},\,M=mN\), let \(P_B\) be the column basis polytope, and write \(Z_B(x)=\sum_J|\det B_J|^2 x^J\). For each position \(j\) prescribe an integer count vector \(c_j\). With \(c_j(I)\) the counts of letters in position \(j\) among the distinct word columns \(I\) of a maximal minor, there is the **exact count-table identity**
\[
 \sum_{I:\ c_j(I)=c_j\ \forall j}|\det(B^{\otimes n})_I|^2
       =\prod_{j=1}^n [x^{c_j}]Z_B(x)^N.                              \tag{1}
\]
In particular a genuine basis exists exactly when every \(c_j\in NP_B\); the choices of these integer count vectors need not agree across positions. There is such a basis with squared determinant at least
\[
 \frac{M!\prod_j[x^{c_j}]Z_B(x)^N}
      {\prod_j {M\choose c_j}}.                                      \tag{2}
\]
Every such basis has twice its log determinant at most \(N\sum_j R_\infty(B,c_j/N)\), in the paper’s notation.

For (1) apply Cauchy–Binet with tensor-word weights \(x_w=\prod_j x_{j,w_j}\). The generating matrix is the Kronecker product of the \(B\operatorname{diag}(x_j)B^*\). Its determinant is \(\prod_j Z_B(x_j)^N\). Extract all positional coefficients at once. For feasibility, membership in \(NP_B\) means that \(c_i\) parallel copies of the \(i\)-th matroid element satisfy the subset rank conditions of [Edmonds's matroid partition theorem](https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn1-2p67_A1b.pdf), Theorem 1. Partition them into \(N\) independent sets. Total mass \(mN\) forces bases; their multiplicities give a positive coefficient. Necessity also follows directly: a subset of letters \(S\) in position \(j\) confines those word columns to a space of dimension \(N\,\operatorname{rank} B_S\). For (2), each set of distinct words has \(M!\) orderings; all arrays of letters with the specified positional counts number \(\prod_j{M\choose c_j}\), even allowing repetitions. The upper bound is Hadamard with the product of the independently chosen positive Hermitian matrices in the dual formula for \(R_\infty\).

Furthermore the determinant-squared law **conditioned** on a feasible exact count table still has word inclusion probabilities \(\prod_j c_{j,w_j}/N\). At separated positive weights, the polynomial marked by inclusion of a fixed word has the factors \(Z_B(x_j)^N(Q_j)_{w_jw_j}\), where \(Q_j\) is the weighted row-space projection of \(B\). The projection diagonal is \(x_i\partial_i\log Z_B\). Thus the marked factor is \(x_i\partial_i Z_B(x_j)^N/N\), which multiplies the coefficient of \(c_j\) by \(c_{j,i}/N\). The conditional law statement is not the assertion that one basis has fractional word inclusion probabilities.

For a quantitative bound let \(s\) be the number of scalar bases, \(\Omega\) the oscillation of their log squared determinants, and \(N\ge s\). Define
\[
 D_B(N)=s\log(N+1)+(s-1)(\Omega+\log(eN)).
\]
There is a genuine exact-table basis with twice log determinant divided by \(nN\) at least
\[
 \frac1n\sum_j R_\infty(B,c_j/N)-\frac mn-\frac{D_B(N)}N.             \tag{3}
\]
Indeed for each position, round an optimal \(C_2\) basis law down to multiples of \(1/N\). The residual vector belongs integrally to \(hP_B\) for \(h\le s-1\); the same partition step fills it exactly. Total variation is at most \((s-1)/N\). The energy loss is at most that fraction times \(\Omega\), the entropy loss is at most \((s-1)\log(eN)/N\), and the multinomial type count loses at most \(s\log(N+1)\) after scaling. This gives the lower coefficient bound \(N C_2(B,c_j/N)-D_B(N)\) in logarithms. In (2) use \(\log M!\ge M\log M-M\) and \(\log {M\choose c_j}\le N X(c_j/N)+M\log m\), with \(X(a)=-\sum_i a_i\log a_i\). If starting from arbitrary real common marginals, instead round an optimal scalar basis law to \(N\) atoms; this gives \(O_B(1/N)\) positional frequency error and the corresponding \(O_B(\log(N+1)/N)\) term in addition to \(m/n\).

**Exact controls.** For \(B\) with columns \((1,0),(0,1),(1,1),(2,2),(2,-3)\), \(n=2\), independent integer enumeration gives 6,497 bases among 12,650 maximal sets and verifies (1) on 3,475 count tables. The table \(c_1=(1,1,1,1,0),\,c_2=(1,1,1,0,1)\) gives 24 actual bases and squared sum \(16\cdot76=1216\), maximum squared minor 100. No such basis is Cartesian, and all 24 minors are even. A separate exact quadratic-field control uses \(B=(e_1,e_2,e_1+e_2,(2+\sqrt3,2))\), \(n=2\), both count vectors all ones. The two embeddings have disjoint maximizing permutation bases; their separate maxima of squared magnitudes are \(64+32\sqrt3\) and \(57-24\sqrt3\). The largest common product is 1521, strictly below their product \(1344+288\sqrt3\). Thus the theorem does not supply a prime-unit minor or a common finite maximum at several embeddings.

## Two-word probabilities and a fixed-count obstruction

Let \(I\) have the determinant-squared law conditional on a feasible exact
table and write \(X_u=\mathbf 1_{u\in I}\). For distinct words \(u,v\) and
\(N\ge2\), there is an exact formula
\[
  \mathbb P(X_u=X_v=1\mid(c_j)_j)
   =\prod_j\alpha_j-\prod_j(\alpha_j-\delta_j).
\]
In coordinate \(j\), take \(N\) ordered scalar bases weighted by the
product of their squared determinants and conditioned on total \(c_j\).
Here \(\alpha_j\) is the joint probability of \(u_j\) in basis 1 and
\(v_j\) in basis 2. For distinct letters, \(\delta_j\) is the probability
that both occur in basis 1; set \(\delta_j=0\) for equal letters.
Exchangeability gives \(N(N-1)\alpha_j+N\delta_j
=c_{j,u_j}(c_{j,v_j}-\mathbf 1_{u_j=v_j})\).

For proof, weight the scalar columns by the square roots of positive
variables and let \(Q_j\) be the Hermitian projection onto the weighted
row space in coordinate \(j\). Differentiating the determinant in two
distinct word weights gives the two-row principal minor of
\(\bigotimes_jQ_j\) times the unmarked partition function. It is the
difference of the product of \((Q_j)_{ii}(Q_j)_{kk}\) and the product
of \(\lvert(Q_j)_{ik}\rvert^2\), where \(i=u_j,k=v_j\).
Multiplying the first scalar factor by \(Z_B^N\) marks two ordered
replicas; its coefficient divided by \([x^{c_j}]Z_B^N\) is \(\alpha_j\).
The difference of the two scalar factors marks two distinct columns in
one replica, hence has normalized coefficient \(\delta_j\), including
zero for equal letters. The other coordinates use disjoint variables,
so coefficient extraction gives the stated formula without any claim
of independence of word indicators.

**No nondeterministic fixed-table law is pairwise negatively correlated.**
This is independent of the determinant weights. For \(n\ge2\) and any
word \(u\), put \(V=\operatorname{Var}(X_u)\) and
\(C_v=\operatorname{Cov}(X_u,X_v)\) for \(v\ne u\).
Fixed cardinality gives \(\sum_{v\ne u} C_v=-V\).
If \(h(u,v)\) is Hamming distance, then
\(\sum_vh(u,v)X_v=\sum_j(M-c_{j,u_j})\) is fixed. Thus the
\(h\)-weighted positive and negative covariance masses are equal.
As \(1\le h(u,v)\le n\) for \(v\ne u\), the positive mass \(P\) obeys
\(nP\ge V+P\), or \(P\ge V/(n-1)\). A law with all covariances
nonpositive must have \(V=0\) for every \(u\), hence is a point mass.
At \(n=1\) the table already determines the set.

For sharpness at \(n=2\), use \(B=(e_1,e_2,e_1+e_2)\) with letters
\(0,1,2\), and prescribe \((2,2,0),(2,1,1)\). Exactly two word sets
have nonzero determinant:
\(\{00,01,10,12\}\) and \(\{00,02,10,11\}\), each with squared
determinant 1. Words \(01,12\) have marginal probability \(1/2\) and
joint probability \(1/2\), giving covariance \(1/4\). The other positive
pair is \(02,11\); the bound is attained for each nondeterministic word.
In particular, the product formula for one-word marginals cannot be
promoted to negative dependence for selecting several words from a
fixed exact table. It says nothing about unconditional determinantal
laws, joint prime survival, or a native marked comparison.

The pair coefficient was independently checked, including all 36
unordered pairs of the nine available words in the sharpness example.

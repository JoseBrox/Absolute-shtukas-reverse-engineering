# The determinant line at fixed column multiplicities

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bd90581dd83a5c7d11d20a79aa7e3cbca9e36d71/research/foundations-rebuild/the-determinant-line-at-fixed-column-multiplicities.md).*

**AP-007.13a.** Start with a full-rank system of linear equations over a number field and prescribe how often each input is to be used in a basis. Before giving the inputs any measured labels, this determines an arithmetic line. It comes from powers of the determinant, restricted to those multiplicities, with the **primitive** integral structure. Its norm at infinity is determined by the finite word equality pairing and a limit with explicit error. The line has exact product and change-of-field laws.

We prove three features useful for the [starting volumes](prime-volumes-on-the-full-word-space.md#1-scalar-comparison).

* There is a simultaneous change of input and output lattices that makes the prescribed multiplicities feasible after reduction at **every** finite place. No principal ideal hypothesis or field extension is needed.
* The determinant bound there, optimized over all positive column prices, is precisely the sum of a content term at finite places and the height of this primitive line.
* The height is at least half the largest entropy of any distribution of bases with the prescribed marginals. Equality has an algebraic test on the active configuration. Over the rationals it is equivalent to admitting a totally unimodular representative there.

The ingredients include the Plücker embedding, weighted configurations, valuated basis exchange, the capacity of a real stable polynomial and adelic line metrics. We give the arguments to specify the integral objects and the normalizations. This note uses no geometric or prime prices.

## 1. Data

Use a number field $K$, its ring of integers $\mathcal O$, and a full row rank $m$ by $n$ matrix $B$ over $K$. Write $\mathcal B$ for the sets $I$ of $m$ columns with nonzero minor $d_I$, using the given order within each set. Write $e_I$ for the indicator vector, and put
$$
     P_B=\operatorname{conv}\{e_I:I\in\mathcal B\},\qquad
     \mathcal M(a)=\{\pi\text{ a probability on }\mathcal B:
                              \sum_I\pi_I e_I=a\}.
$$
The weights $a\in P_B$ are real and sum to $m$. Use rational weights for the actual line. Write $v_{\mathfrak p}$ for the integer-valued valuation at a prime ideal, and define
$$
 \begin{split}
 c_{\mathfrak p}(B,a)&=\min_{\pi\in\mathcal M(a)}
                             \sum_I\pi_I v_{\mathfrak p}(d_I),\\
 \Theta_\sigma(B,a)&=\frac12\inf_{x\in\mathbf R^n}
     \left[\log\det\big(\sigma B\operatorname{diag}(e^{x_i})(\sigma B)^*\big)
                                                    -a\cdot x\right].
 \end{split}                                                         \tag{1}
$$

Here $\sigma$ runs over all embeddings in $\mathbf C$, counting both members of a conjugate pair. Set
$$
      h(B,a)=\frac{1}{[K:\mathbf Q]}
         \left(\sum_\sigma\Theta_\sigma(B,a)
                 -\sum_{\mathfrak p}c_{\mathfrak p}(B,a)
                                             \log N\mathfrak p\right). \tag{2}
$$
Only primes appearing in nonzero minors can contribute to the second sum. These definitions are also meaningful for rank zero by the empty determinant convention.

For $T\in\mathrm{GL}_m(K)$ and nonzero column scalings $s_i$, replacing $B$ by $TB\operatorname{diag}(s_i)$ adds
$$
    v_{\mathfrak p}(\det T)+\sum_i a_i v_{\mathfrak p}(s_i)
$$
to the finite quantity, and the same expression with $\log|\sigma(\cdot)|$ at infinity. This follows by scaling the minors and translating $x$. Thus $h$ is invariant by the product formula. Scalar extension also preserves $h$ since the finite quantities multiply by ramification indices and the norms of primes supply the residue degrees.

## 2. Simultaneous integral modification

For every finite place there are integers $k_i$ such that
$$
 c_{\mathfrak p}(B,a)=
      \min_{I\in\mathcal B}\left(v_{\mathfrak p}(d_I)+\sum_{i\in I}k_i\right)
                                                          -a\cdot k.  \tag{3}
$$
The minimizing bases on the right have $a$ in their convex hull of indicators. To prove this, use finite linear programming duality in the first equation of (1). It gives real $k_i$ with the asserted properties. Round all $k_i$ down. To see that no old minimizer is lost it suffices to check single exchanges out of it. The comparison for an exchange uses an integer difference of valuations and the difference of two of the $k_i$. The weak inequality is preserved by simultaneous rounding down.

Here is why local minimality suffices. For a fixed basis $I$, left-normalize the original matrix by its $I$-columns. Each nonzero entry in row $i\in I$ of an outside column $j$ has valuation $v(d_{I-i+j})-v(d_I)$. With the shifts included, local minimality says these valuations plus $k_j-k_i$ are nonnegative. Every nonzero permutation term of any minor then has nonnegative shifted valuation, so the ultrametric inequality gives global minimality. Rounding retains all old minimizing bases, including the support of an optimal $\pi$, proving (3). Where all valuations vanish choose $k=0$.

Put $L_i=\prod_{\mathfrak p}\mathfrak p^{k_{\mathfrak p,i}}$ and $M=\sum_i B_i L_i\subset K^m$. These are projective $\mathcal O$-modules, with $B_i$ denoting a column. Use the actual image in
$$
                        \bigoplus_i L_i\longrightarrow M .
$$
Locally choose generators of the $L_i$ and a basis of $M$. The determinant index of $M$ in the reference coordinates is the minimum in (3), since the top wedge of an image is generated by the maximal minors. Thus the bases with nonzero determinant after reduction are exactly those minimizing (3). In particular $a$ is feasible on the reduced configuration. This simultaneous modification of the integral relation works even for irrational $a$.

Suppose now that $N\ge1$ and $Na$ is integral. Form
$$
            w_{N,a}=
             \sum_{\substack{I_1,\ldots,I_N\in\mathcal B\\
                            e_{I_1}+\cdots+e_{I_N}=Na}}
               \left(\prod_{\nu=1}^N d_{I_\nu}\right)
                    [I_1,\ldots,I_N] .                              \tag{4}
$$
This is the indicated weight component of the $N$th tensor power of the row wedge. Use the word lattice on the ordered sequences of subsets. Then $w_{N,a}\ne0$ and its coefficient content has valuation **exactly** $N c_{\mathfrak p}(B,a)$ at each prime.

For the proof use the reduced columns at that particular prime. Take $Na_i$ requests for column $i$, each of which can be assigned its copy in any one of $N$ independent row spaces. Every subfamily of requests has at least its cardinality as dimension of the span of its available choices. For the set $S$ of involved labels this follows from $\sum_{i\in S}a_i\le\operatorname{rk}(\bar B_S)$ using a feasible distribution of reduced bases. Here $\bar B$ is the reduced map in the modified lattices. The span of the choices has dimension $N\operatorname{rk}(\bar B_S)$.

The dimension condition gives independent representatives by [Rado's linear form of Hall's theorem](https://doi.org/10.1093/qmath/os-13.1.83). If a nonempty proper subfamily is tight, solve it by induction and solve the rest modulo its span. Otherwise choose a nonzero representative of one request and quotient by it. The strict inequalities protect all remaining requests, including when there was only one to start. Thus all $Nm$ choices are independent and each copy gives a reduced basis. Their original determinants attain the lower bound $Nc_{\mathfrak p}$ by (3). Attaining words at different primes may differ.

## 3. The archimedean norm with finite error

Fix an embedding and abbreviate $\sigma B$ by $B$. By Cauchy–Binet,
$$
          P(z)=\det(B\operatorname{diag}(z)B^*)
                         =\sum_{I\in\mathcal B}|d_I|^2 z^{e_I}.
$$
With the word equality pairing of [AP-007.12a](integral-relations-and-their-determinant-lines.md) extended to the Hermitian pairing, $\|w_{N,a}\|^2=[z^{Na}]P^N$. Put
$$
     \gamma(N,k)=\binom Nk(k/N)^k(1-k/N)^{N-k}
$$
including endpoint value 1. We claim
$$
    \boxed{\quad
     e^{2N\Theta_\sigma(B,a)}\prod_i\gamma(N,Na_i)
          \le\|\sigma w_{N,a}\|^2
          \le e^{2N\Theta_\sigma(B,a)} .
    \quad}                                                          \tag{5}
$$
Each factor is at least $1/(N+1)$, since $k$ is a mode of this binomial law by the ratio of adjacent probabilities. The upper bound follows by retaining one monomial at arbitrary positive weights.

Here is a coefficient proof of the lower bound. If a nonzero polynomial $p$ of degree at most $N$ has nonnegative coefficients and only real nonpositive roots, then
$$
              [z^k]p\ \ge\ \gamma(N,k)\inf_{z>0} p(z)/z^k .         \tag{6}
$$
Outside the range of its support the infimum is zero. At an endpoint it equals the coefficient by a limit. Otherwise choose a scale so that $zp'(z)/p(z)=k$, by continuity and the endpoint slopes. The normalized polynomial $p(zu)/p(z)$ is the generating function of a sum of $N$ Bernoulli variables whose expectations sum to $k$, padding by deterministic zeros as needed. Its probability at $k$ is at least $\gamma(N,k)$. Indeed minimize this probability with fixed sum of parameters, and among minimizers use the fewest parameters strictly between zero and one. For two fractional parameters of fixed sum the probability is affine in their product, by conditioning on the others. If the two parameters differ one can improve the value or move to the boundary without cost. Thus all fractional parameters agree. The probability is now $\gamma(M,l)$ where deterministic successes and failures have been removed, or 1 for a deterministic sum. Adding back either a deterministic failure or success to the counts can only lower this binomial quantity. For a success the ratio is $(1+1/l)^l/(1+1/M)^M\le1$ with the natural endpoint convention, and a failure follows by symmetry. This proves (6).

The polynomial $P^N$ is stable, meaning nonvanishing if all variables are in the open upper half-plane. Indeed the matrix has positive definite imaginary part there. Coefficient extraction in any variable preserves stability or gives zero. For completeness, specialization to a real constant follows by a limit from above and Hurwitz's theorem. For differentiation in one variable the leading coefficient as a polynomial of the other variables is stable by sending that variable to $i\infty$ after dividing by its leading power. Thus in the remaining upper half-planes the degree does not drop. The one-variable roots and Gauss–Lucas give stability of the derivative if the degree was positive. The limit argument in several variables follows by restricting to small complex lines through any putative zero of a nonzero limit. Now extract coefficients by differentiation and specialization.

In each extraction the degree in that variable is at most $N$, and after fixing other variables to positive real numbers all remaining univariate roots are real nonpositive by stability, reality and nonnegativity. Apply (6) at each step and take the infimum in the remaining positive variables with their prescribed powers. This gives (5) without any interior assumption.

## 4. A line with exact transitions and products

For rational $a$ take the intersection of the rational line $K w_{N,a}$ with the word lattice over $\mathcal O$. This is a projective line module, with the primitive lattice at every finite place. Give it at infinity the limiting norm
$$
                       \|\sigma w_{N,a}\|_{\lim}
                               =\exp(N\Theta_\sigma(B,a)).           \tag{7}
$$
This prescription is intrinsic to the word powers. Indeed it is the limit of $\|\sigma w_{kN,a}\|^{1/k}$ by (5), using repeated concatenation as the identification of the rational lines. At two admissible orders $N,M$, project the word of order $N+M$ to the part with the prescribed count in the first $N$ positions and split the sequence. This sends $w_{N+M,a}$ to $w_{N,a}\otimes w_{M,a}$. By §2 it is an integral isomorphism of the lines, and by (7) an isometry at infinity. These transitions are associative. In the original finite word norms the projection is contractive and (5) bounds the discrepancy.

The normalized Arakelov degree of this line is $-Nh(B,a)$, using a rational section with finite valuations counted positively and log norms negatively. Thus (2) is the height per copy of an integral determinant line. In particular it is nonnegative, also seen by the product formula applied to any nonzero word coefficient in (4).

**Independent product.** For another system $C$ of rank $k$ with weights $b$, use the Kronecker columns and weights $(a_i b_j)_{ij}$. For each of $c_{\mathfrak p}$, $\Theta_\sigma$ and $h$ one has
$$
      D(B\otimes C,a\otimes b)=kD(B,a)+mD(C,b).                      \tag{8}
$$
In fact the line in (7) for the product at any common admissible order identifies isometrically with the tensor product of the $k$th and $m$th powers of the respective lines, by sending the displayed generator to the indicated product of generators.

To see feasibility, take independent random bases of the two systems with the given weights. Their Cartesian product is a basis with the required marginals. At a finite prime use the modified lattices in §2 for both. Products of reduced bases remain bases over the residue field, so the resulting integral matrices have $c_{\mathfrak p}=0$ separately and on their product. Undoing the local basis changes and scalings gives (8) by §1.

At infinity we use the elementary formula
$$
         \Theta_\sigma(B,a)=\max_{\pi\in\mathcal M(a)}
          \left(\tfrac12\operatorname{Ent}(\pi)
                           +\sum_I\pi_I\log|\sigma d_I|\right).      \tag{9}
$$
Here entropy uses natural logarithms. Indeed the right side is a concave upper semicontinuous function on $P_B$, by compactness, and its maximum after adding $a\cdot x/2$ is $\tfrac12\log P(e^x)$ by the finite entropy identity. Closed concave duality gives (9). It is continuous on the whole polytope. To check the lower limit at a boundary point, any approaching point is a convex combination of that point with a further point on the same ray in the polytope, with weight on the latter tending to zero. This uses the finite list of facets and their positive slacks at the fixed point for the nonincident ones. Now use concavity and boundedness. The same argument with signs changed gives continuity of $c_{\mathfrak p}$ by its minimum formula.

In the relative interior choose $x$ attaining the infimum in (1), by a supporting affine function in (9). The stationarity condition is that the diagonal of
$$
          Z^*(ZZ^*)^{-1}Z,\qquad Z=(\sigma B)\operatorname{diag}(e^{x_i/2})
$$
is $a$, by differentiating the determinant. With an analogous $y$ for $C$ use weights $x_i+y_j$. The two projections tensor, giving the required diagonal $a\otimes b$ for all the product columns. Hence this is a global minimum by convexity, even allowing arbitrary non-product variations of the weights. Taking the determinant gives (8) and continuity handles all faces. Formula (8) for the individual places proves the line assertion and makes it compatible with all the transitions.

## 5. The smallest possible height

The product formula applied separately to each nonzero minor in (9) yields
$$
                  h(B,a)\ \ge\ \tfrac12\max_{\pi\in\mathcal M(a)}
                                                    \operatorname{Ent}(\pi). \tag{10}
$$
This compares the height to the entropy of **bases**, including their dependencies.

There is an exact equality criterion. Keep the bases on the smallest face of $P_B$ containing $a$. They are realized by a matrix $B_0$ over $K$ with their original maximal minors up to a common scalar and all other minors of size $m$ zero. To construct it expose that face by a minimizing integral weight vector and multiply columns by the corresponding powers of a parameter. Left-normalize by a minimizing basis. Single exchanges show that all entries then have nonnegative powers, and specialization at zero retains precisely the desired ratios of maximal minors. Every feasible probability is supported on this face, so (1)–(2) are unchanged.

**Criterion.** Equality holds in (10) if and only if $B_0$ can be transformed by an invertible row operation and individual nonzero column scalings over $K$ into a matrix in which **every nonzero square minor of every size is a root of unity**. Over $\mathbf Q$ these are exactly totally unimodular representatives.

Indeed the entropy maximizer on the active face is strictly positive on all its bases. There is a feasible distribution of full support by relative interiority, and mixing a little of it into a distribution with zeros gains entropy of order $-\epsilon\log\epsilon$. For equality in (10), this same distribution must minimize every finite linear objective and maximize every archimedean objective in (9). In particular at every finite place $v(d_I)$ is affine in $e_I$ on the active bases, by vanishing against all infinitesimal variations of zero mass and zero marginals. The same holds for $\log|\sigma d_I|$ at every embedding, since the entropy term alone is stationary on these variations. Conversely this affinity suffices.

Normalize an active basis to the identity, writing the remaining columns as $Y$. At each place the logarithmic sizes of all nonzero $Y_{ij}$ are of the form $w_j-w_i$ by single exchange, using valuation for finite size here. On the bipartite graph of nonzero entries choose a spanning forest and rescale rows and columns over $K$ so the forest entries are one, keeping the identity columns by compensating scalings. This is possible successively from a root of each tree. The affinity persists, and now the $w$'s are constant on each component, separately at every place. For any nonzero square minor of $Y$, choose a nonzero permutation term. Its columns and rows match within components. The minor up to sign is the maximal minor exchanging exactly those rows for those columns. Its valuation or log absolute value must therefore be zero at every place by affinity. The same holds with identity columns included by expansion. Such an element is a root of unity: it is an algebraic integer with all conjugates of absolute value one, and its powers have monic minimal polynomials of bounded degree with uniformly bounded integral coefficients. Conversely the stated representative has all size terms zero on its bases, proving equality.

Equations (2), (5) and (8) give a global line from the integral system and the multiplicities alone. They put no measured labels on the columns. Identifying which further modifications those labels induce is an additional arithmetic question. Paper proof.

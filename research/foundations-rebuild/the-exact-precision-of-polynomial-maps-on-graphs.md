# The exact precision of polynomial maps on graphs

**AP-007.19c.** There is a largest class of polynomials over $\mathbf Z_{(p)}$ that can be evaluated from specified input depths to a specified output depth uniformly in the coefficient system, compatibly with ordinary lifts. We give a coefficient test and construct this entire class on the scalar graphs of [AP-007.19a](the-valued-field-of-scalar-graphs.md). The construction respects composition even when the intermediate graphs have no known higher lifts.

## 1. Precision

Let $q(t)=\min(pt,t+1)$ and write $q^d$ for iteration, including $q^0(t)=t$. For $m\ge1$ put
$$
          h_m(t)=q^{\nu_p(m)}(t)
                 =\min_{0\le i\le \nu_p(m)}
                            (\nu_p(m)-i+p^it),\qquad h_0(t)=+\infty .
$$
For the iterated minimum, among words with $i$ multiplications by $p$ and the remaining increments by one, doing the multiplications first is optimal. Let $t_i>0$ be the input depths and $u>0$ the output depth in the group $G$ of the component. We call $P=\sum_\alpha c_\alpha X^\alpha$ admissible from $\mathbf t$ to $u$ if
$$
 \boxed{\quad
        \nu_p(c_\alpha)+h_{\alpha_i}(t_i)\ \ge\ u
                \quad\text{for every nonzero term and every }i .
 \quad}                                                               \tag{1}
$$
In particular constants are unrestricted. A vector of polynomials uses the test separately with each output depth.

**Theorem.** The admissible polynomials at these depths form a ring. For any $a_i\in R_{t_i}$ there is a canonical unital homomorphism
$$
                   P\longmapsto P_{\mathbf t,u}(a)\in R_u
$$
on that ring. It commutes with reduction in jointly admissible depth diagrams and with composition of admissible maps, and agrees with ordinary evaluation on compatible lifts. If (1) fails, there is a valued coefficient system and two choices of actual inputs with identical graphs at the prescribed input depths whose outputs differ at depth $u$. This last assertion concerns all systems together. A specific residue field, restricted set of inputs or extra congruence may allow a better bound.

When every $t_i=t\ge1/(p-1)$ and $u=t+r$ for an integer $r\ge0$, condition (1) is simply that **every partial derivative be coefficientwise divisible by $p^r$**. For smaller depths the intermediate binomial terms matter.

## 2. A sharp universal bound on ordinary lifts

For every $m\ge1$,
$$
             \min_{1\le k\le m}
                 \left(\nu_p\binom mk+kt\right)=h_m(t).              \tag{2}
$$
Indeed $k\binom mk=m\binom{m-1}{k-1}$ gives the lower bound using $\max(0,\nu_p(m)-\nu_p(k))$ and $k\ge p^{\nu_p(k)}$. Equality in the coefficient bound holds for $k=p^i$ with $i\le\nu_p(m)$, since $m-j$ and $j$ have equal valuations for $1\le j<k$. This proves (2). The binomial expansion on changing one input at a time proves sufficiency of (1) on ordinary integral lifts.

For necessity take independent variables $X_1,\ldots,X_l,Z$ in a rational function field over $\mathbf Q$, with the Gauss valuation extending $\nu_p$, the $X_i$ of value zero and $Z$ of value $t_i$ for a chosen index $i$. Include additional independent variables of values $u$ and all $t_j$ so every depth is available. The monomials $X^{\alpha-ke_i}Z^k$ in
$$
              P(X+Ze_i)-P(X)
$$
are distinct as $(\alpha,k)$ varies. Its value is therefore the exact minimum from (2) over the terms involving $X_i$, with the coefficient valuations added. Choose an index violating (1). This gives the announced failure, including when a depth is irrational.

These examples belong to the integral framework. Use all finitely generated full lattices over the valuation ring in finite powers of its free unit, with the same objects available on empty support, and ordinary tensor product over the ring. The field and this diagram are countable. Finite pivot elimination by an entry of least value gives elementary divisors, closure under the required subquotients, and normalized volume by determinant valuation. This volume is unique. In fact an isomorphism between two bounded lattice quotients given by a linear map over the valuation ring identifies their index classes by projecting the pullback of its graph on both axes, using [AP-007.18a (1)](integral-comparison-before-choosing-a-volume.md#1-the-input-and-the-allowed-operations). For the graph take the preimage in the two numerator lattices and the product of the denominators as lower member. In particular a principal interval has length depending additively and monotonically on its value by cutting intervals and using multiplication isomorphisms. The value one has length one, so rational comparisons force the given length on the whole group. Elementary divisors finish the assertion. Thus this is a component, and actual scalar graphs with different outputs in the example remain different there.

The ordinary-lift criterion already implies closure under ring operations, reducing the output precision, increasing the input precisions, and composition. We must still construct these operations without lifts.

## 3. Evaluation on the intrinsic rings

Use the cyclic operation $\Phi_s$ of [AP-007.19b](lifting-frobenius-by-cyclically-invariant-relations.md) and the additive output shifts $V_j$ of [19a (3)](the-valued-field-of-scalar-graphs.md#3-division-with-a-precise-loss-of-accuracy). Superscripts on $\Phi$ count iterations with the depth increased at each step. For each nonzero exponent $m=p^d b$ with $p\nmid b$ put
$$
                       L_m(a_i)=\Phi^d(a_i)^b\in R_{h_m(t_i)} .
$$
For a term $c_\alpha=p^j c'$ with unit $c'$, take zero if $j\ge u$. Otherwise evaluate it as
$$
                 V_j\left(c'\prod_{\alpha_i>0}
                              L_{\alpha_i}(a_i)|_{u-j}\right)\in R_u . \tag{3}
$$
The bar indicates reduction to that depth. Condition (1) is precisely what permits every reduction in the formula. Add the terms.

Here are the identities proving that this is a homomorphism. The operations $V_j$ compose by adding their indices, commute with simultaneous reductions of the two depths, and satisfy
$$
             V_j(z)y=V_j(z\,y|_{u-j})\quad(y\in R_u)
$$
when $z\in R_{u-j}$, by composition of graphs. Hence $V_j(z)V_k(w)$ is zero if $j+k\ge u$ and otherwise equals $V_{j+k}$ on the product reduced to $u-j-k$. Ordinary multiplication by $p^k$ is $V_k$ after reduction from the higher level. This proves additivity in coefficients, including carries when a sum has increased valuation. It also handles unit factors and $V_0$ is the identity.

If $m,n$ are both positive, $L_{m+n}(a)$ agrees with $L_m(a)L_n(a)$ through the smaller of the two latter depths. Indeed reduce to the number of cyclic operations given by $\min(\nu_p(m),\nu_p(n))$. Every further operation reduces there to an ordinary $p$th power. This proves multiplicativity in (3) after using the rule for $V_j V_k$. Terms with exponent zero cause no change. Formula (3) agrees with ordinary evaluation on compatible lifts since at every depth the cyclic operation applied to a lifted coefficient is the reduction of its $p$th power, by 19b and compatibility with higher levels.

## 4. Composition without choosing lifts

Abbreviate the evaluation at fixed inputs by $E_s$ when the output depth is $s$. It commutes with reduction immediately from (3) and compatibility of the cyclic operations. We have
$$
      E_{s+j}(p^j P)=V_j(E_s(P)),\qquad
      E_{q(s)}(P^p)=\Phi_s(E_s(P))                                   \tag{4}
$$
whenever $P$ is admissible through $s$. The first equality is termwise. The second requires care for coefficients divisible by $p$.

For an integer $0<j<s$ and $z\in R_{s-j}$ one has
$$
     \Phi_s(V_j z)=
       \begin{cases}
           0,& pj\ge q(s),\\
           V_{pj}((z|_{q(s)-pj})^p),&pj<q(s).
       \end{cases}                                                    \tag{5}
$$
Indeed the graph of $V_j z$ is the image of the graph of $z$ under $\operatorname{diag}(1,p^j)$ on the pullbacks. In the $p$-fold product the all-output coordinate is multiplied by $p^{pj}$. Before this multiplication it is known through depth $s-j$ as $z^p$ applied to the input, even without imposing invariance. This suffices since $q(s)-s\le 1\le (p-1)j$. Apply the full input projection of the invariant part. The first case follows also from [19b (3)](lifting-frobenius-by-cyclically-invariant-relations.md#4-values-and-sharpness).

For a single monomial with unit coefficient, the second identity in (4) follows by one further cyclic operation on each letter and multiplicativity, including the ordinary power of the unit coefficient. For a coefficient of valuation $0<j<s$ use (5). If the output is nonzero at the desired depth, the ring homomorphism at depth $q(s)-pj\le s-j$ evaluates the ordinary power of the unit-coefficient monomial there. No new higher lift is used. A term with $j\ge s$ gives zero on both sides. Finally the binomial identity [19b (2)](lifting-frobenius-by-cyclically-invariant-relations.md#3-multiplication-and-addition) passes (4) from two polynomials to their sum, using the first identity on the mixed terms and the homomorphism at depth $s$.

For a composition, each monomial of the outer polynomial in (3) acts by repeated cyclic operations on the inner outputs, ordinary powers, reduction, products and one $V_j$. By (4) each intermediate result agrees with evaluation of the corresponding formal polynomial at the indicated precision. Adding proves substitution for the whole map. This proof includes non-surjective reduction systems. Testing equality only on liftable inputs would not give that conclusion.

# Scalar extension and the Galois orbit of a price

**AP-007.10a.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e82a617250203c8237d05f83545574159eeeac49/research/foundations-rebuild/scalar-extension-and-the-galois-orbit-of-a-price.md)); independently reviewed and clarified by Euler’s team. On changing the ground field we can now specify exactly how much choice remains in a geometric or finite-place tensor price. Over a finite Galois extension **all prolongations form a single Galois orbit**. One automorphism works on every tensor and every placement together. With a place prescribed upstairs the corresponding group is the decomposition group. The result includes ramified places. A formula over the base completion computes the largest value in a fiber.

The starting point is the field question in [AP-007.8d §5](construction-of-the-joint-prime-prices.md#5-preserving-the-starting-geometry-in-field-extensions). The construction here uses coefficient projections, the differentiation method of [AP-007.8d §2](construction-of-the-joint-prime-prices.md#2-finite-place-optimization), and the trace of a multilinear form in growing tensor powers. The statements concern values on tensors. They impose no preferred coordinate basis on the integral lattices.

## 1. Statement

Let $K$ be a number field and let $|\cdot|_v$ be either the trivial absolute value or a finite-place absolute value. Use natural logarithms. A price $P$ on a finite list of sites of scale $D>0$ has finite values on nonzero tensors, value $-\infty$ at zero, and

* $P(TU)=P(T)+P(U)$ on tensor products grouping legs at each site, and $P(a)=\log|a|_v$ on scalars,
* local linear maps with entries of modulus at most one cannot increase price,
* synchronized direct sum on the list takes the value $D\log\sum_i \exp(P(T_i)/D)$.

The trivial absolute value gives ordinary spectral prices. We also allow compatible prices on arbitrary sets of sites, where the direct sum rule on each finite sublist has its own scale, given by the binary diagonal price divided by $\log 2$. At scale zero take the maximum. All statements apply to the geometric and local prices in [AP-007.8d §1](construction-of-the-joint-prime-prices.md#1-what-is-constructed). For a positively rescaled local price use the corresponding powered absolute value, not the unscaled scalar normalization. Consistency means that adjoining trivial legs and regrouping at coincident sites preserve prices. For a finite list of just one site, or of zero scale, the price of $T$ is forced to be $\log F_v(T)$, with $F_v$ the maximum entry modulus, by coordinate extraction and expansion.

Let $L/K$ be a finite extension and $w$ a prolongation of $v$, trivial in the ordinary case. A prolongation of $P$ has the same sites and scales and agrees on every $K$-tensor.

**Theorem.**

1. There is a prolongation at every $w$. Write $E=K_v$, $M=L_w$, using the fields themselves in the ordinary case. Choose any $E$-basis $(b_j)$ of $M$. For a placed nonzero $T$ over $L$ write $T^n=\sum_j b_j T_{n,j}$ in that basis. Then
$$
          \max_{P'\ {\rm over}\ w} P'(T)
                    =\lim_{n\to\infty}\frac1n\max_j P(T_{n,j}).    \tag{1}
$$
   On the right extend $P$ by continuity to $E$.
2. Suppose $L/K$ is Galois with group $G$. On the pairs $(w,P')$ extending $(v,P)$ the group acts transitively by acting on coefficients and places. At fixed $w$ its stabilizer on places acts transitively on the prices there. In particular each fiber is finite at a finite level.
3. If an ordinary $P$ is monotone for the blocked arithmetic order over $K$, **every** ordinary prolongation is blocked over $L$. If $P$ on a Euclidean plane is homogeneous under spatial dilations, every prolongation is homogeneous. If such a $P$ is minimal among homogeneous blocked planes, every prolongation is also minimal. These conclusions hold also for nonnormal finite extensions. Over an algebraic closure, the orbit assertion holds for the absolute Galois group.

No assertion of Galois invariance of an individual price is required.

## 2. Completion and a function of multiplicities

First fix a finite list of positive scale $D$. Projection onto an entry and expansion of the tensor into its entries give, for dimensions $q_i$,
$$
        \log F_v(T)\le P(T)\le\log F_v(T)+D\sum_i\log q_i.            \tag{2}
$$
An ordinary sum costs at most the direct-sum price by local folding. Thus $N(T)=\exp(P(T)/D)$ satisfies
$$
                  |N(A)-N(B)|\le N(A-B)
                        \le (\prod_i q_i)\, F_v(A-B)^{1/D}.
$$
This gives a unique continuous extension in each format to $E$. The price rules persist by density, including approximation of integral maps by integral maps. This also applies to a price upstairs and its completion. In particular its restriction to $E$ is fixed.

For $T=\sum_j b_j T_j$ over $M$ put
$$
              g(T)= D\log\sum_j \exp(P(T_j)/D).
$$
It equals the largest coefficient price up to $D\log[M:E]$. The following properties are uniform in the dimensions of the tensors.

* For $A$ over $E$, $g(TA)=g(T)+P(A)$. A synchronized sum over $M$ obeys the exact direct-sum rule for $g$, since it does so on each coefficient.
* $g(TU)\le g(T)+g(U)+C$. Indeed expand $b_i b_j$ in the basis, then apply the ordinary sum inequality and multiplicativity over $E$. This uses a fixed multiplication table.
* For nonzero $c\in M$, $|g(cT)-g(T)-\log|c|_w|\le C$. The coefficients of the matrix of multiplication by $c$ are bounded by a constant times $|c|_w$ by finite-dimensional norm equivalence. Use the same estimate with $c^{-1}$ for the lower bound.
* A product of local integral maps over $M$ increases $g$ by at most $C$. Expand each matrix in the basis. Every coefficient matrix over $E$ has entry moduli bounded by a fixed constant. Its application changes the price upwards by at most the log of a fixed scalar modulus, by scaling to an integral map. The number of summands depends just on the degree and number of sites. In particular the cost is bounded independently of how many copies are grouped into a site.

Here and below $C$ may increase and depends on the basis, sites and scale. The same coefficient estimates give
$$
 \log F_w(U)-C\ \le\ g(TU)-g(T)\
                 \le\ \log F_w(U)+ D\sum_i\log q_i(U)+C.            \tag{3}
$$
Indeed, project the $U$ legs onto a largest coefficient for the lower bound. For the upper bound combine subadditivity up to $C$ with (2) on the coefficient arrays. For trivial absolute values all estimates follow in the same way, since the nonzero scalar moduli are one.

List finitely many nonzero tensors $A_1,\ldots,A_s$ over $M$, write $T(a)=\prod_i A_i^{a_i}$, and for $x$ rational nonnegative put
$$
                   f(x)=\lim_{n\to\infty} n^{-1}g(T(nx)),
$$
taking multiples clearing the denominators. Subadditivity after adding $C$ and (3) give existence. The function is homogeneous and subadditive, hence convex. Inequality (3) gives two-sided coordinate slope bounds as in (2) with $w$ in place of $v$. Thus $f$ extends continuously to the closed real orthant. More precisely, for $a_n/n\to x$ one has $g(T(a_n))/n\to f(x)$. Compare the counts with multiples of a fixed rational vector close to $x$ using the common coordinatewise minimum and (3), then approximate $x$ arbitrarily closely. This convergence is uniform for scaled counts in compact sets, by subsequences.

## 3. Recovering a price at a maximum

At an interior differentiability point of $f$ its gradient gives prices satisfying all the relations on the list. We detail this step.

* A product relation among listed tensors persists with arbitrary additional tensor factors, up to permutations over $E$. Thus replacing copies along the corresponding direction preserves $f$, and gives the product identity on the slopes. A factor over $E$ has increment exactly $P(A)$ in $f$. A scalar in $M$ has increment exactly its log modulus, by the bound for $c^n$ divided by $n$.
* For an integral restriction $A_i\to A_j$, apply the powered map in the presence of the other factors. The last uniform bound on maps in §2 costs only $O(1)$ in $g$, so the slope at $j$ is at most that at $i$.
* If $Z=A\oplus B$ is listed, use the count directions $[Z],[A],[B]$. For $t>0$,
$$
   f(x+t[Z])=\max_{0\le u\le1}
      \{ f(x+t u[A]+t(1-u)[B])+Dt\,h(u)\},                         \tag{4}
$$
   where $h(u)=-u\log u-(1-u)\log(1-u)$ with the continuous endpoints. Indeed expand the powered sum, also in the presence of $T(nx)$, and group equal counts by permutations. At $g$ the direct sums are exact. After division by $n$, replacing the log-sum by the maximum over counts costs at most $D\log(nt+1)/n$, with the binomial multiplicities left inside. Uniform convergence from §2 and the binomial entropy estimate give (4) first for rational data and then by continuity. The first-order expansion is uniform over this compact segment of directions. Taking derivatives in (4) gives the stipulated soft maximum by the elementary entropy identity.

The relations involving a zero term follow by integral zero maps, inclusions and projections. If a distinguished tensor $T$ is on the list, take interior differentiability points approaching $[T]$. They exist by finite-dimensional convexity. The gradients are bounded by (2) and the slope bounds. At each differentiability point $x\cdot\nabla f(x)=f(x)$, so any limiting vector gives $T$ the price $f([T])$.

For any finite collection of required price relations, include all its tensors and $T$ in the list. The preceding argument meets every such collection with the prescribed maximum at $T$. Compactness of the product of the intervals (2) gives an actual price on all tensors over $M$ extending $P$. Conversely, for any prolongation the ordinary sum inequality applied to $\sum_j b_j T_{n,j}$ gives $nP'(T)\le g(T^n)+O(1)$. This proves (1).

For many sites use finite unions of their lists. On any sublist the scale is already fixed by the binary diagonal over $K$. The sublist has its exact sum rule by expanding a high power by counts, as in [AP-007.9h §2](a-disk-from-four-arithmetic-prices.md#2-passing-from-finite-prices-to-a-geodesic-space). The right side of (1) is independent of additional trivial legs, since the maximum of coefficient prices is unchanged. Hence the same finite feasibility argument works on all lists together, even with attainment in (1). Zero-scale lists have their forced values from §1.

## 4. Trace of a power and the full orbit

Now let $L/K$ be Galois of degree $d$. Take a $K$-basis $a_1,\dots,a_d$ of $L$ consisting of algebraic integers. It need not span the integer ring over $\mathcal O_K$. For $T=(t_{i_1,\ldots,i_s})$ with one grouped leg at each of $s$ sites, define a tensor over $K$ by
$$
      R(T)_{(i_1,j_1),\ldots,(i_s,j_s)}
          =\operatorname{Tr}_{L/K}(t_{i_1,\ldots,i_s}a_{j_1}\cdots a_{j_s}).
                                                                    \tag{5}
$$
Trivial legs may first be added to work on a list of positive scale. Over $L$, (5) is a synchronized direct sum of the $T^\sigma$ for $\sigma\in G$, followed at each site by the matrix $(\sigma(a_j))_{j,\sigma}$ on the tag. This matrix is invertible by separability. At finite places its entries are integral, and its inverse has bounded entries depending only on the basis and the place. Thus
$$
\begin{split}
  0\le D\log\sum_{\sigma\in G}\exp(P'(T^\sigma)/D)-P(R(T))
                  \le C_{w,s}.                                    \tag{6}
\end{split}
$$
The error is zero for ordinary prices. The constant is independent of every leg dimension. The same relation holds with the maximum at zero scale. At archimedean places and with the Frobenius norm, (5) has norm at most a fixed multiple of the largest conjugate norm since only the tag spaces are transformed.

Apply (6) to $T^n$, taking the trace **after** forming the power. For every prolongation, with the place allowed to vary,
$$
            \lim_{n\to\infty}\frac{P(R(T^n))}{n}
                          =\max_{\sigma\in G}P'(T^\sigma).           \tag{7}
$$
This computes the upper envelope of all conjugates using just the given price, even at wild primes. If the entire space has zero scale one can use (5) with a single tag site; with scalars and no sites, use transitivity on places directly. For the one-site and zero-scale instances of (1), coefficient norm equivalence gives the formula directly since the entry norm of a tensor power is the corresponding power of its entry norm.

To see why this determines much more than individual maxima, fix any finite list of placed nonzero $T_i$. Form the vector
$$
                     z=(P'(T_i^\sigma))_{i,\sigma}
$$
and similarly $\tilde z$ from another prolongation. Use (7) for every product of the $T_i^\sigma$. With $G$ acting by the corresponding permutations on these coordinates we obtain
$$
             \max_{g\in G} c\cdot g z=\max_{g\in G} c\cdot g\tilde z
$$
for all nonnegative integer $c$. Rational scaling and continuity allow all nonnegative reals. The all-ones vector gives equality of the coordinate sums, so adding a constant vector to $c$ allows arbitrary real coefficients as well. If the tensors occupy different lists take their union, with trivial legs as needed.

Set $c=z$ and use Cauchy–Schwarz. This gives $\|z\|^2\le\|z\|\|\tilde z\|$. Interchanging the vectors gives equality of the norms, including in the zero case. Equality in the maximization now gives $z=g\tilde z$ for some $g$. Thus a single automorphism works on the chosen finite list. These conditions have the finite intersection property on the finite group, proving the assertion for the whole price. On scalars this same automorphism matches the places. For any one price the transformed pairs are themselves prolongations, proving transitivity and its decomposition-group version.

One consequence useful below is an **exposing tensor**. Given a fixed ordinary prolongation $H$ and its stabilizer $S\le G$, there is an integral placed $U$ such that
$$
          H(U^\sigma)=H(U)\quad(\sigma\in S),\qquad
          H(U^\sigma)<H(U)\quad(\sigma\notin S).                  \tag{8}
$$
Choose a finite list detecting every element outside $S$, and use its vector $z$ with all conjugates. The linear form with coefficient vector $z$ is strictly maximal at this vector in the finite orbit. Add a constant to all coefficients if necessary and approximate by nonnegative rationals preserving the strict gaps. Clear denominators and use the coefficients as tensor multiplicities. Multiply by a scalar in $\mathcal O_K$ to clear tensor denominators, which leaves all ordinary prices unchanged. If $S=G$, take the unit.

## 5. Arithmetic and spatial compatibility

A blocked price over $K$ has a blocked prolongation to $L$ by the projection and seed argument of [AP-007.8d §5](construction-of-the-joint-prime-prices.md#5-preserving-the-starting-geometry-in-field-extensions) and the extension criterion of [AP-007.9g §1](constructing-prices-by-finite-replacements.md#1-rate-and-extension). On several lists apply the criterion on their union, then compactness. Every Galois conjugate of this price is blocked since divisibility is preserved and the embeddings in the tests are permuted. By §4 these exhaust the ordinary prolongations.

Suppose the ground price is homogeneous. For any ordinary prolongation $H$ on a Euclidean plane the rescalings $H_t(T;x)=H(T;tx)/t$ for $t>0$ extend the same ground price. They vary continuously by wire transport. Their values lie in one **finite** orbit, so this path is constant. Thus homogeneity is automatic. If a smaller homogeneous blocked plane exists and the base price is minimal, its restriction to $K$ agrees with the given one. By §4 it is a conjugate. Iterating the finite-order automorphism in the pointwise inequality forces equality.

For a nonnormal finite extension $L/K$, prolong to a normal closure $M/K$ by §§2–3. Blocked monotonicity and homogeneity descend by restriction. For minimality let $H_1\le H_2$ over $L$ be two prices extending the same ground price. Choose lifts $H'_1,H'_2$ to $M$. They are conjugates over $K$ but need not have been chosen comparable. Use the tensor $U$ of (8) for $H'_1$ over $K$. With $J=\operatorname{Gal}(M/L)$, apply (7) for **$M/L$** to the assumed inequality to obtain
$$
      H'_1(U)=\max_{\tau\in J}H'_1(U^\tau)
                  \le\max_{\tau\in J}H'_2(U^\tau)\le H'_1(U).
$$
By (8) a $J$-conjugate of $H'_2$ is $H'_1$. Hence $H_1=H_2$ on $L$. This proves minimality at every finite level.

Finally take a nested exhaustion by finite normal extensions for existence over $\overline{\mathbf Q}$, respecting any fixed place above $v$. For two prolongations the closed conditions on an element of $\operatorname{Gal}(\overline{\mathbf Q}/K)$ matching their restrictions to finite normal fields have the finite intersection property. Compactness yields one element matching everything. All the preceding conclusions on homogeneous blocked planes hold on the union when the tests are imposed at each finite level.

**Scope.** These are paper proofs. The theorem describes the fiber over a fixed price. It gives neither uniqueness of the ground price nor a distinguished extension in a nontrivial orbit. In particular transporting an entire system of prime laws while preserving its height bound requires a separate argument.


**Audit and scope.** Independent computations tested deliberately nonintegral coordinate bases for integral grouped maps at wild primes, split-place examples where two places give different prices, exact synchronized tag multiplicities, and 65,536 finite-vector orbit tests. The tagged trace is taken after forming the tensor power, and the conjugate products force a single automorphism on every tensor and placement rather than just matching separate entry maxima. These are assertions about individual prices. They do not specify a probability law on a fiber or prove a coupling, place marginals, or a tower theorem for prescribed joint laws.

# Fixed multiplicities and products of prime modifications

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/51b36e2ae86b674da961c97788aba81a239cf40a/research/foundations-rebuild/fixed-multiplicities-and-products-of-prime-modifications.md).*

**AP-007.13c.** At rational multiplicities the change of norm in [AP-007.13b](prime-modifications-of-the-weighted-determinant-line.md) can be read on a **single unweighted array** common to all finite places. It is the restriction of the original power to the prescribed column counts. No shifts or counts of output rows need to be chosen. We give an explicit bound for the error from this power, and a direct proof of the adelic inequality using just these restrictions.

There is an exact product law for the resulting arithmetic line. It holds for every local sample, and it allows arbitrary correlated variations of the shifts on the product. A finite-height estimate measures the possible deviation from additivity by mutual information. The argument works before introducing submodules or complementary rows.

## 1. Statement

Use the number field, matrix $B$ of rank $m>0$ with $m$ rows and $n$ columns, positive physical labels $X$, and realizations of [AP-007.13b §§1–2](prime-modifications-of-the-weighted-determinant-line.md#1-statement). Zero columns can be deleted with their necessarily zero weights. For $a\in P_B$ write $u=a/m$, a probability vector. For a second list $C,Y,b$ of rank $k$ use disjoint physical positions and put $w=b/k$. Use all Kronecker columns with the labels $X_i\oplus Y_j$. Then
$$
 \boxed{\quad L(B\otimes C,X\oplus Y,a\otimes b)
      =k L(B,X,a)+m L(C,Y,b).\quad}                                 \tag{1}
$$
This holds for $L=J^\star,\phi^\star,D_v,E_v$ separately, taking both factors in the same realization. In particular it holds for $\mathbf E_v E_v$, with expectation taken **after** the separate local optimization of shifts. For $J,\phi$ we also have the full subgradient implication
$$
       a\in\partial F_B(\beta),\quad b\in\partial F_C(\gamma)
          \quad\Longrightarrow\quad
       a\otimes b\in\partial F_{B\otimes C}((\beta_i+\gamma_j)_{ij}).  \tag{2}
$$
Pairing two arbitrary tied choices is allowed.

Consequently the isometries of [AP-007.13a §4](the-determinant-line-at-fixed-column-multiplicities.md#4-a-line-with-exact-transitions-and-products) remain isometries after the expected changes of norm of AP-007.13b. This is a statement at rational weights and common orders clearing denominators. The assertions on numerical functions hold also at irrational weights. We distinguish $\mathbf E_v\phi^\star$ from $(\mathbf E_v\phi)^\star$ throughout.

For the formula with a single array use the [full physical words](gaussian-physical-registers.md#3-physical-readings) of length $r$, of total alphabet size $D$. Fix common horizontal sites, padding with intermediate readings and tags on all columns. Write $h>0$ for the hub height. Denote the array **without scores** by $T(B)$ and the centering scores at shift zero by $s_i(r)$. Use
$$
     U_{N,u}(B)=T(B)^{\otimes N}
                \big|_{\#\{j:i_j=i\}=Nu_i\ \text{for all }i}.         \tag{3}
$$
The restriction in the input tags uses each order $N$ with $Nu$ integral. For brevity $r,h,X$ are suppressed in (3). Write $\Pi=H$ or $P_{v,1/\log p}$ and respectively $F=J$ or $\phi$. For any sequence of admissible $N=N(h)$ with $h\log(N+1)/N\to0$, at integer $h\to\infty$ we have
$$
   \boxed{\quad
   F_B^\star(a)=\lim_{h\to\infty}\lim_r m
       \left(h\log(mD)-u\cdot s(r)-\frac1N\Pi(U_{N,u}(B))\right).
   \quad}                                                            \tag{4}
$$
The inner limit uses the fixed word limit with the local sample retained as in §3. For $D_v$ the expression inside both limits is just
$$
                   \frac mN\left(H(U_{N,u}(B))-P_{v,1/\log p}(U_{N,u}(B))\right).
                                                                         \tag{5}
$$
For the expected change one can take the ordinary local expectation of (5) at the finite arrays **inside** the limits and subtract the content $c_v$. Thus the shifts disappear also from the numerical tests for this stronger comparison.

## 2. A counting lemma before any limits

Here is the finite argument. Take a nonzero tensor on a fixed set of sites of width $W$ with its entries partitioned by a tag $i$ readable at one site. Delete empty parts. Use any price $\Pi$ with product additivity and the integral restriction and direct sum rules of [AP-007.8d §1](construction-of-the-joint-prime-prices.md#1-what-is-constructed), including the geometric case. We will use the sum bound, obtained by folding a direct sum. The value of a sum of $L$ terms in the same format is at most the largest value plus $W\log L$.

Let $\mathcal T_N(u)$ be the set of tag sequences with counts $Nu$. For a rational probability $u$ put
$$
      t_N(u)=N^{-1}\Pi(U_{N,u}),\qquad
      \tau(u)=\sup_{Nu\ {\rm integral}} t_N(u).
$$
Use (3) for the given tensor. Superadditivity of the numerator follows by keeping two consecutive blocks of prescribed counts. Thus the supremum is the limit through all admissible orders. It is finite by restriction to the full power for the upper bound and to a single sequence for the lower bound.

Suppose a collection of $M$ tag sequences is transitive under a finite group of position permutations. If $L$ of the sequences are kept, the translates of this subset cover the collection using at most
$$
                          \lceil (M/L)(1+\log M)\rceil
$$
translates. Indeed choose these independently and uniformly. The expected number left uncovered is less than one. Make the cover disjoint by assigning each sequence to just one translate. Each resulting part has value at most the original restricted value since tag subsets can be selected at one site and position permutations give invertible maps. Thus the cover gives a price estimate by the sum bound even though the translates can overlap.

Apply this to $\mathcal T_{jN}(u)$ and its subset $\mathcal T_N(u)^j$. Divide by $jN$ and let $j\to\infty$. The multinomial estimate
$$
      (N+1)^{-n}\exp(N\operatorname{Ent}(u))
         \le |\mathcal T_N(u)|\le \exp(N\operatorname{Ent}(u))
$$
uses natural entropy. Indeed the count vector $Nu$ is a mode under the product distribution $u$, by moving one count from an excess to a deficit, and there are at most $(N+1)^n$ count vectors. This gives
$$
 \boxed{\quad 0\le \tau(u)-t_N(u)
      \le W\left(\operatorname{Ent}(u)-N^{-1}\log|\mathcal T_N(u)|\right)
      \le W n\frac{\log(N+1)}N.\quad}                              \tag{6}
$$

More generally for $u=\sum_j\lambda_j u^j$ with rational probabilities, take long blocks of proportions $\lambda_j$ with respective counts prescribed by $u^j$. Restriction gives the lower inequality below and the same cover of $\mathcal T_N(u)$ by those blocks gives the upper one after taking limits.
$$
  0\le \tau(u)-\sum_j\lambda_j\tau(u^j)
            \le W\left(\operatorname{Ent}(u)
                            -\sum_j\lambda_j\operatorname{Ent}(u^j)\right). \tag{7}
$$
In particular $\tau$ extends continuously to the closed probability simplex. On each relative interior use the bounded concave function on rational points, whose slopes on compact interior sets are bounded by extending segments within the face. At the boundary write an approaching rational probability as a mixture of its conditional probabilities on the face and outside, with outside weight tending to zero. The upper error in (7) is then at most $W$ times the binary entropy of this weight. This argument also applies after adding any linear function and constant.

For two tensors with tags at the same site, consider their product with joint tag $(i,j)$. For any joint distribution $z$ with marginals $u,w$ the rates obey
$$
   0\le\tau_B(u)+\tau_C(w)-\tau_{B\otimes C}(z)
               \le W\big(\operatorname{Ent}(u)+\operatorname{Ent}(w)
                                           -\operatorname{Ent}(z)\big). \tag{8}
$$
For rational probabilities restrict the two marginal classes to the joint class. For the other direction cover the product of those marginal classes by copies of the joint class, now permuting the two strings of positions independently. Regrouping the product indices at each site makes all these permutations free. Count sequences and take limits as in (6). Continuity gives the general statement. In particular **equality of rates holds at independent probabilities**.

Finally the finite Gauss formula in shifts at this tag becomes
$$
           \operatorname{Gauss}_{\Pi}(T;\beta)
                   =\max_u\{\tau(u)+u\cdot\beta\}.                   \tag{9}
$$
Indeed at each power take its count projections and add the corresponding linear scores, as in [AP-007.4b (5)](prime-volumes-on-the-full-word-space.md#3-the-same-coefficient-at-every-prime). Taking a supremum over powers gives the stated expression by (6) and continuity. This also supplies a definition of (9) solely from the unweighted values. By (7) and closed concave duality the conjugate of (9) is $-\tau$ on the simplex.

## 3. From count restrictions to the line

Apply §2 at length $r$ and fixed height $h$. Subtract the common term $h\log(mD)$ and add the centering term $u\cdot s(r)$ to $\tau$, obtaining $\rho_{r,h}$. These normalized functions are uniformly bounded on the simplex for fixed $h$ and finite place, including the geometric case. At a vertex there is a single column. A nonzero entry gives a lower bound and the column map an upper bound by the single-wire estimate of [AP-007.4b §2](prime-volumes-on-the-full-word-space.md#2-limits-and-matrix-operations), with a fixed coefficient cost. Now use (7) on the vertices and $W=h+O(r^{-1/2})$. There is uniform equicontinuity too. Write two probabilities at total variation distance $\epsilon$ as a common part of mass $1-\epsilon$ and remainders of mass $\epsilon$. By (7) the difference is bounded by the range times $\epsilon$ plus $W$ times the binary entropy at $\epsilon$.

Take the word limit at every fixed integer height, retaining the common price sample. One can add the normalized count coordinates at all rational probabilities to the joint compact table of [AP-007.13b §2](prime-modifications-of-the-weighted-determinant-line.md#2-retaining-local-samples), by (6) and the uniform bounds. Equivalently, on the support of the table take an ultralimit on pairs of word lengths and prices as in [AP-007.5c §2](primitive-products-at-every-depth.md#2-at-a-single-local-functional). Uniform equicontinuity gives a limit $\rho_h$ on the entire simplex with uniform convergence along this choice. Write $V_h$ for the word limit of the normalized volume before sending $h$ to infinity. By (9)
$$
       V_h(\beta)=m\max_u\{\rho_h(u)+u\cdot\beta\},\qquad
       V_h^\star(m u)=-m\rho_h(u).                                   \tag{10}
$$
In particular $\rho_h$ is determined by the original table. If fixed-order count coordinates are retained in an extension of that table, the estimate (6) controls every such choice by the same error.

As $h$ increases $V_h$ decreases to $F_B$. Hence
$$
          F_B^\star(a)=\sup_h V_h^\star(a),
$$
by commuting two suprema. For $a\in P_B$ this is finite by AP-007.13b §2. By (6), the inner expression in (4), after the word limit, lies between $V_h^\star(a)$ and
$$
                  V_h^\star(a)+m h n\,\log(N+1)/N.
$$
This proves (4) and (5). For expectations, use the same bounds and bounded convergence. Indeed for $h\ge1$ the conjugates are between the uniformly bounded first-height value and the upper bound from any feasible distribution of pivot bases in AP-007.13b §2. Each fixed-height count coordinate passes first by weak convergence on its bounded interval. No uniformity in the finite place is needed.

On a product, use identical horizontal sites, so each product tag and its readings are the pair of the individual tags and readings. The centering scores add and $D$ multiplies. We can choose the common set of taps from the start since their insertion is immaterial for the final volume by AP-007.4b §2. Both the normalization and the linear terms in (10) thus respect (8). At $u\otimes w$ this gives
$$
    V_{h,B\otimes C}^\star(a\otimes b)
           =k V_{h,B}^\star(a)+m V_{h,C}^\star(b).
$$
Letting $h$ grow proves (1) for the conjugates. For arbitrary joint probabilities the first inequality of (8) says that the normalized conjugate on the product is at least the sum of the two normalized marginal conjugates. On additive shifts the maximum therefore separates and is attained by any pair of marginal maximizers at their independent product, giving (2). The rule for $D_v$ follows by subtraction and that for $E_v$ by the content identity of AP-007.13a (8). The changes of log norm multiply by the order of the line, so the isometries also follow.

The order of operations in (4) matters. The matrix in (3) can have deficient row rank, even with $a$ in the basis polytope. Taking infinite hub height at a fixed power with the full normalization can therefore diverge. For instance with two identity columns and one use of each, only two of the four output sequences remain.

## 4. A direct adelic proof on the unweighted restriction

We prove the bound of AP-007.13b (2) again from (3). This argument uses no choice of nearly optimal shift or projection and needs no estimate for the row counts of an optimizer. Start with rational $a$ and integral $B$. Fix an integral $A$ nonsingular over $K$ and use $U=U_{N,u}(AB)$ in (3). Choose $h$ even with $N=N(h)$ as in (4).

The hub alphabet has size $(mD)^N$. Comparing heights $h$ and $h/2$ on the **same restriction**, we have in the word limit
$$
      N^{-1}\left(H(U;h)-H(U;h/2)\right)
                               =\tfrac h2\log(mD)+O(1).             \tag{11}
$$
This means that after subtracting the displayed logarithm term before the word limit, the result stays bounded as $h$ grows. Indeed use (6) and (10) at both heights. The scores cancel and the two geometric conjugates are bounded at $a$ as above. The horizontal readings are a chain of functions of the origin on this restriction, of maximum position $O(r^{-1/2})$. Hence [AP-007.4a (1)](copying-from-the-hub-derivative.md#1-statement) gives a copying deficit at most $O(N/h)$ relative to the logarithm of the hub alphabet, in the same limiting sense. The angular loss costs $O(N\log(mD)/(rh^2))=O(N/h^2)$.

Fix $x_\sigma\in\mathbf R^n$ equal on conjugate embeddings and put
$$
       D_\sigma=\sigma B\operatorname{diag}(e^{x_{\sigma i}})(\sigma B)^*,
           \qquad
       R_\sigma=\max_l(\sigma A\,D_\sigma\,(\sigma A)^*)_{ll}.
$$
Every squared slice norm fixing the hub at $\sigma$ is at most
$$
                        \exp(-N u\cdot x_\sigma) R_\sigma^N .
$$
Indeed, the input counts hold exactly and the hub fixes all words. For the upper bound sum the priced squares over arbitrary column sequences and bound each output row separately. Apply [AP-007.8e (2)](signed-contractions-and-the-starting-volumes.md#2-a-slice-inequality-over-the-base-field) at scales $1/\log p$ on a finite set $S'$ of places containing all divisors of $\det A$. Multiply by $m/N$, take the word limit and then let $h$ grow. The copying deficit disappears. By (5) we obtain
$$
     2\sum_{v\in S'}l_v\,\mathbf E_v D_v(AB,X,a)
                   \le\frac1d\sum_\sigma(m\log R_\sigma-a\cdot x_\sigma). \tag{12}
$$
Here $d=[K:\mathbf Q]$ and $l_v$ and $D_v$ are as in AP-007.13b §1.

Remove the row correction as in [AP-007.13b §5](prime-modifications-of-the-weighted-determinant-line.md#5-all-weights-and-all-embeddings). For any fixed finite $S\subseteq S'$ this leaves a bound on the losses at $B$ on $S$, by nonnegativity. The new row expression at infinity is
$$
                    m\log R_\sigma-2\log|\sigma\det A|.
$$
It is bounded below by $\log\det D_\sigma$ by Hadamard, and the same simultaneous approximations to $D_\sigma^{-1/2}$ with denominators cleared attain the infimum over $A$. Indeed the maximum diagonal entry tends to one before clearing denominators, and scalar multiplication cancels exactly. One may enlarge $S'$ for each approximant. Optimize $x_\sigma$, subtract the contents and exhaust the places, obtaining
$$
             \sum_v l_v\,\mathbf E_v E_v(B,X,a)\le h(B,a)
$$
with the height of AP-007.13a. Continuity and Fatou's lemma extend from rational $a$ to all $P_B$, and row invariance clears denominators. In particular this proof applies directly at rational boundary points even when no finite geometric shifts expose the required counts.

**Scope.** The product and comparison proofs above still use price evaluations on ordinary unweighted arrays. The arithmetic line in AP-007.13a exists without them. The present result identifies the extra tests for the changes of its norms and proves their compatibility with products. It does not derive unique prices from that line alone. Paper proof.

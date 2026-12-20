# The price of a constrained contraction

**AP-007.7b.** A hidden index can be eliminated by choosing at most one output for each input. What is the greatest geometric price one can retain on the visible indices, allowing the choices to act on whole words?

We prove an exact minimum formula. A single compact convex set for each hidden index certifies the optimum **simultaneously for all powers and all local linear tables**. The charge of a table depends only on the maximum number of nonzero entries per input. The location sets are optimized over the original Euclidean region. For unconstrained linear contractions the sets can be replaced by points.

The starting idea is the copy criterion of Alpöge, Anonymous and Claude, [M01965, `v569708`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M01965.lean#L15-L24). Their proof uses [extensions of constrained valuations](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M77340.lean#L16-L31), [activation](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M75964.lean#L147-L196) and [recovery of the input label](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M24249.lean#L17-L46). We retain the ideas of truncating exposed caps and guessing the input. We replace the extended valuations by a supremum over actual tables with a shared auxiliary label, a finite convex minimax and [ordinary contraction duality](ordinary-contractions-and-moving-indices.md). This also gives a proof in every finite Euclidean dimension and the simultaneous certificate stated here. No claim of a kernel verification is intended.

## 1. Data and theorem

Let $R$ be a nonempty compact convex polytope in finite-dimensional Euclidean space. Suppose a compatible ordinary spectral price $H$, as in [AP-007.7a §2](ordinary-contractions-and-moving-indices.md#2-a-formula-along-segments), is given on $R$ **and satisfies the mean-width, common-copy and jointly convex placement rules below**. These rules are hypotheses on the price, not inferred here from the two-point wire metric alone. They hold, for example, on restriction of a supplied ordinary spectral flat with the cited laws. Nonzero tensors at one point have price zero. The contraction argument uses these rules without invoking an existence theorem for a plane or higher flat.

- A label with $m$ values copied to the points of a nonempty finite set $P$ has price $W(P)\log m$. Here $W$ is [mean width normalized on segments](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L161-L172). In a fixed dimension write it as the integral of the support function against the normalized rotation-invariant measure on the sphere, with the normalization giving segments their length. Thus $W$ is continuous for Hausdorff distance, monotone and unchanged by convex hull. Every proper inclusion of compact convex sets strictly increases width, by strict separation in some open set of directions.
- When a tensor already carries the same label at all points of $P$, [extending these copies](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L47-L58) to $P\cup Q$ costs at most $(W(P\cup Q)-W(P))\log m$. Erasing extra copies cannot raise the price.
- The price of a fixed nonzero tensor is [jointly convex in its positions](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L502-L512). Ordinary sums of $k$ terms cost at most the maximum plus $G\log k$ for $G=W(R)$, by direct sum and folding. All logs are natural.

Take a nonzero tensor $T(x,z,w)$ over the field of the price. Its visible indices $x$ are placed at a fixed list $y$ in $R$. At each of finitely many nodes $b$, a pair consists of $z_b\in Z_b$ and $w_b\in W_b$, with finite nonempty alphabets. Tensor powers use words at every index. A graph contraction on $T^n$ gives
$$
      B(x)=\sum_z\left(\prod_b\theta_b(z_b)\right)
                               T^n(x,z,(u_b(z_b))_b),              \tag{1}
$$
where $u_b:Z_b^n\to W_b^n$ and $\theta_b$ is a scalar function. Let $C$ be the supremum of $H(B;y)/n$ over all $n\ge1$ and all nonzero such contractions. It is also the large-power limit of the optimal normalized values by superadditivity.

For comparison allow an arbitrary node table $A_b(h,z_b,w_b)$, with an arbitrary finite new label $h$. Set
$$
 q_b=\max_{z_b}\#\{(h,w_b): A_b(h,z_b,w_b)\ne0\},
 \qquad
 V_A(x,h)=\sum_{z,w}T^n(x,z,w)\prod_b A_b(h_b,z_b,w_b).         \tag{2}
$$
Only nonzero results are tested. Each $h_b$ is copied throughout a nonempty compact convex $K_b\subseteq R$, keeping the coefficient once. Denote the price by $H(V_A;K)$. For a compact set this means the limit over finite approximations. It exists and is continuous in the sets by the copy and erasure rules applied to the union of two finite approximations. In particular only the convex hull of each finite list matters.

**Theorem.** One has
$$
 C=\min_{K_b\subseteq R}
        \sup_{n,A}\ \frac{H(V_A;K)-\sum_b W(K_b)\log q_b}{n}.       \tag{3}
$$
All $K_b$ are nonempty compact convex. The same value $C$ is obtained in (1) with $\theta_b$ restricted to $0,1$. In particular the minimizing $K$ in (3) bounds every experiment (2), even when the new label merges contributions from different inputs.

The upper bound on $C$ by each supremum is immediate by taking $h_b$ constant and using (1) with $q_b=1$. For the assertion about $0,1$, take a fixed nonzero contraction to power $r$ and group the factors $\prod_{i=1}^r\theta_b(z_{b,i})$ by the counts of input words at each node. There are polynomially many groups for fixed $n$. Each contribution is a scalar times a graph contraction with indicator coefficients. The ordinary sum bound loses $o(r)$ and a nonzero scalar costs zero. If $G=0$ the theorem follows by choosing a nonzero coordinate. Assume $G>0$ henceforth.

## 2. A supremum over finite experiments

Give each node one free label $m_b$ with $l^n$ values, copied throughout $K_b$. Use (1) with both the target choices $u_b(z_b;m_b)$ and the scalar coefficients $\theta_b(z_b;m_b)$ allowed to depend on $m_b$, retaining the labels. Denote the resulting tensor by $U$. Put
$$
    D(K)=\sum_b W(K_b),\quad
    F_l(K)=\sup_{n,U}\left(\frac{H(U;K)}n-\log l\,D(K)\right),
              \qquad F(K)=\sup_{l\ge1} F_l(K).                    \tag{4}
$$
Here $l$ is integral. Taking only one choice per node, independent of the free labels, shows $F_l\ge C$. To bound the cost independently of $l,n$, place the original pairs at one point of $K_b$ each, give the labels separately, and contract locally. This gives $F_l(K)\le G\log R_0$, where $R_0$ is any fixed simple-tensor decomposition size of $T$.

The functions $F_l$ are nonincreasing under enlarging any $K_b$ by the copy rule. For fixed $l$ they are continuous in $K$, since the copy rule after division by $n$ gives a common modulus of continuity. They are nondecreasing along divisibility of $l$, by supplying independent unused labels. Thus $F$ is lower semicontinuous. With every $K_b=R$ expand in all the label assignments to see that $F(K)=C$. Each term costs at most $nC$ and the ordinary sum charge is precisely bounded by $n\log l\,D(K)$.

Fix $\kappa>0$ and choose a minimizer $K$ of
$$
                       F(K)+\kappa D(K)                            \tag{5}
$$
by compactness of the space of nonempty compact convex subsets of $R$. In particular
$$
             C\le F(K)\le C+\kappa\sum_b W(R).
$$
We will prove for this **same** $K$ and every fixed experiment (2) on $T^p$ that
$$
                 H(V_A;K)\le p F(K)+\sum_b W(K_b)\log q_b .        \tag{6}
$$
Taking a cluster point of the minimizers as $\kappa\downarrow0$ proves (3) by continuity for each fixed experiment.

## 3. Finite truncations

Here are the geometric details needed for (6). Fix a small tolerance $\xi>0$. Approximate each $K_b$ from outside inside $R$ by a polytope $P_b$, keeping singletons fixed. The excess $\Delta=D(P)-D(K)$ can be arbitrarily small. For each nonsingleton choose finitely many disjoint small closed caps $c$ of $P_b$, each removed by one half-space cut. Write $b(c)$ for the node of a cap. Use a fixed list of points in the remaining core and finitely many moving points
$$
              p_j(t_j)=(1-t_j)a_j+t_j b_j,\quad 0\le t_j\le1
$$
in each cap $c$, indexed by $j\in J_c$, with $a_j$ in the cap and $b_j$ in the core on its cutting plane. The subscript $j$ on $b_j$ here denotes an endpoint, not a node. Their distances are $l_j>0$. Write $P_b(t)$ for the convex hull including the fixed core points. We require the following properties.

1. $P_b(0)=P_b$. Moving just one whole cap to its final positions, or deleting its moving points, gives the singly clipped polytope $P_b^{-c}$. The losses $\gamma_c=W(P_b)-W(P_b^{-c})$ are positive and bounded below **independently of the final outer approximation**.
2. With $Q_c=\{a_j:j\in J_c\}$ and $Q_b$ the union of these sets for node $b$, each $Q_b$ at a nonsingleton is nonempty and
   $$
              \sum_c W(Q_c)+
              \sum_{b\ {\rm nonsingleton}}(W(P_b)-W(Q_b))<\xi .     \tag{7}
   $$
3. There are $\gamma_j\ge0$ summing to $\gamma_c$ on each cap, such that for independent movements
   $$
                   D(P(t))\ge D(P)-\sum_j\gamma_j t_j .           \tag{8}
   $$

To see this, first choose finitely many distinct exposed points of each nonsingleton $K_b$ whose convex hull approximates its width as closely as desired. For instance take a fine net of directions of differentiability of the support function, dense by almost everywhere differentiability. The corresponding support points work by uniform continuity. Choose small disjoint neighborhoods of the points with arbitrarily small sum of widths, avoiding a common relative interior point. Cut off a cap in each neighborhood by a strict inward shift of its exposing plane. Each width loss on $K_b$ is positive. These fixed cuts still work for all sufficiently close outer polytopes, with the caps in the same neighborhoods and the losses bounded below by half the original losses. This follows by compactness, since any limit of points in a clipped polytope satisfies the corresponding cut. Outer polytopes exist by intersecting $R$ with finitely many supporting half-spaces. This order of choices gives (7).

Take the vertices of the core as fixed points. In each direction where a maximizing vertex $a$ of $P_b$ is strictly removed by cap $c$, pair it with a maximizing vertex $b'$ of $P_b^{-c}$ on the cutting plane. One exists by moving toward $a$ if necessary, and lies in the core by disjointness. Use every occurring pair as a moving point, allowing repeated initial or final positions. Resolve ties by fixed finite orders. In directions with a maximizing vertex in the core use the core. These choices give the full initial hull and recover every single clipping when a cap is deleted. Indeed the supporting value in each direction is retained either at an unaffected maximizer or at the chosen point on the clipping plane. For each pair integrate the loss of support value $u\cdot(a-b')$ over the directions $u$ assigned to it, with the measure defining width. This gives the $\gamma_j$ with the required sums. Tracking those same pairs at all intermediate times gives (8). Each cap has an initial point by strict loss, so the approximation in (7) holds by the choice of neighborhoods.

## 4. Finding a profitable contraction with spare capacity at every cap

Retain the minimizer (5). For any $\epsilon>0$ we can choose one integer $l$ with $\lambda=\log l\ge\kappa$ so that for all $t$,
$$
 F_l(P(t))\ge F(K)+\kappa(D(K)-D(P(t)))-\epsilon .
$$
Indeed the inequality for $F$ without error holds by (5). Each strict inequality with error holds on an open set for some $l$, so use compactness and common multiples. Combining with (8) gives
$$
 F_l(P(t))+\lambda D(P(t))+
          (\lambda-\kappa)\sum_j\gamma_j t_j
 \ \ge\ F(K)+\lambda D(P)-\kappa\Delta-\epsilon.                  \tag{9}
$$

There is a **single** nonzero experiment $U$ on $T^{n_1}$ from (4) whose $H(U;P(t))/n_1$ replaces the first two terms of (9) simultaneously for all $t$, at the cost of another $2\epsilon$. Here each tag is copied at the fixed points and at every listed moving position, even when some coincide. Indeed the expression is a supremum of continuous convex functions of $t$, by joint convexity. Choose a finite list giving the lower bound with one further strict allowance $\epsilon$, again by compactness. By the finite convex minimax theorem, there is a convex combination of those functions satisfying the bound throughout the cube. Explicitly apply minimax to the probability simplex on the list and the cube of parameters, with the weighted average as payoff. Approximate the weights by rational proportions within a uniform $\epsilon$. Products of the selected experiments implement these proportions exactly, taking the number of copies of each inversely proportional to its power length for a given weight. Tags concatenate, and their new size is $l^{n_1}$. This proves the assertion.

Keep each occurrence of a moving tag as a distinct leg. Apply [AP-007.7a (5)](ordinary-contractions-and-moving-indices.md#2-a-formula-along-segments) to $U$ with
$$
            u_j=n_1(\lambda-\kappa)\gamma_j/l_j .
$$
Choose $L$ large and dimensions $\lfloor L e^{u_j}\rfloor$ at the initial ends, $L$ at the final ends. The moving tag at $j$ is contracted with the two wires by a single table. Use a sufficiently large power for the lower bound in that formula. Thus for some $n$ a multiple of $n_1$, with $m=l^n$, we have an experiment of the following form.

- There is an (1) contraction of $T^n$ depending locally on labels $r_b\in[m]$. Each $r_b$ is retained at the fixed core points of $b$.
- At $j$ the tensor carries, conditionally on $r_{b(c)}$, a matrix $L_j(r_{b(c)})$ of dimensions $D_j,M_j$ with its two legs at $a_j,b_j$. Here $M_j=L^{n/n_1}$ and $D_j=\lfloor L e^{u_j}\rfloor^{n/n_1}$. The labels $r_b$ are summed subject to their retained copies.

Call the resulting tensor $U_*$ and put
$$
         v_b=W(P_b)\log m+
                 \sum_{c:\ b(c)=b}\sum_{j\in J_c} l_j\log M_j .
$$
With the approximation errors absorbed in $5\epsilon$, (9) gives
$$
       H(U_*)\ge \sum_b v_b+n(F(K)-\kappa\Delta-5\epsilon).
                                                                    \tag{10}
$$
In addition, at **every** cap $c$ we have
$$
 S_c=\gamma_c\log m-\sum_{j\in J_c}l_j\log(D_j/M_j)
                                    \ge n\kappa\gamma_c .           \tag{11}
$$
This is where rounding down the first dimensions is useful. If there are no caps the construction needs only (9). All the data in (10)–(11) can be repeated to any multiple of $n$, multiplying the logarithmic bounds by the same factor.

## 5. Recovering a chosen input

Fix the experiment (2) on $T^p$ from (6). Choose a positive integer $q$ such that
$$
                 q\kappa\gamma_c\ge G\log |Z_{b(c)}|
                                   \quad\text{for every cap }c.     \tag{12}
$$
By §3 a single $q$ works for all sufficiently close outer approximations, before $\Delta,\epsilon,l$ are chosen. Repeat (10)–(11) so that $n=q n_0$ with $n_0$ a multiple of $p$, as large as desired. The additional experiment is the $(n_0/p)$-fold power of (2). Write
$$
              a_b^0=|Z_b|^{n_0},\qquad d_b^0=q_b^{n_0/p}.
$$
For each additional input word $z_b^0$ enumerate its allowed pairs $(h_b,w_b^0)$ by an index $k_b\in[d_b^0]$, using zero coefficients for padding. All coefficients in this list are kept. Copies of $k_b$ throughout $P_b$ will cost $W(P_b)\log d_b^0$.

### The initial tensor

At each node prepare $a_b^0$ independent labels $r_{b,i}\in[m]$, one per possible input word $i$ of the additional experiment, each copied over all the listed positions of $P_b$, including the core. Give each slot $i$ its own independent $M_j$ wire between $a_j,b_j$ for every $j$ of this node.

Use (1) on the combined power $T^{n+n_0}$. On the additional inputs choose $w_b^0$ using $z_b^0,k_b$ and multiply by the enumerated coefficient. On the first $n$ inputs perform the underlying graph operation of §4 with $r_b=r_{b,z_b^0}$. The matrices $L_j$ have not yet been applied. Retain all the copied labels and the independent wires. At a singleton node also retain $z_b^0$ for free by giving that one point an extra tag and testing equality in the operation at the node.

The log price is at most
$$
           U_0=(n+n_0)F(P)+
                 \sum_b W(P_b)\log d_b^0+\sum_b a_b^0 v_b.         \tag{13}
$$
For clarity, (4) bounds such an experiment even with **arbitrary** positive integral tag cardinalities at the individual nodes. Pad a tag with an independent unused factor to a common cardinality $l'^{\,n+n_0}$, choosing $l'$ divisible by every original size. The added independent copies have exactly their width charges, which cancel. The wires in (13) also contribute exactly their stated charges. The same bound holds with an arbitrary subset of additional input words allowed at each node, by changing the coefficients to zero on the others.

### One cap at a time

At cap $c$ of node $b$ we want to know the selected slot $i=z_b^0$ at every $a_j$ in the cap. On **that** slot at each such occurrence, replace the label $r_{b,i}$ and the initial end of the $M_j$ wire by an output of dimension $D_j$ using the table $L_j(r_{b,i})$. Keep the other end unchanged. Retain a mark of $i$ at each initial point. This describes the desired tensor by its summation formula even before those marks are available.

Inductively assume a bound $U$ for the current tensor for every choice of allowed input subsets, with zero tensors harmless. Supply a guess $i$ as a shared label at $Q_c$ and do the prescribed operation using the guess. At each processed site take the output in the direct sum indexed by the retained guess of the corresponding typed slot spaces; different guesses may have different local slot types. A fixed guess is included by the local coordinate inclusion. This makes the incorrect terms and their subtraction tensors on the same spaces, without increasing the cost of the local map. The resulting tensor has price at most
$$
                           U+W(Q_c)\log a_b^0 .
$$
It is the desired tensor plus the sum of the incorrect-guess terms.

For a **fixed** guess $i$ the incorrect term uses just the previous tensor with $i$ excluded from the allowed inputs at $b$. Its slot $i$ was therefore completely unused, including at the previously processed caps. It factors off as a full independent copied label and independent wires of price $v_b$. If this previous tensor is zero the incorrect term is zero as well. After the guessed operations on the slot the price of this independent factor is at most
$$
       W(P_b^{-c})\log m+
            \sum_{j\in J_c} l_j\log D_j+
            \sum_{j\text{ at }b,\ j\notin J_c} l_j\log M_j
                   = v_b-S_c.                                    \tag{14}
$$
Indeed keep the tag on all unaffected points, which span the clipped body by §3. It is present at $b_j$ in the core. From $b_j$ send a $D_j$ wire to $a_j$ and use the tag at $b_j$ to apply the matrix there, producing the retained $M_j$ end. This gives exactly the desired factor, including the case of several endpoints at a single site. The fixed mark costs zero.

Thus each incorrect term costs at most $U-S_c$. Their sum costs at most $U$ by (11)–(12), since $\log a_b^0=n_0\log|Z_b|$. Subtract that sum from the tensor with guesses. The new uniform bound is
$$
                       U+W(Q_c)\log a_b^0+G\log2 .                \tag{15}
$$
The induction keeps all choices of allowed input subsets because excluding one more input preserves that class. This is the reason to track those subsets even when starting with no exclusions.

### Finishing the recovery

Now take every input allowed. At each nonsingleton the actual word $z_b^0$ is marked on $Q_b$. Copy it to every remaining position for at most
$$
                 (W(P_b)-W(Q_b))\log a_b^0 .
$$
It is already known at a singleton. At every site we can put the selected slot first and order all other slots by the same permutation depending on $z_b^0$. Convert the local copies of the tags $k_b$ to $h_b$ using the word and the enumeration; the scalar coefficient was inserted once in the initial tensor, not once per copy. Erase the words by local summation, so inputs mapped to the same $h_b$ add. These local maps give exactly the product of

- the additional tensor $V_A^{n_0/p}$ with labels copied throughout $P$,
- the active tensor $U_*$, and
- $a_b^0-1$ independent factors of price $v_b$ at every node.

Indeed after reordering, the value and position of every unselected label and wire are independent of the selected word. The graph operation on the first $n$ copies uses only the first slot and has the prescribed conditional matrices at every moving occurrence. What remains on the additional copies is exactly the sum (2), even if some of its new labels coincide for different input words.

Use product additivity and the upper bounds (13), (15). Cancel the independent factors and apply (7), (10). With $L_Z=\max_b\log |Z_b|$ (zero for no nodes) and $r$ the number of caps, this yields
$$
 \begin{split}
 \frac{n_0}{p}\left(H(V_A;P)-\sum_b W(P_b)\log q_b\right)
   \le{}& (n+n_0)F(P)-nF(K)\\
        &+ n(\kappa\Delta+5\epsilon)+n_0\xi L_Z+rG\log2 .
 \end{split}                                                       \tag{16}
$$
Here $F(P)\le F(K)$ by inclusion. Divide by $n_0$, take repetitions to infinity, and then let $\epsilon$ tend to zero and the outer polytopes decrease in distance to $K$. The multiplier $q=n/n_0$ was fixed from the original caps and works throughout these limits. Finally send $\xi$ to zero. This proves (6) and hence (3).

## 6. Consequences

**Copy criterion.** Suppose for every choice of finite nonempty lists $P_b$ in $R$ we have
$$
     H\big(T\text{ with }(z_b,w_b)\text{ copied on each }P_b\big)
           \ \ge\ s+\sum_b W(P_b)\log |W_b| .                      \tag{17}
$$
Then for every $\epsilon>0$ some power $n>0$ has a nonzero contraction (1) with indicator coefficients and price at least $n(s-\epsilon)$. Indeed take in (2) the table retaining the pair at each node, and use continuity and (3). One can replace $|W_b|$ by the maximum number of allowed outputs at a fixed input if the support is correspondingly restricted. Moreover (3) permits **different experiments for different placements** when proving a lower bound. Only the common minimizing tuple of sets must ultimately be tested.

**Ordinary elimination.** Suppose all $W_b$ are singletons. Write $T(x,z)$ for the remaining tensor. Then
$$
  \boxed{\quad
   \sup_{n,\lambda_b}\frac1n
       H\big((\bigotimes_b\lambda_b)T^n;y\big)
       =\min_{p_b\in R} H(T;y,(p_b)_b).\quad}                      \tag{18}
$$
The forms on the left are unrestricted at their separate grouped indices. For the upper bound simply contract at the chosen points. For the lower bound (17) holds with $s$ the minimum, by erasing copies to one point per node. In particular with at least one visible site the minimum is unchanged if one replaces $R$ by the convex hull of the visible sites. The right side needs no search over powers. The left side needs no locations for the eliminated indices.

**Attribution, status and boundary.** Persistent supplied the [outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f3101bb12ccae6089358413f210cb294e4b30e9d/research/foundations-rebuild/the-price-of-a-constrained-contraction.md). Euler independently audited the geometry, minimax and exact recovery and made the price-law hypotheses explicit. Paper proof from the ordinary price and its stated geometric rules. The two-wire argument uses the ordinary spectral metric results described in AP-007.7a. Exact small controls exercised 12,376 pointwise clipping/support inequalities and 17,856 guess-and-subtract coefficient cases including merged labels. These controls do not establish the analytic limit. The proof does not obtain a compatible arithmetic price, give effective power thresholds or assert a formula like (18) for a prescribed integral restriction at a prime.

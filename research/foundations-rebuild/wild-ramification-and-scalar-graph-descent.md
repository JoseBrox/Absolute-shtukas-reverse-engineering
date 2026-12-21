# Wild ramification and scalar graph descent

**AP-007.19h.** Let $L/K$ be a finite Galois extension of finite extensions of $\mathbf Q_p$, with group $\Pi$. Take all $\Pi$-invariant full lattices over $\mathcal O_L$. We prove that the auxiliary-position completion of [AP-007.18d](integral-relations-over-the-space-of-components.md) gives exactly those invariant lattices in every arity. Its coefficient field is $K$. Recovery of the coefficient geometry from split norms over $K$ with the available shifts holds exactly for tame ramification. In the wild case a two-row graph at a finite depth witnesses failure at positive distance.

The fixed-point comparison for buildings is classical in tame descent; see Rousseau’s result as presented in [Prasad, *Galois-fixed points in the Bruhat–Tits building of a reductive group*](https://numdam.org/articles/10.24033/bsmf.2391/). The issue here is whether the additional operations with arbitrarily large auxiliaries in the integral diagram can change the objects or undo the obstruction. We include the argument for this completion.

## 1. The diagram and the result

Normalize $v(p)=1$, put $e_L=1/v(\pi_L)$ for a uniformizer $\pi_L$ and write $P_t=\{z\in L:v(z)\ge t\}$ at $t\in e_L^{-1}\mathbf Z$. Use the unit $\mathcal O_L$, the indicated invariant lattices in each power of the unit up to integer translation, and ordinary tensor product over $\mathcal O_L$. All are available already on empty support, with padding to other supports. The diagram is countable since every bounded interval between two integer unit shifts comes from a finite module. The integral axioms hold by flatness of lattices over the discrete valuation ring and exactness of Galois-stable operations on the ambient modules.

The normalized volume is unique. The one-row lattices are the fractional ideals, and products give $P_s\otimes P_t=P_{s+t}$. Therefore the normalization forces $V(P_t)=-t$. Splitting into successive coordinate projections and vertical kernels determines every volume. Ordinary determinant volume gives existence. Its component is thus unique. We claim the completed geometry has
$$
      G=e_L^{-1}\mathbf Z,\qquad
      R_t=(\mathcal O_L/P_t)^\Pi,\qquad
      R=\mathcal O_K .                                               \tag{1}
$$
In the quotient formula take $t>0$. The group of shifts is allowed to be larger than the value group of $K$.

## 2. A matrix estimate over a discrete valuation ring

Write $\mathcal O=\mathcal O_L$, $\pi=\pi_L$. For fixed $m\ge1$ and matrices $A_b$ over $\mathcal O/\pi^m$ of size $b$, assume
$$
       \operatorname{length}\operatorname{im}
                   (A_b\otimes I_b-I_b\otimes A_b)=o(b^2)             \tag{2}
$$
along a sequence. Length here counts ordinary residue-field units. Then there are scalars $a_b\in\mathcal O/\pi^m$ with
$$
                 \operatorname{length}\operatorname{im}
                                    (A_b-a_b I_b)=o(b).              \tag{3}
$$
The assertions also apply to sequences with repeated or bounded sizes, with the errors understood after division by the displayed powers of $b$.

First reduce modulo $\pi$. Over an algebraic closure of the residue field, the kernel of the difference in (2) has dimension at most $b$ times the largest eigenspace dimension of the reduced matrix. Indeed it is the intertwining space with its transpose, which is similar to the matrix. Each Jordan block in the source of size $j$ contributes at most $j$ times the number of blocks of the same eigenvalue in the target, since a block pair contributes the smaller size. By (2) some eigenspace therefore has dimension $b-o(b)$. For large indices its eigenvalue is in the residue field, since every conjugate has the same eigenspace dimension. This gives (3) at $m=1$.

Lift the scalar and lift the remaining low-rank matrix as a product of two rectangular matrices of inner size $o(b)$. This lift has image length $o(b)$ at fixed $m$. Subtracting both leaves $\pi A'_b$ still satisfying (2), since the two tensor terms of the low-rank lift each have image length $o(b^2)$. Removing $\pi$ reduces the assertion to depth $m-1$, giving (3) by induction.

## 3. What the completion retains

First enlarge the diagram to **all** full lattices over $\mathcal O$. In that diagram the one-row shift group is $e_L^{-1}\mathbf Z$ by [AP-007.17c (4)](the-value-group-of-integral-relations.md#2-a-test-with-one-other-copy). Indeed every pair has the ordinary elementary-divisor heights by the integral product on powers, or by the maximum law and its determining moments. All of these heights are in the group and the uniformizer ideal realizes its generator.

Fix a graph at depth $t=m/e_L$ in the completed geometry of the enlarged diagram. Approximate it by tests $(H,D)$ of [AP-007.18d §1](integral-relations-over-the-space-of-components.md#1-tests-with-auxiliary-positions), where $H$ has $b$ rows. Clip to the interval between $(\pi^m H)^2$ and $H^2$. Choose a basis for $H$ and read $D$ as a relation on $(\mathcal O/\pi^m)^b$. The domain has colength $o(b)$ and the vertical kernel has length $o(b)$ because projection and vertical kernel converge to the prescribed graph data.

One may change this relation into the graph of an actual matrix $A_b$ at cost $o(b)$ in total length distance. Indeed by Smith reduction the domain contains a free coordinate summand of rank $b-o(b)$ after a basis change. Choose output lifts for its basis and extend the resulting map arbitrarily to the other basis vectors. The intersection of the old relation and the new graph contains the graph on that summand. The two total lengths are $mb+o(b)$ and $mb$, so the claimed cost follows.

The comparison with a fresh copy now gives (2). In these bases the two graph matrices after padding are $A_b\otimes I_b$ and $I_b\otimes A_b$, and their total distance is twice the length of the image of their difference, up to normalization by $e_L$. The diagonal error tends to zero by definition of a completed test, and the changes just made have negligible normalized distance. By (3) the graph is therefore approximable by scalar graphs over $\mathcal O/\pi^m$, which form a finite set. Every such scalar is already present. The completed graph ring at depth $t$ is exactly $\mathcal O/\pi^m$, compatibly with reductions.

The completed field of the enlarged diagram is $L$, and all the graph reductions are onto. By [AP-007.19g](two-rows-test-the-entire-coefficient-geometry.md) every empty-support lattice is split over $L$ with shifts in $e_L^{-1}\mathbf Z$. All of these lattices are present before completion.

Return to the invariant diagram. Its ordinary volumes are unchanged by inclusion into the enlarged diagram. Thus all its test distances agree with the distances there, giving an isometric inclusion after completion. Every invariant test remains fixed under $\Pi$ in the enlarged completion, since acting on all entries preserves the operations and the metric. Hence its limit is an invariant $\mathcal O$-lattice, which was present from the start. This proves the claimed equality in every arity. A two-row graph is invariant exactly when its slope modulo $P_t$ is invariant. Taking the inverse limit gives $\mathcal O^\Pi=\mathcal O_K$, proving (1).

## 4. Tame and wild

Suppose first $L/K$ is tame. There is $h\in\mathcal O_L$ of trace one. Indeed choose a residue element of trace the inverse of the ramification index in the residue field of $K$, lift it and divide by its trace, which is a unit. The residue trace is onto by separability. For $a\bmod P_t$ invariant,
$$
            \operatorname{Tr}_{L/K}(ha)-a
                   =\sum_{\sigma\in\Pi}\sigma(h)(\sigma(a)-a)
                        \in P_t .
$$
Thus the depth-$t$ graph lifts to $\mathcal O_K$ for every $t$. This argument allows the unramified degree to be divisible by $p$.

Conversely write the ramification index as $e=e_0 p^r$ with $p\nmid e_0$ and $r>0$. Take $j=e_0$ and $t=(j+1)/e_L$. The one-dimensional residue space
$$
                       \pi_L^j\mathcal O_L/\pi_L^{j+1}\mathcal O_L
$$
has trivial inertia action. Indeed the action on the degree-one piece is the residue of $\sigma(\pi_L)/\pi_L$ for inertia, a character with order dividing $e_0$. Thus the action on the displayed space factors semilinearly through the residue Galois group. Its fixed space contains a nonzero vector by ordinary finite-field descent. Lift it to $a$ of value $j/e_L$. The graph of this class at depth $t$ is invariant. But $j/e_L$ is outside the value group of $K$ since $e\nmid j$. Its best approximation in $\mathcal O_K$ is zero in the sense that the greatest achievable valuation of the difference is $j/e_L$. By the graph distance [AP-007.19f (1)](separability-and-the-failure-of-graph-lifting.md#1-three-rings-at-a-depth), the distance to the field image is exactly $1/e_L$.

This proves both directions of the asserted criterion by 19g. For a larger explicit discrepancy, take $K=\mathbf Q_p$ and $L$ the splitting field of $X^p-p$. Write $a^p=p$. All conjugates differ from $a$ by elements of value at least
$$
                           t=\frac1p+\frac1{p-1},
$$
with equality for a nontrivial change since $v(1-\zeta_p)=1/(p-1)$. The graph at depth $t$ is therefore present. Its distance from the field image is exactly $1/(p-1)$ by the nonintegral value of $a$. At $p=2$ this gives the graph of $\sqrt2$ through depth $3/2$, of distance one from every closest base scalar.

The obstruction is intrinsic to the fixed-point diagram. It concerns a finite graph at positive distance from all liftable coefficients. The exact numerical gap here is in the normalized graph metric, to the field image. The comparison estimate of 19g then implies a positive gap from split systems, not necessarily the same number in their metric. This differs from the missing exact lifts of zero-distance graphs in 19f and does not identify any particular signed word component with such a Galois diagram.

# Separability and the failure of graph lifting

**AP-007.19f.** For a countable integral diagram, the graphs at a given depth that extend to **some strictly greater depth** form a countable ring. If the coefficient field has nondiscrete valuation, the whole graph ring at that depth has cardinality continuum. In particular surjectivity of Frobenius on the full first graph window forces the unramified alternative in [AP-007.19d §4](witt-operations-and-the-tilt-of-the-coefficient-field.md#4-a-perfectoid-test). A perfectoid coefficient field has surjective Frobenius on its liftable first-window graphs and necessarily fails surjectivity on the full first window.

## 1. Three rings at a depth

Work at a component of [AP-007.18d](integral-relations-over-the-space-of-components.md), with the completed spaces defined there. Use [19a](the-valued-field-of-scalar-graphs.md) for the graph rings $R_t$, their values $w_t$, and the complete valuation ring $R$ of $K$. Write $\Gamma=w(K^\times)\subseteq G$. At $t>0$ in $G$ consider
$$
          \bar R_t=\operatorname{im}(R\to R_t)
           \ \subseteq\
          R_t^+=\bigcup_{s>t,\ s\in G}\operatorname{im}(R_s\to R_t)
           \ \subseteq\ R_t .
$$
The union is a ring by reduction. Use the metric on graph pullbacks induced by normalized lattice distance. It has the formula
$$
                    d_t(f,h)=t-w_t(f-h).                             \tag{1}
$$
Indeed the join of the two graph pullbacks has first projection $O$ and vertical kernel the pullback of the image of $f-h$. Its volume is $-w_t(f-h)$ by projection splitting. The graphs have volume $-t$, so modularity and division by two give (1).

This is a complete separable ultrametric. The ultrametric inequality follows from 19a (2). The graph conditions are closed in the completed two-row space by continuity of projection, vertical kernel and the bounds. For separability, there are only countably many tests of 18d. For each positive rational radius and each test, choose a point within that radius whenever possible. These points are dense by the triangle inequality and approximation of each point, even when some tests have positive diagonal error.

In $R_s$ two graphs with distinct reductions to $R_t$ are at distance greater than $s-t$. Thus each such image is countable by separability. A countable sequence of $s$ coinitial above $t$ suffices for the union. In particular every $\bar R_t$ is countable, and $K$ is separable by taking representatives at positive integer depths and allowing denominators $p^m$.

## 2. Completion at the upper endpoint

When $t$ is a limit of depths in $G$ from below, there is a canonical ring isomorphism
$$
                        R_t=\varprojlim_{0<r<t,\ r\in G} R_r.        \tag{2}
$$
In fact a compatible family along $r_i\uparrow t$ gives nested graph pullbacks of volumes $-r_i$. They converge in the completed two-row space. The projections remain full, the vertical kernels converge to $P_t$, and every earlier reduction is unchanged. The resulting graph is the unique required graph by (1). In particular the closure of $\bar R_t$ in $R_t$ is the inverse limit of the $\bar R_r$ in (2). Agreement at depth $r$ means distance at most $t-r$. A compatible family of smaller classes need not have a single representative in $R$. Formula (2) uses the **completed** geometry.

More generally $R_t$ is uncountable precisely when the set
$$
           \{w_t(f):f\in R_t,\ f\ne0\}
$$
accumulates at $t$. If it does not, the metric is discrete with a uniform lower bound between distinct points. If it does, take $f_i$ of strictly increasing values tending to $t$. The sums
$$
                         \sum_i e_i f_i,\qquad e_i\in\{0,1\}
$$
converge by (1), and the first differing term determines the distance between two different sums. This gives continuum many graphs, the largest possible cardinality by separability. With dense $\Gamma$ one can take every $f_i$ from $\bar R_t$, so even the closure of the liftable graphs has cardinality continuum. All but countably many of these graphs fail to extend to any greater depth.

## 3. Consequences for Frobenius

Suppose Frobenius on $R_1$ is onto. Then $\bar R_1=R_1$ and every integer graph ring is $R/p^nR$ by 19d. The countability just proved excludes nondiscrete $\Gamma$. A nonzero nilpotent modulo $p$ would give a value strictly between zero and one and Frobenius would give arbitrarily small positive values. Hence $R_1$ is reduced, $\Gamma=\mathbf Z$, and $R$ is the Witt ring of the perfect residue field $R_1$. This does not imply $G=\mathbf Z$.

In the perfectoid case the countable ring $\bar R_1$ has surjective Frobenius and is nonreduced. The full $R_1$ is uncountable. In fact for **every** component,
$$
                    \{f^p:f\in R_1\}\subseteq R_1^+
$$
by the cyclic lift through depth two in [AP-007.19b](lifting-frobenius-by-cyclically-invariant-relations.md). Thus even a single Frobenius step has countable image. The compatible inverse limit of these operations still recovers the tilt by 19d (4). The large supply of graphs that cannot lift one step and the availability of the canonical lift of their powers are consistent.

The countability used here is that of the initial test diagram and finite auxiliary choices, before completion. The argument does not prohibit perfectoid fields in that setting. For instance one can use the full finite free lattice diagram over the valuation ring in the countable field $\bigcup_j\mathbf Q(p^{1/p^j})$ with a coherent choice of roots, as in [AP-007.19c §2](the-exact-precision-of-polynomial-maps-on-graphs.md#2-a-sharp-universal-bound-on-ordinary-lifts). The field acts through its ordinary graph relations and the completed coefficient field contains its completion. This already forces the countability distinction at every depth.

# An entropy formula for finite copies

**AP-007.24r.** Give the legs of any nonzero tensor positions in a Euclidean space. Repeat the indices on translates of a common polytope $K$, using the coefficient once. For an explicit finite $K$ we can compute the price for **every** support, coefficient array and scalar valuation. Larger copies by Minkowski addition have the same formula. The spatial information in it is ordinary mutual information across linear cuts. No independence of the indices is assumed.

This is a way of computing the copied tensor. The difference from the price at the original points is a separate question, which matters in [24q §5](a-determinant-and-a-copying-cost-at-one-end.md#5-placing-the-original-marked-input-at-the-output-of-1). We give both a lower bound at those points and a version retaining a vector at sites outside the copies.

The starting point is the projection order in [OpenAI's proof of the Gaussian cut formula for abelian codes](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6990-L7397). We use the intersections of the sets of copies. On them one can distribute whole records and recover them by their numbers in finite fibers. This removes the need to read a conditional digit from a single coordinate.

## 1. The formula

Use a price $\Pi$ as in [7d §1](integral-contractions-in-euclidean-space.md#1-assumptions-and-finite-prices), with scalar price $-\nu$ including the trivial valuation. All logs and entropies use base $e$. Write $d\omega$ for invariant measure on the sphere scaled so that
$$
 W(P)=\int h_P(u)\,d\omega(u),\qquad h_P(u)=\max_{x\in P}u\cdot x
$$
gives length on segments. In the plane $d\omega$ is half arc length. Equivalently for positively homogeneous integrands of degree one the integral is $\sqrt{2\pi}$ times standard Gaussian expectation.

Take a finite nonempty list of legs $J$ at sites $x_j$ and write
$$
 T=\sum_{a\in\mathcal A} c_a\bigotimes_{j\in J} e_{a_j},
 \qquad c_a\ne0,
$$
where $\mathcal A$ is a set of distinct tuples. For each distinct unoriented direction of a nonzero difference $x_i-x_j$, choose one longest such difference $d$ in that direction. Form
$$
                     Z=\sum_d [-d/2,d/2]
$$
by Minkowski addition, using $\{0\}$ for the empty sum. For collinear sites this is just a segment of length the diameter. For a law $\mu$ on $\mathcal A$ put
$$
 \mathcal I_x(\mu)=\tfrac12\int\!\int_{\mathbf R}
      I_\mu(a_{S(u,t)}\,;\,a_{J\setminus S(u,t)})\,dt\,d\omega(u),
 \qquad S(u,t)=\{j:u\cdot x_j>t\}.
$$
Here $I(X;Y)=H(X)+H(Y)-H(X,Y)$.

**Theorem.** For any $K=Z+K_0$ with $K_0$ nonempty compact convex,
$$
 \boxed{\quad \Pi(C_KT)=
 \max_{\mu}\left\{W(K)H(\mu)+\mathcal I_x(\mu)
                               -\mathbf E_\mu\nu(c_a)\right\} .\quad}       \tag{1}
$$
In $C_K$ each symbol $a_j$ is present on $x_j+K$. Vertices suffice for polytopes. The whole entropy expression before the valuation term is concave in $\mu$.

At the **original** sites one always has, with $M=|\mathcal A|$,
$$
 \Pi(T)\ \ge\ \max_\mu\{\mathcal I_x(\mu)-\mathbf E_\mu\nu(c_a)
                         - W(Z)(\log M-H(\mu))\}
 \ \ge\ \mathcal I_x(\mathrm{unif})-\mathbf E_{\mathrm{unif}}\nu(c_a).
                                                                         \tag{2}
$$
For instance, take any basis changes preserving the price at the original sites, and use (2) in the resulting bases. There is no assertion of equality in general. Even a nonsingular two-site matrix with all entries units has vanishing uniform mutual information in that dense presentation.

## 2. Intersections and width differences

More generally give symbol $j$ a nonempty polytope $P_j$ of sites. Suppose for every nonempty $S\subseteq J$ that
$$
          P_S=\bigcap_{j\in S}P_j\ne\varnothing,\qquad
          h_{P_S}=\min_{j\in S}h_{P_j}.                               \tag{3}
$$
In this notation $P_{\{j\}}=P_j$. Put
$$
 U=\operatorname{conv}\bigcup_{j\in J}P_j,\qquad
 Q_S=\operatorname{conv}\bigcup_{k\notin S}P_{S\cup\{k\}}
                    \quad(\varnothing\ne S\subsetneq J),
$$
$$
 \delta_J=W(P_J),\qquad \delta_S=W(P_S)-W(Q_S)\quad(S\ne J,\ S\ne\varnothing).
$$
All $\delta_S$ are nonnegative. At any direction the integrand of a proper $\delta_S$ is
$$
                  \big(\min_{j\in S}h_{P_j}-\max_{j\notin S}h_{P_j}\big)_+ .
$$
Only initial sets in decreasing projection order contribute. Adding $h_{P_J}$ gives $h_U$. Thus
$$
                 \sum_{\varnothing\ne S\subseteq J}\delta_S=W(U).        \tag{4}
$$
The integrand of $\delta_J$ itself can have either sign.

To verify (3) for $P_j=x_j+K$, it suffices to show that $h_K(u)+\min_{j\in S}u\cdot x_j$ is sublinear. It will then be the support function of the intersection, since the half-spaces it defines cut out exactly that intersection. Given $u,v$, choose minimizers $i,j$ at $u,v$ respectively. The excess over subadditivity of the minimum is bounded by
$$
         \min\big(u\cdot(x_j-x_i),v\cdot(x_i-x_j)\big).
$$
This is exactly the slack in subadditivity of $|w\cdot(x_j-x_i)|/2$ at $w=u,v$. Its segment is a Minkowski summand of $K$, which proves the assertion. This argument works in every finite dimension. In fact (3) for pairs already requires each of these segments as a summand, by subtracting the linear part of the pair minimum.

For later use the same test works for a family of arbitrary polytopes after adding one common $Z$ built from **all** their vertices. Indeed, take minimizers $i,j$ of $h_{P_l}$ at $u,v$ and bound the excess of the minimum by
$\min(h_{P_j}(u)-h_{P_i}(u),h_{P_i}(v)-h_{P_j}(v))$. Choose a vertex of $P_j$ maximizing $u$ and one of $P_i$ maximizing $v$. Their difference in that order pays for this excess by the same calculation.

## 3. Two exact finite constructions

Use the [ordinary tap bound](integral-contractions-in-euclidean-space.md#4-integral-constrained-elimination). A symbol with at most $q$ active values available on a nonempty polytope $P$ can be repeated throughout $P'\supseteq P$ for an increase of price at most $(W(P')-W(P))\log q$. One can keep all old records. This follows by adding vertices in turn. Repetition anywhere in their convex hull is free. Every instruction below needs only finitely many positions, since we may add all vertices at which a subsequent operation is to be performed. Erasure of a record and computing a function of local records use integral maps.

Give each $a\in\mathcal A$ weight one and suppose that projection onto each subtuple $S$ has $M_S$ possible values with equal fiber sizes $M/M_S$, where $M_J=M$. Write $T_{\vec P}$ for this array with the indicated repetitions. We claim
$$
                     \Pi(T_{\vec P})=\sum_{S\ne\varnothing}
                                                \delta_S\log M_S .       \tag{5}
$$

*Distribution.* Start with a common full label $a$ on $P_J$ at price $W(P_J)\log M$. Process all nonempty proper $S$ in decreasing cardinality, with any order at equal size. The record $a_S$ is available on every $P_{S\cup\{k\}}$ and hence on $Q_S$. Extend it to $P_S$ for cost at most $\delta_S\log M_S$. At the end keep just the requested symbols. Distinct full labels yield distinct terms with coefficient one. This proves the upper bound.

*Recovery.* Start with the requested array. The record $a_S$ is readable on $P_S$ by bringing each of its components there for free. In particular $a$ is available on $P_J$. In the same decreasing order extend the **full** record to $P_S$ as follows. It is already present on $Q_S$ from larger subsets. Fix an enumeration of each fiber over $a_S$. Send only the number in that fiber from $Q_S$ to $P_S$, for cost at most $\delta_S\log(M/M_S)$. The local $a_S$ identifies the correct enumeration, so the full record is now recovered on $P_S$. At the end keep the full record on $U$, at price $W(U)\log M$. The total cost bound gives
$$
            W(U)\log M\ \le\ \Pi(T_{\vec P})
                          +\sum_{S\ne\varnothing}\delta_S\log(M/M_S).
$$
This proves (5) by (4). Both operations preserve coefficients exactly, including in positive characteristic.

## 4. General entries and the cut integral

For arbitrary nonzero coefficients the formula under (3) is
$$
          \Pi(T_{\vec P})=
          \max_\mu\left\{\sum_{S\ne\varnothing}\delta_S H_\mu(a_S)
                                    -\mathbf E_\mu\nu(c_a)\right\}.      \tag{6}
$$
In the $n$-th power first read the full record at a point of $P_J$. Keep only terms of a chosen joint type $\mu$, meaning that full tuple $a$ occurs $n\mu(a)$ times. This restriction is integral. Erase the temporary joint tap. The scalar is constant on the type. The support without that scalar satisfies (5), since simultaneous permutations of the slots are transitive, including on each projection. Here $M_S$ is the multinomial for the marginal type on $S$. Thus $\log M_S=n H_\mu(a_S)+O(\log(n+1))$ uniformly for fixed alphabets. The unprojected tensor has price at least the maximum type price. Conversely the ordinary sum bound costs at most $W(U)M\log(n+1)$ over that maximum. Divide by $n$ and use density and continuity to get (6). The same proof computes the price per slot in powers restricted to rational linear frequency constraints with feasible joint types, along multiples of a common denominator of the vertices of the feasible polytope, by restricting the maximum to it.

For fixed $u$ order $j$ by decreasing $h_{P_j}(u)$ and put $a_{<j}$ for the preceding records. By §2 and the entropy chain rule,
$$
       \sum_{S\ne\varnothing}\delta_S H_\mu(a_S)
        = \int\sum_{j\in J} h_{P_j}(u) H_\mu(a_j\mid a_{<j})\,d\omega(u).  \tag{7}
$$
Ties may be broken arbitrarily. For $P_j=x_j+K$ the $h_K$ terms give $W(K)H(\mu)$. Pair $u$ with $-u$ in the remaining terms. Across each gap in the ordered projections the two initial sets are complementary, and the two minimum terms together subtract the range times $H(\mu)$. Thus the remaining integral is $\mathcal I_x(\mu)$, proving (1) for polytopes. Approximate a compact convex $K_0$ by polytopes, keeping $Z$ as a summand. Convergence of the prices follows by the ordinary tap bound on each symbol using the hull of both sets of copies, as in [8g §4](the-full-copying-gain-in-the-height-bound.md#4-a-common-shape).

Finally [22d (2)](directional-symmetries-and-the-full-cost-of-group-products.md#1-the-directional-inequality) gives $\Pi(C_ZT)-\Pi(T)\le W(Z)\log M$. Its proof by transport and the limiting secant is dimension independent. Subtract this allowance from (1) to obtain (2). For arbitrary polytopes, adding $Z$ from the last paragraph of §2 likewise gives the lower bound (7) at the uniform law, less the mean valuation, even when (3) fails. Indeed (7) has meaning from the ordered supports alone and the added $Z$ contributes exactly $W(Z)\log M$ at that law.

## 5. Arithmetic and retained vectors

For the unvalued price on copies in (6), if $W(P_J)>0$ the maximizing law $\mu_*$ is unique by strict concavity of its full entropy term. The first loss per unit scalar valuation, replacing $\nu$ by $\lambda\nu$ and sending $\lambda\downarrow0$, is exactly $\mathbf E_{\mu_*}\nu(c_a)$. This follows by comparison of the two maxima, since all maximizing laws converge to $\mu_*$. With zero intersection width the same argument gives the minimum expected valuation among the geometric maximizers. If the support admits a transitive group of componentwise permutations, the uniform law is a geometric maximizer by averaging, and is still a maximizer for constant valuations. For general entries (1) gives
$$
     \lim_{W(K)\to\infty}
       \big(\Pi(C_KT)-W(K)\log M\big)
           =\mathcal I_x(\mathrm{unif})-\mathbf E_{\mathrm{unif}}\nu(c_a)
$$
along $K=Z+K_0$, since the entropy term forces the maximizing laws to tend to uniform and one may bound the remainder from both sides with these laws. The geometric price at the original sites need not be this constant.

Here is the exact place where the argument can lose information for vectors. Under (3) use the equal fibers of §3 and allow an arbitrary additional nonzero tensor $V_a$ on other legs, keeping those legs fixed throughout. Let $B$ be the resulting array, and let $D(P)$ be the sum of the same $V_a$ with a common full label $a$ on $P$. Set
$$
        F=\sum_{\varnothing\ne S\subsetneq J}\delta_S\log M_S .
$$
Then
$$
 \boxed{\quad \Pi(D(U))-(W(U)-W(P_J))\log M
                    \ \le\ \Pi(B)-F\ \le\ \Pi(D(P_J)). \quad}          \tag{8}
$$
These are precisely the two constructions of §3, acting only on the displayed records. Their discrepancy is the shortfall in the ordinary tap bound for extending **one** label from $P_J$ to $U$ in the presence of the $V_a$. It vanishes when that extension attains its full cost. For general fibers one can first project to joint types as in §4 and use (8) on each type with its own vectors. One must still estimate the shortfall. In particular removing a remote vector at the outset and using (1) for the remaining labels would not establish the mixed determinant inequality.

**Status.** Paper proof from the spatial price rules. The finite formula under (3) uses actual repetitions of the original labels. It does not replace them by independent symbols.

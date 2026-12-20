# Integral contractions in Euclidean space

**AP-007.7d.** The whole constrained contraction formula of [AP-007.7b](the-price-of-a-constrained-contraction.md) holds over a nonarchimedean valued field using only integral operations. The coefficients in the optimizing graph contractions can still be taken to be zero or one, even for one prescribed valuation. For unrestricted integral linear contraction this gives the particularly simple rule
$$
 \boxed{\quad
   \sup_{n\ge1,\ \ell_j}\frac1n
       \Pi\big((\bigotimes_j\ell_j)T^n;y\big)
       =\min_{z_j\in\operatorname{conv}(y)}\Pi(T;y,z).\quad}          \tag{1}
$$
The forms may couple all copies at their own site and have entries $0,1$. In their planar setting this applies sample by sample to the [local laws of the simultaneous comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L215-L239). The formulas are variational identities, with no choice of an optimizing sequence asserted to work at all primes simultaneously.

The proof below works in mixed characteristic. It does not need a trivially valued subfield, a curvature theorem or a geodesic completion of a valued spectral point. We use the [price extension theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/prices.tex#L69-L181) of OpenAI, *The matrix multiplication exponent is nine fourths*, and finite exterior algebra. The extension theorem is more general than the ordinary price result in AP-007.7a §1. We spell out the passage to the integral formulas because both control of the new sites and integrality of the recovery operations matter.

## 1. Assumptions and finite prices

Let $k$ have a real nonarchimedean valuation $\nu$, possibly trivial, with valuation ring $\mathcal O$. In a finite-dimensional Euclidean space suppose a price $\Pi$ obeys the [three tensor rules](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L174-L185), with the corresponding normalized mean width $W$ in this dimension. Products add, the price of a scalar is $-\nu$, integral maps at a point cannot increase price, and direct sum on all sites of a finite nonempty set $S$ takes the soft maximum of scale $W(S)$. The soft maximum of $b_i$ at scale $D>0$ is $D\log\sum_i e^{b_i/D}$, with ordinary maximum at scale zero. Use natural logs. Group all indices at each site. Zero has price $-\infty$ and all nonzero prices are finite.

Take a finite list of visible sites $y$ and a nonzero tensor $T$ there with further indices $j$ whose placements are variable. Insert a trivial visible site if necessary. With all indices at one point every nonzero tensor has the value $-\nu_{\min}(T)$, minus the least valuation of an entry, by a coordinate projection and its converse after scaling.

On a list of at least two sites, a finite valued price of scale $D>0$ is defined by the same rules using the direct sum only on the **whole** finite list, with parameter $D$. There need be no given placement. For a wire $E_{ab}(m)$ its price is $d(a,b)\log m$ with $0\le d(a,b)\le D$, by comparing powers with binary wires. Joining wires gives the triangle inequality. Moving an index of dimension $m$ from $a$ to $b$ costs at most $d(a,b)\log m$ in either direction by integral contraction with a wire. For any nonzero array $U$ on that list,
$$
 -\nu_{\min}(U)\ \le\ p(U)\ \le\
 -\nu_{\min}(U)+ D\sum_i\log\dim_i(U).                             \tag{2}
$$
Use a coordinate for the lower bound and expand into coordinates for the upper bound. These observations apply to $\Pi$ on any finite set of positive diameter, and there the wire distance is Euclidean.

We use the following part of the cited extension theorem. For a nonzero array $U$ on old and new sites, the supremum of normalized old prices after integral linear contraction at the separate new sites in powers equals the least price of $U$ in a finite valued extension of the **same scale**. The extension agrees on all old tensors with trivial new factors. One can also prove this by [AP-007.7a §1](ordinary-contractions-and-moving-indices.md#1-least-extension). In its increment estimates first divide every tensor by an entry of least valuation. The integral normalized tensor has a unit entry and supplies the unit, and its coordinate expansion costs at most the right side of (2) with the scalar term removed. Restoring each scalar adds its price exactly times its multiplicity. A form on a direct sum is integral exactly when its restrictions to the blocks are, so the binomial identity there is unchanged.

## 2. Uniqueness inside a finite list

In a finite valued price let $a,b$ have distance $l>0$. If $c$ satisfies
$$
             d(a,c)=t l,\qquad d(c,b)=(1-t)l                  \tag{3}
$$
we say it is at fraction $t$. We need the following two facts.

1. If two indices independently have positions satisfying (3) at the same $t$, each with its own pair of endpoints, the price is at most $(1-t)p_{00}+tp_{11}$, with $p_{ij}$ the simultaneous endpoint prices. This conclusion also holds for any finite number of moving indices.
2. In particular two sites at the same fraction of the same pair are at distance zero.

Here is a finite proof of the first fact using the [one-index exterior identity](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L407-L492) and the [integral midpoint induction](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L843-L993) of OpenAI, with arbitrary $t$ throughout. This avoids inserting any new points. We include the details that allow (3) to refer just to the distances in a finite price.

For one moving index of dimension $m\ge2$ write $N_0,N_1$ for its endpoint prices. In power $n$ its dimension is $Q=m^n$. For any $|c_0|\le l\log m$ choose $1\le h<Q$ with
$$
 R=\binom Qh,\qquad R_\pm=\binom Q{h\pm1},\qquad
                   \frac l n\log(R_\pm/R)=\pm c_0+o(1).
$$
For $0<c_0<l\log m$ take $h=\lfloor Q e^{-n c_0/l}\rfloor$ for sufficiently large $n$. At $c_0=l\log m$ take exactly $h=1$. For $c_0<0$ reflect the choice ($h\mapsto Q-h$), and for zero take a middle level.

With $L_i$ creation and $D_j$ contraction on the exterior algebra in dimension $Q$, use
$$
                     D_j L_i+L_i D_j=\delta_{ij} I
$$
on grade $h$. This identity is integral in the ordered subset bases. Multiply the original power by an $R$-wire between $a,b$ and replace $\delta_{ij}I$ by its two terms, summing over the old index $j$, with $i$ the new moving index. The row and column of $I$ remain at $b,a$. Denote the summand prices minus $l\log R$, divided by $n$, by $p_+,p_-$. Ignore a zero summand. Their maximum bounds the original price above up to $D\log 2/n$.

Both normalized prices at either endpoint are at most the corresponding original price, by applying the entire operation there with the wire. At a fraction $s$ satisfying (3) with $t$ replaced by $s$ we also have
$$
                 p_+(s)\le N_1+(1-s)c_0+o(1),\qquad
                 p_-(s)\le N_0-s c_0+o(1).                         \tag{4}
$$
For the first bound create at the moving site and contract with the old index at $b$. The dimensions on the two subsegments are $R,R_+$. For the other, contract at $a$ and create at the moving site, using $R_-,R$. The maps use $0,\pm1$. Taking $c_0=N_0-N_1$, allowed by transport, proves the one-index claim.

Induct on the number of moving indices, separating the first from all others. Write $N_{ij}$ for the two-by-two endpoint table and $\Delta=N_{01}+N_{10}-N_{00}-N_{11}$. The one-index bound and induction give
$$
             p(t)\le (1-t)N_{00}+t N_{11}+\alpha\Delta
                        \qquad\text{for }\alpha=t(1-t).             \tag{5}
$$
If the bound is known for all tensors at $\alpha$, use the exterior split on the first index with
$$
                   c_0=(N_{00}+N_{01}-N_{10}-N_{11})/2 .
$$
Apply (5) to each summand, with the two exterior indices stationary. Its coefficients are nonnegative and sum to one, so normalization by the same wire price is valid. For the plus summand the bound on entry $01$ can be replaced by $N_{11}+c_0=N_{01}-\Delta/2$ by (4). For the minus summand replace entry $10$ by $N_{00}-c_0=N_{10}-\Delta/2$, up to vanishing errors in both replacements. This gives (5) at $\alpha/2$ after $n\to\infty$, for either sign of $\Delta$. Iterate. A moving index of dimension one or endpoints at distance zero can be omitted by transport.

Apply this assertion to the two ends of a binary wire, with the same endpoint pair. At either common endpoint its price is zero. This proves the second fact. In Euclidean space the first fact gives joint convexity. Common translations leave the price unchanged by (2), since a bounded convex function on a line is constant.

**Limit form.** Within finite prices at a common scale, suppose two sites have distances to the two given endpoints tending to the same pair $(tl,(1-t)l)$, with endpoint distance tending to $l$. Their mutual distance tends to zero. Otherwise take a converging subnet of the price data on those four sites with distance bounded below. For this step it suffices to retain the common product, scalar, restriction and ordinary sum bounds on the four sites after trivial padding. The ordinary sum bound still costs at most $D\log 2$ for two terms. The intervals (2) are compact for every nonzero tensor. The proof just given passes to that limit, a contradiction.

## 3. Moving indices using integral linear forms

We can now use [AP-007.7a (5)](ordinary-contractions-and-moving-indices.md#2-a-formula-along-segments) with $\Pi$, allowing **only integral forms** at the new sites. In detail let $U$ have additional indices $j$ to be placed at $p_j(t_j)=(1-t_j)a_j+t_j b_j$ with $l_j=\|a_j-b_j\|>0$. Give each such index its own new site, with wires of dimensions $\lfloor L e^{u_j}\rfloor,L$ to the two endpoints, where $u_j\ge0$. If $G_L$ is the supremum of the normalized values after integral contractions at those new sites on powers, then
$$
 \lim_{L\to\infty}\left(G_L-\sum_j l_j\log L\right)=
         \min_{t\in[0,1]^J}
          \left(\Pi(U;y,(p_j(t_j))_j)+\sum_j u_j l_j t_j\right).
                                                                    \tag{6}
$$
Placing and contracting gives the upper bound. For the reverse, add visible meshes on all segments with mesh size tending to zero. This changes neither the contracted evaluations nor the scale $D$ of the visible data since the endpoints are already visible. Assume at least one moving index. Use the same-scale minimizing extension in §1. If $z_j$ are the new sites, write $r_j=d(a_j,z_j)$ and $s_j=d(z_j,b_j)$ in this extension. Then
$$
 G_L-\sum_j l_j\log L
  =p(U;y,z)+\log L\sum_j(r_j+s_j-l_j)
                   +\sum_j r_j\log(\lfloor Le^{u_j}\rfloor/L).
$$
The first term is bounded below by (2), and the last two are nonnegative for integral $L$. Hence every triangle excess tends to zero. Pick mesh points with fractions $t_j$ closest to $r_j/(r_j+s_j)$. By §2 their distances from $z_j$ tend to zero, as one sees on each subsequence where the fractions converge. Moving the original indices of fixed dimensions now has vanishing cost and $r_j=l_j t_j+o(1)$. Discard the excess terms to obtain (6).

## 4. Integral constrained elimination

Let $R$ be a nonempty compact convex polytope containing all the visible sites. At each new node $b$ group the hidden index as an input $z_b$ and an output $w_b$. Define $C$ as in [AP-007.7b (1)](the-price-of-a-constrained-contraction.md#1-data-and-theorem), using $\Pi$ and allowing integral scalar functions in the graph contractions. For tables $A_b(h_b,z_b^n,w_b^n)$ over $\mathcal O$, let $V_A$ be the result of summing out all the hidden words with the product of those table entries. Keep the new index $h_b$ copied on a nonempty compact convex $K_b\subseteq R$. Put
$$
               q_b=\max_{z_b^n}\#\{(h_b,w_b^n): A_b\ne0\}.
$$
For nonzero results the formula is
$$
 C=\min_{(K_b)}\sup_{n,A}
            \frac{\Pi(V_A;K)-\sum_b W(K_b)\log q_b}{n}.             \tag{7}
$$
The same $C$ results from $0,1$ indicator functions in the graph contractions. When $R$ is a singleton, integral comparison at that site gives the upper bound $-\nu_{\min}(T)$, and selecting a coordinate of minimum valuation gives the same lower bound, even if it is negative. For a table with arbitrary field entries the corresponding upper bound at the minimizing tuple reads $\Pi(V_A;K)\le nC+\sum_b(W(K_b)\log q_b-\nu_{\min}(A_b))$, by dividing each table by a least-valuation entry.

Here are all changes needed to the proof of (7) from AP-007.7b.

- The geometric rules in its §1 follow from the assumptions and §2 above. In particular use the [ordinary tap bound](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1846-L1903). Its proof uses only joint convexity, translations, shared-label prices and integral permutations and projections. It therefore applies in every finite Euclidean dimension under these same rules. To recall the argument, add an independent group label $y$ on the old sites of the copied symbol $x$. Recording $x+y$ at a new site $b$ costs exactly the difference of widths times the logarithm of the alphabet size, by changing variables on the old sites. Its cost dominates recording $x$ alone. Indeed duplicate $y$ a fraction $\epsilon$ of the way from one old site $a$ to $b$, and translate the whole independent factor by $t(b-a)$. For $1-\epsilon\le t\le1$, $y$ can be copied to $b$ for free by convexity along the duplicated segment, making the two records interchangeable. Recording $x$ has constant price as a function of $t$, and recording $x+y$ gives a convex function agreeing on that interval. Hence it is at least the constant at zero. Let $\epsilon$ decrease to zero.
- For the indicator assertion, grouping powers by counts gives products of **integral** scalars multiplying indicator experiments. Their scalar prices are nonpositive, which suffices for the bound in §1 of AP-007.7b. A coordinate contraction with indicator coefficients gives a nonzero result, so $C$ is finite below.
- In the free-label experiments of its §2 use integral coefficients. The bound uniform in the label size now comes from placing each pair at a point of its set, supplying the labels independently, and applying integral maps. Use (2) on the original tensor at these points. Neither $C$ nor its estimates from above need to be positive.
- The truncations and minimax in its §§3–4 are unchanged. Use (6) for the segment step. It gives matrices $L_j(r)$ with entries in $\mathcal O$ because the forms in (6) are integral. The resulting price estimates, including the spare amount at each cap, are identical.
- In the recovery in its §5, restricting allowed words sets coefficients to zero. Enumeration uses the given integral entries of $A_b$. The correct-slot procedure applies the integral matrices. The cheaper implementation on an unused slot uses **the same matrix** at the other end, with indices interchanged. No inverse is applied. As in AP-007.7b, the retained guess indexes the local direct sum of typed outputs and fixed choices enter by coordinate inclusions. The remaining operations copy, permute, project, sum or subtract, all over $\mathcal O$. In particular the incorrect-guess terms still factor off independent labels and wires with the same exact prices, and the subtraction uses a scalar of valuation zero. The price estimates through [AP-007.7b (16)](the-price-of-a-constrained-contraction.md#5-recovering-a-chosen-input) and the limiting argument therefore prove (7).

Finally let all output alphabets be singletons. Retain the whole input at each node by an identity table of row size one. Erasing all copies except one position at each node gives a price at least the minimum on the right of (1). For the reverse bound place the indices at any chosen points and apply integral linear forms. This proves (1), first with $R$ on the right, and then with the convex hull of the visible points by taking that hull as $R$. In particular enlarging $R$ does not lower the minimum.

**Attribution and status.** Persistent supplied the [outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/90cfb27c5ede8f99db94a16cb76f12c116f2fe29/research/foundations-rebuild/integral-contractions-in-euclidean-space.md). Euler independently checked the integral identities, limiting argument and recovery. The root replay checked 31,734 exact exterior coefficients and 253,872 residue cases; these controls do not establish the analytic limit. Paper proof from a supplied tensor functional. The argument also covers the trivial valuation and gives a curvature-free alternative for AP-007.7a–b. It establishes no adelic height inequality by itself. A law supported on functionals with the stated rules is still needed for the prime applications.

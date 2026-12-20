# Opening a gap in the two-sided matrix

**AP-007.11h.** A violation of the sharp determinant bound on the signed two-sided volumes forces a geometric deficit on a **whole interval of fixed positive lengths**. Here is the test. On a near-optimal projection keep the same coefficient matrix and move the right readings to the right by $s$, leaving the left readings fixed. Include a copy of the column tag on either bank of the gap. If the limiting increase per unit length is at least half the log size of the active column alphabet, the determinant bound holds without the extra term. In making this test one can take both the hub and word limits **before** differentiating in $s$.

This differs from differentiating a copy cost on each finite word. The proof uses the finite-scale inequality of [AP-007.11g](a-common-finite-copy-in-the-height-bound.md). We give the quantitative form, including the uniform obstruction that a counterexample would require. The general growth assertion itself remains open.

*Attribution:* Persistent's [AP-007.11h proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e4e226288e51f02682b167b99f63242892959aca/research/foundations-rebuild/opening-a-gap-in-the-two-sided-matrix.md), independently audited by Euler. The finite estimate is on independent type words, not on a correlated finite word by replacement of limiting values.

## 1. The geometric test

Use the finite setup of [AP-007.11c §1](copying-two-chains-with-a-shared-matrix.md). The coefficient matrix has $m$ rows and $\ell$ columns. In a single slot the hub reads $(l,w,v)$ and the origin reads $(i,w,v)$. The right chain reads nested functions of $(i,w)$, the left of $(i,v)$, with the column $i$ available at each horizontal site. The separate transitivity assumptions on the two word alphabets are those of AP-007.11c. Write $T$ for the **unscored** projection in power $N$ to given column and row counts. With natural logs put
$$
 \begin{split}
 w_0&=\log|\mathcal W|,\quad v_0=\log|\mathcal V|,\quad
 M=w_0+v_0+\log m,\\
 I&=N^{-1}\log|\mathcal I|,\qquad
 R=N^{-1}\log|\mathcal R|,
 \end{split}
$$
where $\mathcal I,\mathcal R$ are the active column and row sequences. We take $h\to\infty$ at fixed word format, allowing $N$ and the counts to vary, with
$$
             H(T;h)-H(T;h/2)\ge N(hM/2-O(1)).                       \tag{1}
$$
In particular $\log m-O(1/h)\le R\le\log m$ and $I\ge\log m-O(1/h)$ by the two flattening bounds in AP-007.11c (4).

Split the origin into $(i,w)$ on the right and $(i,v)$ on the left. Translate the right cloud, including its half of the origin, horizontally by $s$. Retain the hub at $(0,h)$. Call the result $T_s$ and put
$$
            G_T(s)=\frac{H(T_s)-H(T)}N,\qquad E_T(s)=sI/2-G_T(s).    \tag{2}
$$
On every bounded interval, $G_T$ differs uniformly by $o_h(1)$ from an $I$-Lipschitz convex function vanishing at zero. Indeed also move the $w$ part of the hub by $s$. The price of this displacement alone is at most $NI |s|$. At each of the two displacement sites all the corresponding word data including the hub word are together. Conditional on $i$ they separate, with the row and coefficients on the left. Thus one shared column sequence makes the displacement tensor by ordinary restriction. Use subadditivity of the homogeneous convex price in both directions.

To check the cost of holding the hub fixed, all three hub parts have log alphabets summing to at most $NM$. In any bounded horizontal perturbation under consideration the backward vertical secant for their simultaneous motion is at least $N(M-O(1/h))$, by (1) and transport at both heights. The constants may depend on the fixed word format. At any subgradient the vector for each hub part has norm bounded by its log alphabet, and the sum of vertical components is at least this secant. Thus each horizontal component divided by $N$ is $O(h^{-1/2})$. This justifies the claim, also for moving the whole hub horizontally. In taking limits in the word length **after** $h$, we retain the Lipschitz bound $I\le\log\ell$ independent of the word length. Two elementary controls use physically independent words with all horizontal readings initially collapsed. For the one-row all-ones matrix, the column sequence is shared on the two banks only and contributes $Is$ in the hub limit. For the identity matrix and matched row/column counts, the same tag is also at the hub. Its half-perimeter gain is $I(s+\sqrt{h^2+s^2}-h)/2$, tending to $Is/2$. In either case the independently translated word contributes $w_0(\sqrt{h^2+s^2}-h)$. This checks the factor $1/2$ without treating the coefficient matrix as two copies.

## 2. A finite copying inequality

Let $K$ be compact convex and translate it to contain zero with minimum vertical coordinate zero. Put
$$
 \begin{gathered}
   k=W(K),\quad x_-=\min_K x,\quad x_+=\max_K x,\quad d=x_+-x_-,\\
   A=\tfrac12\int_{u_y<0} h_K(u)\,du,\qquad \Delta=d/2-A\ge0 .
 \end{gathered}
$$
Here $h_K$ is the support function, $du$ arc length and $W$ half perimeter. For fixed $k$,
$$
 \boxed{\quad
 \frac{H(C_KT)-H(T)}N
       \ \ge\ M k-E_T(d)+(I-R)A-o_h(1).
 \quad}                                                               \tag{3}
$$
The error tends to zero uniformly under (1) for the fixed format. The term $E_T(d)$ can have either sign in the argument.

**Proof.** First take a polygon or a segment. Enlarge $K$ to
$$
               L=\operatorname{conv}(K\cup\{(x_-,0),(x_+,0)\}).
$$
The upper support is unchanged and $W(L)=k+\Delta$. Starting with the copied tensor, enlarge **only the horizontal copies** from $K$ to $L$. This costs at most
$$
                         N\Delta(I+w_0+v_0).                        \tag{4}
$$
Indeed, the tag copies are on the horizontal list plus $K$. Use the ordinary tap bound and Minkowski additivity. Conditional on a column sequence, encode each word by digits for the successive refinements of the chain on its side. Transitivity makes fibers equicardinal at each step. The successive sizes on a sequence depend only on its counts. The log sizes of the digits sum to $Nw_0$ and $Nv_0$, respectively. Each digit can be read on a fixed sublist plus $K$ and extended to that sublist plus $L$ at cost $\Delta$ times its log size. The tags allow all the conditional encodings and decodings. This proves (4).

For a lower bound start with the right cloud translated by $x_+$ and the left by $x_-$. Both are present in the enlargement. Their price with the hub retained is $H(T_d)+o_h(N)$ by translation and the hub estimate in §1. We now use the localized transitive tap inequality of [AP-007.11c (5)](copying-two-chains-with-a-shared-matrix.md). Whenever an equivariant index is transitive, adding taps gains at least the log alphabet times the increase in width of a set containing the sites of the action and the existing taps.

* First add the row sequence on $(0,h)+K$, using simultaneous permutations of the slots. The gain per $N$ is at least $R(k-A)-o_h(1)$. Indeed in the upper half of the directions the initial hub is extreme except on arcs of length $O(1/h)$, and there the missed increment is at most $k$.
* Next use the action on the right word in each slot. This acts just on the right cloud and its hub part. Add the right word over $L$ at the origin and over $K$ at the hub. In the lower left quadrant, away from a strip of angles of size $O(k/h)$ adjacent to the horizontal where the hub may dominate, the initial extreme has horizontal coordinate $x_+$, since the right chain goes to the right from there. The lost width from that strip is $O(k^2/h)$, absorbed in the fixed-format error. The added origin extends this to $x_-$. The increase contributes $d/2$ to width. In the upper half the hub gives $k-A$ up to $o_h(1)$ as before. Thus this gain per $N$ is at least $w_0(k+\Delta)-o_h(1)$.
* The independent left action gives $v_0(k+\Delta)-o_h(1)$ using the lower right quadrant and the upper half. Neither word action moves the other side or the row symbols.

The enlarged tensor contains every tap used in these steps. Subtract (4) and use $R=\log m+O(1/h)$. The result is (3). Compact convex sets follow by finite approximation, with diameter bounded by $k$. The finite-height errors just used depend on the diameter and format, with no bound needed on the number of vertices.

## 3. Application with a fixed set of primes

Fix a nonempty finite set $P$ of primes. Write $D=2\sum_{p\in P}\log p$, and use the simultaneous $K$ of AP-007.11g for these scales, so $k=1/D$. In particular $0\le d\le 1/D$. Use the type restriction of [AP-007.11d §§2–3](two-sided-prime-volumes-and-the-ordered-estimate.md) for positive weights on separate words. Word types are indexed by $\tau$, with weights $\rho_\tau$ given by their relative sizes. For any full-rank integral matrix $B'$ take a projection as above for each type within $1/h$ in geometric price of the optimum with its prescribed scores. Write $\theta_i$ and $u_l$ for the column and row frequencies of this projection. All the quantities in (2) may depend on the type.

Put $Z_l=\sum_i z_i |B'_{li}|^2$ for arbitrary $z_i>0$. With the type-normalized volumes $J_{\tau,h}, f_{p,\tau,h}$ there, we obtain
$$
 \begin{split}
 2\sum_{p\in P}\log p\,(J_{\tau,h}-f_{p,\tau,h})
   \le {}& m\sum_l u_l\log Z_l-m\theta\cdot\log z\\
         &+mD\big[E_T(d)-(I-R)A\big]+o_h(1).                        \tag{5}
 \end{split}
$$
In fact the log squared norm of $T$, divided by $N$, is at most
$$
                         M+\sum_l u_l\log Z_l-\theta\cdot\log z ,
$$
since the hub symbols and column sequence determine the other symbols. Apply AP-007.11g (1) with (3), which cancels $M$ exactly. The same projection is available at each prime, with the same scores. This proves (5). The type-dependent constant in (1) is finite at fixed positive input and word length. Thus the limits below can be taken simultaneously over the finitely many types at each stage. The row frequencies tend to $1/m$ by the entropy estimate in AP-007.11d.

Here is one precise form avoiding subgradient selections. For fixed positive data, shifts $\beta$, word length $n$ and $B'$, take one such family of projections for each $h$ and put
$$
 \begin{split}
 \overline G_n(s)&=\lim_{h\to\infty}\sum_\tau\rho_\tau G_{T}(s),\\
 \overline I_n&=\lim_{h\to\infty}\sum_\tau\rho_\tau I,\qquad
 \overline E_n(s)=s\overline I_n/2-\overline G_n(s).
 \end{split}                                                        \tag{6}
$$
Take any common cluster limit, locally uniformly for the functions. These exist by §1. The bounds $\log m\le\overline I_n\le\log\ell$ and $\operatorname{Lip}(\overline G_n)\le\overline I_n$ persist. Pass to the word ultralimit and, for signed labels, to any subsequent common cluster limit with both lists raised as in AP-007.11a §3. Denote the results by $\overline G,\overline I,\overline E$. Then $\overline E$ is concave, vanishes at zero and is $(3/2)\log\ell$-Lipschitz.

In (6) one may also let the shifts approach a fixed value at the last stage. More explicitly take $\beta+t\log z$ with $t>0$, finish all the above limits at each $t$ and then let $t\downarrow0$ on a common cluster. For **every** $a\in\partial_\beta J(B')$ we get
$$
 2\sum_{p\in P}\log p\,(J(B')-f_p(B'))
  \le \sum_l\log Z_l-a\cdot\log z
       +mD\big[\overline E(d)-(\overline I-\log m)A\big].            \tag{7}
$$
Here $J,f_p$ use the original unperturbed shifts. To see this, in (5) at the perturbed argument use the backward difference quotient from $\beta$ in place of $m\theta\cdot\log z$, with the vanishing trial error divided by $t$. This uses the affine trial at both shifts. Sum with the type weights. At fixed raise the type averages of both volumes differ from the full positive volumes by $o_n(1)$ after the hub limit, by AP-007.11d §2. The common raise gives the signed volumes on separate or identical words by [AP-007.11a (3)](separating-opposite-readings-of-the-same-word.md). Now use continuity and the directional derivative at zero from the right, which is at least $a\cdot\log z$. This proves (7) for any such **perturbed** profile: the hub, word, and common raise limits are taken at $\beta+t\log z$ before $t\downarrow0$. An unperturbed profile at a tie is not asserted to support every subgradient.

## 4. A necessary witness for failure

Suppose the sharp bound fails for a full-rank integral $B$, a finite prime set $S$, some $z>0$ and some geometric subgradient $a$. The excess is
$$
 \eta=2\sum_{p\in S}\log p\,(J(B)-f_p(B))
       -\log\det(B\operatorname{diag}(z)B^t)+a\cdot\log z>0 .
$$
Choose a nonsingular integer matrix $U$ giving the Hadamard approximation to this log determinant within $\eta/2$ from above, as in [AP-007.4b §4](prime-volumes-on-the-full-word-space.md). Thus with $B'=UB$ and $Z_l$ as in §3,
$$
        \sum_l\log Z_l-2\log|\det U|
                \le\log\det(B\operatorname{diag}(z)B^t)+\eta/2 .
$$
Use $P$ equal to $S$ enlarged by the primes of $\det U$. If needed, adjoin one more prime to make $P$ nonempty. By the row rule the subgradient is unchanged, and the total prime loss on $B'$ with the factor two is at least that on $B$ over $S$ plus $2\log|\det U|$. Here we used nonnegativity on the extra primes for $B$. Therefore for **every profile formed by the perturbation procedure** of §3 for $B'$,
$$
                 \overline E(d)\ge
                     (\overline I-\log m)A+\eta/(2mD).
$$
In particular $\ell>1$ and
$$
 d\ \ge\ \frac{\eta}{3mD\log\ell}.
$$
By concavity of $\overline E$ and $d\le1/D$ this forces
$$
 \boxed{\quad
     \overline G(s)\ \le\
         s\left(\frac{\overline I}{2}-\frac{\eta}{2m}\right),
      \qquad 0<s\le\frac{\eta}{3mD\log\ell} .
 \quad}                                                               \tag{8}
$$

Thus it suffices to find for each changed matrix and perturbation procedure a limiting profile with $\overline G'_+(0)\ge\overline I/2$. Equivalently for this purpose one can approach zero along positive separations **after** taking the limits in (6). The assertion also follows if the gap inequality holds in type average with an error going to zero for each fixed $s$ in a neighborhood of zero. It need not hold on every type. A proof would deliver the sharp determinant bound at the original primes, and hence the sharp ordered estimate by AP-007.11d §6.

The test is a geometric assertion about a translated pair of clouds and one coefficient matrix. In particular it asks for no independent arithmetic normalization on the translated arrays. The direction in (8) matters. The proof gives a necessary witness for failure of the sharp bound and does not infer a failure of that bound from a deficient profile. Paper proof.

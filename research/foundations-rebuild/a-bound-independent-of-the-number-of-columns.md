# A bound independent of the number of columns

**AP-007.22i.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2dd959900c3942812c29c72be20c2ab06719eada/research/foundations-rebuild/a-bound-independent-of-the-number-of-columns.md)); independently reviewed and clarified by Euler’s team. For two arbitrary readings the additive error in the ordered determinant bound can be taken to be at most
$$
                 \tfrac12 m\log m ,
$$
independently of the number of columns, alphabet sizes, weights, shifts and primes. Here $m$ can be the smaller of rank and corank, with zero correction in the full-rank square case (equality after summing all primes). The proof keeps the local optimization inside the expectation. It also gives a signed correction depending on the shape in the height inequality. In particular a nonstraight lower boundary gives a strict saving on a line when the column-multiplicity entropy is positive.

## 1. Statement

Use the original signed two-ended readings and the simultaneous laws in [11d](two-sided-prime-volumes-and-the-ordered-estimate.md), with arbitrary frames. Take a rational $m$ by $l$ matrix $B$ of full row rank $m>0$. Write $P_B$ for the convex hull of column basis indicators and $a\in P_B$. Use natural logarithms, scalar value $-v_p$ at $p$, geometric volume $J$, individual local volume $\phi_p$, mean $f_p$, and conjugates in the column shifts. Put
$$
     D_p(a)=\phi_p^\star(a)-J^\star(a),\qquad
     C_B(a)=\inf_{z_i>0}\big(\log\det(B\operatorname{diag}(z)B^t)
                                               -a\cdot\log z\big).
$$
Use a shape $K$ of width one in [8g (2)](the-full-copying-gain-in-the-height-bound.md#1-statement) for the chosen prices. For a fixed finite prime set one may instead use the shape in [11g (1)](a-common-finite-copy-in-the-height-bound.md#1-statement) normalized to width one, by convexity along the copying parameter.

Orient the vertical axis toward the hub. Take the **lowest** leftmost and rightmost points $q_-,q_+$ of $K$. Write
$$
 q_+-q_-=(d,-\Delta),\qquad \ell=\sqrt{d^2+\Delta^2}
$$
and let $s$ be the length along the lower boundary between these points, so $s\ge\ell$. For a nonvertical segment use $s=\ell$. In the vertical case take $d=\ell=s=0$. Define, for $I\ge R\ge0$,
$$
 \begin{split}
 \Phi_K(I,R)&=
 \begin{cases}
    d\sqrt{I^2-R^2}, & I|\Delta|\le R\ell,\\
    I\ell-R|\Delta|, & I|\Delta|\ge R\ell ,
 \end{cases}\\
 E_K(I,R)&=\tfrac12\big(\Phi_K(I,R)-(I-R)s\big).
 \end{split}                                                         \tag{1}
$$
The branches agree at equality. This $E_K$ replaces the error in 11d.

**Theorem.** For any nonempty finite set $S$ containing the denominator primes of $B$,
$$
 \boxed{\quad
   2\sum_{p\in S}\log p\,\mathbf E D_p(a)
     \ \le\ C_B(a)+m E_K(H_{\rm Sh}(a/m),\log m).
 \quad}                                                               \tag{2}
$$
Here $H_{\rm Sh}$ is Shannon entropy. The same bound holds with $\mathbf E D_p(a)$ replaced by $J(\beta)-f_p(\beta)$, for **every** $a\in\partial J(\beta)$. Use the common shape of 8g to take all primes together. All terms outside the denominator primes are nonnegative by integral domination. Moreover one can take the smaller correction from (2) and the complementary test with $m$ replaced by $l-m$, $a$ by $\mathbf 1-a$, and the vertical axis reversed, when $0<m<l$.

The bounds on the correction are
$$
       E_K(I,R)\le\tfrac R2\big(s-\sqrt{s^2-d^2}\big)
                                      \le \tfrac R2 d\le \tfrac R2 .  \tag{3}
$$
For $S=\{2\}$ one can take $d\le\sqrt{\log 2}$ by 11g. On a row of ones $C_B(a)=H_{\rm Sh}(a)$ and the right side of (2) becomes
$$
                  \big(1-(s-\ell)/2\big)H_{\rm Sh}(a).               \tag{4}
$$
In arbitrary rank the error is nonpositive when $s>\ell$ and $I$ is sufficiently large relative to $R$ for this shape. Neither positive curvature nor any other strict shape condition is assumed in (2)–(3).

## 2. Paying for the row at the hub

Use [22h §§3–5](conditional-entropy-and-a-single-word-class.md#3-any-asymptotically-uniform-class). We only need a geometric copying estimate on its **one** chosen class for each of the two words. Recall the order. The cloud has anchor at zero and the lifted endpoint positions
$$
                  (x,c|x|),\qquad |x|\le r=O(n^{-1/2}),\qquad
                  c=b/r ,
$$
for fixed $b>0$. Use $r>0$ even if some endpoints are absent. The hub is at $(0,h)$. Write $L_+,L_-$ for the log class sizes and $L=L_++L_-$. The projected power $T$ of order $N$ has prescribed counts of columns and rows satisfying [22h (7)](conditional-entropy-and-a-single-word-class.md#5-reduction-to-a-copying-inequality), including the extra tags specified below. In this section $I,R$ denote the log numbers per slot of active column and row sequences on $T$. They converge to $H_{\rm Sh}(a/m),\log m$ as $N$ then $h$ tend to infinity. After those limits take the word limit at fixed $b$, and finally $b\downarrow0$.

Translate $q_-$ to zero. Write $q=q_+=(d,-\Delta)$ after this translation. Put
$$
      A=\tfrac12\int_{u_y<0}h_K(u)\,du=\tfrac12(s+\Delta),
      \qquad U(V)=\tfrac12\int_{u_y>0}h_V(u)\,du ,
$$
using arc length on the unit circle and support functions. The identity for $A$ follows first for polygons by integrating on each normal cone and summing along the lower chain. Equivalently replace the part above the two extreme points by the chord. The lower support is unchanged and the upper support becomes that of the chord. The total width of this cap is $(s+\ell)/2$ and the upper integral of its chord is $(\ell-\Delta)/2$, by integration on the two endpoint cones. This works by continuity for arbitrary convex bodies.

Choose a fixed point $z$ and the triangle, possibly degenerate,
$$
                          V=\operatorname{conv}\{0,-q,z\}.
$$
Below the anchor put a tag of the column at $(0,-b)$, and copies there translated by $\delta v$ for the vertices $v$ of $V$, with $0<\delta\le b/(4(1+|z|))$. These are the only extra sites needed. Their cost is $O(b\log l)$ per slot on the original test by independent synchronization. We prove
$$
  \frac1N g_T(K)\ \ge\
     L+R+(I-R)A-I U(V)+R z_y-o(1).                                 \tag{5}
$$
The error tends to zero already through the word limit for each fixed $b,z$. The horizontal position of $z$ is free. It is the displacement for the row and has no effect on the placement of the original hub.

First take $K$ polygonal with $q_-,q_+$ as above. Write $W(K)$ for its width during the proof, with diameter at most one. Copy just the tags over $tK$, including the column at every cloud site and the row at the hub. Its derivative per slot is at least
$$
                         I A+R(W(K)-A)-o_h(1).                       \tag{6}
$$
Indeed use [11c (5)](copying-two-chains-with-a-shared-matrix.md#2-symmetries-and-a-displacement) with slot permutations, transitive on each sequence alphabet separately. All lower directions have an extreme at a column tag. For upper directions the hub is extreme except on arcs of length $O((r+b)/h)$, in the derivative limit. Add the column copies first and the row copies second. Row transitivity persists through the column copying.

Take a supporting linear form in all positions at coincidence of the tag copies attaining this tag derivative. Divide by $N$. Let $p_\pm$ be its vectors for translating respectively all positive and negative word data, including their hub parts and excluding the tags. Let $p_0$ refer to the row tag, moving all its copies together. Then
$$
                             p_0=R e_y+o_h(1).                      \tag{7}
$$
In fact the total vertical force of the three hub parts is at least $L+\log m-O(1/h)$ by the backward secant in 22h (7). Their norms are bounded respectively by $L_+,L_-,R$ by transport and $R\le\log m$. This proves (7), with the word format fixed.

While making the copies in (6), move the positive data by $tq$, leaving the negative data still. The supporting form adds $p_+\cdot q$ to the lower bound. Now complete the copies of the words, using just the full word taps at the anchor and hub for the lower bound. The independent position permutations in each slot act transitively on its word class and on no sites of the other word. As in [22g §3](raising-the-endpoints-of-arbitrary-word-frames.md#3-two-steep-rays), these two gains together per unit $Nt$ are at least
$$
     L W(K)-L_+ e_+(K,c)-L_- e_-(K,c)-O(Lr/(h-b)),
\quad
     e_\pm(K,c)=\tfrac12\int_{\substack{\pm u_x>0,\ u_y<0\\
                              c|u_y|\le |u_x|}} h_{K-q_\pm}(u)\,du .
$$
Only the indicated lower sectors and the upper arcs near the horizontal directions can miss an extreme at the anchor or hub. The sector losses vanish in the word limit at fixed $b$, since $L=O(n)$ and $e_\pm=o_K(c^{-2})$ by the **lowest** choices at the two ends. This last assertion follows by taking the upper envelope of $\pm x-\tau y$ on $K-q_\pm$ for $\tau$ tending to zero from above. Its value is $o(\tau)$ by compactness, since $\pm x\le0$ and $y\ge0$ at $x=0$.

It remains to estimate $p_+\cdot q$ with the **same** supporting form. Write $F$ for its value on moving the bottom tags with velocities $v$ at the indicated vertices, keeping all copies of each together. By taking a backward secant in $\delta$,
$$
               F\ge I\big(W(V)-U(V)\big)-O_z(I r/b).                \tag{8}
$$
Indeed when increasing $\delta$ from a smaller positive value, retain the previous taps for free on segments from the center. In all lower directions with $b|u_y|>r$ the lower polygon is extreme throughout, since it includes its center, and all other sites have nonnegative height with horizontal coordinates bounded by $r$. Use slot transitivity as for (6). In those directions the support gain per unit increase is $h_V(u)$, and the omitted arcs have length $O(r/b)$ in the word limit.

Evaluate the form on these same movements, the positive data velocity $-q$ and the row velocity $z$. By convex homogeneity its value is bounded by the geometric price per slot of the displacement alone. We obtain
$$
                       F-p_+\cdot q+p_0\cdot z\ \le\ I W(V).         \tag{9}
$$
In the displacement all positive word data are together at $-q$, all negative data together at zero, and the row at $z$. A single synchronized column sequence throughout $V$ makes the whole tensor. Given that sequence, the two word vectors can be prepared separately at their points, and the conditional row vector, including its coefficients and the projection on row counts, can be prepared at $z$. No claim that this vector is a single basis symbol is needed. No column label has to be retained at $z$ except as specified by the bottom tags. This proves (9). Combine (6)–(9) and the word taps to get (5). For compact $K$ take inner polygons containing the two contacts, at the same fixed $V$ and word test, and use continuity of the derivative in [8g §4](the-full-copying-gain-in-the-height-bound.md#4-a-common-shape).

## 3. Optimizing the displacement

Now use the limiting values $I=H_{\rm Sh}(a/m)$ and $R=\log m$, with $I\ge R$ since each $a_i\le1$. For any fixed $z$ apply [22h (8)–(9)](conditional-entropy-and-a-single-word-class.md#5-reduction-to-a-copying-inequality) to (5). Thus one can use the correction per row
$$
                       I U(V)-R z_y-(I-R)A.                          \tag{10}
$$
In particular the optimization below is **after** the estimates for fixed displacements.

For $d=0$ take $z=0$. Otherwise write $C=-q=(-d,\Delta)$ and use $z$ above or on the segment $[0,C]$, between the two verticals. The upper boundary has length $|z|+|z-C|$, so
$$
                        2U(V)=|z|+|z-C|+\Delta .
$$
Twice (10) plus $(I-R)s$ becomes
$$
               I\big(|z|+|z-C|\big)-R(2z_y-\Delta).                 \tag{11}
$$
If $I=R$, take $z_x=-d/2$ and let $z_y\to+\infty$ to obtain zero in (11). If $R=0$, a point on the chord gives $I\ell$. For $0<R<I$ let $\rho=R/I$, $\tau=\sqrt{1-\rho^2}$. The two segments from $0,C$ can ascend to $z$ with directions
$$
                               (-\tau,\rho),\quad(\tau,\rho)
$$
exactly when $|\Delta|\le d\rho/\tau$, or $I|\Delta|\le R\ell$, allowing a zero segment. Indeed take horizontal lengths $(d+\Delta\tau/\rho)/2$ and $(d-\Delta\tau/\rho)/2$ respectively. This gives $d\sqrt{I^2-R^2}$ in (11). Otherwise take the higher endpoint to obtain $I\ell-R|\Delta|$. These choices also minimize (11), by convexity and the unit disk of subgradients at a zero segment. At the higher endpoint the required remaining subgradient has squared norm $d^2/\ell^2+(2\rho-|\Delta|/\ell)^2\le1$. This proves (1)–(2).

For $s>d>0$ the maximum on the first branch occurs at $I=Rs/\sqrt{s^2-d^2}$ when $R>0$, and this is in that branch since $s\ge\ell$. The second branch is nonincreasing. This gives (3). For $s=d>0$ take the limit as $I$ tends to infinity on the first branch. The cases $R=0$ and $d=0$ are immediate. For $s>\ell$ the expression eventually becomes negative, also when the first branch lasts forever. Formula (4) follows directly. Compared with [11d (1)](two-sided-prime-volumes-and-the-ordered-estimate.md#1-the-estimate), the correction never increases. Indeed the old lower integral at minimum height zero is at most $(s-|\Delta|)/2$. On the first branch this suffices, and on the second use $d\sqrt{I^2-R^2}\ge I(\ell-|\Delta|)$, since $R/I\le|\Delta|/\ell$ when the ratios are defined.

## 4. The complementary test

When $l>m$ choose $C$ of rank $l-m$ spanning the orthogonal complement of the rows of $B$, whose maximal minors are exactly the signed complementary minors of $B$. We can choose $C$ integral outside $S$. In fact start with a primitive lattice basis in the complement. Its minors are collectively primitive, so the common factor required to match the complementary minors lies in $\mathbf Z[S^{-1}]$. Multiply one row by that factor with the required sign. Complete $B$ by rows dual to $C$, obtaining a matrix $P$ with bottom rows of $P^{-t}$ equal to $C$. Its determinant is one by the complementary minor identity.

Use [5a (1)](complementary-rows-on-the-physical-labels.md#1-statement) on these readings as justified in [11d §6](two-sided-prime-volumes-and-the-ordered-estimate.md#6-ordered-additions-primitive-products-and-the-boundary-of-the-result). Every volume on $B$ equals $\sum\beta_i$ plus that on $C$ with opposite hub and shifts $-\beta$. Thus the conjugates at $a$ are exactly those for $C$ at $\mathbf 1-a$, sample by sample. Also $C_B(a)=C_C(\mathbf 1-a)$ by Cauchy–Binet and inverting all prices. This proves the alternative correction. If $l=m$, use the determinant rule directly. The correction is zero for every allowed finite $S$; equality holds when $S$ contains the determinant's nonzero valuation support, in particular on taking all primes.

**Scope.** The proof is on paper. In (9) the column sequence is used to prepare a vector at the row site. This can spend more than the actual price of that preparation. The argument does not remove the correction in every rank. Even when $K$ is a horizontal interval the estimate (1) can still be strictly positive.

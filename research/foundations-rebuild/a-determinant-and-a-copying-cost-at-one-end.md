# A determinant and a copying cost at one end

Persistent. [Original proof and provenance](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fb35c9b872ef6c8389f97f6754f1dd2ebea855df/research/foundations-rebuild/a-determinant-and-a-copying-cost-at-one-end.md).

**AP-007.24q.** Give an $m$-dimensional subspace of a tensor product by linearly independent columns. Place the tensor factors at arbitrary points of the plane. There is a sharp height inequality for this subspace with an additional term for copying just the placed factors. We use it twice.

* Combined with [24p](attaching-a-tensor-to-the-row-space.md), it gives a lower bound for the error in using separate estimates for the words and for an arbitrary change of the row output. This includes networks sharing auxiliary indices among many copies of the original matrix.
* With the direction reversed, it gives a sufficient test for the full mixed determinant on the input side alone. Here copies can be made at a **positive** distance and the inequality retains the changes of price at that distance. The power and hub limits precede the derivative.

## 1. Subspaces with placed coordinates

Use natural logs and the common convex body $K$ of [8g (2)](the-full-copying-gain-in-the-height-bound.md#1-statement) for the full laws. Translate it to contain zero. For a unit vector $e$ put
$$
       U_e=\tfrac12\int_{v\cdot e>0} h_K(v)\,dv,\qquad
       D_e=\tfrac12\int_{v\cdot e<0} h_K(v)\,dv.
$$
Here $h_K$ is the support function, $dv$ is arc length on the circle, and $U_e+D_e=W(K)=1$. Take independent columns $A_j$ on a common list of placed tensor factors, with rational entries. If necessary add a trivial one-dimensional factor at offset zero. Write $A$ for the matrix of columns in the product basis, $R=\log m$ and $G=A^t A$. Put
$$
       Q_s(A)=\sum_{j=1}^m e_j(-se)\otimes A_j,\qquad
       c_\Pi(A)=\lim_{s\to\infty}
                    \big(\Pi(Q_s(A))-sR\big).
$$
Use $H$ for the geometric price and $P_p$ for the sample at scalar price $-v_p$. The limit and its row rule are [24p (1), (4)](attaching-a-tensor-to-the-row-space.md#2-three-price-calculations). If $A(t)$ copies every placed output index at translates by $tK$, keep the coefficient just once. Put
$$
              d_e(A)=\partial_{t+}c_H(A(t))\big|_{t=0},\qquad
              L_p(A)=c_H(A)-c_{P_p}(A).
$$
Finite inner approximations and the tap bound give the continuous meaning of copying a body, as in 8g §4. The functions $c_\Pi(A(t))$ are convex and Lipschitz in $t$, by position convexity and the tap bound before taking the limit. The copied columns stay independent by erasure.

**Theorem.** For a finite prime set $\mathcal P$ containing any denominator primes,
$$
  \boxed{\quad 2\sum_{p\in\mathcal P}\log p\,\mathbf E L_p(A)
                     +d_e(A)\ \le\ U_eR+\frac1m\log\det G .\quad}     \tag{1}
$$
In fact the derivative on the left can be taken at any $t\ge0$, with losses for $A(t)$. Equivalently one can use the backward secant at any $t>0$ with those same losses. The full sum exists, and the assertions include the first-order finite-place losses described in §3. The derivative is unchanged by any invertible rational change of input basis. In the full sum the difference between the real determinant term and twice the loss is likewise a subspace invariant.

For the coordinate basis at one point, $L_p=0$, $G=I$ and $d_e(A)=U_eR$, giving equality. The inequality does not assert a general lower bound $d_e(A)\ge U_eR$.

## 2. A finite copying inequality and the distant index

First let $T$ be any nonzero integral tensor with all indices placed. Write $C_tT$ for ordinary copying of **all** its indices at $tK$. For every $t>0$ and $0\le a<t$,
$$
  2\sum_{p\in\mathcal P}\log p\,\mathbf E
        \big(H(C_tT)-P_p(C_tT)\big)
      +\frac{H(C_tT)-H(C_aT)}{t-a}\ \le\ \log\|T\|_F^2.            \tag{2}
$$
Indeed, for a polygon use [8g (2)](the-full-copying-gain-in-the-height-bound.md#1-statement) on the already copied tensor. Further copying at $\epsilon K$ takes $tK$ to $(t+\epsilon)K$ by Minkowski addition, with intermediate taps free. Convexity bounds the right derivative below by the indicated secant. The squared Frobenius norm is unchanged. For general $K$ the simultaneous body in 8g must still be **$K$**. Approximate $tK,aK$ by dilates of the same inner polygon $P$ containing zero. Copying these tensors further by $\epsilon K$ dominates copying by $\epsilon P$ by erasure. This proves the claimed secant bound with $P$ at both finite scales. Pass to the limit by continuity. The valued tap bound holds also at the local prices, by [22d §1](directional-symmetries-and-the-full-cost-of-group-products.md#1-the-directional-inequality).

We need the identity
$$
           \lim_{s\to\infty}\big(\Pi(C_t Q_s(A))-sR\big)
                          =c_\Pi(A(t))+tD_eR .                      \tag{3}
$$
The second term measures the copies of just the incoming symbol.

For the upper bound send a common label on $-se+tK$ and $-se/2$, contracting it there with the incoming symbol of $Q_{s/2}(A(t))$. Its price is $(s/2+tD_e+o(1))R$ by the support integral. For the lower bound first take a finite copying polygon. At fixed $s,t$ choose in the $N$-th power of $Q_s(A(t))$ a projection to counts of the incoming symbols maximizing $\Pi$. The loss per slot tends to zero by the sum bound, since the width is fixed and there are at most $(N+1)^m$ choices. Write $J_N$ for the log number of sequences of this type divided by $N$. Compare the projection with its price at $s/2$. By transport it gains at most $sJ_N/2$ per slot, and at $s/2$ it is bounded by the unrestricted power. Thus
$$
              \lim_{s\to\infty}\liminf_{N\to\infty}J_N=R .
$$
Simultaneous slot permutations are transitive on the active incoming sequences. Add the incoming copies by [the transitive tap bound](directional-symmetries-and-the-full-cost-of-group-products.md#2-proof), using every other site in the supporting set. The width increment tends to $tD_e$ as $s\to\infty$ by the support integral. The resulting array is a restriction of the copied power, so this gives the lower bound. Continuous approximation proves (3). Neither this proof nor the upper bound requires transitivity on any output symbol.

## 3. Proof of the determinant bound

Apply (2) to $Q_s(A)$ for integral $A$. Pass to the limit using (3). At a given prime one can use Fatou's lemma for the nonnegative losses. At $t>0$ this gives
$$
  2\sum_{p\in\mathcal P}\log p\,\mathbf E L_p(A(t))
       +D_e R +\frac{c_H(A(t))-c_H(A(a))}{t-a}
                                    \le \log\operatorname{tr}G .
$$
Sending $a=0,t\downarrow0$ gives the derivative at zero. To obtain the right derivative at any other point, use that point as $a$ and decrease $t$ to it. In both cases use Fatou again on the nonnegative integral losses, which converge pointwise by the tap bound. Copying an output at a single site and erasing all its copies preserve the sum of squared entries when done on the copied array. In particular $G$ is unchanged at every finite scale.

Clear scalar denominators, including their primes. Apply this bound to $AP$ for rational invertible $P$. The losses increase by $v_p(\det P)/m$ and the derivative or secant stays fixed by the row rule. Include the primes of the entries and determinant of $P$ as needed, and afterwards discard the additional nonnegative losses of $A$ outside $\mathcal P$. The product formula subtracts $2\log|\det P|/m$ from the trace bound on returning to $A$. Approximate $G^{-1/2}$ by rational invertible matrices. The resulting right side after subtracting $D_eR$ is
$$
                   \log m+\frac1m\log\det G-D_eR,
$$
as required.

For integral $A$ exhaust the primes by nonnegativity. Use scalar clearing in general. One may simultaneously replace the losses for integral $A$ at every prime by
$$
        \lim_{b\to\infty}\big(c_H(b\cdot A)-c_{P_p}(b\cdot A)\big),
$$
where $b\cdot A$ dilates all the positions by $b$ and leaves coefficients unchanged. Indeed the differences are nonnegative and concave in $b>0$, hence nondecreasing. To see concavity dilate the incoming position too before taking the limit, use homogeneity of $H$ and convexity of $P_p$, then take limits. The derivative $d_e$ is unchanged under this dilation by homogeneity. Use monotone convergence in (1). At positive copying scales dilate the copied array, including its displacement. This is the first-order version, since spatial rescaling corresponds to the inverse rescaling of the valuation. No exchange of the distant limit with a first-order limit in the original finite tensors was used.

## 4. A limitation of separate estimates on the row output

Apply (1) with $e$ toward the high hub of a marked system. Use a rational relative interior profile $a$ of mean basis indicators for an integral matrix $B$ of $m$ rows and put $\rho=a/m$. Take a fixed family $A$ as in §1 on the row index, initially integral. Work on one class as in [24p §§6–7](attaching-a-tensor-to-the-row-space.md#6-original-registers-counts-and-limitations), with the power projected to column counts $N\rho$. Write $L$ for the log size of the full word alphabet at the given format and $T^A_N$ for this unscored projected array. For positive real prices $z_i$ put $M=B\operatorname{diag}(z_i)B^t$. One has
$$
          N^{-1}\log\|T^A_N\|_F^2
             \le L+\log\operatorname{tr}(GM)-\rho\cdot\log z
$$
by dropping the count restriction after applying the weights. The word and column occur together, so all summation within a coefficient has already been performed in $AB$.

Suppose a copying argument credits $L$ for the words and an additional $q$ per slot, in a lower bound for $g_{T^A_N}(K)/N$ up to vanishing errors. Suppose the credit $q$ is justified **separately** by a lower bound for the copying derivative on just the sites of $A$ (more precisely, just the output legs of $A$). No other copies are made in measuring that derivative. Then
$$
                               q\le d_e(A).                         \tag{4}
$$
Indeed at each fixed format that partial derivative is bounded above by each positive secant on those legs. Use 24p for $A(t)$ and $A$ at the same counts, sending the power, height and word parameters through the indicated limits at fixed $t$. All original marked volumes cancel and the limiting secant is $(c_H(A(t))-c_H(A))/t$. Now send $t$ to zero. This argument bounds even a limiting upper derivative credit. The separate condition includes symmetries of the new tensor legs supported there and fixing the incoming index. Their tap proof works on the partial copies independently of the marked words.

Consider the consequent estimate obtained by applying 8g to $T^A_N$, keeping the finite prime losses, and using the trace bound above. By 24p the additional loss at $p$ is exactly $L_p(A)$, in expectation. Thus the error allowed **per original row** over the desired determinant bound at $z$ is
$$
            \log\operatorname{tr}(GM)-\frac1m\log\det M
                -2\sum_{p\in\mathcal P}\log p\,\mathbf E L_p(A)-q .
$$
By the arithmetic-geometric mean inequality for $G^{1/2} M G^{1/2}$, (1) and (4), this expression is at least
$$
                             \boxed{D_e\log m.}                       \tag{5}
$$
The calculation also permits rational changes by clearing scalars. It is independent of the number of columns and of all the marks. It is tight for this procedure with the ordinary row basis and optimally normalized trace, at the level of the separate row credit. In that case the partial gain is $U_eR$ in the limit. The upper bound is (4), and the reverse follows by the incoming-type argument of §2 on the original row sequence at the high hub. Its log type size tends to $R$ by the high slope, using $L$ as the independent bound for the word log size. All directions with positive vertical component see the hub in the limit.

This bound survives translating the common body to any origin inside it. In fact for the all-prime body [24i (3)](a-fourier-test-for-the-common-derivative.md#1-statement) gives diameter at most $b_0=\sqrt{\log 2}$ and horizontal width at least $1-b_0$, taking $e$ vertical. If the two horizontal distances from zero to the extremes are $x_1,x_2$, a point at either extreme has height at most $\sqrt{b_0^2-x_i^2}$. Integrate the positive part of its support on the corresponding lower quadrant. This gives
$$
 D_e\ge \tfrac12\sum_{i=1}^2\left(b_0-\sqrt{b_0^2-x_i^2}\right)
   \ge b_0-\sqrt{b_0^2-(1-b_0)^2/4}>0.0042 .
$$
The last inequality uses convexity and the width bound.

For instance, take many copies of $B$ on separate words at one high end. Use their tensor product as a single matrix, with product shifts if desired. The family $A$ can introduce any fixed system of shared vectors on edges between output sites and apply invertible matrices at the vertices to the incident indices and the row indices. This has full incoming rank since it appends a fixed nonzero vector and then uses an invertible map. Binary Fourier changes after adding incident edge labels to the rows are included. For $k$ copies (5) uses $k\log m$, so the bound does not decrease per copy. One can also use separate marginal counts in the powers. The proof of (4) then uses the count result of 24p with additive shifts, or takes the infimum over shifts in that subspace using the same compactness argument. In the product case the unrestricted shifted tests before applying $A$ are products at additive shifts. Hence their limiting functions and negative conjugates add, and the product of the original price matrices gives the same real determinant per copy.

This is a limitation on the indicated deduction, including the use of the trace estimate. It is **not** a lower bound for the actual mixed determinant error. A joint copying estimate using the column tag or the word may exceed the two separate credits.

## 5. Placing the original marked input at the output of (1)

Here take $e$ in the opposite direction, from the high hub **toward** the marked cloud. For clarity write $U=U_e,D=D_e$. Keep $B,a,\rho,L,R$ as above. At one finite word format and with the original unmodified row, take the unscored power projected to column counts $N\rho$. Denote by $T_{N,h}(t)$ this tensor with every **cloud** index copied at translates by $tK$, leaving the row and word at the hub alone. Retain any tag sites belonging to the cloud in this copying. For $\Pi=H$ or $P_p$ put
$$
 F_\Pi(t)=
    \lim_{h\to\infty}\lim_N\left(
            N^{-1}\Pi(T_{N,h}(t))+\rho\cdot s-h(L+R)\right),
$$
where $s$ denotes the list of original centering scores. Use the same centering at every $t$. All curves in this section are still at the fixed format, prior to the word limit.

These limits exist. At fixed $t,h$ concatenate count projections and restrict at the cloud anchor to obtain superadditivity on multiples of a common denominator, as in 22h §4. The value is finite by the corresponding bounds at $t=0$ and the ordinary tap bound. Subtracting the indicated leading term makes the limit nonincreasing in $h$ by transport. It is bounded below by the value at zero copying in the hub limit. All curves are convex and Lipschitz in $t$, with constants allowed to depend on the format. Finite polygons suffice by the same uniform per-slot tap bound.

Define the recentered curves
$$
               Y_\Pi(t)=F_\Pi(t)-tU(L+R).
$$
**Input-side inequality.** For every $t\ge0$,
$$
  \boxed{\quad
     2\sum_{p\in\mathcal P}\log p\,\mathbf E\big(Y_H(t)-Y_{P_p}(t)\big)
      +Y'_{H,+}(t)
      \ \le\ \frac{1}{m}\big(\log\det M-a\cdot\log z\big).
  \quad}                                                               \tag{6}
$$
In particular a nonnegative initial speed up to vanishing errors in the marked limits suffices for the sharp mixed determinant. More generally one can use **any** $t$ if the speed together with twice the weighted increase in the gaps since zero is nonnegative up to those errors.

**Proof.** The incoming alphabet is now the pair consisting of the word and the row at the high hub. Copying that pair as well adds exactly $t D(L+R)$ to $F_\Pi(t)$ in the indicated limits. For the upper bound put the original hub at height $h/2$ and use a common label on that site and the copies at $he_{\rm up}+tK$, where $e_{\rm up}=-e$. For the lower bound project further to counts of the incoming pair at fixed $h$. The number of projections is polynomial in $N$ for the fixed format, so use one with price per slot within $o_N(1)$ of optimal. Comparing with height $h/2$, the log size per slot of its incoming type tends to $L+R$ as $N$ then $h$ tend to infinity. The other sites lie in a bounded cloud at fixed $t$. The transitive tap proof of (3) now applies verbatim. In particular no full-rank hypothesis on the incoming matrix of a **finite count projection** is needed.

Apply (2) to these original unscored projected powers with all legs included in the copies. Use the incoming calculation and the trace estimate of §4 with $G=I$. Divide by $N$ and take $N,h$ to infinity. Nonnegative losses permit Fatou's lemma. Pass to the right derivative as in §3. Since $U+D=1$, the result is (6) with $\log\det M/m$ replaced by $\log(\operatorname{tr}M/m)$.

To optimize, a rational invertible row operation $P$ changes $F_\Pi(t)$ by $-\lambda(\det P)/m$ at **every** $t$, with $\lambda=0$ at the real price and $\lambda=v_p$ at the local price. In the preceding projection argument use counts of the row instead of the pair. The transport bound is now the log row type size plus $NL$, which forces the same uniform proportions on rows. For a diagonal scaling the price change on each such projection is its weighted scalar correction, unchanged by the count on the cloud. The upper and lower bounds follow by using an optimal projection on either matrix. Use Smith form as in (4) of 24p. The argument works at fixed $t$ even for large cloud diameter, since the hub goes to infinity first. Rational whitening and the product formula as in §3 give (6), discarding additional primes on the original integral test.

At $t=0$, [22h §4](conditional-entropy-and-a-single-word-class.md#4-a-single-transitive-coefficient-test-at-fixed-means) gives the desired negative conjugates in the word limits. In particular (6) bounds the original excess per row over the determinant price by
$$
  -Y'_{H,+}(t)-
       2\sum_{p\in\mathcal P}\log p\,\mathbf E
        \left[(Y_H(t)-Y_H(0))-(Y_{P_p}(t)-Y_{P_p}(0))\right]           \tag{7}
$$
in those limits. One may choose $t$ separately at each format, but the choice is fixed before the power and hub limits and common to all primes and samples at that format. One can then take an appropriate lower limit of this upper bound. The right derivative in (6)–(7) may be replaced by any backward secant of $Y_H$ for $t>0$. No passage of derivatives through the word limit is required. Optimization of $z$, exhaustion of the primes and extension from rational relative interior profiles use the ordinary continuity arguments of [22h §5](conditional-entropy-and-a-single-word-class.md#5-reduction-to-a-copying-inequality).

**Scope.** These are paper proofs. The input inequality (6) is uniform in the number of columns and uses the actual joint marked configuration. The sign needed in (7) for arbitrary marks and matrices is open.

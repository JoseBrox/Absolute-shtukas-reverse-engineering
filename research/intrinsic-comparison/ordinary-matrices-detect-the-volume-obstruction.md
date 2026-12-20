# Detecting the volume obstruction with ordinary integer matrices

**AP-006.9b · F0.7a / F0.7b.** A finite lattice cannot have both the exact opposite flags described below and the ordered comparison on **all** scalar matrices at that stage, once sufficiently many blocks are used. There is no assumption of a determinant formula for the real degree. The test matrices are ordinary integer matrices on copies. Their size and entries may depend on the stage. This quantifier is essential.

The main tool is a finite-dimensional converse to an arithmetic determinant bound. It works for any arrangement of rational subspaces. In the case of one graded piece the loss in this converse is at most half the sum of the binary entropies of the individual ranks, even when those ranks are different. The more general form treats unequal slopes by the ordered indices on the actual lattices. It lets us test the **positive** as well as the signed physical observations. We prove it by exterior powers and compact group averaging.

## 1. Statement

Take $n$ rational subspaces $U_i$ of a rank $D$ lattice $M$ with their primitive lattices. Write $r_i=\dim U_i/D$, $H$ for binary entropy. In the first instance assume $q=\sum r_i$ is integral, which can be arranged by repetition. Let $A$ be the infimum of the sum of their log covolumes divided by $D$ over all real positive metrics giving $M$ volume one.

Test an integer matrix $V$ of size $kq$ by $kn$ on $k$ repetitions of the list. Column $v_j$ sends $x$ to $v_j\otimes x$. When the resulting map on the input lattices has full rank it is square. Write $\Delta$ for its ordinary determinant in integral bases. Its ordered loss in the [filtered comparison](ordered-determinant-and-filtered-columns.md) is $D^{-1}\log|\Delta|$, the sum of the local lengths weighted by $\log p$ and divided by $D$. There is no redundant part of any input. The allowance is
$$
 K_V(r)=\tfrac12\inf_{z_j>0}
       \big(\log\det(V\operatorname{diag}(z)V^t)-\sum_j r_j\log z_j\big)
$$
using repeated ranks. If the test appends full coordinate columns, give these vanishing prices. Let $E$ be the supremum of $(D^{-1}\log|\Delta|-K_V(r))/k$ on these tests over all $k$. Use $\sup\varnothing=-\infty$.

**Finite converse, one piece.**
$$
             \boxed{\quad A-\tfrac12\sum_i H(r_i)\le E\le A.\quad}     \tag{1}
$$
In particular, if the infimum over metrics has a strictly positive excess over the elementary prices on this list, an actual integer matrix violates the arithmetic allowance. The minimizing metric need not exist.

### The version with a flag

Choose any rational flag $0=M_0<M_1<\cdots<M_s=M_{\mathbb Q}$ with primitive lattices and graded lattices $L_a$ of dimensions $D_a$. Put $w_a=D_a/D$. In $L_a$ take the image $B_{ia}$ of the primitive lattice of $U_i\cap M_a$. Keep this **raw image**. Let $d_{ia}$ be its rank and put
$$
 q_a=\sum_i d_{ia}/D_a,\qquad
 \rho=\sum_a w_a q_a/n,\qquad
 A=\sum_a w_a\inf_{G_a}\frac1{D_a}\sum_i \log\operatorname{vol}_{G_a}(B_{ia}),
$$
where $L_a$ has volume one for $G_a$. The volume of a zero lattice is one. Assume $q_a$ is nonincreasing. Equal consecutive values are allowed. No stability hypothesis is needed. Put
$$
 e(t)=\sum_{a:\,t\le n-q_a} w_a,\qquad 0<t\le n.
$$
This time start with the repeated input list on the identity in $N=kn$ rows. Add the columns of an invertible integer $N$-by-$N$ matrix $V$ on full inputs in order. Take $k$ clearing all the $q_a$. For each $a$ require the map in grade $a$ from the input blocks and the **first $k(n-q_a)$** full columns there to be square nonsingular. Denote its determinant by $\Delta_a$ in the actual bases. Use
$$
 E_{\rm fl}=\sup_{k,V}\frac1k\left(
       D^{-1}\sum_a\log|\Delta_a|-K_{[I,V]}(r,e)\right),            \tag{2}
$$
where the final gains are $e(j/k)$, $1\le j\le N$.

**Finite converse with a flag.** With
$$
 B=\tfrac12\left(\sum_i H(r_i)+\int_0^n H(e(t))\,dt
                 -nH(\rho)+n\sum_a w_a H(q_a/n)\right),
$$
one has
$$
                          A-B\ \le E_{\rm fl}\le A.                 \tag{3}
$$
The last two terms in parentheses together are nonpositive. We give a direct deduction of (1) in Section 5.

## 2. Why (2) uses the actual ordered arithmetic

At step $j$ the kernel of the full input modulo the preceding rational state is the flag part formed by grades with $k(n-q_a)<j$. These grades are initial by the slope order. Indeed before step $j$ the entire corresponding flag part of the target is filled. This follows by lifting successively through those grades where the full square list has entered. In each remaining grade the used columns, including the new one, are independent with the input blocks. Taking the highest nonzero grade of a relation proves the asserted kernel. In particular the gains are precisely the numbers in (2).

Choose an integral basis adapted to the flag. At each step keep the complement to this kernel from that basis. Together with the original input bases these columns form a square full-rank map. Its absolute determinant is the product of the successive primitive indices, since the deleted columns land in the preceding saturated lattice. To see the product, compare the span of retained columns after each step with the preceding primitive span plus the new columns. Their index is the preceding accumulated index by rational independence modulo the preceding span. With bases of $U_i$ adapted to $U_i\cap M_a$ the map is block triangular with diagonal determinants $\Delta_a$. Thus (2) measures the entire prime sum.

For example take $D=2$, $n=3$, the flag through $\mathbb Q e_1$ and the three lines generated by $e_1,e_1,e_1+6e_2$. The grade ranks summed over the three inputs are $2,1$. Use continuation columns $(1,0,1)^t,(0,1,0)^t,(0,0,1)^t$. The first determinant has absolute value one, and the second has absolute value six from the raw image in the last input. The first continuation already has index six, as seen by recording the second coordinate on row one and the quotient by $e_1+6e_2$ on row three. The gains are $1,1/2,0$. The initial gains are $1/2$ each. The contributing bases of $[I,V]$ contain the first continuation, omit the last and choose one of the first and third identity columns and one of the two second-coordinate columns. All four minors have absolute value one and the uniform law has the right marginals. Thus $K=\log 2$ by the minor formula, while the actual loss is $\tfrac12\log 6$. Saturating the graded image would erase both prime contributions.

The upper bound follows at once in every grade. Put any determinant-one metric on $L_a$ and orthonormalize each input basis there. For any positive column prices squared, weight the selected columns by the square roots of their prices, then normalize the rows by the inverse square root of the full matrix covariance. The selected map is a restriction of a coisometry, so its absolute determinant is at most one. Undo the normalizations, sum the logarithms over grades, divide by $D$ and minimize over common prices. Each initial price occurs with exponent given by its repeated rank, each later one with the indicated gain. Taking the infima over metrics proves the upper bound. The same proof gives the upper bound in (1).

In lower bound arguments we may test the corresponding inequality at any fixed positive prices on complex matrices, using $*$ in place of transpose. Indeed realify a complex matrix on two copies, placing the real and imaginary continuations consecutively for each column. Each change of grade in the full columns is between pairs. Absolute determinants square, covariance determinants square and the logarithmic price terms double. Approximate real matrices by rational ones and clear column denominators. A column rescaling contributes its logarithm times the gain to both sides in rank-one units, after compensating the price. Thus every strict violation of a fixed-price bound yields an integral violation. This argument works if $E$ or $E_{\rm fl}$ is empty by first testing against any finite proposed upper bound.

## 3. Averaging the graded determinants

We may assume $A>-\infty$ and $0<\rho<1$. The endpoints have all inputs empty or full and follow directly. By an initial common repetition assume all $q_a$ integral. All terms scale with repetition, with the possible restriction to multiples of the repetition in the supremum harmless for a lower bound.

Identify the graded sum with $\mathbb C^D$ in lattice bases. Write $u$ for the exterior product of the columns $e_i\otimes B_{ia}$ over all $i,a$ in $\mathbb C^n\otimes\mathbb C^D$, using basis matrices for the images. Write $u_k$ for its $k$ repeated wedges on disjoint first-factor coordinates. This is the isometric image of a tensor power, equivariantly for the second factor.

Take a Haar unitary $V$ of size $N$. The product of the absolute determinants in (2) is
$$
                         |\langle\omega_V,u_k\rangle|,
$$
where $\omega_V$ is the unit wedge of the last $kq_a$ columns of $V$ tensored with a basis of the $a$th grade, over all $a$. Indeed wedge against the initial full columns of $V$ in each grade and use their orthogonal complement. We claim
$$
 \limsup_{k\to\infty}\frac1{2kD}\log
       \mathbb E|\langle\omega_V,u_k\rangle|^2
       \ \ge\ A-\tfrac n2\sum_a w_a H(q_a/n).                       \tag{4}
$$

Here is the representation argument. Order the basis of $\mathbb C^D$ by increasing grade index. Let $\lambda$ be the decreasing list with $q_a$ repeated $D_a$ times. In the exterior power, let $\Pi_k$ project to the space of highest vectors of weight $k\lambda$ for the second factor. This is the sum of the highest **lines** in the copies of that irreducible representation. The wedge $\omega_V$ belongs to this space, since the sets of its first-factor vectors are nested and a raising operation duplicates a vector. It generates that space under first-factor unitaries. To recall the classical algebra behind the last assertion, Schur–Weyl duality on the two tensor powers and antisymmetrization give
$$
 \Lambda^l(\mathbb C^N\otimes\mathbb C^D)
   =\bigoplus_{\nu\vdash l} S_{\nu^t}\mathbb C^N\otimes S_\nu\mathbb C^D ,
$$
omitting the shapes that do not fit. Indeed tensoring a Specht module by the sign representation transposes its diagram, so precisely those pairs contribute, with multiplicity one. Hence the indicated highest-vector space is irreducible for the first factor. Its dimension $a_k$ is at most
$$
            \prod_a {N\choose kq_a}^{D_a}
       \ \le\ \exp\left(kn\sum_a D_a H(q_a/n)\right),
$$
by the entire diagonal weight space. Consequently averaging the rank-one projector of $\omega_V$ gives $\Pi_k/a_k$.

It remains to show
$$
                  \limsup_k\|\Pi_k u_k\|^{1/k}=e^{DA}.               \tag{5}
$$
Within each grade the highest weight is constant, so the highest vectors in question are invariant under the product of the special unitary groups of the grades. Both vectors and duals are invariant under their complexifications, by the Lie algebra and connectedness. Thus the projection of $u_k$ is unchanged by acting on $u$ by the product of the special linear groups.

Choose $w$ of least norm in the closure of this complex orbit, by compactness on bounded sets. Its norm is $e^{DA}$. Indeed the squared norm is the product of squared volumes for the separate grades and inputs. Complex and real infima agree since the logarithm is convex along positive Hermitian matrix geodesics. After a fixed change of basis and diagonalization the squared norm is a sum of exponentials with nonnegative coefficients by Cauchy–Binet. The midpoint between a metric and its complex conjugate is real, and their values on the original real data coincide. The repeated wedge of $w$ has the same projection as $u_k$ by continuity, proving the upper bound in (5).

Normalize $w$ to $w_0$ of norm one. The derivative of $\langle w_0,\gamma w_0\rangle$ at the identity of $\mathrm U(D)$ in a skew-Hermitian direction $X$ is
$$
                        \sum_a q_a\operatorname{tr} X_{aa}.
$$
We take inner products linear in their second variable. Off-diagonal grade blocks change the multidegree, hence pair to zero. Traceless diagonal blocks give zero by minimality in the direction $iX$. The grade scalars act with the known multidegrees $q_aD_a$.

Let $v$ be a unit highest vector of weight $\lambda$. Its matrix coefficient has the same derivative, by diagonal weights and orthogonality of weight spaces. Schur orthogonality gives
$$
 \int_{\mathrm U(D)}
   \left(\langle w_0,\gamma w_0\rangle
                \overline{\langle v,\gamma v\rangle}\right)^k\,d\gamma
       =\|\Pi_k (w_0)_k\|^2/\dim S_{k\lambda}\mathbb C^D ,
$$
because $v^{\otimes k}$ generates the irreducible with highest weight $k\lambda$.

For completeness the limsup of the $k$th root of this integral is one. The integrand before taking the power is the coefficient of $\xi=w_0\otimes\bar v$, a unit vector, and has derivative zero. Its absolute value is one precisely on the compact subgroup preserving the line of $\xi$. The phase character there has zero derivative, hence finite order by finiteness of the component group. Use $k$ divisible by this order. Transverse to the subgroup the expansion at the identity is
$$
           1-\tfrac12\|X\xi\|^2+O(\|X\|^3)
$$
with positive definite quadratic form on a transverse complement. On a tube use coordinates $\gamma_0\exp X$ for $\gamma_0$ in the subgroup, and scale $X$ by $k^{-1/2}$. Dominated convergence with a Gaussian majorant gives a positive constant times $k^{-c/2}(1+o(1))$ for transverse real dimension $c$. The complement of the tube is exponentially small. This proves (5) and hence (4).

## 4. Averaging the allowance

Fix positive initial prices squared $z_i$ and continuation prices squared $y_j$ for one list. Let $Z$ repeat the $z_i$ on its diagonal and let $Y$ repeat each $y_j$ consecutively $k$ times. Put
$$
                        F(V)=\log\det(Z+VYV^*).
$$
For fixed prices, $D,n$ and $k\to\infty$ we use
$$
          \mathbb E e^{DF}\le e^{o(k)}(\mathbb E e^F)^D.             \tag{6}
$$
Reveal the columns of $V$ in order and take the martingale of conditional means of $F$. When the next column varies on the unit sphere of a remaining complex $l$-space, the conditional mean is Lipschitz with a constant independent of $l,k$. Indeed map one choice to another by a unitary on their span, identity outside it, at operator distance from identity at most twice the distance of the choices. In a basis starting with the first choice, complete the coordinates $(a,b)$ of the second, $b\ge0$, by $(-b,\bar a)$. This transports the conditional law of the remaining frame. The covariance difference has rank at most four and norm bounded by a fixed multiple of this distance. Integrate the derivative of log determinant on the segment, using the lower spectral bound from $Z$.

Each increment is therefore bounded with conditional variance $O(1/l)$ by the sphere Poincaré inequality. For example apply the Gaussian Poincaré inequality to the radially constant extension in $2l$ real coordinates, with squared gradient bounded by the squared Lipschitz constant divided by squared radius. The expected reciprocal squared radius is $1/(2l-2)$ for $l>1$, and the last step uses boundedness. Taylor's inequality on the bounded range gives conditional exponential moment at $D$ at most $1+O_D(1/l)$ for the centered increment. Multiply these bounds and apply Jensen to $e^{\mathbb E F}$. This proves (6).

Expansion in minors gives, with $s_j$ the elementary symmetric polynomial,
$$
                  \mathbb E e^F=\sum_{l=0}^N
                      \frac{s_l(Z)s_{N-l}(Y)}{\binom{N}{l}} .       \tag{7}
$$
The mean squared absolute value of each unitary minor of size $l$ is $\binom{N}{l}^{-1}$ by symmetry and orthonormality of exterior powers.

Write $e_j=e(j)$, so $\sum_j e_j=n(1-\rho)$. First take probabilities $p_i,b_j$ strictly interior with means $\rho,1-\rho$, respectively. Set
$$
            z_i=\frac{1-\rho}{\rho}\frac{p_i}{1-p_i},
             \qquad y_j=\frac{b_j}{1-b_j}.
$$
The probability of $l$ successes among independent trials with the repeated parameters $p_i$ is at most $(N+1)\binom{N}{l}\rho^l(1-\rho)^{N-l}$. Indeed the exponential moment is bounded by the binomial moment at the mean by the arithmetic-geometric mean inequality. Optimize the exponential bound at $l$, then use that the binomial with parameter $l/N$ assigns mass at least $1/(N+1)$ to its mode $l$. The endpoints follow directly. Express the two symmetric polynomials in (7) by the success probabilities for $p_i,b_j$. The factor $((1-\rho)/\rho)^l$ makes the remaining bound independent of $l$, so
$$
         \mathbb E e^F\le
    \frac{(N+1)(1-\rho)^N}{\prod_i(1-p_i)^k\prod_j(1-b_j)^k}.
$$

Apply a proposed upper bound for (2) to this Haar matrix at these prices, exponentiate to bound the squared determinant product, and integrate. The realification argument in Section 2 applies, and the inequality holds trivially when the product vanishes. By (4) and (6) we obtain
$$
 A-\tfrac n2\sum_a w_a H(q_a/n)
   \le E_{\rm fl}+\tfrac12\left[
    n\log(1-\rho)-\sum_i\big(\log(1-p_i)+r_i\log z_i\big)
                 -\sum_j\big(\log(1-b_j)+e_j\log y_j\big)\right].
$$
Approach $p_i=r_i$, $b_j=e_j$ by mixing each list with its mean. The bracket tends to $\sum_i H(r_i)+\sum_j H(e_j)-nH(\rho)$. Since $q_a$ are integral, the middle sum is the integral in (3). This proves the claimed lower bound, including the existence of some nonsingular tests when $A$ is finite.

## 5. The square input test

For (1) use the one-grade setup of Section 3 with $Q=kq$, and take a Haar $Q$-by-$N$ coisometry $V$. Its adjoint supplies the frame in that section. Write $\Pi=\Pi_k$, $a=\operatorname{rank}\Pi$ and $Z$ for the repeated initial diagonal. We have
$$
 \mathbb E|\Delta(V)|^2=\|\Pi u_k\|^2/a,\qquad
 \mathbb E\det(VZV^*)^D
   =a^{-1}\operatorname{Tr}\big(\Pi\,\Lambda^{QD}(Z\otimes I_D)\big)
   \le a^{-1}\prod_i(1+z_i)^{kD}.
$$
The inequality sums over the entire exterior algebra. Compare these averages at the same fixed prices as in the definition of $K_V$. The common dimension cancels. Equation (5) now gives
$$
             A\le E+\tfrac12\sum_i(\log(1+z_i)-r_i\log z_i).
$$
The independent infima give (1). Thus the one-piece result needs neither ordered partial filling nor the concentration estimate.

## 6. Application to the physical blocks

Take the $m$ readings on each of $b$ independent blocks of [AP-006.9a](ordinary-volume-and-the-balanced-marks.md). We spell out the stronger hypothesis on the finite stages.

* At each stage use finite step flags with rational scores, up to a common scale. The full reading $C_j$ of each block is the same in all its frames. In each pair of distinct directions the signed scores $X_{j,i},X_{j,i'}$ are opposite, and conditionally symmetric given $C_j$. Use the same scalar pair model for every choice of directions, with exact product ranks on independent blocks. Thus all the indicated score operations in **one** frame are on a common rational split. This is automatic for identically discretized independent bit scores with the frame identifications imposed exactly. The rational split need not be integral.
* In the limit each block's pair $(C_j,X_{j,i})$ tends in distribution to two independent standard normals, with bounded second moments. The elementary cuts to which the arithmetic comparison is applied below are solely the cuts of the final scores
$$
             F_{\mathbf i}=Y+\sum_{j=1}^b X_{j,i_j},
          \qquad Y=0\ \text{or}\quad Y=\sum_{j=1}^b C_j .             \tag{8}
$$
The second option uses only nonnegative weights. It suffices to include the final thresholds on a grid separating the finite values. The finite hypotheses concern the displayed frame calculations and identifications, without any higher relations between unrelated frames.

Write $\mathcal I(G)=\int H(\Pr\{G\ge t\})\,dt$ on the scalar score distribution. If the respective comparisons in (1) or (3) have no violations at this stage, then necessarily
$$
    \frac{a_m}{2}\sum_{j=1}^b\mathbb E|X_{j,i_j}|
       \ \le\ \tfrac12\left(\mathbb E_{\mathbf i}\mathcal I(F_{\mathbf i})
                              +\mathcal I(Y)\right),
        \qquad a_m=\tfrac12\log\frac{2(m-1)}m.                         \tag{9}
$$

To see this take a symmetric interval $[-R,R]$ containing the scores, subdivided at all their values, including those of $Y$. Form a list of the cuts of (8) with multiplicities proportional to interval lengths and uniform direction choices. In other words take a common factor $l$ so the multiplicity for an interval of length $\delta$ and one direction tuple is $l\delta/m^b$ integral, and $n=2Rl$. Rescale all scores first if necessary. Use the actual flag $Y$ for (3), a single grade for (1).

In a grade $Y=y$ the aggregate rank is $q_y=l(R+y)$, since the increments have conditional mean zero. These numbers decrease in the flag order. The initial entropy sum divided by $l$ is $\mathbb E_{\mathbf i}\mathcal I(F_{\mathbf i})$. The continuation entropy integral divided by $l$ is $\mathcal I(Y)$, since the full columns remain active in a grade until $t=l(R-y)$. Ties at finitely many endpoints are irrelevant.

On each grade and for **each** metric of volume one use the [finite increment inequality (8) of AP-006.9a](ordinary-volume-and-the-balanced-marks.md#4-consequences-and-the-finite-version) on the primitive subspaces inside that grade. The shift $y$ leaves the integrated height unchanged. Start with zero and insert the $b$ signed increments successively. Conditioned on $Y=y$ and any value of the previous partial sum the new pair is still opposite with symmetric law, independent of the choice of its two directions. This follows by conditioning first on all full block readings and then mixing. All the pair splits descend to this grade by the exact frame calculation. Thus the average integrated height there is at least $a_m/2$ times the sum of the conditional expectations of the absolute increments. The raw images used in $A$ only increase those volumes. Average over grades and take the metric infima. This gives the left side of (9) as a lower bound for $A/l$. Equations (1) and (3), dropping the nonpositive correction in $B$, give (9).

In the Gaussian limit the comparison becomes
$$
    b\,a_m/\sqrt{2\pi}\ \le\
    C_*\sqrt b \quad\text{or}\quad C_*(1+\sqrt2)\sqrt b,
      \qquad C_*=\mathcal I(Z)/2,\quad Z\sim N(0,1).
$$
Indeed the entropy integrals converge by bounded second moments and the tail bound $O((1+\log|t|)/t^2)$ from Chebyshev's inequality, and the absolute first moments converge as well. With two physical bits per block, $248$ blocks suffice in the signed case and $1445$ in the positive case by the [integer checks](../../computations/check_ordinary_volume_obstruction.py). Hence all sufficiently late stages have an actual scalar integer violation. A strict excess also persists after restriction to a sufficiently large finite set of primes and sufficiently long finite durations, since an ordinary finite determinant has finite prime support and finite valuations, and the successive indices are recovered by [the weighted image tests](geometry-from-prime-power-tests.md#5-why-the-single-weighted-image-sees-successive-indices).

**Scope.** The conclusion concerns comparison uniform over **all matrices at each stage** of an exact finite frame model. The same matrix, number of copies, prime set or depth need not detect anything at later stages. This leaves room for limits satisfying each fixed numerical test. Nor does it rule out an approach in which the frame identities themselves hold only in the limit. The ordinary volume obstruction of AP-006.9a does allow those rank errors, with its separate hypotheses on the real degree.

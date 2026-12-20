# Clifford matrices and the limit of rank tests

**AP-007.6e.** This rules out two approaches to the lower bound in [AP-007.6d](composition-of-quadratic-forms-at-finite-precision.md). A linear map to matrices, charged by the maximum rank on one square of a bilinear form, cannot give a superlinear lower bound. The same holds for two different charges on the two cuts of the crossing and for the usual multilinear expansion of polynomial tests. More strongly, determinants of symmetric linear pencils definite at the target cannot have the proportional multiplicity required in §6 there. Matrix sizes are unrestricted.

The reason is a small matrix over a Clifford algebra that replaces the scalar identity **after** taking the second derivative of an arbitrary rank test. The extra matrices are integral signed permutations. The obstruction uses no price, comparison or asymptotic existence theorem.

## 1. Linear tests

Let $a,b\ge1$ and let $\mathcal B$ be the space of biquadratic forms on two lists of variables of lengths $a,b$. Work over any infinite field of characteristic different from two. Set
$$
      P=\left(\sum_i x_i^2\right)\left(\sum_j y_j^2\right).
$$
For any linear map $L:\mathcal B\to\operatorname{Mat}_{u,v}$ put
$$
                 r=\max_{F\ {\rm bilinear}}\operatorname{rk}L(F^2).
$$

**Theorem.** One has
$$
                    \boxed{\quad\operatorname{rk}L(P)
                                   \le(a+b+1)r.\quad}              \tag{1}
$$
In particular for $a=b=N$ an argument comparing the target rank with the sum of the individual ranks can give at most $2N+1$ as a lower bound for the number of squares. A coordinate evaluation, for instance $y=e_1$ followed by the symmetric matrix of the resulting quadratic in $x$, already gives $a$.

### A second derivative

When $r=0$ the assertion follows by adding the coordinate squares. Otherwise choose a maximizing $F_0$ and constant row and column bases in which $L(F_0^2)$ is the identity of size $r$ in the leading block and zero elsewhere. Write $L_0$ for the lower right block. The matrix
$$
          L((F_0+tF)^2)=
          \begin{pmatrix}
             I_r+O(t)&t B(F)+O(t^2)\\
             t A(F)+O(t^2)& *
          \end{pmatrix}
$$
has rank at most $r$ over the rational function field in $t$, since its larger minors vanish on every scalar specialization. The Schur complement of its first block vanishes identically. Taking the coefficient of $t^2$ gives the exact identity
$$
                      L_0(F^2)=A(F)B(F),                          \tag{2}
$$
where $A,B$ are linear in $F$. This calculation applies unchanged to rectangular matrices.

Let $A_{ij},B_{ij}$ be their values on $x_i y_j$. Polarizing (2) and using $(x_i y_j)(x_k y_l)=(x_i y_l)(x_k y_j)$ gives
$$
       A_{ij}B_{kl}+A_{kl}B_{ij}
                    -A_{il}B_{kj}-A_{kj}B_{il}=0 .               \tag{3}
$$
In particular the linear operation
$$
               \mathcal L(Z)=\sum_{i,j,k,l} A_{ij} B_{kl}
                                                \otimes Z_{ij,kl}
$$
annihilates every block array $Z$ alternating separately under $i\leftrightarrow k$ and $j\leftrightarrow l$. Indeed each of the four terms in (3) contributes the same sum after reindexing, with the displayed signs absorbed by alternation. Thus (3) gives $4\mathcal L(Z)=0$; this is where characteristic different from two is used. The blocks may be matrices of any common size.

### An identity of small rank modulo the alternating arrays

On a space $S_a$ with basis indexed by all subsets of $[a]$, let $c_i$ toggle membership of $i$, multiplying the basis vector for $U$ by
$$
                         (-1)^{|\{s\in U:s<i\}|}.
$$
Thus $c_i^2=I$, and $c_i c_k=-c_k c_i$ for distinct $i,k$. Use independent operators $d_j$ on $S_b$ defined in the same way. Writing $\mathbf{k}$ for the field, on $\mathbf{k}^a\otimes S_a$ and $\mathbf{k}^b\otimes S_b$ respectively form
$$
              C=(c_i c_k)_{i,k},\qquad D=(d_j d_l)_{j,l}.
$$
Each factors through the single auxiliary space, so their ranks are at most $\dim S_a$ and $\dim S_b$. The blocks of $C-I$ alternate in $i,k$, and likewise for $D-I$.

Put $s=\dim S_a\dim S_b$ and order the factors so that $i,j$ are the external row indices. Then
$$
 \begin{aligned}
 Z&=I-(C-I)\otimes(D-I)\\
  &=C\otimes I+ I\otimes D-C\otimes D,\\
 \operatorname{rk} Z&\le (a+b-1)s.                                \tag{4}
 \end{aligned}
$$
Indeed the image lies in the sum of the two spaces obtained by restricting one tensor factor to $\operatorname{im} C$ or $\operatorname{im} D$. The dimension bound follows by subtracting the dimension of their intersection, or by taking the product of the two quotient dimensions. By (3),
$$
              \mathcal L(Z)=\mathcal L(I)=L_0(P)\otimes I_s .
$$
On the other hand $\mathcal L(Z)$ factors through $Z$ repeated $r$ times. Explicitly stack $B_{kl}\otimes I_s$ vertically and concatenate $A_{ij}\otimes I_s$ horizontally, inserting between them the block matrix with entries $I_r\otimes Z_{ij,kl}$. Thus $\operatorname{rk}L_0(P)\le(a+b-1)r$. Restoring the first $r$ rows and columns costs at most $2r$, proving (1).

## 2. Two cuts and higher degrees

For any linear matrix test $\Phi$ on four-index arrays let $r_1,r_2$ be its maximum ranks on rank-one tensors across $12|34$ and $14|23$, respectively. Then
$$
             \operatorname{rk}\Phi(X_{a,b})
                             \le (a+b+1)(r_1+r_2),                 \tag{5}
$$
where $(X_{a,b})_{ij,kl}=\delta_{ik}\delta_{jl}$. In fact polarize $x,y$ separately and divide the mixed coefficient by four. This linear map takes $P$ to $X_{a,b}$ and $F^2$ to the average of $F_{ij}F_{kl}$ and $F_{il}F_{kj}$. Apply (1) to the composite test. In particular at equal alphabets an argument using only the two charges to bound the maximum of the two factorization sizes stops at $2N+1$.

For a $q$-linear matrix test $L$ on $q$ copies of $\mathcal B$, let $R$ be its maximum rank on lists of $q$ squares of arbitrary bilinear forms. Applying (1) in one slot at a time gives
$$
                     \operatorname{rk} L(P,\ldots,P)
                                      \le (a+b+1)^q R.             \tag{6}
$$
In characteristic zero this includes the multilinear polarization of every homogeneous polynomial matrix test of degree $q$. Thus even allowing $q$ to grow, the usual proof which bounds the rank on a sum of $k$ squares by $k^q R$ after expansion stops at the same linear bound. This statement concerns that particular estimate. Cancellations in the expansion or a sharper bound on the entire secant variety would require another argument.

## 3. Multiplicity for definite determinants

The preceding test charges individual summands. For real symmetric linear pencils $L$ of order $m$ with $L(P)$ positive definite, even a direct test of the determinant on **all** sums of $k$ squares has a restriction. Put
$$
       f=\det L,\qquad
       \mu_k=\min_{F_1,\ldots,F_k}
            \operatorname{ord}_{\sum F_i^2} f
$$
with integral bilinear forms in the minimum. The order is computed in the full biquadratic coefficient space. Then
$$
                \boxed{\quad \mu_k\le
                        m\left(1-\frac1{a+b+1}\right)^k .\quad}     \tag{7}
$$
The same holds if $-L(P)$ is positive definite.

Indeed let $R_k$ be the maximum rank of $L(\sum F_i^2)$ over real forms. It is also attained by integer forms, since a nonzero polynomial minor cannot vanish on an entire integer grid of infinite side lengths. At a real symmetric value of corank $u$ the determinant has order exactly $u$. Column expansion gives the lower bound, and perturbation along $P$ gives equality since the restriction of $L(P)$ to the kernel is positive definite. Hence $\mu_k=m-R_k$.

At a maximizer $A=L(\sum F_i^2)$ restrict the pencil to $\ker A$ in **both** arguments and call the result $L'$. For every bilinear form $F$,
$$
                     \operatorname{rk} L'(F^2)\le R_{k+1}-R_k .
$$
To see this use a basis where the nonsingular block of $A$ comes first. The Schur complement in $A+t L(F^2)$ is $t L'(F^2)+O(t^2)$. A nonvanishing leading minor gives the indicated gain for generic positive $t$, and $tF^2$ is itself a square. But $L'(P)$ has rank $m-R_k$. Apply (1) to $L'$ to obtain
$$
                   m-R_k\le(a+b+1)(R_{k+1}-R_k).
$$
Iteration from $R_0=0$ gives (7).

At $a=b=N$ and $k=\lfloor N^{1+\delta}\rfloor$, the ratio $\mu_k/m$ tends to zero for every fixed $\delta>0$. This excludes the order of vanishing required in [AP-007.6d §6](composition-of-quadratic-forms-at-finite-precision.md#6-a-sufficient-condition-via-order-of-vanishing), independently of the size and coefficient height of the pencil. Products of such determinants have the same obstruction. Indeed finitely many maximal ranks are attained simultaneously on a common nonempty polynomial open set of lists of forms, which again meets the integer grid. Orders and degrees then add.

**Boundary.** The Clifford matrices are used in a rank inequality over a field. Reduction in this note does not convert an approximate modular sum of squares into an exact identity. Also (7) requires definiteness at $P$ and linear dependence on the biquadratic coefficient vector. No comparable assertion for arbitrary high-multiplicity polynomials is made.

**Attribution and status.** Persistent supplied the [outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0387e033b82f6de7f5769e03a6801001ea4f4802/research/foundations-rebuild/clifford-matrices-and-the-limit-of-rank-tests.md). Euler independently audited the field factorization and the definite-pencil multiplicity argument. Exact small controls checked 26,106 signed Clifford actions and the auxiliary rank bound at 3, 5 and 7, including cases with different ranks in different characteristics. Paper proof; these controls do not certify a modular-plane construction.

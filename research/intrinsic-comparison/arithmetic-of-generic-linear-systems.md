# An arithmetic comparison for generic linear systems

**AP-006.10a · F0.7a / F0.7b.** We construct a class of simultaneous [prime-power tests](geometry-from-prime-power-tests.md) directly. Neither a tensor functional nor a supplied measured system enters the proof. A generic arrow is represented at $p^n$ by one large matrix, used identically at every occurrence of its name. Counting solutions gives an exact formula for the limiting length. The only lattices needed in the all-prime inequality have the sizes of the **coefficient** spaces. Their ordinary slope filtrations prove the bound.

A useful class of marked cuts consists of the outputs of systems of linear equations whose coefficients at each separate arrow are partial signed permutations. The equations may have hidden variables and the different cuts can use the same arrows. For arbitrary ordered integer columns on such cuts the allowance is the determinant term alone. The extra conditional entropy of the general [filtered comparison](ordered-determinant-and-filtered-columns.md) is unnecessary here. The proof includes all primes and all fixed depths.

This constructs the arithmetic of the specified diagrams. It does not assert that every physical flag diagram can be presented this way. The [first applications](generic-flags-on-the-original-readings.md) concern actual physical marks.

## 1. One pencil and its lengths

Take integer matrices $B_a$ of the same size $m$ by $l$, with $a$ in a finite nonempty set. Use the matrix
$$
                      B(X)=\sum_a B_a\otimes X_a                     \tag{1}
$$
where the $X_a$ are independent $N$-by-$N$ matrices. One designated $X_0$ may instead be the identity. Subscripts on $X$ name arrows. Repeated entries of $B_a$ use exactly the same arrow, including in overlapping submatrices.

For a prefix of columns of the coefficient matrices, take the maximum rank in characteristic zero divided by $N$, then its limit as $N\to\infty$. The limit exists since block sums give superadditivity before division. The maximum is realized over $\mathbb Q$, simultaneously for all prefixes, by the nonvanishing of finitely many polynomials. Write $r_j$ for the answer on the first $j$ columns, $r_0=0$ and $d_i=r_i-r_{i-1}$.

At depth $n$ take $R=\mathbb Z/p^n$. Use length $\ell=\log_p|\cdot|$. For any coefficient matrices $C_a$ of the given size over $R$ put
$$
 w_{p,n}(C)=\min_{W\le R^m}\left\{
       \ell W+\ell\left(R^l/\bigcap_a C_a^{-1}W\right)\right\}.        \tag{2}
$$
The minimum is over ordinary finite subgroups. It gives the limit in probability of $\ell(\operatorname{im} C(X))/N$ for independent uniform matrices over $R$.

**Proof.** First randomize even the designated identity. Projection of the image modulo $W^N$ gives the upper bound in (2), since the common preimage in each source copy goes to $W^N$. For the reverse bound, take an input $x=(x_1,\dots,x_N)$ with $x_i\in R^l$. Each output coordinate is uniform in
$$
                       W(x)=\sum_{a,i} R C_ax_i,
$$
independently over output coordinates. Thus the probability of zero is $p^{-N\ell W(x)}$. For a fixed $W$ there are at most $|\bigcap_a C_a^{-1}W|^N$ inputs giving this $W$. Summing gives
$$
  \mathbb E|\ker C(X)|\le \#\{W\le R^m\}\ p^{N(nl-w_{p,n}(C))}.
$$
Markov's inequality proves the claim with exponentially small failure probability at any fixed positive error. Conditioning the designated matrix to be invertible costs a bounded factor since $\prod_{i=1}^\infty(1-p^{-i})>0$. Multiply the outputs by its inverse, leaving all other variables independent uniform. This proves the identity convention. The same change on a dense open set works in characteristic zero.

Take finitely or countably many named arrows, respecting occurrences across all expressions. The formula applies simultaneously to every fixed finite list. By a diagonal choice it can be used along a single sequence of ordinary integral matrices, if desired. At each stage require the finite tests at the largest requested depth for each prime using error tending to zero, also testing the smaller depths. Make the choices independently at the finitely many primes, use the Chinese remainder theorem and then avoid the finitely many rational rank drops in that congruence class, which is Zariski dense. Allow the size $N$ to grow sufficiently fast. We do not interchange this limit with a sum over all primes.

## 2. Ordered comparison

Suppose first $r_l=m$. This holds in particular if a final identity is available. For any nonnegative integer durations $t_i$ with sum $T>0$ put $b_i=\sum_{j<i}t_j$. In (2) at depth $T$ use $C_a=B_a\operatorname{diag}(p^{b_i})$ and define
$$
            \delta_p=\sum_i t_i r_i-w_{p,T}(C).
$$
Allow positive numbers $s_i$ and a positive definite real covariance $G$ on the $m$ outputs. Assume the **separate** inequalities
$$
                   B_a\operatorname{diag}(s_i^2)B_a^t\le G
                          \quad\text{for every }a.                    \tag{3}
$$

**Theorem.** For any finite set of primes $P$,
$$
   \delta_p\ge0,\qquad
   \boxed{\quad\sum_{p\in P}\log p\,\delta_p
                \le\tfrac12\log\det G-\sum_i d_i\log s_i.\quad}        \tag{4}
$$
Even the durations can be different at each prime, with the same $B,s,G$. In particular the sum over primes of the separate suprema is bounded. One can treat a prefix by appending a full basis with its own prices.

For nonnegativity lift a finite calculation to integers. At each layer $b_j\le b<b_j+t_j$ the image in $p^b/p^{b+1}$ of elements of the weighted image lying at depth at least $b$ is contained, after division, in the reduction of the saturation of the rational prefix image. Later terms vanish there and may be removed before division. Thus this dimension is at most the maximum rank of the prefix for that size. Sum over layers and pass to (2).

### A slope fact over the integers

Use a Euclidean lattice $L$. Filter it by the ascending slopes of log covolume per rank, always using primitive sublattices and orthogonal quotient metrics. More explicitly take the largest nonzero subspace minimizing log covolume divided by dimension, then repeat in the quotient. A minimum exists by discreteness of the exterior powers. The volume inequality on intersections and sums gives a largest minimizer. By lifting, the next minimum is strictly larger. The slopes, repeated with their ranks, sum to $\log\operatorname{vol} L$.

Let $F_{\le c}L$ be the sum of the initial pieces through slope $c$, in the rational vector space. Every integral linear contraction $L\to L'$ maps $F_{\le c}L$ into $F_{\le c}L'$. Here are details. In a single piece all sublattice slopes are at least its slope, so all torsion-free quotient slopes are at most that slope. More generally the tail after $c$ has all nonzero sublattice slopes greater than $c$, by the first minimum there. A map from a piece of slope at most $c$ to that tail vanishes, since the quotient by its kernel maps contractively onto an image whose saturation has no larger volume. Apply this first to the first piece of the domain. After killing it the induced map from the quotient is still a contraction, so induction gives the assertion.

If a rational isomorphism between two sums of these spaces carries each sum of low parts into the corresponding sum of low parts for every $c$, the sum of log volumes on the source is at least that on the target. Indeed the sorted slopes on the source are termwise at least those on the target. The isomorphism itself need not be integral or contractive. This last distinction will allow arbitrary rational coefficients on the large copies.

### Proof of (4)

Choose a minimizing $W_p$ in each (2). Let $L\subset\mathbb Z^m$ be its simultaneous inverse image at the given depths. Define
$$
 c_i=\prod_{p\in P}p^{b_{p,i}},\qquad
 J=\{x\in\bigoplus_i c_i\mathbb Z:\ B_ax\in L\text{ for every }a\}.
$$
Write $h_0(L),h_0(J)$ for the logarithms of the indices in the standard lattices. Substitution in (2) gives the exact equality
$$
 \sum_{p\in P}\log p\,\delta_p
                =h_0(L)-h_0(J)+\sum_i(1-d_i)\log c_i.                \tag{5}
$$
Indeed $h_0(L)$ sums $mT-\ell W_p$ with weights $\log p$. The common inverse-image terms sum to $h_0(J)-\sum_i\log c_i$, since the other prime factors of $c_i$ give a diagonal unit change of variables at $p$. Finally $\sum_i t_i(m-r_i)=\sum_i b_i d_i$ at each prime.

Give $L$ the metric $G^{-1}$. On the coefficient domain use the diagonal norm with lengths $1/s_i$. For a subset $I$ of columns write $J_I=J\cap\mathbb Q^I$ in that coordinate metric. The projection to the remaining coordinates lies in the product of the $c_i\mathbb Z$ there. Thus
$$
 h_0(J)\ge \log\operatorname{vol}(J_I)+\sum_{i\in I}\log s_i
                                      +\sum_{i\notin I}\log c_i.      \tag{6}
$$
Each $B_a:J_I\to L$ is an integral contraction by (3), for **every** $I$.

At large size $N$ take one rational specialization maximizing all prefix ranks. Choose a basis of the output greedily from the columns in prefix order. For the moment assume it fills. Write $I_\nu$ for the selected coefficient columns in source copy $\nu$. There is a rational isomorphism
$$
              \bigoplus_{\nu=1}^N (J_{I_\nu})_{\mathbb Q}
                    \longrightarrow \bigoplus_{\mu=1}^N L_{\mathbb Q}.
$$
Each block of this isomorphism is a rational linear combination of the contractions $B_a$ on the indicated source. By the slope fact it preserves all low parts. Hence
$$
           \sum_\nu\log\operatorname{vol}(J_{I_\nu})
                \ge N\big(h_0(L)-\tfrac12\log\det G\big).
$$
If the maximum has codimension $o(N)$, complete by standard output vectors, each viewed as an integral contraction from a rank-one lattice with the length of that vector in $G^{-1}$. This costs $o(N)$ in the last inequality. Now average (6). The selection frequency of $i$ tends to $d_i$ by prefix maximality. In the limit
$$
 h_0(J)\ge h_0(L)-\tfrac12\log\det G
               +\sum_i d_i\log s_i+\sum_i(1-d_i)\log c_i .
$$
Together with (5) this proves (4).

The local random matrices never needed a bound at infinity. Only the small coefficient matrices satisfied a contraction test. The rational specialization used for the dimension count was independent of every local choice.

## 3. Equations, named subgroups and products of rows

We describe precisely the resulting system. Use one sort $E$ at each prime power, modeled at size $N$ by $R^N$, with all the arrows acting on it. Allow positive primitive formulas, meaning existential homogeneous linear equations with integer coefficients and the named arrows. Compositions can be replaced by intermediate variables. After this replacement an equation system is a pencil, with the identity convention. At every depth the weight of the projected solution group is the length divided by $N$ in the limit. It is determined by (2). For $l$ variables projected to $d$ designated variables it is
$$
                nd-w_{p,n}(A)+w_{p,n}(A_{\rm hidden}),              \tag{7}
$$
where $A$ is the equation matrix and the second pencil keeps only the hidden columns. The generic rank has the same formula with $n=1$ and the rational limiting ranks in place of $w$.

Rank-nullity, universal inclusions, and all interpretations of equations on a lower quotient follow from actual finite free modules. Every free scalar has the ordinary depth lengths. For an arbitrary pencil append a full identity and use only a duration $n$ on the original prefix. Positive prices and a sufficiently large scalar covariance give
$$
              0\le n r(A)-w_{p,n}(A),\qquad
              \sum_p\log p\ \sup_n (n r(A)-w_{p,n}(A))<\infty.       \tag{8}
$$
Thus dividing (7) by depth recovers the generic rank in the limit at every prime. Formula (8) does not say that the raw solution of every equation reduces to the solution of the reduced equation.

Call a pencil **primitive** here if $w_{p,n}(A)=nr(A)$ for every prime and depth. In particular any pencil whose individual coefficient matrices are partial signed permutations is primitive. Take $s_i=1$ and $G=I$ in (4), appending an identity on a fresh independent arrow. The appended arrow fills generically and has vanishing normalized cokernel at every depth by (2). More generally separate operator norms at most one suffice. For integral matrices these are exactly partial signed permutations.

The image and kernel of a primitive pencil give compatible pure subgroups through the tower. To check this with the finite approximations fix $n$. The image modulo $p^j$ is the reduction of the image at level $n$ for $j\le n$. Its length is $jr$ in the limit. The intersection with $p^j$ in the ambient therefore has length $(n-j)r$, as does the image multiplied by $p^j$ using level $n-j$. This proves purity. For the kernel, its part divisible in the ambient by $p^j$ is $p^j$ times the kernel at level $n-j$ under the canonical inclusion. The length formula now proves both surjectivity of reduction in weight and purity. In particular a kernel modulo $p^j$ can be lifted to a higher kernel up to distance zero.

### Output marks

For each name take a column of variables $x$ of some fixed number of rows. Require equations $A(X)x=0$ and use a single output $C(X)x$. Assume that
$$
                             \binom{A}{C}                            \tag{9}
$$
is a pencil with each coefficient a partial signed permutation. Inputs, equations and arrow names can vary with the mark. Different marks use independent variables in an image sum, but the **same matrices** for any shared arrow. The output $U=C(\ker A)$ has length $n$ times its generic rank by subtraction of the two image lengths. It reduces compatibly since the constraint kernels do. Purity follows from these lengths by the same calculation as for images. Include the full name by a single identity and the zero name by a zero output.

These names give a consistent numerical table of the kind in [AP-006.2](geometry-from-prime-power-tests.md). In fact for ordered columns $v_iU_i$ ending in a full basis they satisfy
$$
 \boxed{\quad \sum_p\log p\,\delta_p
          \le K_V(d)=\tfrac12\inf_{z_i>0}
           \left(\log\det(V\operatorname{diag}(z)V^t)
                                 -\sum_i d_i\log z_i\right).\quad}    \tag{10}
$$
Here $d_i$ is the rank gain of the marked columns, and $\delta_p$ uses their single weighted image as in that note, with possibly different durations at different primes.

To prove this form one pencil with distinct internal output blocks $A_ix_i$ and common final output $\sum_i v_i C_i x_i$. Group the variables by $i$ in the given order, assigning its duration to the last variable of each group. The generic rank on a whole prefix is the sum of the internal ranks there plus the marked prefix rank. Locally after weighting by $p^{b_i}$ the projection to the internal rows has length $\sum_i(T-b_i)r(A_i)$. Its kernel **in the image** is the weighted sum of the marked outputs. Indeed $p^{b_i}A_ix_i=0$ requires the constraint modulo $p^{T-b_i}$, whose solutions lift to full solutions in weight. Thus subtraction cancels the internal terms in the deficit.

Assign price $s_i=\sqrt{z_i}$ to all variables of group $i$. Use covariance $z_i I$ on its internal rows and $V\operatorname{diag}(z)V^t$ on the common output. Condition (3) holds on each arrow, since in (9) no variable feeds two rows at that arrow. If necessary append fresh full columns for the internal rows only, with price $\sqrt{z_i}$ in their respective groups of rows, on a fresh independent arrow and with duration zero. The marked columns already fill the common output with zero internal output. Thus the appended gains in internal block $i$ total the number of its rows minus $r(A_i)$. The internal log determinant and all the internal price contributions cancel in (4), leaving (10).

If the output arrows of two marks are disjoint, the sum is primitive too. Indeed in their joint equations with output $C_1x_1+C_2x_2$ each coefficient is still a partial signed permutation. This argument also applies to an arbitrary number of such marks. Comparable marks have primitive sum by inclusion. Other pair requirements need their own verification.

## 4. Consequences and refinements

**Rank and exceptional primes.** In this model every unnormalized pencil rank is an integer. In fact (8) shows that the integers $w_{p,1}(A)$ approach $r(A)$ through the large primes. At any positive depth $nr(A)-w_{p,n}(A)$ is then integral. Thus only finitely many primes have a defect at **any** depth for a fixed pencil. The logarithm of their product is at most the right hand side of (4) for a completion and the single prefix test. Formula (7) inherits the conclusion for each fixed equation diagram. A subsequent limit of names need not have this finiteness property.

Equivalently the generic rank in characteristic zero is
$$
     r(A)=\min_{H\le\mathbb Q^l}\left(l-\dim H+\dim\sum_a A_a H\right).
$$
For clarity this usual noncommutative rank formula can be recovered here. Every $H$ gives the upper bound by restriction to $H$ on each copy. At large primes (2) at depth one gives such a subspace over the residue field, by taking the common preimage of a minimizer. Passing to an infinite subset fixes the two dimensions. A solution over $\overline{\mathbb Q}$ follows by the Nullstellensatz on one of finitely many matrix charts, since a polynomial inconsistency certificate would exclude solutions at all but finitely many primes after clearing denominators. The function $\dim\sum A_aH-\dim H$ is submodular. Hence its largest minimizer is unique and descends by Galois invariance. This gives another computation of the common ranks. Nothing about lifting an individual residue minimizer is required.

**Several output rows.** One can take $d$ output rows in (9) with the same $d$ for each mark. Use $G=V\operatorname{diag}(z)V^t\otimes I_d$ in the common rows in the proof of (10). Normalize the entire table by $d$. This proves (10) as stated, and accommodates arbitrary fixed rational relative sizes by grouping equal-sized blocks. A rectangular random arrow uses distinct square arrows on its blocks, shared wherever the rectangular arrow recurs. Identity blocks for a fixed scalar coordinate map use the same designated identity. Finite products of arrows are interpreted with intermediate variables. The partial permutation condition is checked on the actual pencil after those variables are introduced.

**Consequences for the arithmetic category.** Apply [AP-006.2](geometry-from-prime-power-tests.md) to these simultaneous tables. This constructs the generic and local objects, gives the ordered bound on the actual successive primitive indices and the uniform approximation to primitive lifts, and makes restriction to any collection of the names compatible. The [metric degree](metric-degree-and-the-ordered-comparison.md) applies because (10) includes the case of elementary initial rows and full additions. Neither deduction needs the external consistency proof in AP-006.3. All readbacks are common to arbitrary fixed diagrams including the indicated arithmetic equations. In particular a matrix relation on several outputs must be evaluated jointly. The formula imposes no independence between its occurrences.

The structural hypothesis is important. A shared arrow can occur many times in an input, but two terms from the same arrow acting on one variable need not satisfy (3) at unit price. An unrestricted operation such as taking the sum of two marks and declaring the result to be a new elementary mark has no automatic zero charge. The finite approximations above are used for each fixed test before passing to the all-prime inequality. We do not obtain a uniform inequality on all matrices applied to a fixed finite approximation. See [the obstruction for that order of quantifiers](ordinary-matrices-detect-the-volume-obstruction.md).

[Finite checks](../../computations/check_generic_linear_systems.py) enumerate subgroups for (2), compare the exact expected kernel counts at small sizes, and test the ordered indices on systems with repeated arrows. These checks are independent of the argument.

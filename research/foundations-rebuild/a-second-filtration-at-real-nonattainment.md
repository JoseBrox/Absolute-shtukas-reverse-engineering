# A second filtration at real nonattainment

**AP-007.22v.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/abba2d379e677183d611f9bc7005f30537c770b9/research/foundations-rebuild/a-second-filtration-at-real-nonattainment.md)); independently reviewed and clarified by Euler’s team. We treat the missing real case of [22u](selection-by-the-second-order-determinant.md). If the first-order determinant has no minimizing Hilbert norms, the excess has exact order $(\log\rho)^2/\rho$. It selects **filtrations of the original graded spaces over the real or complex ground field**. The leading coefficient is the weighted variance of their relative levels. These filtrations tensor under independent product.

The proof uses the uniqueness of the nonarchimedean minimizer over extensions of a trivially valued field. This prevents hidden changes of basis from escaping without showing up on the double graded spaces. At the end we use comparison of consecutive scales to rule out a rotating flag.

## 1. Statement

Use the real operator problem of [22s](the-real-product-and-the-canonical-hilbert-norms.md) over $\mathbf R$ or $\mathbf C$ and the notation of 22u at one infinite place. In particular $P_\rho$ is the optimum at gaps $\rho d_i$, $H$ is the geometric value at gaps $d_i$ and $C=\inf M$ is the graded determinant. We use the first-order formulas of [22r](an-adelic-determinant-on-the-line.md) for tensors over number fields at this place. The argument also works for arbitrary real or complex entries whenever the graded problem is bounded below. We explain that boundedness in §3.

Each actual normalized optimizer gives a feasible graded system $Z_\rho$ by 22u (9). Its norms are on the $E_i$ grades of the incoming spaces and the $F_i$ grades of the outgoing spaces, after removing respectively the factors $e^{\rho a}$ and $e^{\rho b}$. For a graded system $Z$ let $\xi_i$ be the log singular values from its incoming to its outgoing norms after the **second** filtration on each common space $V_{i,a,b}$. Use the probabilities $p_i$ of 22u, constant on each of these spaces. Recall
$$
      m_i=p_i\cdot\xi_i,\qquad M=\sum_i m_i,\qquad
                  V=\sum_i\operatorname{Var}_{p_i}(\xi_i)/(2d_i).
$$

**Theorem.** The limit
$$
              \Gamma=\lim_{\rho\to\infty}
                 \frac{\rho(P_\rho-\rho H-C)}{(\log\rho)^2}          \tag{1}
$$
exists and is finite. It vanishes exactly when $M$ attains $C$. For every graded norm $N_\rho$ in $Z_\rho$ the levels
$$
                   \tau(x)=\lim_{\rho\to\infty}
                         \frac{\log N_\rho(x)}{\log\rho},
                         \qquad x\ne0 ,                             \tag{2}
$$
exist. They define an increasing filtration over the original field. In a fixed splitting basis, $N_\rho$ has log distance $o(\log\rho)$ to the diagonal norm with factors $\rho^{\tau_j}$, where $\tau_j$ are the levels. Each tight symbol map preserves the resulting filtrations.

On each $V_{i,a,b}$ induce the two filtrations from (2) by subquotients. Let $\eta_i$ list the differences of their levels, outgoing minus incoming, in common splitting bases on these spaces. Then
$$
      p_i\cdot\eta_i=0,\qquad
      \boxed{\quad \Gamma=\sum_i
          \frac{\operatorname{Var}_{p_i}(\eta_i)}{2d_i} .\quad}      \tag{3}
$$
The filtrations on a product are the tensor filtrations with summed levels, with direct sums on coincident original grades. The coefficient adds. In particular a nonattained determinant on one factor cannot become attained by tensoring with a second system.

We give an alternative formula for (1) using just the graded contraction constraints and real algebraic arcs in §5.

## 2. A bound on changes of basis

Use fixed orthonormal coordinates in a geometric splitting. Put $R(Z)$ equal to the largest log distance of a graded norm from the coordinate norm. For all feasible graded systems,
$$
            R(Z)\le K\big(1+\max_i\|\xi_i\|_\infty\big).              \tag{4}
$$
This includes systems before normalization.

We describe the limiting field argument. Suppose some graded norms vary along a sequence, with $R(Z)=O(L)$ for $L\to\infty$. Write the norms as Euclidean norms after applying invertible matrices. Include their inverses. All entries have sizes at most $\exp(O(L))$. Work over a countable subfield of the real or complex constants containing all fixed coordinates in the chain, splittings and symbol maps. By diagonal subsequence selection the $1/L$ powers of the absolute values of every polynomial in these entries over the constants converge. The resulting multiplicative seminorm is ultrametric, since the factor two in the triangle inequality disappears. Quotient by its kernel and pass to fractions. We obtain a real-valued nonarchimedean field containing the constants with trivial valuation. The given matrices define invertible norm matrices there, now using standard maximum norms. All symbol contractions persist by applying the entry bounds to the matrices in norm coordinates. The geometric price and normalized pair also persist by [22t §4](canonical-and-stable-norms-on-every-cut.md#4-completion-field-extension-and-products). For this last assertion one may first restrict the fixed geometric splitting to the countable constants. Its optimality follows by the field invariance in 22q.

On any fixed subspace or subquotient used here, the ordered log stretches of the resulting norms are the limits of the old ones divided by $L$. Here are details for quotients. In the initial Hilbert spaces append the orthogonalization along each fixed flag to the list of matrices before taking the subsequence. For each norm use a basis adapted to the flag, orthonormal for that norm. The basis matrix and inverse are bounded by $\exp(O(L))$. In the norm coordinates the change is unitary, hence in the limit it and its inverse are integral. The basis still respects all required subspaces by triangularity and invertibility. It therefore supplies the quotient coordinates over the new field too. The top partial sums of log singular values now pass to the limit by minors, since the largest absolute minor and the exterior operator norm differ by at most a fixed dimension factor. The same argument gives the limiting log distances from coordinate norms.

Every resulting system over this field has $M\ge0$. In fact lift it by 22u §3 at a new large dilation $h$. The full chain tensor is constant, so its price is exactly $hH$ by field extension. The lifted cost is $hH+M+O(1/h)$. This uses only the split nonarchimedean calculation, which works over this field by the same exterior argument. If all the resulting $\xi_i$ are zero, (7) of 22u gives **exactly** the geometric list on every gap for sufficiently large $h$. Thus the lift is a normalized optimum. By uniqueness over the extension it is the standard extension of the geometric pair. All the graded norms must then be the coordinate norms.

If (4) failed, take $L=R(Z)\to\infty$ with all $\|\xi_i\|_\infty=o(L)$. The limiting graded norms would have largest distance one from the coordinate norms and yet all be those coordinate norms. This contradiction proves (4).

## 3. Precision and size in the graded problem

The feasible Gram matrices are a semialgebraic set. Here complex matrices can be written in real coordinates. Norm bounds on the matrices and inverses, and bounds on the individual positive singular values in fixed subquotients, are semialgebraic too, by Schur complements or orthogonalization. The objective $M$ is a real linear combination of logs of positive semialgebraic determinants with smooth rational entries in these Gram coordinates. In particular its differential is semialgebraic. We need the following elementary use of real algebraic geometry.

**Minimization on a semialgebraic family.** Let nonempty compact feasible subsets be given by semialgebraic conditions with a real parameter $t$ tending to infinity. The minimum of $M$ on each fiber, for all sufficiently large $t$, equals the minimum among the values on a fixed finite collection of semialgebraic sections. The same applies if the family was only known to be nonempty on an unbounded sequence, since the projection then contains a final interval.

To justify this use the standard $C^1$ semialgebraic cell decomposition theorem with $t$ first. Over a final interval the cell projections to $t$ are submersions. In each cell take the critical set of $M$ in the fiber directions. It is semialgebraic by the differential observation. Any minimizer lies in one of these sets, including the case of zero-dimensional fibers. Decompose each critical set again with $t$ first, respecting the original cell. The fibers of the new cells are connected by piecewise $C^1$ paths there, so $M$ is constant on each of them by the derivative along paths in the original fiber. Take a semialgebraic section in every such cell persisting over a final interval. This proves the assertion. This argument does not require the weights $p_i$ to be rational.

On each of these sections a positive semialgebraic function of one variable has a convergent Puiseux expansion at infinity, beginning with a positive constant times a rational power of $t$. We use here the ordinary one-variable semialgebraic growth and Puiseux theorems. In particular $M$ has an expansion consisting of a multiple of $\log t$, a constant and a convergent series of positive rational powers of $1/t$ with bounded denominators. A finite list of such functions has an eventual ordering.

Apply this to the box $R(Z)\le\log t$. This box is compact after imposing feasibility. It is nonempty for large $t$ by scaling the free norms on each transition. The minimum is decreasing in the weak sense. It cannot tend to minus infinity. Otherwise the expansion gives a strictly negative coefficient of $\log t$, contradicting the nonnegative limiting $M$ of §2 with $L=\log t$. This proves boundedness also for arbitrary real or complex entries. The first-order formula of 22r §5 then applies directly, since the lift and subquotient inequalities there use no arithmetic inputs.

If $C$ is not attained, we have proved for some $c,q>0$
$$
                \min_{R(Z)\le\log t} M(Z)
                           = C + c\, t^{-q}(1+o(1)).                \tag{5}
$$
Indeed the difference is positive and tends to zero, so it has a first nonzero Puiseux term. In particular there are feasible systems of size $O(\log\rho)$ with $M-C=O(1/\rho)$. Conversely for all feasible systems
$$
                        M-C\ge c_0\exp(-q R(Z))                    \tag{6}
$$
for some $c_0>0$, using a single fixed box to include smaller sizes.

## 4. The scale of escape

In the attained case 22u gives (1)–(3) with zero coefficient and trivial second filtrations. Assume for now that $C$ is not attained. Put $l=\log\rho$. The competitors of §3, lifted by 22u §3, give
$$
             0\le P_\rho-\rho H-C=O(l^2/\rho).                      \tag{7}
$$
In fact their $\xi_i$ are $O(l)$ entrywise, since taking fixed subquotients does not increase log distances. The lift calculation gives the following cost for **every** feasible $Z$ of size $O(l)$,
$$
            \rho H+M(Z)+V(Z)/\rho+O(l^3/\rho^2),                    \tag{8}
$$
by Taylor expansion with bounded scaled log stretches. Its normalization changes the log norms by at most $O(l)$, since the individual gap costs differ from their geometric costs by $O(l)$.

By stability [22u (4)](selection-by-the-second-order-determinant.md#2-stability-also-holds-at-infinity) applied to these competitors, $R(Z_\rho)=O(l)$. Hence the reverse estimate 22u (10) gives
$$
      P_\rho-\rho H\ \ge\
            M(Z_\rho)+V(Z_\rho)/\rho-O(l^3/\rho^2).                 \tag{9}
$$
Moreover $m_i(Z_\rho)=O(1)$. Indeed each gap cost of the normalized optimizer differs from its geometric term by $d_i(P_\rho-\rho H)/w$. The individual inequalities in 22u §4 lower bound this difference by $m_i$. Their total slack is at most $P_\rho-\rho H-C$.

We have $M(Z_\rho)-C=O(l^2/\rho)$. Thus (6) gives $R(Z_\rho)\ge c_1 l$ for large $\rho$, with $c_1>0$. By (4) and the bounded means, $V(Z_\rho)\ge c_2 l^2$ for some $c_2>0$. This proves that the ratio in (1) stays bounded away from zero in the nonattained case.

## 5. Existence of the coefficient

Consider all semialgebraic sections $Z(t)$ of the **graded** feasibility conditions on some final interval, with
$$
                            M(Z(t))-C=O(1/t).
$$
They exist by §3 using a sufficiently large integer power of $t$ in the size box. On each, $R(Z(t))=O(\log t)$ and the lists
$$
                   \zeta_i=\lim_{t\to\infty}\xi_i(Z(t))/\log t
$$
exist by Puiseux expansion, sorting within individual double graded pieces. Let $G$ be the infimum over these sections of $\sum_i\operatorname{Var}_{p_i}(\zeta_i)/(2d_i)$. A fixed minimizing graded system may be used as a constant section when attainment holds.

We claim
$$
         \Gamma=G=\lim_{\rho\to\infty} V(Z_\rho)/l^2,
              \qquad  M(Z_\rho)-C=o(l^2/\rho).                      \tag{10}
$$
For each section apply (8) at $t=\rho$ to bound the limit superior of (1) by $G$. For the reverse direction choose a subsequence realizing the limit inferior of $V(Z_\rho)/l^2$. Pass further so that each $\xi_i(Z_\rho)/l$ converges. Fix an arbitrarily small closed box with rational endpoints containing this limiting list in its interior. Require $\xi_i(Z(t))/\log t$ to belong to that box and $R(Z(t))\le N\log t$ for a sufficiently large integer $N$. The constraints are semialgebraic, because one bounds positive singular values by rational powers of $t$. They give compact fibers, nonempty along the chosen subsequence.

By §3 a semialgebraic section minimizes $M$ in this family for all sufficiently large $t$. Its excess over $C$ along the subsequence is $O((\log t)^2/t)$ by (9). The expansion of §3 then gives $O(1/t)$ everywhere on a final interval, since any nonzero leading power in a decaying difference must have exponent at least one. Thus this section is admissible in $G$. Shrinking the box proves $G\le\liminf V(Z_\rho)/l^2$. Together with (9) this proves (10).

In particular the coefficient in (1) has a description by finite-dimensional contractions and asymptotic real algebraic arcs. The last estimate of (10) is needed to compare two different separations.

## 6. A fixed flag over the original field

We first show that for every graded norm the ordered logs of its singular values relative to a fixed standard metric, divided by $l$, converge. Take a subsequence giving a cluster point of all these lists and of $\xi_i/l$. In the box argument of §5 constrain also these new lists to boxes of diameter at most $\delta$, with rational endpoints and the cluster point in their interiors. The extra conditions are again semialgebraic. We get a section with $M-C=O(1/t)$ and limit variance coefficient at most $\Gamma+O(\delta)$, by (10). On this section $|m_i|/\log t\le O(\delta)$ for large $t$, since the original cluster point has zero means. All constants here may be taken uniform for the small boxes by using the same size bound.

Lift this section at $t=\rho$ by (8). Normalization changes its log norms by at most $O(\delta)l+o(l)$ by the individual gap expansions. By (4) of 22u its normalized lift is within $O(\sqrt\delta)l+o(l)$ of the true optimizer for **all** large $\rho$. Extract the graded norms as in 22u (9), which does not increase this distance. The ordered log singular values relative to a fixed metric change by at most the log distance. Thus all cluster points for the new lists must agree, by taking $\delta\downarrow0$.

Next, uniformly for $\rho\le t\le2\rho$,
$$
                     d_\infty(Z_\rho,Z_t)=o(l),                     \tag{11}
$$
where the maximum over the graded norms is understood. Indeed use $Z_t$ in the lift at separation $\rho$. Its means are bounded by §4, so normalization costs $O(1)$ in log distance. By (8) and (10) the normalized competitor has excess $o(l^2/\rho)$ above $P_\rho$, since $\log t/l\to1$ uniformly on the interval. Use stability and extract the graded norms again. This proves (11).

We give the passage from (11) to the flag because just taking limits of eigenvectors need not control a changing norm. In one space let $U_t$ be a unitary or orthogonal frame diagonalizing its Gram matrix, with norm factors $t^{b_j+o(1)}$ in the established ordering. Group equal $b_j$ into blocks. If $s\le t\le2s$, applying (11) in both directions to the frame vectors gives
$$
              |(U_s^*U_t)_{ij}|\le s^{-|b_i-b_j|+o(1)}
                            \quad(b_i\ne b_j).                      \tag{12}
$$
Fix $0<\delta<1$ and let $D_\rho$ have entries $\rho^{(1-\delta)b_j}$. To compare $\rho$ to any $t\ge\rho$, multiply consecutive frame changes at $s=2^k\rho$ followed by a last partial step. Conjugate each by $D_\rho$, or each by $D_\rho^{-1}$. The diagonal blocks have operator norm at most one. By (12) the off-diagonal part has norm at most $C s^{-\delta g/2}$ for large $\rho$, where $g$ is the smallest positive gap between distinct $b_j$. If there is no such gap the assertion is immediate. The resulting product norms are uniformly bounded by convergence of the geometric sum. Consequently
$$
                     |(U_\rho^*U_t)_{ij}|
                       \le C_\delta\,\rho^{-(1-\delta)|b_i-b_j|}
                         \quad(t\ge\rho).
$$
Choose any accumulation frame $U_\infty$ at infinity. The bound holds with it in place of $U_t$. Conjugate now by the full powers $\rho^{b_j}$ and their inverses. The two comparisons with the fixed frame have log norm at most $O(\delta)l+o(l)$. Let $\delta\downarrow0$. This proves the claimed $o(l)$ distance in a **fixed** frame, and the same holds in any fixed basis adapted to the resulting flag by triangularity.

It follows that the levels (2) are the maximum of the $b_j$ on the nonzero coordinates of the vector. They are intrinsic and give a filtration. Contraction of the graded transitions preserves it. Restricting or taking quotients by fixed subspaces gives their induced filtrations at this scale. Indeed one can take a fixed basis adapted to both a given subspace flag and the new flag, using a common splitting of two filtrations. Restriction and quotient do not increase log distance. Similarly on a double graded piece take a basis splitting the two induced filtrations. It follows that $\xi_i/l$ converges, up to ordering within each piece, to the relative level list $\eta_i$. This proves (3) by (10) and the bounded means.

Finally, by 22u §6 the actual extracted systems at each finite $\rho$ tensor, with orthogonal sums over coincident levels. This fact uses only the finite separation laws. Tensor the fixed frames and apply the estimate just proved. The levels add under tensor products, and $\Gamma$ also adds directly by (1).

## 7. A shear with a further logarithm

Here is a fully explicit nonattained example. Take two gaps of length one before dilation, with both hidden spaces of dimension two. Read the left and right sites by the identity operator from the left physical input and to the right physical output, respectively. At the middle site use the three individual maps
$$
                 I,\quad U=\begin{pmatrix}1&1\\0&1\end{pmatrix},
                    \quad U^{-1}.
$$
The geometric price is $2\log 2$ by the identity slice lower bound and the two full wires. All geometric scores may be zero. In the graded problem the two identity endpoints and the middle identity give $M\ge0$. Equality would require a single Hilbert norm on the middle transition in which $U$ is an isometry, impossible since its powers are unbounded. Conjugating by a diagonal that makes the upper entry tend to zero and allowing the resulting small norm factor shows $C=0$.

At the actual optimum $A_1=B_2=I$ by monotonicity and strict improvement if one can enlarge the first incoming or shrink the last outgoing norm. The other norms must be diagonal by uniqueness and simultaneous reflection of the second coordinate, which interchanges the two shears. Reversal with duality and interchange of the two coordinates also preserves the problem. Thus if $B_1$ has norm factors $b_1,b_2$, then $A_2$ has factors $1/b_2,1/b_1$. Put $x=\log(b_2/b_1)$. The operator norm of the shear with upper entry $e^{-x}$ is $\exp(\operatorname{arsinh}(e^{-x}/2))$. Consequently (1) of 22s requires $b_1 b_2$ to be at least that number. At fixed $x$ use equality. This gives
$$
        P_\rho-2\rho\log2
          =\min_x\left\{\operatorname{arsinh}(e^{-x}/2)
                        +2\rho\log\cosh\big(x/(2\rho)\big)\right\}.
$$
The unique minimizer satisfies $\sinh(x/(2\rho))=e^{-x}/2$ by differentiation. It is positive and $x e^x\le \rho$, so $x/(2\rho)\to0$ and $x e^x/\rho\to1$. Therefore
$$
                  x=\log\rho-\log\log\rho+o(1),\qquad
                  \Gamma=1/4 .
$$
Each middle norm has weights $-1/2,1/2$ in (2), with the first coordinate as the lower line. In this example removing only these powers of $\rho$ still leaves unbounded log distance, because of the $\log\log\rho$ term.

**Scope.** These are paper proofs. The second flags have been constructed on the given real or complex graded spaces. No claim of descent to the number field, or of convergence of the norms after this second rescaling, is needed for (1)–(3).

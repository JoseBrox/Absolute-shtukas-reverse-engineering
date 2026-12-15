# CP103-N. Gauss coefficients and Newton cuts with an entropy remainder

[Tree comparison](tree-adelic-comparison.md) · [Residue construction](intrinsic-cut-cost.md) · [Checkpoint](../../checkpoints/CP-103-witt-frobenius-and-tree-comparison.md)

We use the definitions and the chain-of-specializations question of OpenAI, [A4](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1056-L1106) and [A5](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1321-L1418). This proof uses neither external comparison theorem. The restriction here is substantial. The tensor and every state being valued have tight support in the indicated coordinates on the same star of paths. Different states may have different scores. We obtain a one-sided coefficient estimate, a joint-entropy saving and, under a no-cancellation hypothesis, a version for crossing sets of formal variables.

## 1. Gauss valuations and tensor powers

Take a star as in CP103-T (1), with $W=\sum c_i$ for the minimal star on the sites. For two sites take the hub on their joining path. Let the starting valuation $\nu$ on coefficients be zero or $\lambda v$ for a finite place. Give variables $X$ arbitrary real weights $t$, and put
$$
      \nu_t(f)=\min_\alpha\{\nu([X^\alpha]f)+t\cdot\alpha\}.
$$
The lexicographically first minimizing exponents add in products and have unique minimizing decomposition at that sum, proving multiplicativity. Extend by subtraction on fractions. Use the CP103-T formula with cost $\nu_t$ (no further scale). It gives a monotone tensor value on the corresponding expression class. Indeed the only uses of discreteness in the field comparison were integral diagonalization and saturated solution lattices of finitely many linear forms. Over any valuation ring of a real valuation, choose a nonzero entry of least valuation, clear its row and column by integral operations, then repeat. This works even for fraction-field matrices. Kernels on the free source are therefore direct summands as required. A nonzero normalizing coefficient itself serves for division. The finite quotient calculation of CP103-C still concerns discrete places.

For a polynomial tensor $T$ of degree at most $D$ in $d$ variables with tight support, write $\Pi_t$ for this value. Every coefficient of its $n$-fold tensor power has tight support as well, by generic positional scores. With $f_n=n^{-1}\max_\alpha\{\Pi([X^\alpha]T^{\otimes n})-t\cdot\alpha\}$,
$$
        0\le \Pi_t(T)-f_n\le \frac{W}{n}\log\binom{nD+d}{d}.
 \tag{1}
$$
For the upper bound on $f_n$, at any word of letters its coefficient valuation plus $t\cdot\alpha$ is at least the sum of letter Gauss valuations. The entropy of each marginal word is at most the sum of its positional entropies. Apply the single-letter maximum at each position. Conversely draw $n$ independent letters from a maximizing law in (1) of CP103-T. For each letter choose its lexicographically first minimizing monomial. Their exponent sum $A$ has at most the displayed binomial number of possibilities. At that exponent the word coefficient attains the exact additive valuation, with no cancellation. Conditional on $A$ use the word distribution to bound the corresponding coefficient value from below. Conditioning loses at most $\mathcal H(A)$ in each marginal entropy, by the entropy chain rule. Average, then bound by the largest coefficient value after subtracting its weight. This gives (1) for every $n$.

## 2. Data at the places of deformation

Take a nonzero polynomial tensor $T(X)$ with entries in $\mathcal O_K[X]$. Use $C=H_t(T)$ for the zero coefficient valuation and $P_{v,t}$ for $\lambda v$ with the **same** variable weights. At each place in a finite set $\mathcal B$ containing the infinite ones choose separately the following data.

- Take a polynomial array $S(X,U)$ over $K$ with $S(X,d)=T(X)$. Each state $i$ keeps a prefix of $U$ formal and sets the rest to $d$, giving $S_i$. It has mass $m_i\ge0$ and added weights $w_i$ on $X,U$ vanishing on evaluated coordinates. Extend $t$ by zero. Write $C_i=H_{t+w_i}(S_i)$. Require the tight support hypothesis on $T$ and these $S_i$, in the given tuple coordinates, with the same path lengths. Unused full deformations need not be tight.
- Take log radii $\rho\ge(0,\log|d|_v)+\lambda^{-1}\sum_i m_iw_i$ coordinatewise, with $\log 0=-\infty$. At infinity assume $\|S\|_{\rm F}\le e^{M_v}$ on the corresponding product of circles. At a finite place assume every coefficient of exponent $e$ has maximum entry norm at most $\exp(M_v-\rho\cdot e)$. Set $G_v=\lambda M_v+\sum_i m_i(C_i-C)$.

Let $\mu$ be any optimizer of $C$ on the support of $T$, viewing a full tuple of visible letters as a single joint letter $x$. Then
$$
  P_{v,t}(T)\le C,\qquad
  \sum_{v\notin\mathcal B}n_v(C-P_{v,t}(T))
            +\frac{\lambda}{2}\mathcal H(\mu)
           \ \le\ \sum_{v\in\mathcal B}n_v G_v .                 \tag{2}
$$
Here $n_v$ are the normalized local degrees, including the factor two at a complex place. In particular all infinite places together have weight one. Integrality gives the first assertion at finite places.

## 3. Proof by following one surviving coefficient

For each $x$ choose the lexicographically first minimum-$t$ exponent $\alpha_x$ of $T_x$, and write $a_x=[X^{\alpha_x}]T_x$. Using $\mu$ for each local value gives
$$
 C-P_{v,t}(T)\le\lambda\sum_x\mu_x v(a_x).
$$
All but finitely many such losses vanish. By the product formula it suffices to show at each $v\in\mathcal B$ that
$$
 \lambda\sum_x\mu_x\log|a_x|_v
          +\mathbf1_{v\mid\infty}\frac{\lambda}{2}\mathcal H(\mu)
       \le G_v.                                                   \tag{3}
$$
We now work at that one place. Approximate $\mu$ by counts $n_x$ summing to $n$ on its support, with $\mu_n=(n_x/n)_x$. Put
$$
     A=\sum n_x\alpha_x,\quad
     C^{(n)}=\sum_j c_j\mathcal H((\mu_n)_j)-t\cdot A/n.
$$
Then $C^{(n)}\to C$. The entry of $T^{\otimes n}$ on any word of these counts is $\prod_x T_x^{n_x}$. Its coefficient at $A$ is **exactly** $\prod_x a_x^{n_x}$ by the minimum and lexicographic choice. Write $b_\beta=[X^A U^\beta]\prod_x S_x^{n_x}$. Thus the selected coefficient is $\sum_\beta b_\beta d^\beta$.

**Cancellation step.** Group these terms by each of the retained prefixes $\beta_{\le l}$ in increasing prefix length. These groups are nested or disjoint, even if the states were originally listed in another order. Delete every group whose specialized sum is zero, deleting maximal zero groups just once. The total is unchanged, and there are at most polynomially many full exponents since the number of variables and the degrees of the original polynomials are fixed. Choose a remaining term of largest absolute value with $b_\beta d^\beta\ne0$. At an infinite place
$$
            \sum_x n_x\log|a_x|_v
               \le \log|b_\beta d^\beta|_v+O(\log(n+1)),
$$
and at a finite place there is no error. At **each** retained prefix the group containing this term has nonzero specialized sum. That sum is the coefficient in the state word at $(A,\beta_{\le l})$ times the retained $d$-powers. Those powers are nonzero. Thus this same exponent choice works for all the states. In particular an exponent of a variable with $d_j=0$ must be zero.

For every state some product of monomials in its word entries contributes to this nonzero coefficient. Using $\mu_n$ in its variational formula and bounding each letter's minimum weight by the average of these choices over occurrences gives, for $e=(A,\beta)$,
$$
                 C_i\ge C^{(n)}-w_i\cdot e/n .                  \tag{4}
$$
This step does not require the choices of individual monomials for different states to be compatible. Only the aggregate exponent and word counts must agree.

At an infinite place, Cauchy's coefficient bound on the vector $S^{\otimes n}$ gives norm at most $\exp(nM_v-\rho\cdot e)$. The coefficient $b_\beta$ occurs on at least $\binom{n}{(n_x)_x}$ distinct words by permutation, so
$$
     \log|b_\beta|_v\le nM_v-\rho\cdot e
           -\tfrac12\log\binom{n}{(n_x)_x}.
$$
At a finite place use the given coefficient bound and the ultrametric inequality for products, without the multinomial saving. Add $\log|d^\beta|_v$, divide by $n$ and multiply by $\lambda$. The radius assumption and (4) bound the contribution from exponents by
$$
       -\sum_i m_i w_i\cdot e/n \ \le\ \sum_i m_i(C_i-C^{(n)}).
$$
Zero coordinates of $d$ contribute nothing. Let $n\to\infty$ using $\log\binom{n}{(n_x)_x}/n\to\mathcal H(\mu)$. This proves (3) and hence (2). ∎

**Crossing states in a special case.** If the coefficients of each deformation and all its specializing coordinates are nonnegative in some common real embedding of $K$ for that deformation, any group containing a nonzero term has nonzero sum as a field element. Prefixes can then be replaced by arbitrary subsets, even at a finite place. The same proof applies whenever this noncancellation holds on every group used. Without such a hypothesis a row and a column of a coefficient array can each sum to zero while their union has nonzero sum. For example the rows of $((1,-1),(-1,0))$ have sums $0,-1$ and so do the columns. The total is $-1$ but every nonzero cell lies in a vanishing row or column. The deletion step in that generality is unjustified.

**Sharp check.** Take $S=T$ a shared identity on $r$ labels, no variables or states, and just the infinite places. The left loss sum vanishes. The added entropy is $\lambda\log r/2$, exactly the real norm budget. This is a result for the specified class. The argument does not supply the full window, sector, or arithmetic applications of the external paper.

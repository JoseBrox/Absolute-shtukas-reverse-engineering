# CP116-S. Ordinary prices can miss arbitrarily large ordered losses

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-116-ordered-paths.md) · [Positive comparison](ordered-paths.md)

**Claim.** Even on pairs with the centered independent Gaussian rank law, the ordinary column criterion [CP111-D (2)](column-degree.md) with quadratic residual prices and arbitrarily small positive initial entropy coefficient does not imply the weighted comparison on the same integral labels. The failure can be arbitrarily large at a single prime. Arbitrarily many independent tensor factors are allowed, with each starting row a cut on one factor. This is a separation of tests. These examples do not have the original unimodular opposite pairs, a full alphabet action, or a common independent power identity. They give no counterexample to the released existence theorems.

## 1. The labels

Take $N\ge1$ and $k=\lfloor N^{3/2}\rfloor$. Split the central interval $[1/4,3/4)$ of the unit probability axis into $N$ equal half-open intervals. Take independent standard normal variables $X,Y$, write $\Phi$ for their distribution function and let $A$ be the event that $\Phi(X),\Phi(Y)$ belong to the same one of these intervals. It has probability $1/(4N)$. On $\mathbf Z^2$ both flags get the higher score $\max(X,Y)$ on their respective distinguished lines and the lower score $\min(X,Y)$ on the quotient. Outside $A$ the lines are the two axes. On $A$ use the columns of
$$
                 \begin{pmatrix}a&-b\\ b&a\end{pmatrix},
                   \qquad a+ib=(2+i)^k .
$$
They have squared length $5^k$, determinant $5^k$, and are primitive. A common prime divisor of $a,b$ could only be 5 and modulo 5 the matrix at $k=1$ squares to four times itself, so no positive power vanishes. Use primitive steps and unimodular adapted bases. Relative to the simultaneous **rational** splitting the two score pairs are the two opposite orderings of $X,Y$. Choosing one uniformly restores their independent Gaussian joint law. This holds for every $N$ and the rational data are unchanged by switching the lines. Multiplication of either score list by a positive constant is allowed.

## 2. All ordinary tests

Take any number of independent factors with the standard product metric. For a fixed cut on one factor the normalized expected log covolume is zero except for the contribution of the distinguished line on $A$ when the threshold separates the two scores. This costs $k\log(5)/4$ on that event before averaging. A fixed threshold can separate inside at most one interval, of square probability $1/(4N^2)$. When this happens with positive probability the rank $u$ of the cut is in $[1/4,3/4]$. Hence the normalized mean log covolume is bounded by
$$
          \eta_N H(u),\qquad
          \eta_N=\frac{k\log 5}{16N^2 H(1/4)}\longrightarrow0 ,
$$
where $H$ is binary entropy in nats. Tensoring by full unused factors preserves the normalized cost. Zero and full marks have zero cost. Use fixed thresholds, not choices after seeing the two samples.

Every primitive kernel lattice in standard coordinates has covolume at least one by integral minors. Thus [CP099-D1 (1)](parity-powers-and-entropy.md), dropping the nonpositive kernel and overlap terms, gives CP111-D (2) with $\gamma=2$ and $\eta_N$ times the initial entropies. To average, use concavity of $w\log(c/w)$ jointly in $w,c$ on $0\le w\le c$ and the mean rank increments. The finite integer patterns allow a choice of transport on each pattern. A terminal rank deficit zero in the mean is zero almost surely. All repetitions of the starting marks and all integral column lists are covered. In particular CP111-D supplies a degree with exact projection cuts on the generated system.

## 3. One ordered test

Use $B=(1,1)$, identical scaling $s>0$ of both score lists and zero shifts. The geometric maximum takes both high vectors. At 5 the high pair pays order $k$ on $A$. Taking a high vector and its own integral complement instead pays zero, and no other choice with fewer than two high vectors can do better. Off $A$ there is no loss. Consequently
$$
     \log 5\,(J-\Delta_5)
       =\tfrac12\log 5\ \mathbb E[\mathbf1_A\min(k,s|X-Y|)]
       \ \longrightarrow\ \frac{k\log 5}{8N}
             \qquad(s\to\infty).
$$
The limiting value diverges with $N$. The full row entropy of **any** transport here is at most $\log 2$. For any prescribed excess choose $N$ first and then a finite $s$, since $X=Y$ has probability zero. Even the existential subgradient and finite prime version fails. The releases' matrix has a unit column as required, but the flags here are test data and are not claimed to arise from a released realization.

A single threshold samples at most one small interval. A complete ordered test can select the high pair in all of them. This is why a construction that only bounds every starting cut independently still needs a proof at the level of filtered tensor comparisons.

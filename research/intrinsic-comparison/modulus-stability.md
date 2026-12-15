# CP112-M. Stability of the Gaussian test beyond the matched thresholds

Main/D · F0.7a / F0.7b · [Exact comparison](gaussian-packets.md) · [Test](replicated-degree.md)

We give a quantitative comparison for diagrams whose three arms may **all** have nonzero thresholds and whose amplitudes need not match. The cost here is at a prescribed composite modulus. In particular the entire CP111-R (3) test at $M=5040$ holds for the three near-middle rows in §3 below, with the original constant and all scalar column lists of entries at most two in absolute value. This tests the primes $2,3,5,7$ jointly, down to depths $4,2,1,1$. The radius obtained here shrinks with $M$.

## 1. Perturbing arithmetic and rank

Work with two lists of $n\ge1$ initial rows $U_j,U'_j$ in the same integral rank system. Set $\delta=\sum_j\delta(U_j,U'_j)$ using rank distances. Assume $0\le\delta\le1/2$. Suppose the primed list satisfies [CP112-G (2)](gaussian-packets.md) for all columns. Write $u,u'$ for the initial ranks and $d,d'$ for the column increments. Use the same scalar sequence in the two tests.

Append coordinate columns so both lists fill and remove scalar columns dependent over $\mathbf Q$ on preceding columns. A dependent column has its entire rational direction in the old span, and its integral image is already in the primitive lattice. It has zero increment and zero cost. Appended coordinates have zero limiting increments and zero fixed-modulus cost on the originally terminating list. Consequently it suffices to compare $m=n$ columns. A transport for the unprimed shortened problem restores the original transport by deletion of appended zero-mass columns and insertion of removed zero-mass columns. Let $L\ge1$ bound all absolute entries, including the identity columns.

For the total cost $X_M$ in [CP111-R (3)](replicated-degree.md) the contractions and log sizes in CP111-D give
$$
      X_M\le X'_M+2n\delta\log M,\qquad
      \|u-u'\|_1+\|d-d'\|_1\le 2\delta.                          \tag{1}
$$
For the first bound each pair of successive spans has distance at most $\delta$. Apply the fixed-modulus contraction separately to each charge. For the second, start also from the direct sum of the row intersections. Each gain from this smaller start is at least the corresponding gain from either original start, by the rank formula for adding one fixed subspace. The sum of the two differences of total gains is exactly $\delta$, since all three lists fill. Thus the whole vector of increments costs at most $\delta$ in this estimate, regardless of the number of columns.

## 2. A transport with the correct new masses

Let $w'$ be the primed transport, including the identity columns. There is a feasible $w$ with the unprimed column masses, row sums one, the same allowed support and
$$
                        \|w-w'\|_1\le2n\delta .
$$
Start with any feasible transport, which exists by the rank cut argument of CP111-D. Orient its positive differences from $w'$ from rows to columns and the negative differences back. Cancel directed cycles by their smallest flow. Movements toward $w'$ preserve nonnegativity and all margins. The remaining acyclic flow decomposes into paths between columns, by tracing from a source to a sink and subtracting the minimum along the path. Total flow shipped is at most $\delta$ by (1), and each simple path has at most $2n$ edges.

The coefficient term in the full entropy budget $C(B,w)$ of [CP099-D1](parity-powers-and-entropy.md), $B=[I\mid v]$, decreases by at most $n\delta\log L$. The entropy term decreases by at most $n[H(\delta)+\delta\log(2n)]$, where $H$ is binary entropy. Indeed couple each row distribution with its primed version by retaining the common minima. With discrepancy probability $e$ the old symbol can be encoded given the new by the mismatch bit and at most $2n$ possibilities on mismatch. The entropy chain rule bounds the loss by $H(e)+e\log(2n)$. Use concavity and the mean discrepancy bound $\delta\le1/2$.

The full primed allowance exceeds the primed cost by at least $(1-\eta)\sum_j H(u'_j)$ from CP112-G. The residual entropy also leaves a nonnegative saving which we discard. Combining, **the original CP111-R (3) follows at $M$ for the unprimed list** if
$$
 n\left[2\delta\log M+H(\delta)+\delta\log(2nL)\right]
                  \le(1-\eta)\sum_j H(u'_j).                    \tag{2}
$$
Indeed $X_M\le C(B,w)$ gives every price test by the dual estimate CP111-D (5). The same $w$ works at all divisors of $M$. This proof does not choose new budgets at different prime factors.

## 3. Three genuinely displaced arms

Take the three signed Gaussian middles on a common packet as reference, all of rank $1/2$. On each arm independently vary the nonnegative amplitude vector, keeping the same orientation in each block. Let $\theta_j$ be its angle from the reference amplitude vector and $t_j$ the new cutoff in units of its own standard deviation. For nonzero amplitudes,
$$
            \delta\le\sum_{j=1}^3
                      \left(\frac{\theta_j}{\pi}
                              +\frac{|t_j|}{\sqrt{2\pi}}\right).
$$
Indeed in a common one-arm word splitting the two zero-cut readings are Gaussian projections of the same standard normal vector. The disagreement sectors have total angular fraction $\theta_j/\pi$. Moving the cutoff costs at most the maximum one-dimensional normal density times its displacement. This estimate holds at every harmonic stage in expectation. Different arms need no common splitting.

In particular for unchanged amplitudes and $|t_j|\le1/50$ the sum is below $1/40$ using $\pi>3$. Take all three $t_j$ positive if desired. More generally the same result holds under the displayed angular bound of $1/40$. For $L\le2$ and $M\le5040$, the bracket of (2) is at most
$$
 \frac1{40}\log(5040^2\cdot 12\cdot40\,\mathrm e)
       <\tfrac9{10}\log2 ,
$$
since $H(x)\le x\log(\mathrm e/x)$ and $5040^2\cdot1440<2^{36}$. This suffices since $\eta<0.052$. The full constant is therefore valid on this neighborhood even though the exact opposite-side splitting of CP112-G may be unavailable.

This is a fixed-depth advance. For a fixed nonzero displacement (2) eventually ceases to certify the bound as $M$ grows. It supplies neither a counterexample nor uniform prime control there. Improving the first estimate in (1) to a summable arithmetic error on the displaced part, or proving a different large-modulus comparison, is the next question.

## 4. A nonzero charge outside the plane calculation

For a separate exact control take five sign factors with weights $(1,1,1,1,2)$ and threshold one on each of the three orientations. Let $A,B,C$ be the resulting low spaces in the order of the two axes and the diagonal. In the word frame the first two select 12 words each and the third has columns $\mathbf1_{J\subseteq I}$ for the 12 high sets $J$. On the eight remaining words the latter matrix has nonzero Smith entries $1$ seven times and $2$ once, by the [exact calculation](../../computations/CP-112/check.py). Thus the sum spans rationally with integral index two.

Use $A,B,C$ as initial rows and add the columns $(1,0,1)^t,(0,1,1)^t$. The first step is primitive by the two-line splitting of $A,C$. For both columns together the map $(x,y,z)\mapsto z-x-y$ annihilates their images, which generate its full integral kernel. Thus the second step fills the target with index two and contributes $(\log 2)/32$ at modulus 5040. This computation uses genuine saturation in stage order. An open neighborhood has the same cuts. The example is a finite sample control, not a limiting probability estimate or a violation of the inequality. The general estimate in §3 does not presume all incidences are primitive.

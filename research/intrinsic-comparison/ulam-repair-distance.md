# CP-S19-M. Exact distance to an arithmetic budget for one presentation

16 December 2026 · Support/S · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-S19-arithmetic-shtukas.md) · Proposed result for Main/D

[CP119-P](persistent-loss.md) gives the full series. We give its **exact optimization under changes of subspaces**, including the three-cut addition map. The starting question from [N](ulam-bounded-torsion.md) is which presentations can belong to a rank closure with finite arithmetic cost on the dense part. This is a question about the fixed-modulus price of [CP111-D](column-degree.md). There is no charge here for realizing an edit by marked paths. The optimizing change can break that structure.

## 1. Statement

At each stage use free integral lattices of rank $O(b)$ with $b\to\infty$, a split surjection $u$ from source to target, and a rational subspace $S$ of the source. Take primitive lattices of all rational subspaces. Write $T$ for the primitive lattice of $uS$ and $Q=T/u\Lambda(S)$. Normalize ranks and lengths by $b$ and use a common limiting subsequence or ultralimit. Write
$$
 D_M=\lim b^{-1}\log|Q/MQ|,\qquad
 d_{p,h}=\lim b^{-1}\#\{j:p^h\mid s_j\},\qquad D=\sup_M D_M
$$
with $s_j$ the nonzero invariant factors of the image in $T$, including units. All limits at fixed $(p,h)$ are assumed. Distances are limiting $\Delta(S,S')$ in these units. In this section use deterministic packets. See §3 for averages.

For $\epsilon\ge0$, over **all** sequences $S'$ at distance at most $\epsilon$,
$$
 \boxed{\quad\min D(S')=\sup_{M\ge1}(D_M(S)-\epsilon\log M)
        =\sum_{p,h}\log p\, (d_{p,h}-\epsilon)_+ .\quad}             \tag{1}
$$
The minimum can be attained by enlarging $S$ without changing its rational image. For $u$ the addition of several copies of one lattice and $S$ a direct sum of input spaces, one may enlarge **just one designated input**, retaining the direct sum shape. The same holds for any selected input block on which the ambient map has an integral section.

Consequently, for a fixed scalar budget $C\ge0$, the minimum distance to $D(S')\le C$ equals
$$
 \boxed{\quad\sup_{M\ge2}\frac{(D_M(S)-C)_+}{\log M}.\quad}         \tag{2}
$$
For finite price with no specified budget the infimum distance is
$$
 \begin{split}
 \rho&=\limsup_{p^h\to\infty}d_{p,h}
       =\max\left(\sup_p\lim_{h\to\infty}d_{p,h},\
                         \limsup_{p\to\infty}d_{p,1}\right)\\
     &=\limsup_{M\to\infty}\frac{D_M}{\log M}.                       \tag{3}
 \end{split}
$$
The same infimum holds for numerical readings with finite support in $(p,h)$. A budget here is held fixed during the change. If a geometric allowance depends on the new ranks it must be recomputed.

## 2. Proof and a finite version

By [D §1](ulam-depth-completion.md), every competitor costs at least the middle expression of (1). To optimize over $M$ use $D_M=\sum_{p^h\parallel M}\log p\sum_{j=1}^h d_{p,j}$. The summands after subtracting $\epsilon$ decrease at each prime, so every finite set of positive terms can be covered by an initial segment at each of finitely many primes, incurring no negative terms. This proves the second equality even at infinity.

At a finite stage allow $k$ new dimensions. Choose a Smith basis of $T$, with the invariant factors in **divisibility order over the integers**. Lift the last $k$ basis vectors, or all if fewer, by one integral section. Enlarge $S$ by their rational span. The primitive lattice of $S'$ contains all these lifts. The new image contains the old image plus those basis vectors and is still in $T$. Thus the new count at $(p,h)$ is at most $(\#\{j:p^h\mid s_j\}-k)_+$, since quotienting out the last directions removes the largest orders simultaneously and further quotients can only decrease each layer. Saturating the enlarged source may help. For a designated block use the section in that block, hence the enlargement preserves the other inputs.

For every modulus $M$ the last upper bound is sharp **after summing the layers with their weights**. Indeed maximize $D_N-(k/b)\log N$ over $N\mid M$ in the finite packet. This is precisely the clipped sum restricted to $M$, and it bounds the new $D_M$ from below by the distance estimate and monotonicity in divisibility. Thus every layer agrees with the clipped value, also when a lift was redundant. With $k=\lfloor\epsilon b\rfloor$ this passes to every fixed reading and proves (1). There is no interchange of an infinite sum and a packet limit. Equation (2) follows by solving all the inequalities in (1), including equality at the budget boundary.

For (3), above the stated limsup only finitely many positive terms in (1) survive. Strictly below it infinitely many are bounded below positively, with $\log p\ge\log2$. A sequence of prime powers tending to infinity either has an unbounded prime subsequence or a fixed prime subsequence. Monotonicity then gives the maximum formula by taking a subsequence realizing the limsup. Finally $D_{p^h}/\log(p^h)\ge d_{p,h}$, and for every $\epsilon>\rho$ the middle expression in (1) is finite. This proves the last equality. The infimum need not be attained at $\epsilon=\rho$ when the clipped series diverges there.

## 3. Random packets and the balanced three-cut question

Use expectations inside the limits and allow measurable changes depending on the packet. Assume every fixed $R_{p,h}$ of [CP119-H](primary-phases.md) converges in $L^1$ to its constant $r_{p,h}$, and the expected rational kernel fraction $Z$ tends to $r_0$. Here $Z$ varies at the finite stages and **need not concentrate**. The kernel convention is normalized input dimension minus normalized image length divided by depth. Write $r_*=\inf_{p,h}r_{p,h}$ and $t_{p,h}=h r_{p,h}-(h-1)r_{p,h-1}$, with the absent term at depth one set to zero. Then $d_{p,h}=t_{p,h}-r_0$. The deterministic inequalities apply in expectation, so all lower bounds persist.

If $\epsilon<r_*-r_0$ the lower bound is infinite, since every $t_{p,h}\ge r_*$ by decreasing layers and Cesàro averaging at fixed $p$. Otherwise set $c=r_0+\epsilon\ge r_*$. In each packet allow $k=\lfloor b(c-Z)_+\rfloor$ new directions. Since $Z\le R_{p,h}$ for every pair, $\limsup\mathbf E(Z-c)_+\le(r_{p,h}-c)_+$, hence it is zero by taking the infimum. Therefore $\mathbf E(k/b)\to\epsilon$. The realized distance is at most this. The normalized count before clipping is $hR_{p,h}-(h-1)R_{p,h-1}-Z$. Subtract $k/b$ and take positive part. By $L^1$ convergence and $\max(c,Z)\to c$ in $L^1$, the clipped count tends in mean to $(t_{p,h}-c)_+$. This is precisely $(d_{p,h}-\epsilon)_+$. Deterministic Smith choices can be made by a fixed enumeration of the integral data. This proves (1)–(3) with the stated hypotheses. Convergence of expectations alone for the primary readings would not justify clipping each random packet by their mean.

For the three harmonic inputs, $u$ is addition and the ordinary normalized fixed readings have precisely the form above. Apply the deterministic version to deterministic harmonic packets. For the random version the common comparison in CP119-H must hold in mean absolute error, as follows when the sorted score comparisons bound both differences by errors tending to zero in mean. Alternatively retain that condition explicitly. At the balanced threshold the distance to any finite-cost presentation obeys
$$
               \rho\ \ge\ r_{2,\infty}-r_0\ >\ 0.0185-r_0
$$
by [Main’s CP120-R](radial-loss.md), improving the CP119-P bound. In particular if a future rational upper bound is at most $0.0185$, changes of vanishing rank cannot rescue the price. Even if the fixed-prime limits all agree with $r_0$, the large-prime limsup in (3) matters. If $\rho=0$, a finite-price approximation exists at every positive radius for this one presentation, even if its own series diverges.

For the projected cut of [CP117-P](harmonic-projection.md) one can apply the unrestricted calculation to the **graph** of the map and its second projection. A primitive graph of an integral map projects to its integral image. An enlarged graph need not be a graph any longer. This gives bounds for actual constrained competitors only after the metric of the allowed edits has been compared with graph distance.

## 4. Which implication is intrinsic?

For a point in the rank closure of any finite-cost core at fixed $u$, the lower-bound argument alone gives $D_M=o(\log M)$ **uniformly as the integer $M$ tends to infinity**, regardless of divisibility. This must hold even for the divergent example in N. To see it directly approximate to error $\epsilon$ by a single core point of finite price $C_\epsilon$, obtaining $D_M\le C_\epsilon+\epsilon\log M$. Thus the arbitrarily slow rates of N are compatible with this necessary condition. It yields no general bound on $D$.

The lower bounds here apply under any restrictions on the competitor that leave the metric and map unchanged. The matching upper bounds use arbitrary unpriced Smith directions. They do not prove existence of a single compatible adjustment of many thresholds or diagrams, preserve the Gaussian laws of shifted marks, control archimedean heights, or provide a natural tensor action. To use the construction positively on the marked data would require all of those additional controls. For a finite family needing only **the same enlargement** of a common source, one can at least add all the chosen directions if every chosen lift lies in the preimage of the old rational image for every other map. Then all images are fixed, ranks added are at most the sum, and every individual clipped upper bound survives by monotonicity inside the fixed target. Without this hypothesis other image saturations can change.

# Finite native witnesses at the proof-selected condition-255 cutoff

We qualify concrete, finitely specified rows of the existing native comparisons at the cutoff actually chosen in the pinned Alpöge proof. We also prove its required inequality on these rows directly. This does not rederive the general source theorem or identify the separate cutoff for condition 260.

## Which constant and which heights

Fix $t\ge1$, the dimension $n=3$ and the number of forms $q=4$. From the pinned [proof assembly, L323–344](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/SubspaceTheoremEstimates/CCComputable.lean#L323-L344), define
$$
 A_d=\operatorname{maxInProof}_{32}(\operatorname{maxInProof}_{89},\operatorname{factorialInProof}_{108})(3,4,d,t).
$$
The concrete witness name is also written directly in the [pinned theorem, L167–171](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/SubspaceTheoremEstimates/CCComputable.lean#L167-L171). Equivalently this is the maximum of $\operatorname{maxInProof}_{89}(3,4,d,2t+1)$ and $98304(t+1)+1$. Here $\operatorname{maxInProof}_{89}$ is defined at [L66–68](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/SubspaceTheoremEstimates/CCComputable.lean#L66-L68), and the elementary branch in the maximum is $2(t+1)\cdot49152+1$. Treat the Lean expression as the specified natural integer; we do not claim to evaluate it in decimal.

Take the same native $Q=2$ row $(c,-2ub,uc,-b)$, with $b=u+1$, $c=2u+1$, and tail $y=(-2ub,uc,-b)$ after deleting the first term. With coordinate forms and their sum, each three-element frame has unit determinant and the list has no form-height addition. In [source condition 255, L73–84](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/EffectiveHeightBounds/FormHeights/ComputableComputableCondition.lean#L73-L84), the two strict gates are $h_y>A_d(1+\log|\Delta_K|)$ and $\rho_K(y)>A_d(1+\log|\Delta_K|)$. The CP399 primitive annihilator argument over the **entire** field gives
$$
 \rho_K(y)=\min\left(\frac1d\sum_\sigma\log(1+\sigma u),
                      \frac1d\sum_\sigma\log\max(1,2\sigma u)\right),
$$
and $h_y$ is the sum of those two entries. At finite places the cap is the sum, divided by $d$, of
$\min(3,v_{\mathfrak p}(2)+2v_{\mathfrak p}(ubc))\log N\mathfrak p$.
Every evaluation is nonzero. We verify $R_{\rm clip}\ge[t/(t+1)]h_y$ separately from the height gate, without using the source conclusion.

## A rational witness with one prime

Take the least prime $u>2^{\lceil 3A_1/2\rceil}$, specified by a bounded search using Bertrand's postulate. It is odd. Over $\mathbb Q$ the two heights are $\rho=\log(u+1)$ and $h_y=\log(2u(u+1))$. Since $\log2>2/3$, the shortest-height gate holds strictly. At $u$ the clipped exponent is two; at two it is three since $u+1$ is even. Thus $R_{\rm clip}\ge\log(8u^2)>h_y$; no factorization of $u+1$ or $2u+1$ is used. This is a finite specification, not an expanded huge integer.

### Keeping a prescribed finite cylinder

For a fixed compatible rational cylinder choose $u\equiv a\bmod M_0$, with $4\mid M_0$, $a\equiv1\bmod4$, and exact marked orders $j_p$ in $D=u(u+1)(2u+1)$ specified modulo $p^{j_p+1}$ for every odd prime dividing $M_0$. Let $B_0=\prod_{p\text{ marked}}p^{\max(0,2j_p-3)}$. For integer $X\ge1$ let $u_0$ be the first candidate at least $X$. Set $H=\max(36\lceil\sqrt{X+1}\rceil,1296M_0)$ and search the $H$ integers $u_0+iM_0$. An unmarked odd prime whose square divides a leg gives at most three excluded classes of $i\bmod p^2$ and has $p\le\sqrt{2X+2M_0H+1}$. The count of bad candidates is at most
$$
 3H\sum_{n\ge3,\ n\text{ odd}}n^{-2}
   +(3/2)\sqrt{2X+2M_0H+1}\ \le\ 11H/12.
$$
Indeed the series is at most $1/9+1/6$, and the second term is at most $H/12$ by $H^2\ge648(X+M_0H)+324$. Thus a finite selector exists, without asymptotic sieve notation or a prime-in-progression hypothesis. For its good candidates the exact exponential of the cap is $2D^2/B_0$; the $2$-adic exponent is exactly three. With $X=\max(B_0,2^{\lceil3A_1/2\rceil})$, the same height gate holds and the cap exceeds $h_y$. Trial division by squares coprime to $2M_0$ suffices for the selector. This control uses only prescribed compatible rational marks, not arbitrarily prescribed conjugate constraints in the following examples.

## A nonrational witness in the actual quadratic strip

Work in $K=\mathbb Q(\sqrt2)$ with $|\Delta_K|=8$. Put $M=2^{1+\max(10A_2,12t,4)}$, $n=M!$, and take the least prime factor $p$ of $2n^2-1$. No prime at most $M$ divides it, and $(2n)^2\equiv2\pmod p$, so $p$ splits. The degree-one prime ideal $(p,2n+\sqrt2)$ has a generator by norm-Euclidean division in $\mathbb Z[\sqrt2]$. Multiply the generator by $\sqrt2$ and adjust by the norm-minus-one unit $1+\sqrt2$ and a sign to give a totally positive element of norm $2p$. Using powers of the positive unit $\eta=3+2\sqrt2$, put its short embedding $\sigma$ in $[1/(8\eta),1/8)$. Take the least odd $k$ with $k\sigma>1/4$. Since $\eta<6$, one has $k\le13$ and the new short embedding $\tau=k\sigma$ lies in $(1/4,1/2)$. The resulting $u$ has norm $2k^2p$ and long embedding $v=2k^2p/\tau\in(p,1352p)$. Its valuation at the chosen prime over $p$ is exactly one, and so is the dyadic order of $u$ at the ramified prime.

The two candidate annihilator heights are greater than $(\log p)/2$. The gate follows since $8e<32$ and $\log p>10 A_2\log2$. At the long embedding the primitive tail maximum is $2v(v+1)\le4v^2$, and the short full maximum is at most two. Hence both complete real heights are less than $\log p+12\log2$ (use $1352\sqrt8<4096$). The clipped contribution of the chosen degree-one prime alone is $\log p$. Since $\log p>12t\log2$, it already exceeds $[t/(t+1)]h_y$. This construction does not use a density or squarefreeness hypothesis on the other legs.

## A witness on two different short sides in the actual cubic field

In $K=\mathbb Q(\theta)$ with $f(\theta)=0$ for $f=X^3+X^2-2X-1$, use the usual integral basis $1,\theta,\theta^2$, discriminant 49, and the same three real places as in [CP393](real-cubic-two-deletion-places.md). Put $M=2^{1+\max(24A_3,32t,28)}$, $n=M!$, and choose the least prime divisor $p$ of $f(n)$. This positive integer is $-1$ modulo all primes up to $M$, so $p>M$, the degree-one ideal $\lambda=(p,\theta-n)$ is unramified, and $p$ splits in the cyclic cubic field. Impose $u\equiv2\bmod 4$ and $u\equiv0\bmod\lambda$. This is one nonempty CRT coset of $J=(4)\lambda$ with $Q=N J=64p$.

The target embedding box is
$$
 (2^{28}p,2^{29}p)\times(9/20,1/2)\times(1/2,11/20).
$$
Its volume $V=2^{28}p/400$ exceeds $21^3Q$. To prove it meets the coset, rescale it by a determinant-one positive diagonal map to a cube. The rescaled ideal lattice has covolume $7Q$, and every nonzero point has absolute coordinate product at least $Q$, so its first two sup-norm minima are at least $Q^{1/3}$. Minkowski's second theorem on the unit cube implies $\lambda_3\le7Q^{1/3}$. Three independent lattice vectors within that bound generate a (possibly proper) sublattice whose centered parallelepiped has sup radius at most $(21/2)Q^{1/3}$. Therefore every coset meets the open target cube. To specify a unique integer triple, use the lexicographically first coefficient vector in $[-2^{33}p,2^{33}p]^3$ meeting these conditions. The box is large enough because the embedding Vandermonde has determinant of absolute value seven, its entries are bounded by four, its inverse entries by $32/7$, and $3\cdot(32/7)\cdot2^{29}<2^{33}$. Conditions are exact congruences and algebraic inequalities, so this is a finite search.

The short embeddings put the row in the two-place regime with short values on opposite sides of one half. Its norm is positive and less than $2^{28}p<p^2$, so the chosen prime has exact order one and no other place above $p$ divides $u$. Both candidate annihilator heights exceed $(\log p)/3$; this is greater than $A_3(1+\log49)$ since $49e<256$. In fact the minimum is the zero-middle direction: the CP399 ratio is less than $2(20/29)(22/31)<1$. Each short full-coordinate maximum is at most $21/10$, and the long one at most $4v^2$. Their product is below $2^5v^2$, so $h_y\le h<(2/3)\log p+21\log2$. The chosen prime contributes $(2/3)\log p$ to the cap, already greater than $[t/(t+1)]h_y$ by $\log p>32t\log2$. This gives a finite named qualification without relying on the source inequality or the older moving sieve.

[Exact controls](../../computations/check_native_proof_selected_255_witnesses.py).

[Lean arithmetic bounds](../../computations/formal/cp402/ProofCutoffArithmetic.lean) and [logarithmic inequalities](../../computations/formal/cp402/ProofCutoffInequalities.lean) verify bounds under the stated construction data. They do not formalize the prime selection, CRT enumeration, geometry-of-numbers existence step or the source theorem.

# Supported triangular parity reads and their exact carried branch charge

The positive result below uses the actual folded middle of the two disjoint parity flags from [CP-276](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/20048e4723218bffc04471057b61715bd5031de2/research/intrinsic-comparison/full-six-two-disjoint-standalone-parities.md), the supported coordinate arrows of [CP-274](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f669d28c163ae9755df358dd036dbb9bf218a588/research/intrinsic-comparison/all-six-coordinate-restrictions.md), and the native parity before and after coefficient branch selection of [CP-268](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6a8ced935342d6fe9afd507f5262cd48eaf84add/research/intrinsic-comparison/cp222-noncoprime-branch-marked-budget.md). Pure supported sheet deletion cannot of itself reveal a difference that vanishes before deletion. Nevertheless, an actual retained-site carry can reveal the difference; that supported marked read then survives all genuinely discarded-word projections. One global coefficient chart exhibits a sharply calculated raw/primitive/Tor difference at both 2 and 3, including arbitrarily many layers at 2.

The old CP-274 and CP-276 **all-six** reallocations are different. The claimed common subdiagram is the explicitly described supported graph/middle/read circuit, not equality of the two 207-mark placements or CP-274 factorization for every CP-276 old flag. The old 224 flags can all be kept literally (tensor them with identities), but no new 225-mark real covariance table is claimed. The new native weighted branch gauge below is for the displayed graph/read circuit, not a simultaneous weighted extension of those 224 flags.

## 1. Actual supported graph and the exact deletion no-go

Write $A=\{0,1\}$, $B=\{2,3\}$. In CP-276, at every common row and coefficient/fill index, the two tested-middle words of pair $A$ are matched at **the same** complementary word. The old parity high has the actual middle line $g_A=e_{+-}+e_{-+}$ and the independent extreme line $e_{++}$. In particular its middle line and both coordinate inclusions/projections form a literal tensor diagram over $\mathbb Z[\{\pm1\}^{B}]$. CP-276 also has the analogous $g_B$, and its actual product of the two parity flags uses the tensor of the folded bases. For example
\[
(e_{++},e_{+-}+e_{-+}, e_{--},e_{-+})
\]
is an integral basis, with its first two vectors the old high $H_B^+$. Its determinant is a unit even at 2. These statements concern actual flags and basis rows and do not require averaging over any word.

Here is the no-go in the precise supported setting. For a finite-free marked presentation $F:M\to N$ on the retained registers, a supported lift is $F\otimes 1$ on the whole free discarded-word register. The same is true of any diagram all of whose marked maps and subobjects split by that register. Keeping any nonempty set $L$ of discarded-word sheets just repeats every rank and fixed-depth profile $|L|$ times. If only the target is projected and all old source columns stay, then the kernel is $(\ker F)^L\oplus M^{H\setminus L}$, where $H$ is the set of old sheets, and the cokernel is $(\operatorname{coker}F)^L$. Thus discarded columns contribute only a whole-summand known kernel; after any coefficient base change those summands contribute zero kernel excess. The same multiplicity statements hold for the inherited-versus-recomputed image or kernel, and for scalar extension after these coordinate arrows. This is direct-sum exactness, with no ring flatness assumption on the coefficient change. Consequently two such programs with equal **normalized** named readings before deletion cannot gain a gap from that deletion alone. A difference which was already present is preserved. This applies as well to a common split free subregister of the discarded tensor (e.g. the actual folded $H_B^+$ when both $B$ bits are retained), using its integral adapted basis. It does not let one delete a tested site of $P_B$ and still claim to have restricted its graph as a supported mark.

## 2. A retained carry does discriminate on this actual subdiagram

Tensor the old chart with the following finite free row registers: suffix digits $i,j\in\{1,\ldots,n\}$ for the sites of $A$, a private bit $w\in\{0,1\}$, and an outside copy bit $s\in\{0,1\}$. Here $n$ is a positive even integer. These suffixes are retained row registers in a CP-274 word restriction and also are the low digits of the specified retained physical labels $na+i-1$, $nb+j-1$, where $a,b$ denote the two actual bit labels (as $0,1$). Work on the actual middle, where $(a,b)=(1,0)$ or $(0,1)$. In each fixed suffix/outside/old-row/complementary-word cell, the source is the old graph $H=\{(u,u):u\in R^2_w\}$ for $R$ the coefficient ring. Do not move this old source mark. Define the new arithmetic probe as its inclusion, a private phase on the second actual middle word, then the actual coordinate projection to $w=1$ on both middle words. Off, the phase is the identity; on, it interchanges the two private coordinates on that second port alone. The presented matrix to the two $w=1$ receivers is therefore
\[
 F_0=\begin{pmatrix}0&1\\ 0&1\end{pmatrix},\qquad
 F_1=\begin{pmatrix}0&1\\ 1&0\end{pmatrix}
\]
in the two old graph-source coordinates. Everything is supported on $A$, meaning that these very columns, source parities and receiver identities are independent of the $B$ word. The phase fixes the literal word projectors and either site's actual suffix projectors. The two images are a primitive line and a primitive full plane, respectively.

Fast takes phase on when $i+j<n+1$, or when $i+j=n+1$ and $i\le n/2$. Slow instead takes it on just when $s=1$. The unconditioned Smith profiles of this displayed map agree: exactly half the cells are on in each program. The genuine overflow of the two low digits is
\[
 C={\bf1}_{(i-1)+(j-1)\ge n}.
\]
The literal high bit of their sum is $(a+b+C)\bmod 2$, so on the true middle the carry projector is exactly its zero-high-bit projector. It retains complete graph cells, not one member of each graph pair, and acts on the retained register **before** any discarded-word restriction. On each such cell fast is off while slow is half on over $s$. There are $n(n-1)/2$ suffix cells in the carry, so the difference is positive for all even $n\ge2$. Normalized by the retained *middle ambient* rank (four port/private coordinates per cell), the rank gap is $1/8$, and the primitive fixed-depth gap is $h/8$ for every prime and $h\ge 1$. By §1 it is unchanged by fixing or projecting any nonempty $B$ sheet set, and also by taking the genuine CP-276 disjoint graph product $H\otimes H_B^+$ in the folded basis if one uses this output's corresponding ambient normalization. In the latter case the $B$ parity factor is kept, not deleted. If a full unchanged extreme sector is included in the denominator, the gaps are diluted by its ambient rank in the usual way.

Thus the carry selector genuinely uses a retained site pair. If the supported context admits only spectator deletion and no additional retained-site reads, the no-go of §1 is the result instead. This is not an arbitrary alphabet-deletion theorem or an identification of physical suffix refinement with a discarded two-word site.

## 3. One mixed-prime weighted branch of the actual marked middle

The following coefficient variation uses **the same labeled invariant middle words** $e_{+-},e_{-+}$, with the degree-zero weighted parity row of CP-268. Use one global integer $m=3\cdot2^k$, $k\ge1$, and
\[
 S=\mathbb Z[x,y]/(x^4-m,y^6-m),\quad X=x^2,\quad Y=y^3,\quad
 T=S/(X-Y)=\mathbb Z[w_0^2,w_0^3]\subset\widetilde T=\mathbb Z[w_0]/(w_0^{12}-m).
\]
Here $x=w_0^3$, $y=w_0^2$. The outer variable $w_0$ is unrelated to the private bit $w$. The selected component is generically a field since $w_0^{12}-m$ is Eisenstein at 3. The monic presentation over $\mathbb Z[x]/(x^4-m)$ of $S/(X-Y)$ has degree 3 in $y$, so both it and its displayed image have rank 12; the surjective branch evaluation is injective by integral freeness. No assertion about the full integral closure at 2 is used. The cyclotomic and old row multiplicities, if present, can be adjoined as free tensor factors; all stated underlying $\mathbb Z$ Smith counts are then repeated.

The true kernel before coefficient change is
\[
 K=\ker\big((Y,-X):S^2\to S\big).
\]
It is the native kernel of the row taking the two labeled invariant words to their difference in the both-occupied receiver. Indeed over the generic ring it is spanned by $(X,Y)$, exactly the old invariant diagonal in its shifted native basis, and the displayed kernel is its integral preimage. For its second projection, test $Yu=Xv$ using the free basis $1,Y$ over the $X$ ring, first in $\mathbb Z[X,Y]/(X^2-m,Y^2-m)$. Modulo $Y$, the condition $Xv\in(Y)$ forces the constant $Y$ coefficient of $v$ to be divisible by $X$ (over $\mathbb Z[X]/(X^2)$ the annihilator of $X$ is $(X)$). Conversely $v\in(X,Y)$ passes. Adjoining the remaining free $x,y$ residues preserves this calculation. Thus $P_2K=(X,Y)S$. After branch projection, $(Y,-X)$ is $w_0^6(1,-1)$ and $T$ is a domain, so the recomputed kernel is $T(1,1)$. The actual inherited kernel image is $I(1,1)$ for $I=w_0^6T$, not the recomputed diagonal. Equivalently
\[
 \frac{T(1,1)}{\operatorname{im}(K\otimes_S T\to T^2)}
  \cong T/I
  \cong \operatorname{Tor}_1^S(S/(X,Y),T).
\]
The last isomorphism follows by factoring the true row through its image ideal and taking the two exact sequences. Possible noninjectivity of $K\otimes_S T\to T^2$ is irrelevant: the inherited object is its image. With both private coordinates the unprojected correction is $(T/I)^2$ for **every** phase; applying the actual probe can distinguish how much of it is visible.

The integral basis of $T$ has exponents $0,13,2,\ldots,11$ in residue order mod 12. Multiplying by $w_0^6$ gives a permuted diagonal coefficient matrix with six 1's and six $m$'s (equivalently compute the twelve exponent differences). Thus the inherited image in one coordinate direction has length
\[
 L_{p,h}(I)=12h-6\min(h,v_p(m))
\]
as an image in $T/p^hT$. The recomputed primitive image has length $12h$. On a cell with phase $\tau$, the inherited probe image is $I(1,1)$ for $\tau=0$, and $I^2$ for $\tau=1$; the primitive/recomputed profiles are obtained by replacing $I$ by $T$. The quotient is $(T/I)^{1+\tau}$ with its actual marked receiver maps. This is the visible quotient of the kernel's Tor, not a claim that the unprojected source Tor varies with $\tau$.

Consequently the carry of §2 gives the **exact** global-program gaps in the common normalized middle ambient:
\[
 \begin{split}
 \Delta^{\rm primitive}_{p,h}&=h/8,\\
 \Delta^{\rm inherited}_{p,h}&=\big(h-\tfrac12\min(h,v_p(m))\big)/8,\\
 \Delta^{\rm visible\,Tor}_{p,h}&=\min(h,v_p(m))/16.
 \end{split}
\]
The first is the sum of the other two. One and the same $m=12$ realizes the depth-two test at 2 and the first-layer test at 3. The raw depth gap is never less than $h/16$, and equality holds when $h\le v_p(m)$. The summed log-prime difference of the two visible torsion profiles on this carry is exactly $\log(m)/16$; this is not controlled uniformly by keeping only a fixed number of layers while varying $k$. Viewing the same row in each branch does not create any new deleted-spectator charge.

## 4. Sharp marked fixed-depth escape bound

For any two integral presentations $A_1,A_0$ with **common** source and target, at each prime and depth one has
\[
 \left|\ell_{p,h}\operatorname{im} A_1-\ell_{p,h}\operatorname{im} A_0\right|
   \le \ell_{p,h}\operatorname{im}(A_1-A_0).
\]
Both containments in the other image plus the difference image prove the inequality over $\mathbb Z/p^h$; no assumption about simultaneous splittings or reduction of the kernel is used. In particular the right side is at most $h$ times the rational rank of the difference. Apply this on the same actual inherited graph, after projection to $T^2$ in §3. In every switched cell $F_1-F_0$ is the one receiver row $(1,-1)$, with image $I$, not $T$. On the carry all switched cells change in the same direction, so the bound is met exactly at every prime and depth. The *recomputed* graph similarly saturates the rank-only bound; for the *inherited* graph that simpler bound misses precisely the visible Tor. This shows why it matters to use the difference map on the actual inherited source instead of an ambient automorphism rank alone. The formulas do not extend without proof to branches whose true parity kernel is not the displayed one, or to unrelated named primitive operations.

The separate checker constructs the literal four-word fold, the two private graph matrices, all retained carry cell counts and nested complementary deletions, and the actual wrapped kernel and branch matrices over $\mathbb Z$. In particular it checks the branch image HNF/Smith and depth formulas at $2,3$ and good primes, rather than assuming field rank arithmetic for the inherited row.

[Exact checker](../../computations/check_supported_triangular_parity_and_branch_budget.py).

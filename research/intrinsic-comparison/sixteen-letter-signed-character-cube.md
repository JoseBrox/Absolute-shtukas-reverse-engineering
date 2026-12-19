# A characteristic-two signed repair of the character-basis block

On the rank-eight [character-basis model](sixteen-letter-character-basis.md), a simultaneous signed repair exists over $\mathbf F_2$ in the construction described here. The same type of repair is impossible over $\mathbf Q$, even allowing arbitrary coefficient choices and equally many repeated copies within each of its fifteen blocks. This is a distinction for a specified block architecture, not a characteristic obstruction to the full signed sixteen-letter problem.

## The block structure and the allowed changes

Let $H=\{0,\ldots,7\}$ be the base hyperplane of labels. For an ordered physical frame, record the nonempty four-bit mask $\sigma$ of its labels outside $H$. There are fifteen masks. Two frames with the same mask differ by an actual relabeling stabilizing $H$, so use one representative for each. The regular linear average is a sum of 1,344 repeats of the resulting rank-120 direct sum. The integral character-basis action gives the actual identifications within an orbit. For each representative, let $p_i$ be the four commuting literal projections onto $X_i$, preserving its respective actual complementary seven-label diagram $K_i$. Their simultaneous word cells are indexed by $w$.

We allow a conjugation $S=I+\sum S_{\sigma,D}$ whose off-diagonal maps go only from block $\sigma$ to block $\sigma\setminus D$, with nonempty proper $D\subset\sigma$. On word cells the map goes only from $w$ to $w\cup D$, and is zero if $w\cap D\ne\varnothing$. This exact matching of geometry deletion and word-mask increase is a hypothesis of the result. The strict changes make $S-I$ nilpotent. Thus $q_i=Sp_iS^{-1}$ are commuting projections onto the same $X_i$. They must still preserve every actual mark in $K_i$, and we test their restrictions to $P$, for each of the seven partner labels outside $K_i$ of the form $a_i+\sum_{j\in J}a_j$ with nonempty $J$ not containing $i$.

For a block change $D$, write $M_{i,\sigma,D}$ for the corresponding change in $q_i$. It is zero when $i\notin D$; for $i\in D$, comparing $q_iS=Sp_i$ gives
\[
  M_{i,\sigma,D}=-S_{\sigma,D}
      -\sum_{\varnothing\ne E\subsetneq D}
         M_{i,\sigma\setminus E,D\setminus E}S_{\sigma,E}.
\]
Preserving an actual carried mark amounts to requiring that every target annihilator of that mark kill the image of every source generator. The equations use the same physical coefficient mask in both frames, not the same numerical prototype label. The largest possible change has $|D|=3$; after fixing the degree-one arrows, the remaining equations are linear.

## The finite characteristic-two solution

For a degree-one deletion of $i$, choose another outside bit in the source frame, perform its actual shear of $i$, and compress along the same other three word signs from the old $i$-lower cell to the new $i$-upper cell. Transport the target to its representative under the hyperplane stabilizer. The [exact finite-field replay](../../computations/check_sixteen_letter_signed_comb_cube_f2.js) checks the first-degree mark equations and solves the remaining 4,512 equations in 124 binary unknowns, with rank 124. It then verifies all 28 physical restrictions directly. Each tested parity and its upper output has rank 36, and the restriction has rank 36. Thus these are actual commuting, carried-mark-preserving projections on this residue-field model.

The projections preserve the intrinsic discrete steps of triangles $(X_i,B,P)$ with $B\in K_i$, and of triangles contained in $K_i$. In the former, a retraction onto $X_i$ preserving $B$ preserves the cyclic-sum step and the pair-intersection step by the [intrinsic retraction calculation](sixteen-letter-carried-signed-pairs.md#one-complementary-partition-with-all-its-positive-cuts-retained). It also preserves the extreme steps. This allows the stated grid tests on these named lists, not arbitrary oblique discrete flags or a coherent integral lift.

## Why rational coefficients do not solve the same problem

The [exact rational replay](../../computations/check_sixteen_letter_signed_comb_cube_rational.js) uses all allowed rational first-arrow coordinates and eliminates all direct degree-two coordinates in two actual squares. Index the four bits from zero and write an edge as (source mask, deleted bit mask). For the two-dimensional deletion from source mask $7$, let $x,y$ be the two coordinates on edge $(7,4)$, and let $t,s$ be the single coordinates on edges $(3,1),(3,2)$. The square deleting mask $5$ has residual row
\[
   [1,1,0,0]\quad\text{on }(tx,ty,u,v),
\]
where $u,v$ are the other path's products. The square deleting mask $6$ gives
\[
   [-1,1,0,0]\quad\text{on }(sx,sy,u',v').
\]
The replay includes six-original-row integer certificates in each square, checks their physical generator and annihilator constraints and their cancellation of all five direct degree-two coordinates, and recomputes the spaces of first arrows. Thus $t(x+y)=s(-x+y)=0$, regardless of the other paths. The two equations coincide modulo two, but not over the rationals.

For fixed bit $i$, group the blocks by signature after deleting $i$ from the mask. Only deletion of $i$ stays on a diagonal group; every other participating deletion is strictly triangular. Source parity and target upper ranks agree on each group with equal multiplicity. For the actual partner choices $(i,j)=(0,1),(1,0),(2,0)$, inspect the groups $\{3,2\},\{3,1\},\{7,3\}$, respectively. In each, parity ranks are $4,1$ and upper output ranks $1,4$, with uncorrected diagonal ranks $1,1$. Thus the first two diagonal groups require $t$ and $s$ nonzero. The square identities force $x=y=0$ over $\mathbf Q$, which makes the third group singular. With equal multiplicities the same rows give $T(X+Y)=S(-X+Y)=0$ as ordered matrix products. Surjectivity on the first two groups forces $T,S$ onto, hence invertible: in a cokernel of either, the remaining literal contribution has only one dimension per replica against four. The same contradiction follows.

This does not rule out arrows that raise additional word bits, combine distinct changes of mask in the closed equations, run between other geometries, or mix the character block with other templates. It is not a rational nonexistence theorem for the signed comparison.

A [joint mark-equation calculation](sixteen-letter-character-signed-obstruction.md) subsequently shows that on the isolated character-basis summand the restricted geometry is forced in odd characteristic. It also excludes arbitrary mixing with its own annihilator dual, not mixing with the other kinds of blocks in the weighted model.

# An integral repair of two signed squares using the tensor summand

The [character-basis obstruction](sixteen-letter-character-signed-obstruction.md) applies to that summand, its annihilator dual, and the coordinate summands, not to the full eight-block balanced model. Its two incompatible square conditions can in fact be repaired integrally using the actual tensor-square summand. This solves two full square systems, not the simultaneous signed comparison on the weighted model.

## The actual maps

Use the ordered frame $(8,10,12,1)$ in the source character-basis block with outside mask $7$. Keep the original three primitive first-arrow choices on this block and their original return arrows in the [two-square calculation](sixteen-letter-signed-character-cube.md). Introduce the rank-64 tensor-square block $W\otimes W$ with upper cut $A_l\otimes W+W\otimes A_l$ for every label. Its literal projection is $1-(1-p_i)\otimes(1-p_i)$, so a word cell is the direct sum of tensors whose two word masks have the given union. The mark annihilator is $A_l^\perp\otimes A_l^\perp$. These are the actual primitive bases used to set up the closure equations.

The additional first arrow $U$ goes from the character-basis block of mask $7$ to the tensor block of mask $3$, raising word bit 2 (indices start at zero). The two return arrows $V_0,V_1$ go from this tensor block to character-basis masks $2,1$, raising bits 0 and 1, respectively. Their source and target marks use the same physical coefficient labels in the respective frames, as required by the carried partitions.

Impose that each first arrow preserve its seven carried marks. The resulting integer linear systems have rational solution dimensions 38 for $U$ and one for each $V_i$. In the actual bases emitted by the [exact replay](../../computations/check_sixteen_letter_signed_mixed_square_repair.js), choose
\[
  U=(0,-1,1,0,\ldots,0),\qquad V_0=1,\quad V_1=1 .
\]
On each of the two relevant degree-two word blocks take the five correction coordinates to be $(1,1,1,1,-1)$.

## The square checks

Write the common change of basis as $S=I+N$; its arrows strictly raise the relevant word masks. The signed retractions are obtained by conjugating the literal ones. On a two-step square the closure equation is the direct correction plus the signed sum of the two actual path products, from $q_i S=Sp_i$. Using $V_0U$ in the first square and $V_1U$ in the second gives exact vanishing of every mark-generator/annihilator row, 188 in each square. This is stronger than cancelling the single reduced row that witnessed the obstruction in each pure square. The same $U$ works in both squares.

An independent check constructed the primitive arrow spaces and assembled the rank-112 local carrier consisting of the six involved character-basis blocks and the one tensor block. The full integral conjugation on this carrier uses $N^3=0$ and $S^{-1}=I-N+N^2$. It verified the commuting projections, their images and fixing relations, and all 84,694 selected carried-mark tests on that local carrier.

The calculation demonstrates why the single-summand obstruction cannot prove failure of the full atlas: the tensor block supplies genuine return paths with integral corrections. It does not impose the remaining square and higher-degree constraints on all blocks, and it does not assert that every partner restriction is an isomorphism on this local carrier or on the full weighted model.

The [complete calculation on this mixed summand](sixteen-letter-signed-mixed-cone.md) closes the third square as well and determines all 28 restriction ranks. It does not give 28 isomorphisms.

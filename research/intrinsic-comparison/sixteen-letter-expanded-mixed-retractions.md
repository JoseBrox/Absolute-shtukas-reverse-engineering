# Two integral partner restrictions after enlarging a mixed summand

Start with the [rank-248 mixed summand](sixteen-letter-signed-mixed-cone.md) on the ordered physical frame $(a_0,a_1,a_2,a_3)$. Let $X_i$ denote the axis cuts. Consider the retraction onto $X_0$ and the partner form $a_0+a_1$. Its mark $P$ has the same rank as $X_0$, but the original summand cannot give an isomorphism: the actual carried mark $X_2$ must be preserved, and
\[
  \operatorname{rk}(P\cap X_2)=42>20=\operatorname{rk}(X_0\cap X_2).
\]
Thus this obstruction does not require the other three marked retractions to commute.

## Lower bound within the original list of summands

In this paragraph the permitted additions are arbitrary repeats of the rank-eight primal comb and the rank-64 primal tensor square with the positive cut given by the sum of its two one-factor cuts. The signature of a summand is the mask of physical frame axes outside the comb hyperplane. Each added primal summand changes the difference between the ranks of $P$ and $X_0$ by $0$ or $\pm3$. Only signatures 2 and 10 decrease the difference of the two intersections with $X_2$; each decreases it by 2 and decreases the whole rank difference by 3. Thus fewer than sixteen primal summands, with zero net whole rank difference, cannot erase the intersection deficit of 22. With one rank-64 tensor summand and total added rank below 128, at most seven primal summands remain. A tensor summand with nonzero whole rank difference contributes $\pm33$, which they cannot cancel; a tensor summand with zero whole rank difference does not change the $X_2$ deficit. The same calculation excludes one tensor summand and eight primals at rank 128.

The [exact replay](../../computations/check_sixteen_letter_expanded_mixed_retractions.js) checks the analogous rank tests on the twenty upward-closed unions of the three spectator word conditions. Such tests are necessary if the retraction preserves the three spectator cuts. Among the two-summand additions of rank 128 in the stated list, only the signature pairs $\{2,7\}$ and $\{2,15\}$ pass these and keep the total ranks equal. The first pair makes all twenty inequalities equalities. Nothing here bounds the size of an arbitrary new summand.

## Retractions on the enlarged object

Add the two actual tensor summands of signatures 2 and 7. The physical shear $a_0\mapsto a_0+a_1$ acts on the enlarged rank-376 object by an integral involution $G$. Within each summand the action is the actual change of comb basis (and its tensor square), and on the signatures it toggles bit 0 when bit 1 is present. Both lists of summands are closed under it. The involution preserves the carried marks omitting bit 0 and exchanges $X_0$ with $P$.

For either of the two retractions $p$ described below, set
\[
 q=p+pG(1-p).
\]
Its image is $X_0$, which it fixes, and it preserves all seven carried marks. The partner tests use $L$ for the mask of the named partner without bit 0. Unit pivots give integral isomorphisms for $L=2,10$ in both variants; the same map recovers the latter test independently, not by treating both partners as the shear image. The previously available isomorphism at $L=8$ remains.

| Base retractions | Image ranks at $L=2,10$ (source and target rank 157) | Other four image ranks (source 190, target 157) | Commutation of the new retraction |
|---|---:|---:|---|
| Extended mixed retractions | $91\to157$ | $124\to157$ | With axis 3; four nonzero blocks against axis 1, two against axis 2 |
| Literal retractions | $85\to157$ | $118\to154$ | With axes 2 and 3; one nonzero block against axis 1 |

In the literal variant the only remaining commutator is the tensor block from signature 7 to signature 6, with 54 nonzero unit entries. Thus this variant gives a commuting integral family on three axes, not a simultaneous signed repair on all four. Keeping just the diagonal blocks in the original mixed variant does not solve the problem, because projected maps can lose preservation of the carried marks.

The replay constructs $G$ and both retractions from the primitive marked bases and tests the actual restrictions. A separate exact computation derived $G$ from the physical binary shear, checked 57,456 carried-mark evaluations for all physical forms, then verified the unit restriction ranks and commutators with different elimination and mark bases. The enlargement is not a new calibration of the full fifteen-form balanced carrier.

A [further tensor enlargement](sixteen-letter-cross-summand-tensors.md) removes the remaining commutator on a larger object, at the cost of changing the normalized positive ranks. It is not a repair on the rank-376 object itself.

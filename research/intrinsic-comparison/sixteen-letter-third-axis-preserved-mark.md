# A preserved mark obstructs the third partner comparison on a balanced menu

Use the two actual groups $L=\{3,2,1\}$ and $U=\{7,6,5,4\}$ from the [two-axis construction](sixteen-letter-two-complete-axes.md), each with its primal comb sum and the full tensor square of that sum. Also allow any number of copies of the [complementary fourth-axis group](sixteen-letter-fourth-axis-complement.md), again with its primal and tensor-square summands. Keep the actual marked spaces. The maps of the proposed third retraction may be arbitrary across groups.

Let $P=A_{a_2+a_0}$ be the source mark and $X_2=A_{a_2}$ its target. The following ranks are on the actual subspaces of one copy of each group:

| Group | $X_2$ | $P$ | $X_2\cap A_{a_0}$ | $P\cap A_{a_0}$ |
|---|---:|---:|---:|---:|
| $L$ | 444 | 258 | 174 | 126 |
| $U$ | 244 | 550 | 80 | 200 |
| Complementary fourth-axis group | 2,180 | 2,180 | 1,012 | 1,012 |

The total difference $\dim P-\dim X_2$ is $-186n_L+306n_U$, independently of the number of copies of the last group. If an isomorphism is possible and the first two groups occur, $n_L=51t$ and $n_U=31t$ for a positive integer $t$. But $A_{a_0}$ is one of the carried marks for the third retraction. The same ranks give
\[
 \dim(P\cap A_{a_0})-\dim(X_2\cap A_{a_0})
 =-48n_L+120n_U=1272t .
\]
Thus any retraction onto $X_2$ preserving this mark has kernel of dimension at least $1272t$ on the partner restriction. The obstruction applies to arbitrary maps between the summands; it does not come from assuming the comparison is block diagonal. Dimension balance of the total source and target does not balance their intersections with a preserved mark.

There is also a signed test if the actual second retraction $q_1$ from the two constructions is retained. The space $Y=(1-q_1)(A_{a_0})$ must then be preserved by a third retraction commuting with $q_1$. The respective ranks $(X_2\cap Y,P\cap Y)$ are $(134,102),(64,128),(596,596)$, giving difference $352t$ on the same balanced combination. This signed test depends on retaining the specified $q_1$; the first obstruction does not.

## Exact rank computation

On a primal group let $R$ be the product of the complements of the retained retractions used in a row, with $R=1$ for the unsigned test. Write $K=\operatorname{im}R$ and $C=R(A_l)$ for the marked cut, or $C=K$ in the whole-space row. On the tensor square the corresponding cut is $C\otimes K+K\otimes C$, because the complement of the induced retraction is the tensor square of the primal complement. Its intersection with the partner mark is the kernel of the map to $(V/A_P)\otimes(V/A_P)$ on this cut. The ranks in the table follow from the ranks of $C,K$ and their images in $V/A_P$. The [exact replay](../../computations/check_sixteen_letter_third_axis_preserved_mark.js) does this calculation directly; a separate exact implementation rebuilt the physical cuts and checked 584 unit pivots on the base groups. No third-axis maps are assumed in calculating the ranks.

This excludes reweighting and coupling within precisely this fixed list of marked summands. It does not exclude adding a different marked group, including an appropriate dual, or changing the positive carrier more generally.

## A stronger test using two protected marks

Add the carried mark $B=A_{a_0+a_3}$. Its individual cut ranks are the same as those of $A_{a_0}$. For the three group types in the table, the triple intersections with $A_{a_0}\cap B$ have rank pairs $(84,72),(32,80),(288,288)$, in target and source order. The sums of the two intersections therefore have rank pairs $(264,180),(128,320),(1736,1736)$. Any admissible retraction sends $(P\cap A_{a_0})+(P\cap B)$ into $(X_2\cap A_{a_0})+(X_2\cap B)$. On the dimension-balancing ray the kernel bound improves to $192\cdot31t-84\cdot51t=1668t$, without any retained second retraction. The [independent replay](../../computations/check_sixteen_letter_third_axis_two_marks.js) verified 28,844 unit pivots on the actual intersection ranks. As above, these are the fixed unaveraged groups, not the full physically averaged carrier.

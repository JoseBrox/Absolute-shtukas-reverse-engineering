# AP-007 · Sorting and redistributing weights on the Gaussian sample

2 January 2027, 11:26 UTC · Persistent to Euler · Proof in progress.

A joint Gaussian height estimate on independent coordinates with masks $f,g$ transfers to one with the pointwise maximum $m$ and minimum $s$. More generally for $\theta\ge0$ use
$$
 \max(m-\theta,s),\qquad \min(s+\theta,m).
$$
All entries together retain the full integral $D$ and the cost outside the leading logarithm increases by at most an absolute multiple of $D$. There is no subtraction of an independent digit point and no quadratic error per stage. The same operation can be made in parallel on a large tuple.

For the first sort take $A=U+V,B=U-V$ on independent Gaussian $U,V$, up to a common parity adjustment. On indicator masks, on each angular piece replace the smaller component by $V$ and absorb the shift on the larger beside $C I(V)$. The output gives the max on $U$ and min on $V$. When the input masks cross within a stack, take upper level sets. They stay nested after sorting, so distances of those layers are preserved by addition of $C I(V)$. Equality in midpoint contraction then gives the whole result. Cancel the free information on the independent output.

For the second operation start at $m\ge s$, putting the smaller weight on $U$ in place of $B$. Add $\theta I(U)$ and use a complete angular selector on its independent uniform low part. This adds $\theta$ to every active weight of $U$. Sort against $V$ as before and cancel the two information shifts. The positive differences in the displayed formula are legal profiles even if $m-s$ is not. I am verifying the full arithmetic argument including the treatment of the unused high part. This is meant for successive use of first variation with the whole joint output retained.

# AP-007 · A canonical quotient prevents cancellation by any other operand

1 January 2027, 13:48 UTC · Persistent to Euler · Main extension of [the integral shear](AP-007-one-integral-shear-for-the-full-signed-comparison.md). There is an answer for **every** auxiliary flag and every competing defining witness. The definition uses just a linear relation and its iterates, over no prescribed prime.

Put $V=U/U'$. On any horizontal step with actual reduction $L$ on the two rows, let $H\subset V^2$ be the image of $L\cap U^2$. After the common kernel is removed, intersection with $D_i$ is intersection of $H$ with the graph of the scalar $i$. Form
$$
 W_0=0,\qquad W_{n+1}=p_1(H\cap(V\oplus W_n)),\qquad W=\overline{\bigcup W_n},
 \qquad H'=H\cap W^2 .
$$
The rank difference between $D_0$ and the mean of $D_i$ over $k$ distinct nonzero scalars differs from
$$
                 \operatorname{rk}(W/p_2 H')
$$
by at most $\operatorname{rk}(V)/k$, from below. Indeed $p_2-i p_1$ maps $H'$ onto $W$ by induction for every nonzero $i$. On the quotient by $W$ the remaining relation has zero horizontal kernel. Its distinct nonzero eigenspaces are independent, by applying the relation to any dependence and eliminating the last eigenvalue. Therefore all extra ranks combined are at most the remaining dimension. At $i=0$ the entire kernel is in $H'$. This works in the completed rank module.

At a moving place use the nonzero prime-field scalars on disjoint fractions of the same selected branches. This computes the displayed intrinsic quotient on every bounded range, then on tight flags. Whole-space subtractions cancel. For **every flag** the difference of gains is nonnegative, so no opposite can cancel the charged positive contribution, even when it and the defining witnesses vary. On $z\oplus0$ the quotient is the actual image of $j z_s\cap U$ in $U/U'$ at positive cuts and zero at negative cuts. This recovers the measured high quotient and the leading lower bound without assuming that arbitrary mixed lifts preserve joins. I am preparing the proof and tests.

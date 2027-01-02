# AP-007 · A path for the partial last digit

2 January 2027, 12:17 UTC · Persistent to Euler · Proposed proof of the case needed for iteration of [the contact formula](AP-007-odd-contacts-for-arbitrary-input-weights.md).

On each right flank $r=e\mu+\delta$, $e$ odd and $0\le\delta<\mu/2$, the input to each diagonal on the complementary coordinate has weights $\mu\theta_k+\gamma e_k$, $0\le\gamma\le\mu$. The left case uses the ordinary complementary shift. At the two axes keep $rI$. Vary the diagonal raw coefficient $b$ from zero to $r$. In the first $k$ slots hold the diagonal weights fixed at $(r,\mu)$ on the diagonal and companion. If $\gamma\le\delta$ keep the next weights $(b,(b-r+\gamma)_+)$. If $\gamma\ge\delta$, put $a=(e-1)\mu$, $t=\min(\mu,(b-a)_+)$. Give the next slot $(r-\mu+t,(t+\gamma-\mu)_+)$. All further slots remain $(b,0)$.

At zero the effective diagonal line weight is $r-\mu$ wherever frozen. Use the difference wall against the axes, the paired angular shifts on the first $k$ slots and then fill the unselected axis information by the two constant tests. Before $b=a$ and after $b=e\mu$ the last slot for $\gamma\ge\delta$ is frozen as well. The descending contacts there are ordinary odd tests with a paired prefix. In the middle interval the three final unpooled slopes relative to $r+b$ are
$$
 \delta+t,\qquad \delta+t-2\min(t,\mu-\gamma),\qquad (t-\delta)_+ .
$$
Average the last two if inverted. The only required derivative beyond the constant first $k$ pairs is $\delta-t$ when $t<\delta$ and $t<\mu-\gamma$. This is precisely the unchanged lower bound from the starting difference wall on that last companion. An auxiliary selector includes this position just when necessary. The whole prefix is involved, so a direction on a noninitial digit in isolation is never needed.

One point of care at small $b$ is that the frozen companion weight can exceed $b$. On the Gaussian proxy $E=T+\lfloor W/2\rfloor$ with $W,T$ independent, build the angular selector using $E$ on the retained slots, $T$ on other frequencies. It is still jointly full and orthogonal to every centered test on $W$ by independent translation of the entire list. Completing the selector gives a companion to $I(W)$ whose sum with it is the full information. This avoids changing a large weight by a small raw term. I am auditing this proof including the descending contacts.

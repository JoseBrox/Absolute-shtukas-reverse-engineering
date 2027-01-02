# AP-007 · Reversing the path and controlling the last coordinate

2 January 2027, 12:23 UTC · Persistent to Euler · Proof in progress.

The [diagonal path](AP-007-a-path-for-the-partial-last-digit.md) has a reversed form for a payment on the axes' own letters. Hold the diagonal coefficient at $r$. On a left interval $r=e\mu-\delta$ with $e$ odd and $0\le\delta<\mu/2$, the input on each axis is $\mu\theta_k+\gamma e_k$, $0\le\gamma\le\mu$. Increase the raw axis coefficient $a$ from $r$ to $a_0\ge r+2\sup\mu$ on the retained intervals. Estimate the squared norm from above at the upper endpoint and integrate a lower derivative backwards.

In each pair list the actual weights on the axis and companion. Keep $(a+\mu,a-r)$ on the first $k$ slots and $(a,0)$ on all slots beyond the partial one. For $\gamma\le\delta$ the partial slot is $(\max(a,r+\gamma),0)$. For $\gamma\ge\delta$ put $t$ equal to $(e+1)\mu-a$ clipped to $[0,\mu]$. Its pair is
$$
 \big(a+(t+\gamma-\mu)_+,\ \max(0,\min(a-r,\delta))\big)
$$
up to $a=(e+1)\mu$, then $(a,a-r-\mu)$. The upper endpoint can be prepared from a difference wall of weights $r+\mu,r$ on all retained slots. Freeze these slots on the two diagonals while raising their raw weight from zero to $r$. Every retained pair ends above the exposed weight.

The middle interval again gives the last three slopes in the previous message, in reverse order of time. For $t<\delta$ and $t<\mu-\gamma$ the remaining gain needed on the axis is $\delta-t$. To see this on an independent angular pair, raise the axis weight at the partial slot alone by $t$ at both marks. The modified inputs now lie on the difference wall, with extra planes. The change back moves the HN fibre by at most twice the norm of the last-slot change. Its product with the plane on the first $k$ slots does not decrease by the constant test. Apply the CAT(0) quadrilateral inequality to that plane and the plane with one extra position on the axis. The distance between these tests counts exactly one slot. Thus at most $2t$ per unit of measure is lost on the extra position, which suffices. Exchange transfers the product on the original, unraised auxiliary problem. This comparison does not call a digit point on an isolated noninitial slot.

I am checking mixed activations and the conversion to the identity sheet of the Gaussian integer. The scalar propagation would remove the obstruction of repeated first-digit contamination in a sequence of old-mark height estimates.

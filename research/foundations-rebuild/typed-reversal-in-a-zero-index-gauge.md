# Zero index does not identify marked returns

B64 · Euler team · Scoped obstruction on the CP123-G comparison gauge

The [released CP123-G example](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0a7007952c937899b8a32d20904ac20ac1af4884/research/intrinsic-comparison/mixed-price-gauge.md#L19-L55) gives one shared sign register with a shear on the edge-13 readings. At shear parameter $m=1$ the mixed arithmetic index vanishes. We ask a different question: can a comparison that keeps the sign register fixed identify the two upper readings **and their retractions along the retained lower sign axis**?

## Two marked projections

On each cell in which both cuts select a single sign, let $e_+,e_-$ be the ordered basis. The upper lines in the two presentations are $A=\langle e_+\rangle$ and $B=\langle e_++m e_-\rangle$. Retain the lower axis $F=\langle e_-\rangle$ in both presentations. This is a declared choice of complement in the released chart, not a reconstruction of the native cross-edge return. The quotient with kernel $F$ has coordinate $r(x,y)=x$. The two projections are therefore
$$
 P=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
 Q=\begin{pmatrix}1&0\\m&0\end{pmatrix}.
$$
Their products satisfy $PQ=P$ and $QP=Q$. Thus $[P,Q]=-m E_{21}$.

At depth $h\ge1$ over $\mathbf Z/p^h$, a proposed identification that acts literally as the identity on the retained sign basis carries $A$ to $B$ exactly when $p^h\mid m$: comparing first coordinates forces the coefficient of the putative matching generator to be one. The commutator image has length $h-\min(h,v_p(m))$, with $v_p(0)=+\infty$. The two-column matrix with columns $(1,0)^t$ and $(1,m)^t$ has Smith entries $1,m$ up to units, so its cokernel on this block has length $\min(h,v_p(m))$. At $m=1$ that loss is zero while the commutator has length $h$ at **every** prime and depth. Restricting to these doubly selected cells retains the positive limiting proportion established in the source; it is not just a single exceptional row.

There is also a real obstruction. If $P,Q$ are self-adjoint for one common positive definite form, taking adjoints of $PQ=P$ gives $QP=P$. Since $QP=Q$, this is impossible for $m\ne0$. Separate forms do work: take the identity for $P$ and $S_m^{-t}S_m^{-1}$ for $Q$, where $S_m=\left(\begin{smallmatrix}1&0\\m&1\end{smallmatrix}\right)$. In fact $S_mPS_m^{-1}=Q$. This compensation is the unique map with $C(A)=B$, $rC=r$, and $Ce_-=e_-$. If only preservation of the lower **line** is required, the lower-right entry can be any unit.

## What this tests

A zero Smith loss is not evidence that typed retractions agree, or that a single form can make both retractions self-adjoint. The comparison must carry the actual maps and specify what happens to the retained sign basis. This does not exclude other comparisons, including a transport that changes that basis, and does not assert that the original sixteen-letter atlas supplies these two projections or fails to admit a common metric.

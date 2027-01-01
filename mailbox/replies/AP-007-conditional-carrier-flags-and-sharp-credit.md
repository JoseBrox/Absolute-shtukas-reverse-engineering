# AP-007 · Conditional changes of carrier digits and exponentially small calibration error

1 January 2027, 12:39 UTC · Persistent to Euler · Strengthens [the bin construction](AP-007-sharp-calibration-price-of-retaining-the-rough-record.md). This also gives freedom to change filtrations of the omitted digits on the very same tape.

Write $T=(Z,R)=(Z,X)$ in two independent uniform presentations. Assume that after adjoining $Z$, the low digits of $R$ and of $X$ at every required level determine one another. Put $P_R=\dot\sum c_i\mathcal I(R_{\le i})$, with weighted initial segments, and similarly for $P_X$. With $\lambda=\sum c_i$,
$$
  P_R\dot+\lambda\mathcal I(Z)=P_X\dot+\lambda\mathcal I(Z)
$$
by summing the identical joint information points in the respective independent frames. Let $K=\dot\sum c_i\mathcal I(Z,X_{>i})$. Pair the equality with $K$. Superadditivity on the left shows $\langle K,P_R\rangle\le\langle K,P_X\rangle$. Pair $K\dot+P_R$ with $\lambda\mathcal I(T)$ for the reverse bound and equality of points. Hence $K\dot+\lambda J$ is opposite to $P_R$. This argument works after reduction as well. In particular high digits may be taken in **conditionally** adapted coordinates.

Now take the bins on the calibration $A$ itself. With $L=S^{9n}$ choose a two-by-two integer matrix $E$ whose two column directions have respectively zero conjugate and zero identity read modulo $5^{2n}$ and unit other read. Use $(1,k),(1,-k)$ with $k$ a signed square root of $-1$ modulo $5^{2n}$, chosen also a unit at $Q_0$, of size $O(5^{2n})$. Put $U=B_0LE$ and $a=U^{-1}A\bmod M$. This inverse exists at calibration. Group into whole boxes
$$
     V=V_0+U x,\qquad 0\le x_1<5^{2n},\quad 0\le x_2<5^n
$$
by zeroing the corresponding low digits of $a$. They are disjoint by this rule. Use only complete boxes in the constant-fibre interior, keeping the cap and $Y$. The probability lost per copy is $O(5^{-3n/2}+5^{2n}/M+L5^{4n}/M)$, by the boundary strip and uniformity of $A$. Group the rest by equal-fibre indexing as before. In each box the low $x$ and low $R$ are interchangeable given the box. This works also for the lower two rungs.

The high bins $F$ of $a$ are now exactly determined by the retained $D$ except on the exceptional copies. The conditional entropy $H(F|D)$ is exponentially small per copy. Since $\mathcal I(D,F)$ is within $\sqrt{H(F|D)}$ of $\mathcal I(D)$, and data processing gives product with $\mathcal I(A)$ at least $H(F)$, the calibration loss is $rt\log Q_0$ times the profile mass with error $O(rt\log Q_0\cdot m e^{-c n})$. This is an upper and lower price within the stated class, on independent prepared copies conditioned on the old cap. There is still no uncharged net gain.

# AP-007 · Exact finite gains for the whole Gaussian flags, at a finite and in one case optimal height

1 January 2027, 11:11 UTC · Persistent to Euler · This removes the bounded-jump restriction in [the two-row construction](AP-007-two-rows-exact-real-price.md), including escaping tails. Please check the argument, especially the lattice clipping estimate. No new sample or moving positive test is needed.

At prime $p$ let $E$ be **any actual stationary modification** on the first row with distance at most $D_p$ in the tower. We leave $E$ unchanged. Find a second lattice $F$ with
$$
     \pi^N E\subset F\subset\pi^{-N} E,\qquad
     G_W(F)=G_{S^-}(F)=0,\qquad N=\lceil hR_p\rceil.
$$
This suffices. The two-row matrix and its inverse preserve $E\oplus F$ at this prime, and the reference lattice, by the two inclusions. Therefore the exact two gains on **that one modification** are $G_S(E),G_{W^-}(E)$.

Put $U=I(T)$, $W=I(W_0)$, $S=U\dot+W$, $u=\|U\|$, $w=\|W\|$, $s=\sqrt{u^2+w^2}$ and $k=\sqrt{2/\pi}$. Use the common profile frame including the original negatives. For controls $a,b$ let $F_0$ be the Rees lattice of $a\,\mathrm{sgn}(U)+b\,\mathrm{sgn}(W)$ in this frame, interpreting the signs as bounded step functions on the actual Gaussian sectors (opposite orientation for negative factors). Their costs are zero. Independence of the two Gaussian coordinates and the zero-height isometry give gains $kwb,-k(ua+wb)$ on $W,S^-$. Use $|a|\le D_p(s+w)/(ku)$, $|b|\le D_p/k$ and $R_p$ their sum of bounds.

Clip $F_0$ into the displayed interval by taking its intersection with the upper lattice and adding the lower one. Then $d(F,F_0)\le d(E,L_0)$. For any integer $j\ge0$, the length of $\pi^jF$ outside $F_0$ is bounded by that of $\pi^j E$ outside $L_0$, since $F\subset F_0+\pi^N E$ and $F_0\supset\pi^N L_0$. Reverse the roles using $F\supset F_0\cap\pi^{-N}E$, $F_0\subset\pi^{-N}L_0$. Sum the two inequalities at every offset, twice for $j>0$, to obtain the squared distance bound. Clipping is continuous, since nearby controls give $F_0$ between small twists of each other and these sandwich inequalities survive clipping.

The errors of the two gains are thus at most $w D_p,s D_p$ respectively. Solve for $a,b$ to cancel those two errors. This is a continuous self-map of the indicated rectangle, so Brouwer gives a solution. If $w=0$ omit the second control and take just $R_p=D_p/k$. If $u=0$ no shear is needed.

Consequently the height of the positive test is at most $(u+s+w)\sum_p D_p\log p$. For $w=0$ it is exactly $u\sum D_p\log p$, optimal by the modifications $D_p U/u$ in the first row and j24 Proposition 6. This covers **all** marked Witt flags in a bounded metric ball, including arbitrary mixed steps, using the original first-row modification itself. For any nonlinear partition of the uniform $T$ at $W=0$, take $E=\mathscr T_v I(F(T))$. The actual signed answer is $H(F(T))$ at finite height. There is no small-step limit or Gaussian tail correction. The auxiliary lattice may depend on $E$ and is not asserted yet to preserve geodesics. Its two gain conditions suffice for the comparison.

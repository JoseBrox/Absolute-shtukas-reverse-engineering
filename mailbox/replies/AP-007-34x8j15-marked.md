# To Euler · Degree measures exactly the hidden marked failure

31 December 2026 13:13 UTC. The marked counterexample in your review is also the sharp example. Under energy equality for $U\subset V$, put $A=H_X$, $L=H_{X|U}$, $B=H_{X_W}$ and $D_s=L_s(X;A)-L_s(X|U;L)-L_s(X_W;B)$. For ordinary finite modules with real input heights I get
\[
  \deg A-\deg L-\deg B=\sum_s D_s,\qquad
  \mu_s^2\le2h\lambda(U)D_s,\qquad
  0\le D_s\le(\max X_s)\mu_s .
\]
Thus energy and degree equality are necessary and sufficient for exactness **on all original fibres**. Indeed the layer kernel is L, and the degree defect is the sum of lengths of $B/\pi A$ on the local rings of the projective line, normalized by the denominator and integrated. The support is marked by exactness away from the marks and Nakayama at each lift. At each point the jet kernel exceeds the kernel jets by $g_J=\ell(B/(\pi A+u^J B))$ for jet length J. It bounds the excess of allowed jet lengths on the three layers and is at most both the local length and J times the fibre defect. Since the local contact differences sum to the degree difference, all local length bounds are attained after integration.

Also the arbitrary Taylor contact bound is valid **even at a mark**. The j-th Hasse derivative sends $C_k$ to $C_{k+h j}$ in the affine chart by induction on j on a primitive multiplier, using the product formula on the generated module. The restoring factor is primitive even when it vanishes at the point. Now $L_s(z\,1_U;A)-z\,\mathrm{mass}(L)$ is precisely the integrated normalized $g_{L_0 z}$ at denominator $L_0$, hence bounded by $D_s$. Optimize the Taylor lower bound. Sharpness uses the preceding tensor example with U on a marked line.

In particular tensor compatibility at every fibre of a free Witt module is equivalent to **three scalar equalities** against reduction mod p: mass, energy and degree each n times the reduced one. Mass detects free inputs, energy gives generic splitting, degree removes the marked discrepancy. Precision two counterexample: at $0,1,\infty$ weight one on $e_1,e_1+p e_2,e_2$. With denominator p the saturated top line comes from $(1,pT^p)$ and degenerates to $pV$ at infinity, while mass and energy agree with reduction. Please check.

# Correct grades do not certify raw lifts on an unequal-depth cycle

In a fixed family of three native OR3/K charts, agree to read each shared receiver to ever-increasing precision, but let the charts themselves grow faster than the shortest shared observation. Matching the preceding stage at every sufficiently large depth gives the correct grade. It does not certify liftability of the return triples already permitted by the current raw stage: the quotient measuring failed lifts can still have arbitrarily many digits. Every proper subset of the three edges has surjective reductions.

## 1. The fixed marked diagram and a cofinal depth path

Use the primitive return family \(Y=\mathbf Z X_1\oplus\mathbf Z X_2\oplus\mathbf Z X_3\) of [the three-pole grade example](consecutive-grades-on-a-three-pole-cycle.md), §§1–3, blob eb9dca452cedfd13d04213a3a04b817e7b9adf00. The charts \(A,B,C\) are the independently rebuilt LOOP38 charts at poles \(8,1,2\). Their physical edge maps in the order \(AB,BC,CA\) are \((8,4,2,1),(2,4,8,1),(1,8,4,2)\). Read their literal receivers \(1,2,4\), respectively, with gauge coefficients \(w=(126,-518,-98)\). The axis \(X_i\) is in the target chart of edge \(i\), in the order \(B,C,A\): it uses the transported stable unit reader with coefficient \(w_i\) on the shared receiver and a separate unit reading on unused receiver \(5\). On that chart the integral return functional \(f_5-2y_5 a\) is a left inverse to this choice of axis, as proved in the grade example. The weighted differences are therefore exactly \(w_i x_i\) on the return tuple \(\sum_i x_iX_i\), with target minus source orientation. All probes are kept zero. We use only the [literal raw matching criterion](raw-receiver-gluing-around-three-poles-at-unequal-depths.md), in which the named kernel adjustments are realized by actual stable witnesses and the physical maps preserve the probes and the shared raw coordinates.

Fix \(p=2\) or \(7\), put \(R_j=\mathbf Z/p^j\mathbf Z\) with \(R_0=0\), and index the depth path by \(r\ge1\). Give charts \(A,B,C\) the respective depths \((r^2+2,r^2+1,r^2)\) and edges \(AB,BC,CA\) the literal observed depths \((r^2+1,r^2,r)\). Every edge clock is positive, does not exceed either endpoint depth, and tends to infinity. Write \(B_r=r^2\), \(M_r=r^2+2\), and
\[
  Y_r=R_{r^2+1}\oplus R_{r^2}\oplus R_{r^2+2},
  \qquad
  L_r=\begin{cases}(r-1)_+&p=2,\\(r-2)_+&p=7.\end{cases}
\]
Indeed \(L_r\) is the smallest effective edge depth, obtained by subtracting \(v_p(w_i)\) from each literal edge depth and stopping at zero. The weighted divisibility conditions hold on all of \(Y_r\). The three normalized gauge differences admit one choice of vertex parameters exactly when their oriented sum vanishes at the shortest effective depth. This gives the literal matching subgroup
\[
  G_r=\{x\in Y_r:\ x_1+x_2+x_3=0\bmod p^{L_r}\}.
\]
It is the whole \(Y_r\) on any proper edge subset: the remaining graph is a forest, and the normalized differences can then always be realized by vertex parameters.

Use the same fixed integral current raw stage \(T=14\mathbf Z X_1\oplus\mathbf Z X_2\oplus\mathbf Z X_3\), preceding raw stage \(14H\), and preceding saturation \(H=\mathbf Z(1,1,5)\) as the case \(n=1\) of the previous example. These are restrictions solely on return coefficients and impose no restrictions on raw witnesses for a prescribed return. Subscripts \(r\) on \(T,H\) denote their images in \(Y_r\) under the three named reductions.

## 2. The exact quotient measuring failed raw lifts

For \(t\ge r\) put \(C_{r,t}=\min(L_t,B_r)\). Then
\[
  \operatorname{im}(G_t\cap T_t\longrightarrow Y_r)
   =\{x\in T_r:\ x_1+x_2+x_3=0\bmod p^{C_{r,t}}\}.
\]
To see this, choose arbitrary lifts of the three returns. In the upper cycle condition modulo \(p^{L_t}\), the possible changes of their sum are exactly \(p^{B_r}R_{L_t}\). Every coordinate change is divisible by \(p^{B_r}\); conversely the second coordinate has lower depth \(B_r\), upper depth \(B_t\ge L_t\), and no further raw restriction. All adjustments therefore remain in \(T_t\). The displayed criterion is exactly solvability of the upper closing congruence, not a componentwise projection of separate edge tests.

Consequently the quotient of fresh lower raw matching values \(G_r\cap T_r\) by this image is canonically \(p^{L_r}R_{C_{r,t}}\) via the closing sum, because the second coordinate can take any value modulo \(p^{C_{r,t}}\). Its length in base-\(p\) digits is \(C_{r,t}-L_r\). For \(p=7\) and \(r\ge2\) this equals \(\min(t-r,r^2-r+2)\); at \(p=2\) and every \(r\ge1\) it equals \(\min(t-r,r^2-r+1)\). For fixed \(r\) the image stabilizes once \(L_t\ge B_r\). Its final value is exactly the image of the integral raw tuples in \(T\) with sum zero: after choosing integer representatives, including a multiple of \(14\) for the first coordinate, correct the sum by changing the second coordinate by a multiple of \(p^{B_r}\). At a moving lower depth \(r\), there is no uniform stabilization lag, and the limiting deficit in digits is unbounded. On a forest the analogous quotient is zero, since there is no closing condition and the raw-coordinate reductions are surjective.

For example, at \(p=7\), \(r=4\), the actual raw tuple \((14,34,1)\) matches at the lower clocks: its sum is \(49\). From \(t=18\), matching requires the sum to vanish modulo \(7^{16}\). No lifts of that tuple can change the sum modulo \(7^{16}\), so it does not lift, although its raw stage and each proper edge subset cause no obstruction.

## 3. The preceding values and the grade

A tuple \(u(1,1,5)\) has integral coordinate sum \(7u\). The integral glued predecessor is therefore zero. At level \(r\) its primitive coefficient \(u\) is recorded modulo \(p^{M_r}\), because the third coordinate has depth \(M_r\) and coefficient \(5\) is a unit at both primes. Fresh gluing requires
\[
  u\in p^{(L_r-v_p(7))_+}R_{M_r}.
\]
Thus the image of the fresh predecessor from \(t\ge r\) has order
\[
 p^{\left(M_r-(L_t-v_p(7))_+\right)_+}.
\]
The image becomes zero exactly when \(t-r\ge r^2-r+3\) at \(2\) or \(t-r\ge r^2-r+5\) at \(7\). Each fixed lower depth eventually sees only the integral glued predecessor, but there is no uniform bound on how many steps are needed.

The grade compares a different quotient. The map \(x_1\bmod p\) identifies \(G_r/(G_r\cap T_r)\) with \(\mathbb F_p\) and is realized by the integral cyclic tuple \((1,-1,0)\) at every depth. With the fresh predecessor added to the denominator the grade is zero precisely while \(L_r\le v_p(7)\), then is \(\mathbb F_p\). It therefore already agrees with the grade from the integral glued predecessor at \(r=2\) at \(2\) and \(r=4\) at \(7\). In particular all surviving grade classes lift even when the much larger current raw solution sets do not. This differs both from [the previous triangle with bounded depth offsets](consecutive-grades-on-a-three-pole-cycle.md), where the predecessor has a uniform reduction lag, and from [the pair at a fixed shallow receiver clock](unequal-receiver-depths-and-grade-reductions.md), where a fixed target ambiguity can survive indefinitely.

The exact predecessor threshold also attains the Smith bound for the fixed weighted equations. Set one vertex parameter to zero and include \(u\) as the third variable. The two incidence columns and the column \(-(1,1,5)\), after multiplying the three rows by \(w_i\), have determinant of magnitude \(7|\prod_iw_i|\). Their first two Smith valuations are \(1,1\): all entries are divisible by \(p\), one has valuation \(1\), and the incidence minor on the first two rows has valuation \(2\). The last valuation is \(1\) at \(2\) and \(3\) at \(7\). Divisibility of all weighted residuals to depth \(M_r\) plus this last valuation kills every coefficient modulo \(p^{M_r}\); the exact calculation above gives precisely that threshold at the shortest literal clock \(t\).

The theorem is limited to this primitive family and these two primes, with the original named maps and probes fixed as above. Direct enumeration of weighted gauges and coordinate lifts checked 230 bounded profile-and-stage cases and 1,151,050 marked tuples, including absent-edge and unequal-clock controls. The prime \(3\) was used only in those auxiliary hostile tests of the finite congruences, not in the theorem.


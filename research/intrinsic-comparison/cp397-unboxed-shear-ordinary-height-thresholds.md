# G3120: the literal packed shear has a strict ordinary-height gap

This sharpens the ordinary-height bracket for the actual unboxed shear in [G3000](cp397-moving-cap-exact-source-pairing.md), not for a reselected source law. The least box still uniquely realizes height zero in the exact right class. In ordinary height, the prior midpoint lower bound is not sharp when the shear exponent is positive. We give stronger lower bounds, the exact complete-integer entropy, an exact ordinary minimum for \(m\ge2H\), and an asymptotically sharp comparison at \(m=H\). No exact ordinary minimum at every intermediate exponent is claimed.

## Original actor and exact integer law

Fix one of the tested odd primes \(p\in\{7,11,19,23\}\), \(H\ge1\), integer \(m\ge0\), and the original phase-fixed independent ordered factors. In the actual old notation, \(X\) uses \(2H\) **balanced** base-\(p\) digits and \(K\) uses \(2H\) ordinary digits, and \(Y_m=X+p^mK\), before boxing. Write
\[
  W=\log p,\qquad N=H W,\qquad y_m=\zeta_b(Y_m),\qquad
  v_m=\mathcal I(Y_m\bmod p^H).
\]
Here \(b\) is the original unit weight on the first \(H\) digits of one fixed rational period, as in G3000. That result gives the norm squares \(N,N\), generic orthogonality and exact right equivalence \(y_m\sim v_m\). It does not derive right equivalence merely from the named contact \(\min(m,H)W\).

Put \(P=p^{2H}\) and \(q=p^m\). If \(m\le2H\), translating \(X\) by its fixed center and splitting at \(m\) represents \(Y_m\) by independent \(X_0\) uniform on \(q\) values and a sum of two independent uniform intervals of lengths \(B=P/q\) and \(P\). The latter convolution has two ramps with counts \(1,\ldots,B-1\) and a plateau with count \(B\), repeated \(P-B+1\) times. Thus the literal complete-integer entropy is
\[
 E_m=(2H+m)W+\frac{2}{PB}\sum_{j=1}^{B-1} j\log(B/j).
\]
The correction is in \([0,1/(2q))\) for \(B>1\), by the concave trapezoid estimate for \(x\log(1/x)\) on \([0,1]\), and is zero for \(B=1\). If \(m\ge2H\) the intervals translated by \(p^mK\) are disjoint, so the complete integer is uniformly supported on \(P^2\) values and \(E_m=4N\). This need not be a contiguous interval. The deepest uniform residue is \(2H+m\) for \(m\le2H\), and \(2H\) for \(m>2H\). Indeed for the first case \(K+\text{high block}\) is uniform mod \(P\) and independent of the low block; at the next depth there are fewer than \(p^{2H+m+1}\) actual values. In the second case the next digit still sees only \(X\).

Let \(\mathcal F\) denote the ordinary source height-zero cone and \(R_m=d(y_m,\mathcal F)\). The already established information-ray construction now yields the explicit upper bound
\[
  R_m^2\le N-N^2/E_m.
\]
It uses the actual \((N/E_m)\mathcal I(Y_m)\) and the [source absorption inequality](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L268-L289). When the literal output is uniform this also gives the exact inner product with that information point, hence the best point along that positive ray. It does not optimize the whole free cone.

## A stronger lower bound on the same actor

Set \(r=\min(m,H)\). Then
\[
  R_m^2\ \ge\ N/2+(rW)^2/(8N).
\]
In particular the midpoint of \(y_m\) and its exact right proxy is not ordinary height zero for any \(m>0\). For \(m\ge H\) the recursive argument below strengthens this to
\[
  R_m^2\ \ge\ 5N/8+\frac{\min(m-H,H)^2 W^2}{32N},
\]
so the lower bound is \(21N/32\) for \(m\ge2H\), against the actual upper \(3N/4\).

For the first bound, split \(X=C+p^r X'\) in the original **balanced** digits; \(C\) is independent of \(X',K\). Put \(Z=X'+p^{m-r}K\), \(z=\zeta_b(Z)\), \(c=\mathcal I(C)\), \(a=\mathcal I(Z\bmod p^{H-r})\), and \(u=\mathcal I(Z\bmod p^H)\). At \(r=0\) interpret the zero-digit information point as zero. Decoding the balanced low block makes \(v_m=c\mathbin{\dot+}a\) exactly. Apply the [full-norm absorption rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L105-L160) **directly beside** \(v_m=\mathcal I(C,Z\bmod p^{H-r})\), not by reassociating overlapping cones. The added \(C\) is readable from the actual low cap, and \(v_m\) absorbs it at unit weights. Also \(z\perp v_m\), by splitting off the actual independent high \(K\) digits (with \(C\) already independent). Nonzero scalar invariance reduces the high term to \(z\), so \(y_m\mathbin{\dot+}v_m=z\mathbin{\dot+}v_m\). Now \(c\) is genuinely independent of \((X',K)\), and only **this** split regroups the midpoint to \(((z\mathbin{\dot+}a)\mathbin{\dot+}c)/2\). Its conditional projection onto the actual pair \((X',K)\) is
\[
     M'=(z\mathbin{\dot+}a)/2 .
\]
This uses the independence of \(C\) from that pair and the [independent projection rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/EntropyCone.lean#L276-L302).

The actual upper part of \(K\) makes \(z\) orthogonal to its \(H\)-digit box \(u\) and to both independent sub-boxes in its split \(u=a\mathbin{\dot+}u_{\rm tail}\). Indeed cut \(K\) at \(\max(H-(m-r),0)\); at least \(H\) independent digits remain. Then \(z,u_{\rm tail}\) split \(a\); multiplying out the foregoing split identity gives
\[
  \langle M',z\rangle=N/2,\qquad
  \langle M',u\rangle=(H-r)W/2 .
\]
The original period bound applies on this uniform \(H\)-digit right box. Since \(z\sim u\), the ordinary height-zero excess inequality from G3000 puts every free point in the halfspace \(\langle\cdot,z\rangle-\langle\cdot,u\rangle\le0\). This functional is \(\sqrt{2N}\)-Lipschitz. Its value \(rW/2\) at \(M'\) gives the displayed squared lower contribution \((rW)^2/(8N)\). Conditional projection does not increase ordinary height or distances. For every free \(\xi\), the same excess inequality with \(v_m\) says \(d(\xi,v_m)\le d(\xi,y_m)\); the CAT(0) midpoint inequality therefore contributes the other \(N/2\).

When \(m\ge H\) the first projection is just \(z/2\). Consequently
\[
     R_m^2\ge N/2+\tfrac14 d(z,\mathcal F)^2 .
\]
The remaining actual input is \(Z=X_H+p^{m-H}K\), with \(X_H\) exactly the balanced \(H\)-digit high block. For \(H\le m<2H\) the preceding \(r\)-split works on it with \(r=m-H\), since the unshifted \(K\) at the remaining step has \(2H\) digits. For \(m\ge2H\) absorb its entire low \(X_H\) box; its midpoint projects to \(\zeta_b(K)/2\), using nonzero scalar invariance on the now pure scaled \(K\) (do **not** substitute a box of the nonuniform residue of the scaled integer). The actual uniform \(2H\)-digit \(K\) has free radius \(\sqrt{N/2}\) by the original lower bound and its uniform information half. Thus \(d(z,\mathcal F)^2\ge5N/8\) there, giving \(21N/32\) after the first projection. The block argument below sharpens this last region further.

## The stronger leading bound below the one-block threshold

For \(0<m<H\), a different same-sample estimate gives
\[
   R_m\ge \sqrt{N/2+mW/8}-2\sqrt{\log 2}.
\]
It can be numerically weaker at small format, but its leading improvement is linear in \(m/H\), not quadratic. Split the actual balanced \(X\) at \(H\) and ordinary \(K\) at \(H-m\). Write \(C=\operatorname{balanced}(Y_m\bmod p^H)\), \(Z=X_H+K_H\). Then \(C\) is uniform and independent of both high blocks, and the actual \(Y_m=C+p^H(Z+\epsilon)\), with a single ordinary carry \(\epsilon\in\{0,1\}\). The proxy \(Y^\circ=C+p^H Z\) uses the **same** sample and same low box. By the [entropy metric bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L150-L161) its digit point is within \(2\sqrt{\log2}\) of the real charged point. It is not a replacement of the actual input in the theorem.

The midpoint of the proxy and its right box projects onto the two actual high blocks as \(\zeta_b(Z)/2\). Let \(z_m\) be the actual **first** \(m\)-digit subprofile of \(\zeta_b(Z)\), and let \(u_m=\mathcal I(Z\bmod p^m)\). The high \(K_H\) has \(H+m\) independent digits; after cutting at \(m\), \(H\) independent high digits remain. Thus both \(\zeta_b(Z)\) and \(z_m\) are generically orthogonal to \(u_m\), while \(\langle\zeta_b(Z),z_m\rangle=mW\) by the same-actor full-norm profile formula. With \(z_m\sim u_m\) the ordinary-free supporting functional has value \(mW/2\) at the projected midpoint and Lipschitz constant \(\sqrt{2mW}\). Apply the same nonexpansive projection and CAT(0) lower bound, then the actual carry error. The **literal** non-free midpoint conclusion for each \(m>0\) comes from §2, independent of this proxy estimate.

The carry can instead be charged just in the midpoint comparison, which is sharper at finite format. Its actual one probability is
\(\eta_c=(p^{H-m}-1)/(2p^{H-m})\), since a uniform balanced low \(X\) wraps with probability equal to its upper shift divided by \(p^H\). The two midpoints share \(v_m\); their distance is at most \(\sqrt{h_{\rm bin}(\eta_c)}\). Thus directly
\[
 R_m^2\ge N/2+\big[\sqrt{mW/8}-\sqrt{h_{\rm bin}(\eta_c)}\big]_+^2 .
\]
For \(H\le m<2H\), the same estimate on the actual first residual \(Z\), with parameter \(m-H\), gives
\[
 R_m^2\ge 5N/8+\tfrac14
   \big[\sqrt{(m-H)W/8}
        -\sqrt{h_{\rm bin}((p^{2H-m}-1)/(2p^{2H-m}))}\big]_+^2 .
\]
When \(m=H\) the bracket contribution is simply zero rather than an application of the small-positive-shift argument. These bounds complement the no-carry bounds of §2; use the larger one.

## Exact global threshold at and beyond two shift blocks

For \(m\ge2H\), the actual answer is
\[
 R_m^2=3N/4,
\]
with unique ordinary height-zero minimizer \(\mathcal I(X,K)/4\). The point is not asserted to stay in the exact right class.

Use the actual independent \(H\)-digit blocks \(A=X_L,B=X_H,K_0,K_1\) and define
\[
  f_1=\mathcal I(A),\quad f_2=\mathcal I(A,B),\quad
  f_3=\mathcal I(A,B,K_0),\quad f_4=\mathcal I(X,K).
\]
Absorbing the indicated known low blocks gives
\[
 y_m\mathbin{\dot+}f_1=z_1\mathbin{\dot+}f_1,\qquad
 y_m\mathbin{\dot+}f_2=\zeta_b(K)\mathbin{\dot+}f_2,\qquad
 y_m\mathbin{\dot+}f_3=\mathcal I(K_1)\mathbin{\dot+}f_3=f_4 ,
\]
where \(z_1=\zeta_b(X_H+p^{m-H}K)\). Here \(z_1\sim\mathcal I(B)\), \(\zeta_b(K)\sim\mathcal I(K_0)\), and the corresponding left-known blocks are independent. The local pairing between those known blocks and the right boxes is exactly zero in both directions. The [exact addition rule for the right class](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L263-L273) therefore gives
\[
 y_m\sim f_1,\qquad y_m\mathbin{\dot+}f_1\sim f_2,\qquad
 y_m\mathbin{\dot+}f_2\sim f_3 .
\]
This is an actual sequence on these literal blocks, not an assertion that right equivalence is stable under every addition.

For an arbitrary ordinary height-zero \(\xi\), put \(t=\langle\xi,y_m\rangle\). Each \(f_j\) has height zero, so the G3000 excess inequality gives equality of the local test and inner product against \(f_j\). The displayed right equivalences and generic superadditivity give successively
\[
 t\le\langle\xi,f_1\rangle,\qquad
 t+\langle\xi,f_j\rangle\le\langle\xi,f_{j+1}\rangle\quad(1\le j<4).
\]
Therefore \(4t\le\langle\xi,f_4\rangle\). Completing the square using \(\|f_4\|^2=4N\) yields \(d(y_m,\xi)^2\ge3N/4\). The exact uniform-input information identity gives \(\langle y_m,f_4\rangle=N\); \(f_4/4\) is free and attains equality. Equality in the square or uniqueness of the nearest point to the free convex cone gives uniqueness.

The same argument for a uniform integer section consisting of \(k\) independent complete \(H\)-digit blocks, each balanced or ordinary, gives exact squared radius \((1-1/k)N\): absorb the first \(j\) known blocks for \(j<k\), use the right class of the next \(H\)-digit block, and at the last step the remaining block's actual digit point equals its information point. Ordinary scaling of the information of all \(k\) blocks by \(1/k\) attains. This does not assume a fractional block is interchangeable with a complete one.

The exact block case also gives a quantitative ordinary height envelope on its initial range. Denote the free radius by \(R_*=\sqrt{(1-1/k)N}\). For each **defining height witness** \((\xi,c_0)\), redo the chain with the G3000 divisor bound, so each of the \(k-1\) right-test steps has error at most \(c_0/W\). The last step is the actual cone-sum identity. Thus
\[
  k\langle\xi,y\rangle\le\langle\xi,f_k\rangle+(k-1)c_0/W.
\]
The inner difference against \(y\) and \(f_k/k\) has Lipschitz constant \(R_*\) and value \(R_*^2\) at \(y\). It follows that \(c_0+\Lambda_*d(\xi,y)\ge NW\), with \(\Lambda_*=(k/(k-1))W R_*\). Since \(c_0\ge0\), rescaling this inequality down to \(0\le\Lambda\le\Lambda_*\) and taking the defining infimum gives the lower bound \(H_\Lambda(y)\ge\Lambda R_*\). The free point \(f_k/k\) gives the opposite inequality by Lipschitz continuity, so here \(H_\Lambda(y)=\Lambda R_*\). No defining cost-zero step pair is assumed. In particular any ordinary near-height estimate obeys the sharp-at-zero tradeoff \(D_{\mathrm{height}}+\Lambda_*R\ge NW\) on the literal \(m\ge2H\) actor, with \(k=4\).

There is an exact **same-sample** rounding useful at \(m=H\). In the entropy decomposition of §1 replace \(T=K+X_1\) by \(\operatorname{least}(T\bmod P)\), keeping the balanced low block \(X_0\); this gives a deterministic rounded \(Y^\flat\) uniform on a length-\(Pq\) section with the same right box. The two wrap tails each have probability \((B^2-1)/(8PB)\), by summing \(1+\cdots+(B-1)/2\). If \(\eta\) is their total, the entropy of \(Y-Y^\flat\) is \(h_{\rm bin}(\eta)+\eta\log2\), where \(h_{\rm bin}\) is binary entropy, and \(\eta\le1/(4q)\). The actual digit distance is bounded by twice its square root. For \(m=H\), \(Y^\flat\) is exactly a three-block uniform section (first block balanced, next two ordinary). Therefore the actual \(R_H\) is within \(2\sqrt{h_{\rm bin}(\eta)+\eta\log2}\) of \(\sqrt{2N/3}\). This is an exponentially accurate distance comparison for that exponent, not equality for the nonuniform \(Y_H\).

## One common information point can conceal many distinct generic actors

For fixed original \(X,K\) and any \(m\ne m'\), the two-row integer coefficient matrix sending \((X,K)\) to \((Y_m,Y_{m'})\) has nonzero determinant. The [joint full-norm linear rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L164-L168) and its separate-coordinate rule therefore give exactly zero generic cross and distance \(\sqrt{2N}\) between the two digit points. For \(m,m'\ge H\) they have the same right class, and for \(m,m'\ge2H\) the **complete integer information points themselves** coincide: each is exactly the information of the full original pair \((X,K)\). Thus even displaying the common information point and the exact right class does not identify which generic digit point one has. The original signed ordered tape with \(m\) does distinguish them. Three or more such rows do not form a joint full-norm product merely because the pairs are orthogonal.

All statements concern the ordinary source cone on the original finite sample. No global optimum is asserted away from the proved bounds, no defining cost-zero step witness is inferred, and none of these fixed-stage height estimates supplies an unchanged cofinal raw cap or an inherited native height. Independent source and arithmetic audits; no Lean rebuild.

# Support survival in the original first-row group

In the two [compensated crossed-aperture readings](supporting-windows-for-compensated-crossed-apertures.md), projection onto the **first** left coefficient in every slot retains nearly full rank at the original full-array supporting thresholds. At \(2\) and \(7\) this projection has negligible ordinary loss at the usual depth. At \(3\) the original right section imposes a nonzero depth profile, even though generic rank is retained. The result contrasts with [support collapse in the original second-row group](support-collapse-in-the-original-second-row-group.md), and uses no newly optimized projected thresholds.

## 1. Original left pairs with a score surplus

Keep the original cyclic array and its actual separate unpadded supporting windows from the fixed-right compensated pair. Only the two original score tests are imposed; there is no additional word-frequency requirement. The projection in one slot is the original coordinate map \(\pi_1=\mathrm{id}_{\mathbb Q^3}\otimes e_1^*\). In \(N\) slots it keeps the original row group of full target rank \(M=3^N\). Write \(L_{N,s}=\pi_1^{\otimes N}I_{N,s}\) for the actual projected image of reading \(s\). Use its original two uncentered supporting thresholds \(N(\alpha_R-\eta_N)\), \(N(\alpha_{L,s}-\eta_N)\), with the usual tolerance \(\eta_N\to0\), \(\eta_N\ge2N^{-1/8}\).

For each actual positive right source retain its original right label and support. Its left companion has upper and central apertures \(A,V\), with original center \(c=A-U\). After projection the left coefficients are \((1,0,1,1)\). Use labels 1 and 3 only, on their literal opposite-frame domains
\[
 P_{(A+V)/2}=\{S_1\ge -(A+V)/2\},\qquad
 R_{(A+V)/2}=\{S_3\ge (A+V)/2\}.
\]
These are complementary primitive cuts at every ordinary depth and are contained in the respective original strict domains, since \(V<(A+V)/2<A\). Their projected coefficients are both 1. The two domains select the larger of the two original offers \(S_1+A+c\) and \(S_3-V+c\), in the \(S_1,S_3\) opposite frame. Hence their score law is
\[
 c+\frac{A-V}{2}+\left|S+\frac{A+V}{2}\right|,
 \qquad S\sim N(0,\sigma^2).
\]
Writing \(g(x)=\mathbb E|S+x|\), the full normalized companion mean is \(c+\tfrac12(g(A)+g(V))\). Since \(g\) is nondecreasing on the positive half-line and 1-Lipschitz, the selected projected mean is larger by at least \((A-V)/4\). The normal bounds \(A>19\sigma/20\) and \(V<\sigma/2\) from the second-row calculation give a surplus greater than \(9\sigma/80\) on every original right name.

In each right name first sum those original two left domains, which project to the full primitive left carrier. Then apply the original strict right section, using the original bottom \(R_3\) graph for minus labels 1 and 2, and \(Q_3\) for the third. The resulting section is generically an isomorphism. Its uncut ordinary raw image in \(N\) slots, denoted \(S_N\), is the original strict right tensor image with full primitive left factor, and is the same in both readings.

Now apply **both actual full-array score tests** to every original word in this section. The rank-weighted right score mean is the original \(\alpha_R\), because the two weighted positive truncated scores in each right pair add to \(\mathbb E|S_R+t_j|\). The rank-weighted left mean has the fixed surplus just proved over \(\alpha_{L,s}\). Both score marginals have exponential moments and the disjoint-slot input laws are independent. The true cut section \(T_s\subset L_{N,s}\) therefore loses at most
\[
 D_s=O\!\left(M e^{-c_1N\eta_N^2}\right)
\]
source rank; the fixed-surplus left error is \(O(M e^{-c_2N})\). The restrictions are primitive in the original source, before the generically injective strict map. Thus \(S_N/T_s\) is a primitive free quotient of rank at most \(D_s\), and the actual image has rank \(M-O(M e^{-c_1N\eta_N^2})\). The common section \(T_s\cap T_t\) also loses at most \(D_s+D_t\) rank inside \(S_N\), by imposing its two retained generic output constraints there.

## 2. Ambient caps and the right clock at \(3\)

For an ordinary image \(L\) write
\[
 C_{p,h}(L)=hM-\operatorname{len}_{p,h}(L)
\]
for the missing length in the **full original projected target**. The four original strict right triples have determinants \(-1,3,3,1\). On the bottom, an integral target shear clears the earlier spill from the first two graph sources and leaves the unit bottom diagonal. Thus at \(3\) there is one exponent 1 on each physical unit of \(H_{12}\oplus H_{23}\), of rank \(a_{t_3}-a_{t_1}=1/6\); all other exponents vanish. On these two triples this follows also from the signed determinants of magnitude 3. The projected left pairs add no exponents. The right unit of coefficient rank is 3, so the exact strict tensor caps are
\[
 C_{p,h}(S_N)=0\quad(p\ne3),\qquad
 C_{3,h}(S_N)=M\,\mathbb E\min(h,B_N),
       \qquad B_N\sim{\rm Bin}(N,1/18).                         \tag{1}
\]
This is a formula for the raw strict section. The actual ambient cap is bounded above by (1) plus \(hD_s\), or plus \(h(D_s+D_t)\) for the ordinary meet of two actual projected images. In particular at every fixed \(p\ne3\), including 2 and 7, the cap is negligible at the usual depth \(h_N=\lceil N^{5/4}\rceil\). This estimate does not assert exact full generation at a fixed \(N\).

### The actual lower bound at \(3\)

Drop the left threshold to obtain a containing image for \(L_{N,s}\). This is the original right-only admitted image tensored with the full left carrier: each right word can be paired with the original left label 1 in every slot, which has projected coefficient 1 on the unrestricted left carrier. Its right threshold is still \(N(\alpha_R-\eta_N)\).

In the original right names bump \(X\) to \(X^+=\max(X,0)\), leaving the one-slot generic **output** flag unchanged. Above zero the contributing sources are unchanged, and at and below zero the original strict right section fills. The normalized output law thus has mean \(\alpha_R\) and finite exponential moments. For fixed \(\xi>0\), the bumped tensor output above \(N(\alpha_R+\xi)\) has rank \(O(M e^{-c_\xi N})\). Use the disjoint output convolution on the original one-frame grids; the input atoms at zero are retained when making the grids. The one-slot output law is exactly the original continuous strict right law.

At prime 3, widen the original strict right sources to \(X\ge-\delta\) for fixed small \(\delta>0\), and denote their one-slot ordinary raw image by \(R_\delta\). It contains the strict right image and hence \(3\) times the full right target. Its elementary exponents are 0 and 1, with exponent-1 mass \(\mu_\delta\) divided by the right rank unit 3. At depth one, the extra primitive source strips under this widening have total rank \(O(\delta/\sigma)\). Therefore
\[
               1/18-O(\delta/\sigma)\le\mu_\delta\le1/18 .
\]
The widened tensor image \(R_{\delta,N}\), extended by the full left carrier, has clock \({\rm Bin}(N,\mu_\delta)\).

Call a slot bad if its original \(X<-\delta\), and put \(k_N=\lceil N(\eta_N+\xi)/\delta\rceil\). Any piece of a word that passes the true right threshold and has more than \(k_N\) bad slots lies in the single bumped upper output tail above. Its aggregate image has ordinary length \(O(hM e^{-c_\xi N})\). These classifications take place on the word's original input before applying its coefficient column. For the other pieces, multiply by \(3^{k_N}\) to put their image in \(R_{\delta,N}\): each of the at most \(k_N\) bad slots costs at most one 3, and the factors in the other slots are already in the widened original sources. The replacement uses the disjoint primitive source product rule, one slot at a time.

Consequently the good ordinary image is in the colon subgroup \((R_{\delta,N}:3^{k_N})\), before reduction. Equivalently, test the inclusion at depth \(h+k_N\) before reading the length at \(h\). Its exact clock is \(({\rm Bin}(N,\mu_\delta)-k_N)_+\). The actual image therefore satisfies
\[
 C_{3,h}(L_{N,s})\ \ge\
 M\,\mathbb E\min\!\left(h,({\rm Bin}(N,\mu_\delta)-k_N)_+\right)
       -O(hM e^{-c_\xi N}).                                      \tag{2}
\]
The same lower bound applies to the actual ordinary meet by containment. This argument neither asserts that the actual image equals the strict image nor solves a new congruence after reduction.

In particular, for any fixed \(0<\epsilon<1/18\), choose \(\delta\) small and then \(\xi/\delta\) small. Binomial concentration in (2) gives
\[
  \operatorname{len}_{3,h}(L_{N,s})=O(hM e^{-c_\epsilon N})
   \qquad\text{for all }1\le h\le(1/18-\epsilon)N .
\]
Indeed on that range the probability that the colon clock is less than \(h\) is exponentially small. This is a genuine subcritical loss despite near-full generic rank. If \(h/N\to\lambda\in[0,\infty)\), then (1), (2), and binomial concentration give
\[
      \frac{C_{3,h}(L_{N,s})}{NM}\longrightarrow
               \min(\lambda,1/18).
\]
For the lower bound first take \(N\to\infty\), then let \(\xi/\delta\to0\) and \(\delta\to0\); the upper bound uses the admitted strict truncation. For \(h_N=\lceil N^{5/4}\rceil\), (1) is uncapped and the same bounds give \(C_{3,h_N}/(NM)\to1/18\). These depth conclusions apply to either endpoint and their ordinary meet.

## 3. Intrinsic comparison and scope

The ambient penalty at \(3\) is not an intrinsic loss between the two readings. At \(h_N\) the ordinary length of either endpoint differs from that of the common \(S_N\) by \(o(NM)\), and \(T_s\) lies in both that endpoint and \(S_N\) with length loss at most \(h_N D_s\) in \(S_N\). Thus the outside image of \(L_{N,s}\) in the quotient by \(S_N\) costs \(o(NM)\). This modular estimate also reads that ordinary outside quotient: \(S_N\) contains \(3^N\) times the full target at 3 and is full at every other prime, and \(h_N>N\). First intersect \(L_{N,s}\) with \(S_N\) at this outside cost, then with \(T_t\subset L_{N,t}\) at cost at most \(h_ND_t\) from the primitive deletion quotient. It follows that
\[
 C_{p,h_N}(L_{N,s},\,L_{N,s}\cap L_{N,t})=o(NM)
\]
at every fixed prime, where this last cap uses the axes of the actual endpoint \(L_{N,s}\). No intersection/reduction interchange is assumed.

The first-row unit pairs thus preserve generic support at the original thresholds, unlike the second-row group. The nonzero ambient depth profile at 3 comes from the original right section. These comparisons concern the actual separately generated images in one fixed original row group. They do not retune either endpoint threshold, assert exact equality with the strict binomial caps at finite \(N\), or assemble a Gram bound over groups.

[An exact finite right-section check](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/first-row-right-depth) verifies the signed right Smith factors, two-slot depths, and a literal residue outside the strict image in the finite graph model. It does not simulate actual Gaussian admission.

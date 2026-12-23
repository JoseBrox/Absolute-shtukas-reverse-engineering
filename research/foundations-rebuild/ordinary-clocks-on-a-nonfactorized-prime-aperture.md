# Ordinary clocks on a nonfactorized prime aperture

On one fixed original cyclic array, three independent right marks can move while the three full ordinary prime means stay constant. The own strict law at 3 nevertheless changes: its exponents take values 0, 1 and 2, and are not an independent sum of a right and a left exponent. Ordinary source envelopes give an arity-independent upper comparison for the true unpadded supporting windows. A separate two-reading calculation gives exact finite and square-root effects for **strict** images only.

## 1. Three moving original marks and the compensating profiles

Keep the [six cyclic right columns](three-companion-apertures-on-the-cyclic-rectangular-orbit.md#1-literal-primitive-sources-and-their-ordered-target). The plus columns are \((1,2,0)^t,(1,1,1)^t,(1,0,3)^t\), and the minus columns are \(e_1,e_2,e_3\). On each right name \(r\), the four left columns are \(e_1,e_2,e_1+e_2,e_1+q_re_2\). Fix
\[
              q=(2,3,7,2,3,7)
\]
in order \(1+,1-,2+,2-,3+,3-\), throughout all readings. No original column is chosen differently at different primes.

Let \(b=1/48000\), independently take \(x,u,z\in[-b,b]\), and set
\[
\begin{gathered}
 (a_1,a_2,a_3)=(2/3+x,3/4+u,5/6+z),\\
 (\alpha_1,\alpha_2,\alpha_3)=(408,404,400)/480.
\end{gathered}
\]
These are right and upper left **quantile masses**, respectively. Write \(t_j,A_j\) for the corresponding physical levels at common normal scale \(\sigma\), and \(V_j\) for the physical central left levels of masses \(v_j\). Write \(c_j=A_j-A_3\). The right scores are \(S_1+t_j\) on plus, \(S_3-t_j\) on minus 1 and 2, and the original \(S_2-t_3\) on minus 3. Both original right names of a pair use the same left apertures and the original uncentered left list
\[
         (S_1+A_j+c_j,\ S_2-A_3,\ S_3-V_j+c_j,\ S_1+V_j+c_j).
\]
The right strict cutoff is zero and the left strict cutoff is that pair's \(c_j\).

Put \(v_j=2/3+h_j\), using the unique solution of
\[
\begin{gathered}
 W h=(-\tfrac23(x-u),\ \tfrac83(x-z),\ -\tfrac23(u-z))^t,\\
 W=\begin{pmatrix}
 a_1&1-a_2&0\\ 1-a_1&0&a_3\\ 0&a_2&1-a_3
 \end{pmatrix}.
\end{gathered}
\]
Here \(-\det W=a_1a_2a_3+(1-a_1)(1-a_2)(1-a_3)>1/8\); each cofactor has absolute value at most one. Hence \(\|W^{-1}\|_\infty\le24\), \(\|h\|_\infty\le128b\). Comparing two equations at sup-distance at most \(w\) gives \(\|\Delta W\|_\infty\le2w\), and the right side changes by at most \(16w/3\), so
\[
                          \|\Delta v\|_\infty
                 \le24(16/3+256b)w<129w .
\]
There are three genuinely independent parameters: the three true plus masses of the original right names recover \(x,u,z\) individually.

For the supporting calculation, \(0<V_j/\sigma<1/2\), since \(2/3+128b<\Phi(1/2)\); the central inverse-normal slope is at most \((8/7)\sqrt{2\pi}\). The slope on the other quantiles here is less than 6 (their physical levels are below \(6\sigma/5\)). In particular, for \(i<j\),
\[
\begin{aligned}
 |V_i-V_j|&\le \sigma\sqrt{2\pi}(8/7)256b
           < \sigma\sqrt{2\pi}/120\le A_i-A_j,\\
 2(A_1-A_3)&<(17/240)\sigma\sqrt{2\pi},\\
 \min(t_2-t_1,t_3-t_2)&\ge(1/12-2b)\sigma\sqrt{2\pi}.
\end{aligned}
\]
The four downward companion shifts \(2\Delta c,0,\Delta c-\Delta V,\Delta c+\Delta V\) therefore lie between zero and \(2\Delta c\). The [original right transfer table](three-companion-apertures-on-the-cyclic-rectangular-orbit.md#2-score-transfer-and-actual-supporting-profile) uses every reading's own right bands and bottom graph. On each downhill arrow its threshold bound for a negative input threshold \(s\) is \(\max(0,s+t_j-t_i)\); on other arrows it needs only a nonnegative receiver. Since \(17/240<0.9(1/12-2b)\), the right bump with \(\gamma=1/10\) pays the original downward delays near the two positive unit scales. The left bump is to each own scaled \(c_j\). At the terminal graph the transfer is read on the original paths, not on receiving coordinates. The generic left flag is unchanged by varying a nonzero \(q_r\) in its coefficient list: the original \(S_1\) cut of label 4 is inside label 1 at each common threshold, so subtract label 1 and invert \(q_r\) **generically**. The ordinary \(q_r\) marks are not discarded.

For arbitrary shifts of all 24 original label scores bounded by \(\epsilon\), the two bumps absorb sources below the right mark by \(2\epsilon/\gamma\) or below their own left center by \(2\epsilon\). All remaining off-section contributions are in the summed image \(E\) of 48 named rectangles, of rank \(O(\epsilon)\) by the original densities and primitive products. If \(F_\beta,G_\beta\) are the shifted strict and full generic flags, respectively, the [original perturbation argument](supporting-windows-with-a-moving-right-aperture.md#2-positive-transfer-and-genuine-joint-supporting-derivatives) gives
\[
             F_\beta(s)\subset G_\beta(s)
               \subset (F_\beta(s)+E)\cap F_\beta(s-2\epsilon).
\]
By modularity the excess rank is at most the difference of the two intersections of \(E\) with the displayed shifted strict flags; its integral is at most \(2\epsilon r(E)\). The strict integral is affine in the nearby positive scales and independent label shifts on the original strict domains. This proves that the true full supporting profile and means are
\[
\begin{gathered}
 d_{j,+}^R=a_j,\qquad d_{j,-}^R=1-a_j,\qquad
 \rho_{ri}=\tfrac{d_r^R}{6}(\alpha_j,1-\alpha_j,1-v_j,v_j)_i,\\
 \alpha_R=\tfrac13\sum_j\mathbb E|S_R+t_j|,\\
 \alpha_L=\tfrac13\sum_j c_j+
   \tfrac16\sum_j\bigl(\mathbb E|S_L+A_j|+\mathbb E|S_L+V_j|\bigr).
\end{gathered}
\]
Here \(r\) belongs to pair \(j\), and \(S_R,S_L\) have the original centered normal marginals. The right formula uses the original minus-3 normal law, not replacement of that path. The actual unpadded image \(I_\theta\) uses the **two original** summed tests \(Y_e\ge N(\alpha_e-\sigma\eta_N)\), \(e=R,L\), where \(\eta_N\to0\) and \(\eta_N\ge C_0N^{-1/8}\). Optional original frequency intervals of radius \(\eta_N\) are allowed. On the genuine strict sources the actual truncated laws and uniform centered exponential moments give a retained primitive-source omission \(O(6^Ne^{-cN\eta_N^2})\); this uses the full original label mixture, not a law conditioned on small swept cells.

## 2. Own strict arithmetic at all three primes

In one reading the original terminal \(R_{t_3}\) graph on the minus-1/2 rows can be cleared by its **own** integral shear on those rows. This acts trivially on earlier right bands and does not clear a different reading's graph. The original bottom of minus 3 is \(Q_{t_3}\), not \(R_{t_3}\). On the separate left carrier use the \(q\)-independent [crossed syndrome chart](strict-crossed-apertures.md#2-a-simultaneous-integral-syndrome-for-the-two-parameters) and its [upper-axis construction](ordinary-comparisons-on-a-native-four-parameter-box.md#2-the-actual-upper-graph-and-both-charged-axes): keep the earlier paid axes, transverse upper axes and triangular graph correction. The genuine primitive blocks then carry the literal right triple with each column scaled by its own \(1\) or \(q_r\). None of these integral coordinate changes resets a real metric.

The four unscaled right determinants are \((-1,3,3,1)\). Each charged left name in pair \(j\) contributes rank \(v_j\) of its own \(q_r\) index, weighted by its right-name rank \(d_r^R\). Thus the compensated six-row one-slot ordinary indices, in order \(2,3,7\), are
\[
\begin{aligned}
 \Delta&=W(v_1,v_2,v_3)^t+(0,2(a_3-a_1),0)^t\\
       &=(11/18,10/9,11/18)^t,\qquad \mu_p=\Delta_p/6 .
\end{aligned}
\]
In particular the uncorrected 3-drift at fixed left apertures is \((8/3)(z-x)\), not just the right contribution \(2(z-x)\). All other prime rates vanish.

At 2 and 7 the unscaled right blocks are locally unimodular, and the one-slot exponents are 0 or 1. At 3 the endpoints are right units. In either middle triple \(1-\) and \(3+\) are the two potentially 3-paid names; their columns \(e_1\) and \(e_1+3e_3\) agree modulo 3. The third column is a 3-unit independent of this residue. If neither, exactly one, or both names are paid, respectively, the Smith exponent triples are
\[
                    (0,0,1),\qquad (0,0,2),\qquad (0,1,2).
\]
This follows from the mod-3 ranks and the determinant valuations \(1,2,3\) respectively. The original conductors have exponents \(H_2=1,H_3=2,H_7=1\), so a full integer conductor is 126, not 42. Integral preimages are obtained within the original images after applying the conductor, not by using a 3-unit inverse of the right triple.

The two potentially 3-paid left sets are nested on central bands but use opposite earlier and transverse axes on the upper strips between \(A_3\) and \(A_1\). Their union has rank
\[
                    U=\max(v_1,v_3)+\alpha_1-\alpha_3 .
\]
Indeed the central portions contribute the larger central mass; each upper strip between those marks uses one paid axis for each name, and the axes are distinct. Their paid intersection consequently has rank \(\min(v_1,v_3)-(\alpha_1-\alpha_3)\). The normalized own 3-law on \(0,1,2\) is
\[
\begin{gathered}
 \pi_2=(a_3-a_1)U/6,\qquad
 \pi_1=\mu_3-2\pi_2,\qquad \pi_0=1-\pi_1-\pi_2.
\end{gathered}
\]
At 2 and 7 the law is Bernoulli of mean \(\mu_p\). Taking the genuine disjoint products of the primitive blocks gives the exact own strict cap at depth \(h\),
\[
                       6^N\mathbb E\min(h,Z_1+\cdots+Z_N),
\]
with independent slots of that **one** reading. The 3-law does not factor into independent one-slot right and left clocks. At the center, the putative independent product would give mass \(7/972\) at exponent 2 (right mean \(1/18\), left mean \(7/54\)); the true mass is \(41/2160\). A pure terminal displacement \(x=u=0,z=b\) also changes \(\pi_2\) with \(\mu_3\) fixed, as the exact replay checks.

## 3. Strict finite and late-depth benchmarks

For a separate pair keep \(x=z=0\) and compare \(u=0\) with \(u=b\); the terminal is fixed **for this pair**. For \(u>0\) write
\[
 L=\frac{40u}{31+36u},\qquad K=\frac{16u}{31+36u},
 \qquad U_0=41/60 .
\]
The central offsets are \((L,-24u/(31+36u),-K)\), and \((1-a_1)L=a_3K\). The mass \(\pi_2\) increases by \(L/36\), which is \(5/6696162\) at \(u=b\). Thus the strict normalized depth-one cap **decreases** by this exact amount although the uncapped mean does not change. At \(h=\lfloor N\mu_3\rfloor\) the gap of the two own strict caps divided by \(6^N\sqrt N\) tends to
\[
 \frac{\varsigma_b-\varsigma_0}{\sqrt{2\pi}}>0,\qquad
 \varsigma_u^2=\mu_3+2\pi_2(u)-\mu_3^2 .
\]
This follows from the centered central limit theorem applied to the cap, with uniform integrability of the normalized positive parts by their bounded second moments.

A distinct strict **meet** cost persists even at depths \(h\ge2N\). Use the common physical right bands of this middle-only pair and the common left chart. Off the swept right band the right triples are identical. On the swept band of rank \(u\) the old and new triples are \((e_1,e_2,b_3)\) and \((e_1,b_2,b_3)\), where \(b_j\) is the original plus column. Since \(b_2=e_2+(2/3)e_1+(1/3)b_3\), the relative exponents for old paid bits \(i,j\) and new bits \(k,l\) are
\[
                       (-1-\max(i,j),\ kl-ij,\ 1+\max(k,l)).
\]
The first and last follow from the minimum entry valuations of the relative matrix and its inverse; the determinant gives the middle one. The lost central strip of mass \(K\) changes from both 3-names paid to only pair 1, and the gained strip of mass \(L\) changes from neither to only pair 1. With the relative exponents above, the four masses for a signed relative clock \(D\) are
\[
\begin{aligned}
 \Pr(D=-2)&=uU_0/6,&
 \Pr(D=2)&=u(U_0+L)/6,\\
 \Pr(D=-1)&=\bigl(u(2-U_0)+a_3K\bigr)/6,\\
 \Pr(D=1)&=\bigl(u(2-U_0)+(1-a_1-2u)L\bigr)/6 .
\end{aligned}
\]
The missing mass is at zero and the mean is zero. Relative bases here compare the two image lattices on **this pair's** common primitive physical blocks; they are not claimed to be an ambient coordinate chart. Their genuine disjoint products give the strict ordinary meet's excess above either strict uncapped marginal exactly \(6^N\mathbb E|\sum_iD_i|/2\). At \(u=b\) the variance is \(33332929/1071385920000\); the late strict excess divided by \(6^N\sqrt N\) tends to \(\sqrt{\operatorname{Var}(D)/(2\pi)}>0\). Neither this late overlap effect nor the finite cap gap asserts a second-order lower bound for actual supporting windows.

## 4. Arity-independent strict source envelopes and true retained cuts

Partition the parameter cube into \(O(N^3)\) cells of sup-diameter at most \(1/N\), with a genuine requested representative per occupied cell. On each original name take the common strict right and left portions on its own unchanged paths, including \(S_2\) for minus 3. They are nested on each path. The representative's source splits primitively as \(D_{\rm good}\oplus D_{\rm bad}\), by the retained product and the two disjoint omitted rectangular complements. On width \(w\), the normalized bad rank satisfies
\[
        \beta\le
        \frac{2\sum_j\operatorname{osc}a_j+
                     \sum_j\operatorname{osc}v_j}{6}\le66w .
\]
The two right signs account for the original complementary right width, with full left rank two. The two central complements account for the left width, and the upper marks are fixed.

Use the actual one-slot lower image \(B_C=\Phi(D_{\rm good}\oplus126D_{\rm bad})\). The good part has its literal original lift into every cell reading. On the bad output use the ordinary preimage that exists by the conductor, including all earlier spill. The graph of this transport splits by its source projection and is primitive. Its [genuine disjoint primitive products](primitive-products-at-every-depth.md#1-statement) give the tensor inclusion \(E_C=B_C^{[N]}\subset S_\theta\) for each cell member. This does not replace the moving minus-3 \(Q\)-band \(P_y\cap Q_x\) by its receiving \(R\)-band \(P_y\cap R_x\), nor tensor arbitrary ordinary intersections.

Apply the [two ordinary quotient tails](ordinary-tensor-overlaps-from-common-primitive-sources.md#2-two-ordinary-quotient-tails) to \(E_C\subset S_C\), with \(S_C\) the representative's original strict tensor. The own ambient tail is \(M\mathbb E(\sum Z_i-t)_+\), \(M=6^N\), and the exact relative source tail is \(M\mathbb E(H_p\operatorname{Bin}(N,\beta)-k)_+\). The first floor intersection is \(p^{t+k}X_N\cap p^kS_C=p^k(p^tX_N\cap S_C)\). Take \(t=N\mu_p+O(\sqrt{N\log(N+1)})\) and \(k=O(\log(N+1))\), with sufficiently large constants, using integrated Hoeffding for the own clock and the exponential moment of the source clock (\(N\beta=O(1)\)). The sum of both tails over the polynomially many cells is \(o(M)\). Their floor quotients bound the quotient of the same floor against \(K_*=\bigcap_C E_C\). Thus
\[
\begin{gathered}
 p^{2NH_p}X_N\subset K_*,\qquad
 \ell_p(X_N/K_*)\le NM\mu_p+\mathcal E_{p,N},\\
 \mathcal E_{p,N}=O_p(M\sqrt{N\log(N+1)}).
\end{gathered}
\]
Off \(2,3,7\) the strict images are full. The bound is uniform in finite requested arity and is not log-free.

At width \(1/N\), the total uncentered-score shifts on the same word are bounded by \(6\sigma\) on the right and \(387\sigma\) on the left. The supporting mean changes multiplied by \(N\) are bounded by \(6\sigma\) and \(193.5\sigma\), using the displayed inverse-normal and central bounds. Tighten each representative's own total score threshold upwards by \(600\sigma\) and, if used, its frequency tolerance inwards by \(32/N\) (the original profile changes by at most \(130/(6N)\) per label). These tightened actual sources are literally admitted throughout the cell. This uses unchanged original paths, not common positivity of the strict sections. The primitive strict-source deletions cost
\[
                 D_N=O(N^3M e^{-cN\eta_N^2}).
\]
The retained strict image of each representative is \(S_C\cap\Lambda_p U_C\) for the generic retained image \(U_C\), by the actual primitive restriction inside the original strict source. Hence \(A=K_*\cap\Lambda_p(\bigcap_C U_C)\) lies in the actual ordinary meet \(J=\bigcap_\theta I_\theta\). The quotient \(K_*/A\) is \(p\)-torsion-free of rank at most \(D_N\). The [ordinary Euler identity](../intrinsic-comparison/adelic-subquotients.md#5-torsion-reduction-and-isogeny-indices) bounds the extra cap by \(hD_N\). In particular
\[
\begin{gathered}
 C_{p,h}(J)\le \min(hM,NM\mu_p+\mathcal E_{p,N}+hD_N),\\
                         r(J)\ge M-D_N ,
\end{gathered}
\]
where \(C_{p,h}\) is the ambient missing length at depth \(h\). There is no saturation of an ordinary retained image and no fresh modular intersection.

## 5. The actual lower bound uses both original score tests

For one reading widen its strict cuts by \(\tau\) below zero on the right and below its own \(c_j\) on the left. The widened one-slot source is still primitive and contains the strict source as a split subsource. Its added original source has rank \(O(\tau/\sigma)\), by the bounded densities on the original paths and disjoint primitive products. Write \(S^\tau\supset S\) for the one-slot widened and strict raw images. The quotient \(S^\tau/S\) is killed by \(p^{H_p}\) and is an image of the added source modulo \(p^{H_p}\). Thus its length is at most \(O_p(H_p\tau/\sigma)\).

Both presentations have full generic image of rank six, even though the widened source can have a kernel. The [exact uncapped product formula](primitive-products-at-every-depth.md#1-statement), equation (3), applies to their original maps on primitive rational sources. It gives the difference of their \(N\)-slot uncapped indices exactly \(N6^{N-1}\ell_p(S^\tau/S)\). The difference of any capped ambient lengths is at most that uncapped quotient length, by contraction. This is the use of AP-007.5c, not an iid depth law for widened images and not tensor exactness of arbitrary nonprimitive inclusions.

Split each original word in its own right and left path frames by the widened cuts, and mark the slots falling outside either cut. Impose the two original score tests on these source pieces before applying the coefficient map. Put
\[
              m_0=\left\lceil
               \frac{N\sigma(2\eta_N+\xi)}{\gamma\tau}\right\rceil .
\]
An admitted piece with more than \(m_0\) such slots gains more than \(N\sigma(2\eta_N+\xi)\) from the sum of the two original bumps. Its original totals already satisfy **both** supporting tests. Thus all these pieces land in one aggregate bumped output tail with threshold \(N(\alpha_R+\alpha_L+\sigma\xi)\). The bumped generic flag is the original strict generic total flag, whose disjoint convolution and uniform centered exponential moments give tail rank \(O(M e^{-cN\xi^2})\). No sum over word-dependent output tails is needed.

For the other pieces, multiply by \(p^{H_pm_0}\). In every exceptional slot apply a true conductor preimage in the strict source, and elsewhere keep the original widened sources. Primitive constrained graph substitution on disjoint factors proves the resulting output lies in \((S^\tau)^{[N]}\). The good ordinary image therefore lies in the colon \(((S^\tau)^{[N]}:p^{H_pm_0})\) **before reduction**. The cap saving of this colon is at most \(H_pm_0M\), and the aggregate tail recovers at most \(h\) times its generic rank. This proves
\[
\begin{aligned}
 C_{p,h}(I_\theta)\ \ge\ &C_{p,h}(S^{[N]})
           -O_p(NM\tau/\sigma+H_pm_0M)\\
                       &-O(hM e^{-cN\xi^2}).
\end{aligned}
\]
Choose \(\xi=N^{-1/4}\), \(\tau/\sigma=\sqrt{\eta_N+\xi}\). At \(h_N=\lceil N^{5/4}\rceil\) this gives the true individual lower rate \(NM\mu_p-o(NM)\) uniformly; containment in any individual actual image gives the same lower rate for the common meet. For \(h/N\to\lambda<\infty\) the normalized ambient rate is \(\min(\lambda,\mu_p)\): for the own strict cap use the Lipschitz bound and its second moment to replace the sum of exponents by \(N\mu_p\) with error \(O_p(M\sqrt N)\), then apply both actual comparisons. Rank-correct rates agree by the retained rank bound at these depths. This gives neither an exponential subcritical visible-length estimate nor a matching second-order actual lower bound.

For an intrinsic late cap in any requested anchor, make it the representative of its cell. Its true outside-strict quotient embeds in the ambient quotient by its own strict tensor \(S_0\); this is killed by \(p^{NH_p}\). At \(h_N\) its length is bounded by the difference of the anchor's image length and that of its tightened retained strict subimage, hence is \(o(NM)\) by the matching leading ambient rates and the deletion bound. Inside \(S_0\), pay \(\ell_p(S_0/K_*)\le\mathcal E_{p,N}\) and the remaining pure deletion at most \(h_ND_N\). Thus the intrinsic cap \(\ell_p(I_0/(J+p^{h_N}I_0))\) is \(o(NM)\), independent of actual requested arity. This is not a difference of ambient caps of arbitrary images.

## 6. The same inherited coefficient Gram

Let \(C_N=B_0^{\otimes N}\) be the fixed original signed coefficient array of this \(q\)-fixture and \(G_N=C_N\operatorname{diag}(z_W) C_N^t\) for arbitrary common positive original whole-word prices. This price notation is independent of the right parameter \(z\). In a physical sector of weight \(\theta_\omega\), use the literal signed square on its own marked columns. Its determinant is the square of the right triple determinant times the three original left pivot determinants. The original left pivots are (1,4) below the central cut, (1,3) between central and upper, and (2,3) above upper. Earlier spill is triangular in the original filtration and adds no uncapped index.

On each named paired column the total weight of sectors containing it equals \(d_r^R d_{ri}^L\), the original right and left incidence product. This is at most \((5/6+b)(17/20)<5/7\). The slot capacity \((7/5)\theta_\omega\) therefore spends at most one on every original column, and product capacities spend at most one on every original word. The unspent Gram is a positive sum of original priced column outer products. By determinant monotonicity and Jensen over the genuine sector weights, each reading's own signed squares pay its strict prime means, its complete original price pairing \(\sum_W d_W^\theta\log z_W\), and slack \(NM\log(7/5)\). All readings have the same prime means. Combining with the independent actual cap estimate gives, for a fixed finite prime set \(\mathcal P\),
\[
\begin{gathered}
 2\sum_{p\in\mathcal P}(\log p)\,C_{p,h}(J)
       +\max_\theta\sum_W d_W^\theta\log z_W\\
       +NM\log(7/5)\ \le\ \log\det G_N\\
       +2\sum_{p\in\mathcal P}(\log p)
                         (\mathcal E_{p,N}+hD_N).
\end{gathered}
\]
The maximum is over whole reading-specific price pairings, not taken word by word. These are signed squares of the original array, not a priced basis of the entire meet. No graph or Smith coordinates are assigned a new metric, no physical norm of paired lifts is asserted, and there is no projected or independently padded exact-type conclusion.

The [exact replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/nonfactorized-aperture-clocks) checks the original graph and Smith calculations, the rational clock benchmarks, the exact compensation, all signed diagonal determinants and capacities in the sampled readings, and the coefficient Gram residual for a nonfactorized two-slot price array. These finite checks do not replace the uniform original supporting argument.

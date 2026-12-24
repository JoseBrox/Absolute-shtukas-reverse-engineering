# A linear separated-grid bound for original projection ranks

**AP27BR.** A wider band preserves a projected rank over a short interval of scales. Applied to the Gaussian spectator kernel of the original cuts, this improves the earlier conditional bound for the moving projection from a \(2/3\)-power dependence on the separated-grid sum to a linear dependence. The argument works separately for generic rank and for the original ordinary length at absolute depth one at three. It also gives pointwise lower transport across a smaller-gap box. It does not bound the grid sum itself, prove positivity of the matched-tail defect, or compare the actual fixed W score windows.

## 1. Statement on the true named grade blocks

For equal-width cells with midpoint parameter \(m\), gap \(\delta>0\), and width \(h>0\), put
\[
 R_{\star,h}(m,\delta)=
 \rho_\star\bigl(
 [-m-\delta/2-h/2,-m-\delta/2+h/2],
 [-m+\delta/2-h/2,-m+\delta/2+h/2]\bigr).
\]
Here \(\rho_\star\) is the [original projected rank](raw-crossing-ranks-on-separated-original-score-bands.md#1-a-raw-seed-with-genuinely-separated-source-and-receiver): the input is the primitive score band in the actual \((S_1,S_2)\) chart, and the receiving band is the primitive quotient in the actual \((S_1,S_3)\) chart. These are the [three original paths](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths) with their [ordinary reductions](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#3-reading-a-window). The ambient row has size one, and scores are in standard normal units. The two sorts are \(\star=\mathbb Q\) and \(\star=3\) (absolute ordinary depth one). All bin inclusions and quotient readouts below are inside their respective actual pair frames.

Let the old center \(m_0\) and old gap \(\delta_0\) vary in fixed compact sets, with \(\delta_0\in[D_-,D_+]\), \(D_->0\). Let \(\mathcal R=I\times J\) be a fixed bounded true score rectangle with nonempty interior such that every receiver-minus-source difference is in a compact subinterval of \((0,D_-)\). Write \(\mathcal V_{\star,h}(\mathcal R)\) for the actual unweighted sum of the block ranks on the common \(h\)-mesh, with edge cells clipped. For constants depending on these fixed ranges, and all sufficiently small \(h\),
\[
 \boxed{\quad
   \frac{R_{\star,h}(m_0,\delta_0)}{h}
     \ \le C\sqrt h\,\mathcal V_{\star,h}(\mathcal R).
 \quad}                                                               \tag{1}
\]
If a grid convention uses only full cells, the proof uses a fixed strictly interior score rectangle, and (1) holds for that convention also. The actual pointwise lower used to prove (1) is stronger than an integrated center-only statement: uniformly for a compact range of \(m\) and of \(\delta\) in \((0,D_-)\),
\[
  R_{\star,\,4h\delta/\delta_0}(m,\delta)
       \ \ge c\,\sqrt h\,R_{\star,h}(m_0,\delta_0).                     \tag{2}
\]

## 2. Wider bands preserve the original rank over an interval of scales

Set \(r=R_{\star,h}(m_0,\delta_0)\), \(D=\max(1,D_+)\), \(L=h/(2D)\), \(w_t=4h e^{-t}\), \(\Delta_t=\delta_0e^{-t}\) and
\[
   q_t(m)=w_t^{-1}R_{\star,w_t}(m,\Delta_t),\qquad 0\le t\le L.
\]
At every \(0\le t\le L\), each old band center moves by at most \(h/4\) because
\(\delta_0(1-e^{-t})/2\le D L/2\). If \(|m-m_0|<h/4\), the total center displacement is at most \(h/2\); for small \(h\), \(w_t\ge 3h\). Both enlarged bands contain their original width-\(h\) bands at \(m_0,\delta_0\). Enlarging the original source band and the receiving band in their own charts cannot decrease the projected rank, since restriction and further actual receiver projection recover the smaller block. Hence
\[
   q_t(m)\ge r/(4h)\qquad(0\le t\le L,\ \ |m-m_0|<h/4).               \tag{3}
\]
The available duration \(L\asymp h\) is uniform even at arbitrarily small nonzero \(r/h\). This differs from using height-dependent temporal Lipschitz continuity on the same widths.

The [original static spectator inequality](spectator-transport-and-obstructions-for-original-curvature.md#2-slice-an-actual-synchronized-spectator-without-eliminating-its-spill), with \(\lambda=e^{-s}\) and \(\mu=(1-e^{-2s})^{1/2}\), implies
\[
 q_{t+s}(m)\ \ge\ \int q_t(y)\,
            \frac1\mu\phi\!\left(\frac{m-\lambda y}{\mu}\right)\,dy
 \quad(0<s,\ t+s\le L).                                               \tag{4}
\]
Indeed the active shift is \(y=(m+\mu u)/\lambda\), the active old width is \(w_t=w_{t+s}/\lambda\), and the factor from dividing by the new width cancels the Jacobian \(\lambda\). This is inequality in the genuine ordinary or generic ranks, not a simultaneous scalar probability model. The only underlying mixed projection at 3 is the true active raw image with a [primitive spectator grade isomorphism](primitive-products-at-every-depth.md#1-statement) through the common \(S_1\) quotient. In particular (4) is not tensor multiplicativity for two raw images.

## 3. Backward heat-kernel step

Write \(v_t=q_t/\phi\). By Gaussian detailed balance, (4) reads
\[
           v_{t+s}(m)\ge \mathbf E_m[v_t(X_s)],
\]
where \(X_s\) is the standard Ornstein–Uhlenbeck process with transition mean \(e^{-s}m\) and variance \(1-e^{-2s}\). This auxiliary scalar process just computes the actual kernel in (4). It does not couple incompatible physical score charts. Use for example the continuous realization \(X_s=e^{-s}(x+B_{e^{2s}-1})\) starting at \(x\), where \(B\) is standard Brownian motion. On any finite time grid, the Markov property gives a nonnegative supermartingale \(v_{L-s}(X_s)\). All conditional expectations are finite by (4) and finiteness of \(v_t\); one can also bound \(v_t(m)\le C e^{C|m|}\) directly by the one-frame Gaussian width bound.

On grids of dyadic subdivisions of \([0,L]\), stop at the first time at which \(|X_s-m_0|<h/4\), or at \(L\) if there is none. For the finite-grid calculation sum the conditional supermartingale inequalities multiplied by the indicators of not yet having stopped. The expected stopped value is at most \(v_L(x)\). By (3) the value on a hit is at least \(r/(4h\phi(0))\); on no hit it is nonnegative. By continuity, any sample path starting strictly on one side of \(m_0\) and ending strictly on the other has a hit on some sufficiently fine dyadic grid. If the start is \(m_0\), it hits immediately. Now when \(|x-m_0|\le\sqrt L\), \(|m_0|\) is bounded and \((1-e^{-2L})^{1/2}\ge\sqrt L\) for \(L\le1/2\). The standardized distance between \(m_0\) and the mean \(e^{-L}x\) has absolute value at most \(1+|m_0|\sqrt L\le 2\) for small \(h\). The terminal crossing event therefore has probability at least \(1-\Phi(2)>0\) on either side. The hit events are increasing with dyadic refinement. No limiting stopped values need be interchanged with the bounded deterministic estimate. Multiply the resulting lower bound for \(v_L(x)\) by \(\phi(x)\), bounded below on this compact neighborhood. This proves
\[
 q_L(x)\ge c\,r/h \quad(|x-m_0|\le\sqrt L),\qquad
 \int_{m_0-\sqrt L}^{m_0+\sqrt L}R_{\star,w_L}(x,\Delta_L)\,dx
       \ge c' r\sqrt h.                                               \tag{5}
\]
This lower bound is pointwise on the terminal spatial interval, with no additive far-tail error that could dominate very small \(r\).

## 4. Smaller-gap transport, actual grid sum and the original phase arc

For any desired \(m,\delta\) as in (2), put \(\lambda=\delta/\Delta_L\). For all small \(h\) it stays in a compact subinterval of \((0,1)\). The original static spectator inequality for width \(w=\lambda w_L=4h\delta/\delta_0\), with the change to active center \(x=(m+\mu u)/\lambda\), is
\[
 R_{\star,w}(m,\delta)
    \ge\int R_{\star,w_L}(x,\Delta_L)
              \frac{\lambda}{\mu}\phi\!\left(\frac{\lambda x-m}{\mu}\right)\,dx.
\]
The kernel has a fixed positive lower bound on the interval used in (5), uniformly on the fixed compact parameters. This gives (2). Both uses of AR are at each fixed \(h,L\) and fixed ratio; the already proved real-ratio extension is used before any \(h\downarrow0\).

Choose a strictly interior positive-area rectangle \(I_0\times J_0\) of \(\mathcal R\). For score centers \((a,b)\) therein, \(m=-(a+b)/2,\delta=b-a\), the variable width in (2) is at most \(4h\). For small \(h\) these windows lie inside the respective old sides of the rectangle. Enlarge them to the union of the fine cells they meet and use actual ordinary direct-sum rank subadditivity over those blocks. A particular cell pair can be used only for center pairs in a rectangle of side lengths at most \(5h\). Integration in \((a,b)\) bounds the integrated left side of (2) by \(25h^2\mathcal V_{\star,h}(\mathcal R)\). Its lower bound there is \(c|I_0||J_0|r\sqrt h\). This proves (1); no sum of rank bounds is used as an equality or an independent probability law.

For the [original moving phase arc \(I_{T,\star}\)](spectator-transport-and-obstructions-for-original-curvature.md#3-exact-gap-monotonicity-of-the-center-integrated-thin-mass), \(h=T^{-1}\), its fixed score band centers at a baseline \(m,\delta_*\) are \(-m-\delta_*/2\), \(-m+\delta_*/2+h/2\); the widths \(2zh,(1-2z)h\) are both \(\le h\). Thus every phase lies in the same equal-width pair with \(m_0=m-h/4,\delta_0=\delta_*+h/2\). Apply (1) to that pair and integrate the phase interval of length \(1/2\). For each fixed compact range of \(m\) and each fixed positive gap \(\delta_*\) strictly above all those in \(\mathcal R\),
\[
 \boxed{\quad
   I_{T,\star}(m,\delta_*)\ \le
          C\,\frac{\mathcal V_{\star,1/T}(\mathcal R)}{\sqrt T}.
 \quad}                                                               \tag{6}
\]
This uses the same original normalization as the [earlier \(2/3\)-power estimate](original-gaussian-projection-profile-and-rank-variation.md#4-a-fixed-gap-upper-bound-from-separated-grid-ranks). For a small ratio this is stronger. In particular, a bounded separated grid sum would give an \(O(T^{-1/2})\) point-arc upper. The premise remains open; the [finite signed certificate for the grid sum](finite-readouts-for-original-forward-grid-variation.md#2-a-single-fixed-signed-readout-for-the-whole-unweighted-sum) is not evaluated here.

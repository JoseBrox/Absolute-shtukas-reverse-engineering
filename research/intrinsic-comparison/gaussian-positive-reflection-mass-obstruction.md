# Positive-contrast far reflections: an admissible phase and a rank-mass obstruction

This moves beyond the one-sided reflection boundary of [the gated rigidity proof](gaussian-gated-far-tail-rigidity.md). There is a genuine unbounded positively oriented reflected mode preserving integral reindexing, the separated ordinary exterior, and the old matched extreme residual laws. However **any** locally chosen positive-contrast reflections of the kind stated below, if they retain the tight upper extreme low residual, still cannot give full untagged joint-law equality. The proof needs neither a Far frequency bound nor a fixed geometric gate. It uses the amount of Gaussian contrast mass sent into the wrong tail, not only pointwise presence of a reflected branch.

## 1. An actual positive-contrast far reflection preserving the extreme laws

Use the same active old $(h,z)=(H_e/\epsilon,2Z_f)$ and let $J=[-H_0,H_0]$ for a fixed finite $H_0$. Keep the canonical sign-matched far exchange with trigger $L>H_0$, apart from the following invariant orbits. Write
$$
 A_\pm=J\times(\pm(L,\infty)),\qquad C_\pm=(\pm(L,\infty))\times J .
$$
On $D>0$ and $1/4\le D/\max(|h|,|z|)\le2/5$, replace the canonical ordinary swap $A_+\leftrightarrow C_+$ by the reflected swap $A_+\leftrightarrow C_-$, leaving $C_+$ fixed. Leave $A_-$ fixed as before on this contrast sign. For $D<0$ use the simultaneous sign mirror. For both sign cases preserve the old rule off those orbits and outside the ratio window. Replacing rather than adding the swap is essential: each four-box orbit is globally invariant, and reflection preserves $\max(|h|,|z|)$, so this is an actual involution for every old physical contrast. The analogous native reflection on the other target edge uses distinct private pairs. The old contrast-controlled $B$ rotations commute with both local pair permutations, and prior invariant shutters can remain in the bounded core. Hence the exact inactive fibre reindexing and exterior separation of [the deconvolution proof](gaussian-exterior-deconvolution-tail-obstruction.md) still apply. Symmetric finite quantile arrays make the mode exact integral, with physical and parity projectors literally fixed and the finite primitive subset-prefix comparisons treated as before.

These positive-contrast reflections are present at unbounded visible values for every fixed $h\in J$. At $Y=y\to+\infty$ conditional on the ordinary regression, old $z\to+\infty$, $T/z\to\sqrt2$, and fixed $h$ and all possible $B$ values are bounded on each coupled sample. The canonical low transferred quantile $-AT+\epsilon z+B_+$ is unchanged: its generating $D$ reaches $T$ far beyond the reflected band; reflected scores from that band are bounded below by $-(2/5)Az-\epsilon z-\sup|B'_D|$, still above the desired quantile, since $A(\sqrt2-2/5)>2\epsilon$. The canonical high lower quantile $-cT+H_e+B_-$ also is unchanged: the new reflected positive-half scores are at least $-\epsilon z-\sup|B'_D|$, above that threshold because $c\sqrt2=p>\epsilon$. Outside $J$ the old phase is unchanged for large $z$; the inverse boxes have old visible coordinate in $J$ and are absent eventually. The argument reflects for $Y\to-\infty$. Thus both old extreme centered Gaussian residual limits remain exact, not just their leading slopes. The familiar covariance sign margins can be retained by choosing the onset $L$ sufficiently large, while the earlier named **finite** cut signs are untouched on their bounded good sets. No assertion is made here that old countable unbounded phase choices are kept literally.

## 2. General hypothesis and the reflected-mass test

Retain the independently separated exterior (1) of the preceding deconvolution proof, with the same active Gaussian rank, fixed source and target marginal laws, and fixed finite list of active $B$ rotations. Assume a fixed extreme-bin cutoff beyond which the $B_\pm$ value is constant in contrast and is a rank rotation of the independent old $B$ (conditional on old private labels and selector). Outside a bounded private core, let the active pair operation be any selector-dependent choice of:
* identity;
* standard swap $(h,z)\mapsto(z,h)$ **only if** $D$ has the sign of the dominant label;
* reflected swap $(h,z)\mapsto(-z,-h)$, of either contrast sign.

Each rule must actually define a product-preserving finite permutation when used on the integer chart; e.g. use disjoint invariant pair orbits for its inverse. Neither the selector nor the reflection decision reads the old shared $B$ rank or the ordinary exterior. Bounded core edits may be arbitrary pair permutations within a fixed bounded box. On every active contrast the new private value is therefore one of $H_e,\epsilon z,-\epsilon z$ outside that box. This does not cover unbounded affine mixing, arbitrary hidden-rank reshaping, or exterior-dependent phases. No geometric gate or far-mode probability condition is imposed. Instead assume only that the **low** residual given $Y=y$ is tight about the previously matched high center $m_h(y)=(.4p+.2)y$ as $y\to+\infty$. Convergence to its previously matched Gaussian law is more than enough.

Fix a strictly positive band of deconvolved conditioning values $|w|\le1$ and, for positive old $z$, define the contrast interval
$$
        I_z=[z/\sqrt2-4,\ z/\sqrt2+4].
$$
Call old labels $(h,z,s)$ **bad** if the Gaussian $D$-mass of reflected points in $I_z$ is at least $e^{-z^2/2}$. The definition is about the entire conditional active chart over $D$ at those fixed old labels, not the status at a single point. On bad labels with $z\gg1$ and $T/z$ close to $\sqrt2$, $u=\Phi(-T)<e^{-z^2/2}$. All such reflected scores in $I_z$ are at most
$$
             -(A/\sqrt2+\epsilon)z+4A+M_B,\qquad
             M_B=\max_{\text{allowed shifts}} |B_{\text{shift}}|.
$$
Hence the low increasing $u$-quantile is at most this threshold. Conditional on $Y=y\to+\infty$, $z/y\to1/5$, $T/z\to\sqrt2$, $M_B/y\to0$ in probability, and $X_{0,\ell}$ regresses with slope $d_0/(5/2)$ and bounded conditional variance. The bad-label upper slope lies below the matched center by
$$
      \frac{2\epsilon-A/\sqrt2}{5}=\frac{3-7p}{10}>1/120 ,
$$
where $p<5/12$. Tightness therefore forces the conditional probability of bad labels with $|h|\le1$ to go to zero as $y\to+\infty$. This requires only tightness of the low residual, not a symmetric or exactly Gaussian new far phase. Selector independence of $B$ ensures the same old-label bad definition is usable in the different conditional experiments.

Define $g(z)=\mathbb E_{h,s}[{\bf1}_{|h|\le1}{\bf1}_{\text{not bad}}]$. Since $z\mid Y=y$ is normal with mean $y/5$ and variance $9/10$, the preceding statement implies the Gaussian smoothing of $p_h-g(z)$ at center $z_0$ tends to zero as $z_0\to+\infty$, where $p_h=\Pr(|h|\le1)>0$. The normal density has a positive lower bound on a centered unit interval, so
$$
                \int_{z_0-1}^{z_0+1}g(z)\,dz\ \ge p_h
                 \quad\text{for all sufficiently large }z_0.
                                                               \tag{1}
$$
No pointwise lower bound on the unreflected selector probability is needed.

## 3. Deconvolved tail exponents remain incompatible

By separated exterior Gaussian cancellation, full untagged joint equality would still imply $(Q_{-A},W)\overset{\rm law}=(Q_c+N,W)$ with $N\sim N(0,\Delta)$ independent and $\Delta=A^2-c^2$. Conditional on $W=w$, $T$ has variance $1/3$, and old $z=2w-2\lambda T$. Write $R=-T$ and $b=2\epsilon\lambda$ as in the prior proof.

First the low conditional upper-tail variance bound of the gate-free proof still holds:
$$
                    v_L=\sigma'^2+A^2/3+\epsilon^2.           \tag{2}
$$
For $R$ sufficiently large at fixed $w$, $z>0$ and $\epsilon z= bR+2\epsilon w<AR$. On $D\ge-R$ every reflected value is negative, so cannot raise the low upper envelope. Positive-$D$ standard transfers are at most $\epsilon z<AR$. On negative $D$ a standard transfer to positive $\epsilon z$ requires $H_e\le-\epsilon z$, exactly the rare sector as in the prior proof. Its Gaussian tilt of $R$ changes precision from 3 to 5, giving variance $\sigma'^2+(A+b)^2/5\le v_L$. Outside that sector the bound is $A R_++(H_e)_++M_B+C(w)$. For $T\ge0$, use $D\ge T$; if $z<0$ a reflected positive contribution is at most $-\epsilon z=bT-2\epsilon w$, but $-AD$ dominates it since $b<A$ (equivalently $p>1/3$). If $z$ is positive in this case it is bounded for fixed $w$. This deals with **both** contrast signs of reflection in the low upper estimate. Bounded-core changes are absorbed by the constant. Taking the finite Gaussian union therefore gives $\limsup x^{-2}\log\Pr(Q_{-A}>x\mid W=w)\le-1/(2v_L)$.

For high, let $R=r\to+\infty$ at fixed $|w|\le1$, so $r=z/\sqrt2-w/\lambda$. The interval $[r-1,r-1/2]$ lies inside $I_z$. Its Gaussian $D$-mass is at least $\phi(r-1/2)/2$, much larger than $\Pr(D>r)$ and than $e^{-z^2/2}$. On **not bad** old labels, its unreflected part alone therefore has mass more than $1-\Phi(r)$. On it the high active score is at least $c(r-1)+H_e+B_+$: no swap keeps $H_e$, and a standard swap to $\epsilon z$ increases it for $|h|\le1$, $z\gg1$. Thus the upper quantile obeys $Q_c\ge cR+H_e+B_+-c$ on those old label choices.

Introduce the independent Gaussian $N$ and the comparison variable $L=cR+B_++N-c-\epsilon$, omitting the bounded $H_e$ from below. Its variance conditional on $W=w$ is
$$
                  v_H=\sigma'^2+c^2/3+\Delta .
$$
The old $B_+$ can be defined by its would-be extreme-bin rotation on every label, and is conditionally normal of the same variance independent of $R,h,z,s$ because the decision does not read its rank. Conditional on $L=l,W=w$, $z$ is normal of fixed positive variance and mean tending linearly to $+\infty$ as $l\to+\infty$. The mass (1) in the moving centered unit interval gives a fixed positive lower factor to $|h|\le1$ and not bad there. The same interval ensures the right saddle $R$ is large enough. Therefore $\Pr(Q_c+N>x\mid W=w)$ dominates a fixed positive multiple of $\Pr(L>x\mid W=w)$ at all sufficiently large $x$. Its logarithmic lower tail scale is at least $v_H$. But
$$
                  v_H-v_L=\frac23\Delta-\epsilon^2
                           =\epsilon/3-\epsilon^2>11/450 .
$$
This contradicts the required deconvolution law for almost every $|w|\le1$. Retaining the matched extreme residuals while adding arbitrary positive-contrast reflected *mass* in this class does not make the ordinary mixed-rank laws identical. By the same sum-blind physical Gaussian smoothing it also cannot match an open rectangle exactly. This argument does not imply any uniform finite-grid absolute separation across arbitrary programmes with nonuniform rates of extreme tightness.

The hypotheses leave possible escape mechanisms: reflected decisions may read the old main $B$ rank and suppress only its large-deviation saddle, in which case the good-mass averaging used here is insufficient, but they would still need an exact product reindex in the presence of the one reused $B$ coordinate. Alternatively an unbounded transfer other than a signed exchange, or genuinely exterior-dependent coupling, is outside this result. These are open alternatives, not constructions or matches.

[Exact checker](../../computations/check_positive_reflection_mass_obstruction.py).

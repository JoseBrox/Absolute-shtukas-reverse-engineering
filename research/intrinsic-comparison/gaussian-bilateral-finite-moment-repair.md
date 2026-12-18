# Both rare profiles can match any prescribed finite block of moments

The finite-moment obstruction with a **fixed low rare profile** does not persist when both sides can move. There is an actual signed-exchange controller with both rare profiles strictly variable, matching the first six leading rare moment coefficients at $\alpha=.01$. More generally every prescribed finite moment order can be matched by choosing a sufficiently small positive activation threshold, while the next coefficient fails explicitly. Both fixed-$W$ leading Gaussian prefactors, both full-$Y$ extreme residual laws, and the exact integral reindexing are retained. The full activated profile remains unequal, consistent with the earlier rare-profile rigidity theorem.

## 1. Positivity distinction from a fixed low profile

Use the [two-tail-prefactor mode](gaussian-B-orbit-two-tail-prefactor.md) as base, with $\alpha\in(0,.01]$ in its threshold $\Lambda\ge\alpha M$. At the ordinary-$W$ rare activation $E=\{\Lambda\ge\alpha z\}$ for $W=w\to+\infty$, the shifted saddle has
$$
    z/w\to\kappa=\frac{(2/3)\sigma'^2}{\sigma'^2+\alpha^2(2/3)},
    \qquad T/z\to\rho=\frac{2/\kappa-1}{2\lambda}>\sqrt2 .
$$
The ideal rare centers (after removing the common extreme-bin orbit mark) are
$$
          u_\ell=\kappa(-A\rho+\epsilon),\qquad
          u_h=-c\kappa\rho,\qquad
          \delta=u_h-u_\ell=
               \frac{\epsilon\alpha^2(2/3)}{\sigma'^2+\alpha^2(2/3)}>0 .
$$
On old labels near this saddle the low response cannot exceed $u_\ell$ in a signed-pair programme: on $D\ge T$ the active hidden value is at most $\epsilon z$ and $B=B_+$, so the $u=\Phi(-T)$ quantile is at most $-AT+\epsilon z+B_+$. This precludes simply selecting arbitrary up/down translations of the low ideal. However positive measures **below** the low ideal can compensate finite moments on both readings; the fixed-low Pearson witness does not apply.

For exact leading **law** equality the earlier single-activation orbit-profile argument still forces both ideal point masses, even if both profiles are permitted to vary. The following construction satisfies prescribed moment identities only. It shows why that law-level positivity cannot in this class be replaced by one uniform finite moment order across activation thresholds.

## 2. Positive bilateral compensation by divided differences

For a desired integer $m\ge1$ take $d=.03/m$ and rare centers
$$
                     x_j=u_\ell-jd,\qquad 0\le j\le m .
$$
Select a uniform low profile over these centers. For the high profile use the same centers with weights
$$
  w_j=\frac1{m+1}+L_j(u_h)-{\bf1}_{j=0},
$$
where $L_j$ is the Lagrange cardinal polynomial at $x_j$ in this list. They sum to one, and are positive if $\alpha$ is sufficiently small: $u_h\to u_\ell$ as $\alpha\downarrow0$, and then $L_j(u_h)\to{\bf1}_{j=0}$. This is an actual probability choice, not a signed response. At $\alpha=.01$ one can already take $m=6$: $d=.005$, $r=\delta/d<.0064$, and for $j\ge1$
$$
     |L_j(u_h)|
       \le \frac{r}{j}\binom{6}{j}(1+r)^5
       < .0064\cdot20\cdot1.04<1/7.
$$
Also $L_0(u_h)>1$. For every polynomial $f$ of degree $\le m$,
$$
       \sum_j w_j f(x_j)-\frac1{m+1}\sum_j f(x_j)
                              = f(u_h)-f(u_\ell).
$$
For the next monomial the high-minus-low moment difference instead falls short by the exact positive product
$$
                         \prod_{j=0}^m (u_h-x_j)>0 .
$$
This follows from the interpolation remainder for a monic degree-$(m+1)$ polynomial, requiring no sign assumptions about divided differences of other tests. Convolution with the same independent finite orbit mark preserves the first $m$ difference identities and the degree-$(m+1)$ defect, by triangular expansion of moments. Thus neither positivity nor any fixed finite moment order distinguishes **all** these varying controllers as $\alpha$ is allowed to vary; every fixed constructed programme is nevertheless obstructed at its next moment and at full law.

## 3. Actual local arm geometry for both profiles

In each branch choose low endpoint index $j$ and high endpoint index $i$ using one independent selector with the specified marginals. Only change the base reflection program in the orbit-invariant sector
$$
           M>L,\qquad \min(|h|,|z|)/M\le1/2,\qquad
                     \alpha\le\Lambda/M\le2\alpha,
              \qquad M=\max(|h|,|z|).
$$
Use its old invariant tag $\tau$ (visible dominance gives $\operatorname{sgn}z$, hidden dominance gives $-\operatorname{sgn}h$). The new reflection arm in this sector is
$$
            \tau D/M\in[-k_i,a_j],\qquad
 a_j=\rho-2\epsilon/A+jd/(\kappa A),\quad
 k_i=(A\rho-2\epsilon)/c+id/(\kappa c).
$$
For $j=0$ simply omit its positive arm, using $a_0^{\rm actual}=0$; then the low branch below is ideal. The displayed $a_j$ formula otherwise gives its intended lowered center, and would give the same ideal center at the formal $j=0$ threshold. For $\alpha\le.01$, the positive arms lie below $.7$, all the high arms lie below $.94$, and
$$
         \max(.9,k_i)<\rho-\epsilon/A,\qquad
         k_i+\epsilon/c\ge (A\rho-\epsilon)/c>\rho .
$$
The strict last inequality uses $\rho>\sqrt2$ (however small $\alpha$ is). These simple bounds are checked with the existing $p,\sigma'$ intervals. For a negative-tag arm extending past $.9M$, fix its complementary-tag points throughout $.9M\le|D|\le k_i M$, instead of sending their old standard-swap partners into the reflection. This is the exact inverse-orbit rule: the reflected exchange preserves the tag and the arm criterion, while the ordinary swap flips the tag. Below $.9M$ standard transfer is absent. Away from the altered invariant sector keep the original chart phase. Thus every branch is an actual pair involution, not a switch that only preserves marginals. As in the prior proof the pair reads only the rotation-invariant $\Lambda$ of the shared $B$ rank; finite cyclic rotations and the two distinct private-pair maps still allow exact joint inactive reindexing. The finite quantile arrays and rational selector copies preserve the physical and parity projectors and the prior selected integral pair flag controls.

To verify the rare centers, condition on activation at large positive $W=w$. Then $z/w\to\kappa$, $T/z\to\rho$, $h/z\to0$ and $\Lambda/z\to\alpha$. The actual condition $\Lambda\ge\alpha M$ holds and $\Lambda\le2\alpha M$ with probability tending to one under this rare normalization; the visible label is dominant and positive. For $j>0$ the low positive reflected arm gives minimum score $-A a_jz-\epsilon z+B_+$ at its endpoint, from a contrast mass larger than the required lower quantile mass. Any untransferred positive region up to $\max(.9,k_i)z$ is above even the ideal low threshold by the first strict inequality. Any ordinarily transferred score reaching below this reflected minimum would have to come from $D/z>a_j+2\epsilon/A=\rho+jd/(\kappa A)$, whose mass is smaller than the needed tail. The wrong contrast half and bounded contrasts are above the candidate since $p>2(\epsilon+\alpha)$. Thus the normalized low rare center tends to $x_j$. In the $j=0$ branch, without its positive reflection, the ideal gate comparison gives $x_0=u_\ell$. In the high reading the negative reflected arm endpoint produces $-ck_i z-\epsilon z+B_-$; an untransferred score below this would require contrast magnitude larger than $(k_i+\epsilon/c-o(1))z$ and so cannot supply the tail mass. Thus its center tends to $x_i$. The common mark distribution remains independent of the selector and cancels at all the matched moments.

Off the rare activation nothing was changed, and the faster-exception good-mask estimates of the earlier subleading theorem hold. Conditional Gaussian moments in the activated sector have uniform bounds after scaling by $w$ (Gaussian regression at the orbit maximum, followed by the fixed finite-rank mark), so the polynomial equalities are legitimate leading **conditional moment** cancellations. At each fixed $\alpha$ the degree-$(m+1)$ nonzero coefficient rules out full untagged law equality independently of an old physical held-out cut.

## 4. Preservation of both tail prefactors, extreme laws, and covariance

At fixed bounded $W$, the leading deconvolved low and high Gaussian saddles of the base mode have their decisive $B$ orbit values much larger than $2\alpha M$, so the altered sector is absent there. The altered sector cannot replace an upper exponent either. There $\Lambda\le2\alpha M$ and the active score always has hidden magnitude bounded by $\epsilon M$. Conditional quantile comparison therefore gives
$$
         |Q_t|\le |t|\,|T|+(\epsilon+2\alpha)M+C,\qquad
         M\le |H_e|/\epsilon + 2\lambda |T|+2|w|.
$$
Here $T\mid W=w$ has variance $1/3$ and is independent of old $H_e$. The absolute Gaussian-union upper scale on the altered sector is at most
$$
        (|t|+2\lambda(\epsilon+2\alpha))^2/3
              +(\epsilon+2\alpha)^2<.22<\sigma'^2 .
$$
The same bound applies to the excluded portion of the base law on these old labels, and adding the exterior noise to the high side does not erase the strict gap. Thus the prior exact two-sided Gaussian prefactors are unchanged. Along the full-$Y$ extreme regression with fixed old rank, $\Lambda$ is finite and $M\to\infty$, so both base and amended reflection controllers are eventually off; the old matched extreme residual laws survive. All additions can start beyond every bounded named rank guard; the old finite exact sign calibration/covariance mixing can be carried out as before, with the support $L^2$ bound retaining both covariance signs. Changing an arbitrary old unbounded countable phase programme is not asserted.

Optionally retain the larger-rate *probability* hidden-sign event of [the two-activation construction](gaussian-two-activation-common-rank.md) at exponent smaller than this repaired scale, using its old $\Lambda\ge\alpha |z|-\beta|h|$ condition only off the activation being repaired. Its exact off-activation reindex cancels those larger-probability responses, as in [the secondary-moment proof](gaussian-two-activation-secondary-moments.md). The present bilateral selectors then calibrate the specified finite list of faster coefficients. The sources of cancellation (permuted saddle profiles versus finite moment interpolation) remain distinct.

## 5. A finite positivity certificate exists at each fixed parameter

There is a finite-moment analogue of the full rare-law positivity argument when the **fixed** parameter and a compact support bound are given, even if both profiles vary and their orbit marks are correlated. This is compatible with §2: its degree need not be uniform as the two ideal centers approach each other.

Let the limiting full rare scores, including their orbit marks, be supported in a common compact interval $K$ that also contains the ideal marked triples
$$
        C_\ell=\{u_\ell-a,u_\ell,u_\ell+a\},\qquad
        C_h=\{u_h-a,u_h,u_h+a\},\qquad a=\alpha\kappa.
$$
Such a bound holds for the signed-pair controller class on activated Gaussian limits, since the standardized absolute labels, orbit maxima and contrast ratios have bounded scaled limits. These triples are disjoint since $0<\delta<a$ for the parameters here. Define the nonnegative polynomials
$$
       F(x)=\prod_{r\in C_\ell}(x-r)^2,\qquad
       G(x)=\prod_{r\in C_h}(x-r)^2 .
$$
They are coprime and $F+G$ is positive on $K$. Choose real Bézout polynomials $S_0,T_0$ of degree at most 5 with $FS_0+GT_0=1$. Put $m_0=\min_K(F+G)>0$ and $M_0\ge\max_K(F+G)$. Using the geometric-series polynomial
$$
       R_n(x)=M_0^{-1}\sum_{j=0}^n
                    \bigl(1-(F(x)+G(x))/M_0\bigr)^j ,
$$
set $U=(T_0-S_0)R_n$, $S=S_0+GU$, and $T=T_0-FU$. Then $FS+GT=1$ exactly and $S,T$ converge uniformly on $K$ to $1/(F+G)$: the correct continuous choice is $U_*=(T_0-S_0)/(F+G)$. An explicit sufficient $n$ is any with
$$
 \max_K\{\lvert G(T_0-S_0)\rvert,\lvert F(T_0-S_0)\rvert\}\,
        (1-m_0/M_0)^{n+1}/m_0 < 1/(2M_0).
$$
Hence for such $n$ both $S,T$ are strictly positive and $P=FS$ satisfies $0\le P\le1$ on $K$, with zeros exactly $C_\ell$ and ones exactly $C_h$ in $K$. Its degree is at most $17+6n$.

If ordinary equality held at the leading activated scale, the high-minus-low rare expectation of $P$ would be one (the difference for the ideal profiles). Because $P$ takes values in $[0,1]$, that already forces both actual full rare laws onto their respective ideal triples. Matching the moments through degree 5 in addition then forces the weights at all six distinct positions to be the ideal ones, by the Vandermonde matrix. Thus either the one polynomial expectation exposes a change of support, or moments through degree 5 expose a changed weight. A joint moment match through degree $\max(5,17+6n)$ therefore forces both full rare profiles ideal, **without** fixing the low response or requiring the orbit mark independent of it. The calibration in §2 is no contradiction: the guaranteed degree deteriorates with the small gap, and for any fixed degree that gap is made smaller by reducing $\alpha$.

In this normal orbit class the degree cannot be made uniformly bounded for a separating polynomial of this type on a fixed supporting interval as the two triples merge. For instance the two central points have separation $\delta$, so by the mean value theorem the derivative of such a polynomial reaches at least $1/\delta$ inside that interval, whereas the rescaled Markov inequality bounds its derivative by $2\,\deg(P)^2/|K|$ for $0\le P\le1$ there. This explains the nonuniformity without claiming that the constructive $17+6n$ estimate is optimal.

[Exact checker](../../computations/check_bilateral_finite_moment_repair.py).

# Competing Gaussian activations in the common-rank programme

Two activations enter the leading signed response in different ways. Unequal Gaussian rates give a hierarchy, not a leading cancellation. Equal-rate distinct orbit marks can be rigid under an explicit nonresonance condition; equal-rate *identical* marks can cancel by an actual hidden-sign reindexing. The latter has a nontrivial leading response in each saddle but still fails full ordinary equality at a strictly faster rate.

Throughout retain the separated ordinary exterior of the [deconvolution theorem](gaussian-exterior-deconvolution-tail-obstruction.md), and the shared cyclic $B$ rank with invariant maximum $\Lambda$ over the 64 rotations. Conditional on the deconvolved $W=w\to+\infty$, put $z=2Z$ and $h=H_e/\epsilon$. Then $z\sim N(\mu w,v)$, $\mu=v=2/3$, and $h\sim N(0,1)$ is independent of $z$ and the old rank. Here $T=(2w-z)/(2\lambda)$.

## 1. Rare scales, sigma-fields, and the signed equation

Consider activations $E_i=\{\Lambda\ge \alpha_i z+\beta_i h\}$ with $\alpha_i>0$. For a fixed extreme rotation and its chosen sign, write $B^*$ for the signed old Gaussian of variance $\sigma'^2$. The centered part of $B^*-\alpha_i z-\beta_i h$ has variance
$$
 V_i=\sigma'^2+\beta_i^2+\alpha_i^2v,\qquad
 r_i=\alpha_i^2/V_i,\qquad d_i=\tfrac12\mu^2 r_i .
$$
A single Gaussian tail has leading logarithmic rate $d_i$. Conditional on this tail, the leading saddle values are
$$
 \kappa_i:=z/w\longrightarrow\mu(1-r_i v),\qquad
 h/w\longrightarrow \eta_i=-\frac{r_i\mu\beta_i}{\alpha_i},\qquad
 B^*/w\longrightarrow a_i=\frac{\sigma'^2 r_i\mu}{\alpha_i}>0.
                                                               \tag{1}
$$
These follow by Gaussian regression and vanishing normalized overshoot of the scalar activation. Since the activated threshold is positive linear at its saddle, distinct cyclic rotation/endpoints are asymptotically disjoint: when one rotation grows to the corresponding normal endpoint, all other fixed rotations stay in compact quantile intervals. Thus
$$
             \Pr(E_i\mid w)\ \sim\ 128\,\Phi(-\mu\sqrt{r_i}\,w).
                                                               \tag{2}
$$
The Gaussian exception which has threshold nonpositive lies off the saddle and does not affect (2).

If $d_1<d_2$, the second event has negligible mass relative to the first; a nontrivial leading defect from $E_1$ cannot be canceled by $E_2$. Whether $E_2$ can affect the **next** term depends on controlling the subleading $E_1$ contribution at that same scale; formal cancellation of the first term is insufficient. If $r_1=r_2=r$ and $(\alpha_1,\beta_1)\ne(\alpha_2,\beta_2)$, the two events have equal prefactors in (2) but their overlap is negligible. For the same candidate extreme rotation/sign, the two standardized centered activation forms have correlation strictly below 1 (the $B^*$ loading is the same and the other loadings differ). Conditional on the first event, the second form divided by $w$ tends to that correlation times the common positive standardized threshold, so falls short. Other rotation/sign overlaps vanish by the endpoint separation. Thus these are distinct competing saddle contributions, not a double count.

For equal rates put $\kappa=\mu(1-rv)$ and $\rho=(2/\kappa-1)/(2\lambda)$. Removing the relevant orbit mark, the ideal conditional lower-quantile centers for the active readings at scale $w$ are
$$
       u_\ell=\kappa(-A\rho+\epsilon),\qquad
       u_{h,i}=-c\kappa\rho+\epsilon\eta_i .                  \tag{3}
$$
These are the activated ideals coming from $U_\ell=-AT+\epsilon z+B_+$ and $U_h=-cT+H_e+B_-$. Conditional on each exceptional sign $s$, the signed orbit mark is
$$
       \xi_{i,s}=(63\delta_0+\delta_{s a_i})/64 .
$$
Uniform rotating position in its 64-orbit is the requisite conditional independence: a controller may read invariant orbit information, sign and overshoot, but must not read the moving rotation position. When the decisive low quantile is in its correct extreme bin, a fixed rotation adds exactly that mark conditional on the allowed sigma-field. A sufficient margin in the signed-exchange setting is that $\rho\min(A,c)>2(\epsilon+a_i/\kappa)$ and the old standardized $|h|/z$ stays smaller than 1 at the saddle; then wrong-half and bounded-contrast scores are strictly above the correct-tail upper candidate. The resulting response after subtracting the extreme-bin mark is orbit-position-blind. Without such a marked residual factorization, arbitrary controllers need not obey the convolution below.

Suppose outside the two activations all scaled rank-law corrections are $o(\Pr(E_1\mid w))$, and within each activation let $\nu_{\ell,i,s},\nu_{h,i,s}$ be subsequential laws of the scaled residual response after removing the mark. This hypothesis holds in the explicit construction below by the same faster-error mask from the prior mean proof. The actual exterior remains independent and the ideal conditional pair laws obey the exterior Gaussian convolution identity. Subtract those ideals from required full equality, divide by the common probability in (2), and use bounded continuous functions of $Q/w$ (the independent exterior noise divided by $w$ vanishes). The necessary leading response equation is
$$
 \sum_{i=1}^2\sum_{s=\pm}
    \xi_{i,s} *(\nu_{\ell,i,s}+\delta_{u_{h,i}})
 =
 \sum_{i=1}^2\sum_{s=\pm}
    \xi_{i,s} *(\nu_{h,i,s}+\delta_{u_\ell}).                  \tag{4}
$$
Different activation sigma-fields can affect each $\nu_{t,i,s}$, but do not change the orbit-position mark under these hypotheses. If one observes the rotating position or two candidate events have additional nonnegligible overlap from other controller coordinates, one must instead resolve the joint conditioning or overlap classes; (4) is not a universal mixture assertion.

## 2. Explicit equal-mark cancellation by a literal hidden-sign involution

Start with the [both-tail-prefactor controller](gaussian-B-orbit-two-tail-prefactor.md), $\alpha=.01$, and add a wider activation of the form
$$
       E=\{\Lambda\ge\alpha |z|-\beta |h|\},\qquad \beta=.01 .
$$
Use it only on $|z|$ above a fixed large onset and $|h|\le |z|/10$. When activated and $D$ has sign opposite $z$ with $|D|\ge(11/10)|z|$, use the **hidden sign flip** $(h,z)\mapsto(-h,z)$. On all other labels keep the base mode. This is exactly an involution: the new criteria read invariant $\Lambda$, $z$, $|h|$ and $D$, and are unchanged by hidden sign reversal. The visible dominates so the old hard sign-matched gate was off there; the reflected base ratio interval is also absent because $|D|/M\ge1.1$. Neither a base standard swap nor a base reflection from outside maps into this new sector (they preserve $M$, and the only potential standard inverse has the same dominant sign opposite $D$). Thus the overlay is a literal permutation with no dangling inverse. Use reflected copies on the two distinct private pairs; $\Lambda$ is unchanged by all 64 rotations, so the exact inactive joint reindex and exterior independence still hold. Physical and parity-multiplicity projectors remain literal, together with each intrinsic chart conjugacy. Symmetric finite quantile arrays implement the sign change exactly; the analysis below concerns the true pair limit. Bounded original chart controls can be retained by taking the onset high.

For $w\to+\infty$ the two saddle types of $E$ are $\beta_i=+\beta$ on $h<0$ and $\beta_i=-\beta$ on $h>0$, both with $\alpha_i=\alpha$. The own saddle lies strictly on its stated half and the probabilities are equal. The old activation $\Lambda\ge\alpha z$ has strictly greater logarithmic rate, and is negligible inside the new rare normalization. By (1), both new types have the same $\kappa,\rho,a$, and the $\eta_i$ are nonzero opposites. In particular $|h|/z\to\alpha\beta/(\sigma'^2+\beta^2)<.1$ and $\rho$ is close to $\sqrt2$.

At these saddles the low cutoff comes from the positive far contrast tail; the ordinary sign-matched gated transfer is fully on there and the new hidden flip only touches negative contrast. The low quantile has activated ideal response $-AT+\epsilon z+B_+$. The high cutoff comes from the negative far tail with $T/z>1.1$ and uses the new flipped hidden term, giving $-cT-H_e+B_-$. Competing negative contrasts above $-1.1z$ remain above that high threshold since $c(\rho-1.1)>2\epsilon|\eta_i|/\kappa$; positive contrast is safely above as well. On the low side the original gate competitor stays above because $A(\rho-.9)>\epsilon+\epsilon|\eta_i|/\kappa$. The strict margins have exact arithmetic checks. Thus the high normalized residual is $u_{h,-i}$ rather than $u_{h,i}$, while the low normalized residual is genuinely unchanged. The marks $\xi_{i,s}$ coincide across the two saddle types. Equal weights in (4) now cancel **the entire leading signed response law**, not only a moment. This is a nontrivial rare local reindex: $\eta_i\ne0$ and the two high centers exchange, so the single-activation no-go does not survive simply by summing identical-mark saddle types.

Both conditional extreme full-$Y$ residual laws stay unchanged: fixed old $\Lambda,h$ and $|z|\to\infty$ make the added trigger eventually false. Both leading fixed-$W$ deconvolved tail prefactors also stay unchanged. In the high comparison subsets $|D|\le .72|z|$ the flip is absent, and positively directed upper saddles for $z>0$ do not use it. The low Gaussian saddle has $|h|/|z|\to3\epsilon/(1-p)>.9$ and hence excludes it. Outside the large-positive-$R=-T$ sector the flip contributes at most $|H_e|$, not an extra term proportional to $z$, so the smaller-variance nuisance estimates remain valid. The sign mirror gives the same conclusions on the opposite side. The bounded core can be held fixed.

This example is **not** full ordinary law equality. On the good mask of the prior subleading-mean proof ($z\ge.64w,\ T/z\ge1.38,\ |h|\le z/40,\ \Lambda\le z/20$), the new high quantile is exactly $-cT+\widetilde H+B_-$, where $\widetilde H=-H_e$ when the wider trigger is on and $\widetilde H=H_e$ otherwise. Indeed above $D=-1.1z$ the unchanged negative sector has separating margin at least $.28c-2\epsilon/40>0$ against the candidate, and the old reflected negative sector satisfies $.68c>\epsilon(1+1/40)$ (the conditions are those already used for the old high comparison). Below $-1.1z$ the flip is constant, so the extreme cutoff is exact. The trigger and mask are symmetric in $h$, hence the conditional expectation of the change on that mask is **zero exactly**. The low quantile is unchanged there: every altered input has $D\le-1.1z$ and score safely above the low negative quantile, whose positive-$D$ cutoff is unchanged. Off-mask mean errors remain $O(w e^{-.000076 w^2})$. Thus the older strict conditional mean discrepancy at rate $d_0=\alpha^2(2/3)^2/[2(\sigma'^2+\alpha^2(2/3))]$ survives, although the larger probability scale of the new event cancels. This is an instance of why a leading rare response of zero does not settle the next rate.

## 3. Distinct marks: a geometric-coset rigidity criterion

With equal rates, suppose the two mark amplitudes $a_1,a_2>0$ are distinct, neither twice the other, and the three ideals $u_\ell,u_{h,1},u_{h,2}$ lie in distinct cosets of the additive group $G=\mathbb Z a_1+\mathbb Z a_2$. Then (4) forces
$$
           \nu_{\ell,i,s}=\delta_{u_\ell},\qquad
           \nu_{h,i,s}=\delta_{u_{h,i}}
                 \quad\text{for each }i,s.                   \tag{5}
$$
No monotonicity or same-sign response assumption is needed. Even if $G$ is dense, each particular coset is countable and Borel; the proof uses only mass on these three cosets, not a topology or a separation lemma for the abstract quotient.

Each kernel translates only by an element of $G$. Taking mass on the two high ideal cosets together in (4), their ideal total uses the entire mass budget of the actual high profiles, forcing no low mass there and all actual high mass in the union. Taking the individual cosets assigns the corresponding masses; outside them all actual low mass must be on the low ideal coset. By positivity, in the low coset the sum of actual convolved measures has support contained in $\{u_\ell,u_\ell\pm a_1,u_\ell\pm a_2\}$. Among these points a pair at distance $a_i$ can only be the two adjacent pairs within $\{u_\ell-a_i,u_\ell,u_\ell+a_i\}$: nonresonance excludes the other amplitude and the mixed distances. Therefore sign $+$ of mark $i$ can have response support only at $u_\ell-a_i,u_\ell$, and sign $-$ only at $u_\ell,u_\ell+a_i$. At the two outer endpoints for that mark the equations are $63x-y=63y-x=0$, where $x,y$ are the displaced masses, forcing both zero. In high coset $i$ the output support is only $\{u_{h,i},u_{h,i}\pm a_i\}$. The wrong mark cannot enter, since its amplitude is neither $a_i$ nor $2a_i$. Applying the same two endpoint equations gives (5). This distinguishes generic separated marks from the exchangeable equal-mark example, without asserting a result about resonant cosets or additional competing events.

An actual Gaussian choice satisfying the arithmetic hypotheses is
$$
  \alpha_1=.01,\quad\beta_1=0,\qquad
  \alpha_2=.015,\quad\beta_2=\sigma'\sqrt5/2 .
$$
Here $V_2=(9/4)V_1$, so the rates are equal and $a_2=(2/3)a_1$. The coset lattice step is $a_1/3$. In step units the two high/low center differences are
$$
 \frac{u_\ell-u_{h,1}}{a_1/3}=-\frac{3\epsilon\alpha_1}{\sigma'^2},
 \qquad
 \frac{u_{h,2}-u_{h,1}}{a_1/3}=-\frac{\epsilon\sqrt5}{\sigma'} .
$$
The former lies in $(-.02,0)$ and the latter in $(-.7,-.6)$, giving the three distinct cosets. The same parameter bounds give the correct extreme-bin margin for these tilted saddles. This is a structural obstruction for the leading response under the stated hypotheses, not a claim that all rank controllers at unequal rates or arbitrary multi-activation resonances have been classified.

## 4. Sharper classification: resonant marks and finitely many equal-rate activations

The nonresonance assumption in §3 is in fact unnecessary under the same common low center and distinct high cosets. There is a more useful finite-many statement. Take finitely many competing equal-rate saddle types, with negligible overlaps, positive weights in the rare response equation, common ideal low center $u_\ell$, pairwise distinct cosets of the ideal high centers $u_{h,i}$ modulo $G=\sum_i\mathbb Z a_i$, and no high coset equal to the low coset. Amplitudes may repeat or have exact resonances. The leading equality is possible **only** as follows:
* every low response is its own ideal point mass;
* each high profile can transport mass among high ideal centers of its **same amplitude**, with the sense of its exceptional sign fixed and the total sign-wise center weights preserved.

Conversely every such abstract transport satisfies the signed equation. This is a classification of the leading *measure* constraint; it does not assert that every transport is realizable by an integral phase. The equal-mark hidden-sign construction realizes one nontrivial example.

For the proof, repeat the previous mass-budget argument on the disjoint high cosets to see that all high responses are allocated to them, and all low responses to the low coset. Each low kernel has mass $63/64$ at zero and $1/64$ at a nonzero point. At the central ideal point $u_\ell$, its convolution with a probability law has mass at most $63/64$, with equality only for $\delta_{u_\ell}$. The ideal aggregate mass is precisely the sum of all these **individual maxima**, so every low response is its own ideal. This uses positivity alone and does not need to examine the possible resonant endpoint differences.

For the high responses, start with the largest amplitude $a_{\max}$. In each high coset of that amplitude the output is supported on $\{u,u-a_{\max},u+a_{\max}\}$. Every positive input component present there must place its two output points inside this support, at distance equal to its own amplitude. Hence that amplitude can only be $a_{\max}$ or $2a_{\max}$, and the latter does not occur. The total weight of all such maximal high cosets equals the entire supply of mark-$a_{\max}$ profiles, so none of those profiles is diverted to a smaller-amplitude coset. Remove this amplitude group and iterate over the remaining amplitudes. At each resulting high coset only profiles of its own amplitude can contribute. Its central atom is again the sum of all contributing individual maxima $63/64$, forcing every contribution to be at the ideal center before convolution. The masses at the two separate endpoints now impose sign-wise conservation. This proves the classification even in the formerly excluded $1:2$ cases, and when several centers share the same amplitude but have different cosets. If high centers share a coset, or the low and high ideal cosets coincide, this particular mass-budget proof does not apply.

[Exact checker](../../computations/check_two_activation_common_rank.py).

# Asymmetric shifts in two marked half-cut systems

The original labels admit a replacement section at genuinely shifted thresholds. Both endpoint triples are incompatible, and the left lattices may have different losses at the same prime.

## 1. One shifted section

Use the three scores \(S_1,S_2,S_3\) from [AP-007.20d, §§1–2](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths). The marginal law is centered normal of standard deviation \(\sigma\); each pair is opposite in its common frame. No joint scalar law of the triple is used. On the four columns
\[
 C(q)=(e_1,e_2,e_1+e_2,e_1+qe_2),\qquad 0\ne q\in\mathbb Z,
\]
put the scores \((S_1+u,S_2-u,S_3-v,S_1+v)\), where \(u>v>0\). Set
\[
 \begin{aligned}
 P'&=\{S_1\ge-v\}, & P&=\{S_1\ge-u\}, & Q&=\{S_2\ge u\},\\
 R&=\{S_3\ge v\}, & R_0&=\{S_3\ge u\}, & H&=P\cap R .
 \end{aligned}
\]
The opposite-pair rule gives \(P'\oplus R=P\oplus Q=P\oplus R_0=M\) generically and at every primitive depth. Restricting the first and third splittings gives \(P=P'\oplus H\), \(R=H\oplus R_0\) on those same towers. In \(P'\oplus H\oplus Q\), \(R_0\) is the original graph \(Q\to P'\oplus H\).

Write \(a_w=\Phi(w/\sigma)\), with \(\Phi\) the standard normal distribution function. The strict section on the four labels is triangular:
 
| Physical piece | Rank | Labels | Absolute coefficient determinant |
| --- | ---: | --- | ---: |
| \(P'\) | \(a_v\) | \(1,4\) | \(|q|\) |
| \(H\) | \(a_u-a_v\) | \(1,3\) | \(1\) |
| \(Q\) | \(1-a_u\) | \(2,3\) | \(1\) |

An integral target shear clears the \(R_0\) graph using the unit \(Q\)-block. The actual strict loss at depth \(n\) is \(a_v\min(n,v_p(q))\), before saturation. The generic section is an isomorphism. By [AP-007.23c](the-entire-prime-loss-of-a-basis-of-cuts.md), the individual shift profile is \(d=(a_u,1-a_u,1-a_v,a_v)\). The mean score per coefficient row is \((\mathbb E|S+u|+\mathbb E|S+v|)/2\), for \(S\sim N(0,\sigma^2)\).

## 2. Two ends and their actual supporting thresholds

Use this construction on disjoint right and left supports, with independent choices of \(u_h>v_h>0\) for \(h=R,L\). On left arrays indexed by the right label \(r\), allow different nonzero integers \(q_r\). The original columns are \(b_{ri}=C(q_R)_r\otimes C(q_r)_i\), with the corresponding right and left scores. All left arrays give the same *generic* output flag at every threshold: left label 4 has score \(S_1+v_L\le S_1+u_L\), the score on label 1 in the same frame. Consequently
\[
 c_4(q')=(q'/q)c_4(q)+(1-q'/q)c_1
\]
is an allowable rational change in both directions inside the nested named cuts. This need not be an integral change at \(p\).

The section is a generic isomorphism by applying the left maps then the right map. Let \(F_\beta(t)\subset A_\beta(t)\) be its restricted flag inside the full flag at individual shifts \(\beta\), with \(\epsilon=\|\beta\|_\infty\). For \(t<-\epsilon\) it fills. Otherwise a term with right score below \(-2\epsilon\) has left score at least \(t+\epsilon\): expand right through its positive section and retain the left threshold by equality of the left flags. A term with left score below \(-2\epsilon\) is replaced through the positive left section at the same right label. Apply these steps on per-column rectangle grids and pass to ranks. The remaining off-section contributions are in the images \(K\) of endpoint bands \([-2\epsilon,0)\), of rank \(O(\epsilon)\). At zero shift this gives \(A_0=F_0\), hence
\[
 F_\beta(t)\subset A_\beta(t)\subset
 (F_\beta(t)+K)\cap F_\beta(t-2\epsilon).
\]
Modularity bounds the integrated excess by \(2\epsilon r(K)=O(\epsilon^2)\), uniformly near the chosen scales. The section gives joint supporting data (\(m=4\))
\[
 \rho_{ri}=d^R_r d^L_i/m,\qquad
 \alpha_h=\big(\mathbb E|S_h+u_h|+\mathbb E|S_h+v_h|\big)/2 .
\]
Here \(\rho\) is the normalized individual column profile, and \(\alpha\) is the derivative in the two endpoint scales.

## 3. Paying the projected blocks on one profile

A product sector \(\omega\) has rank \(\theta_\omega\) and square nonsingular coefficient matrix \(C_\omega\): in each slot take the indicated right pair and the left pair for each of those right labels. A nonzero generalized Laplace term assigns its distinct original columns to prescribed row blocks, giving nonsingular minors \(C_{\omega,t}\). Hence \(d_{t,\mathbf i}=\sum_{\omega:\mathbf i\ {\rm assigned\ to}\ t}\theta_\omega\) sums across blocks to the stipulated product profile.

Successive projections of the triangular raw map give length at least the sum of its diagonal lengths. The common-depth defect is at most \(\sum_\omega\theta_\omega v_p(\det C_{\omega,t})\); this does not assert equality with separately clipped indices.

For one endpoint set \(b=r(H)\) and use capacities \(\lambda_H=b\), \(\lambda_{P'}=\lambda_Q=1-b\). Each original label belongs to sectors whose capacities sum to at most one by the table. Use products of these capacities over the endpoints and slots. For positive word prices \(z_{\mathbf i}\), let \(G_{\omega,t}\) be the Gram matrix of the allocated sector columns at those prices, and \(G_t\) the full block Gram. Then \(G_t\succeq\sum_\omega\lambda_\omega G_{\omega,t}\). Concavity of \(\log\det\), applied to \((\lambda_\omega/\theta_\omega)G_{\omega,t}\), yields, for any fixed finite prime set \(\mathcal S\),
\[
 2\sum_{p\in\mathcal S}\log p\, e^{\rm strict}_{p,n,t}
 \le \log\det G_t-\sum_{\mathbf i}d_{t,\mathbf i}\log z_{\mathbf i}
       -m_t\sum_\omega\theta_\omega\log(\lambda_\omega/\theta_\omega).
\]
The saving per endpoint and slot is \((1-b)h(a_v/(1-b))>0\), where \(h\) is binary entropy. It is not the full sector entropy, since some labels occur twice.

For the [actual rectangular windows](rectangular-cuts-at-one-supporting-direction.md), intersect each allocated primitive piece with its original word cut before applying the map. The one-label laws are truncated normals: on label 1 the pieces are the upper part and band \([-u,-v]\); on label 3 they are the band \([v,u]\) and upper part, by the pair law. Choose a sector with weight \(\theta_\omega\), then a uniform active label; this gives the exact profile, with products across slots. The centered score and frequency laws have moment bounds \(e^{Cs^2}\) near zero. The total discarded rank across the disjoint allocation is \(O(M_N e^{-cN\eta_N^2})\), so at \(\eta_N\ge2N^{-1/8}\), \(n_N=\lceil N^{5/4}\rceil\) the length error is \(o(NM_N)\). This bounds the rank-correct defect from above for a fixed finite prime set. The padded orbit's limiting rate uses AP24c §4; no finite-depth equality under padding is asserted.

## 4. Exact limiting prime rate with unequal left indices

For a fixed prime \(p\), let \(I_0\) be the base strict raw image and \(I_\tau\) the widened raw image obtained by allowing each endpoint score to be at least \(-\tau\). For all depths \(I_0\) contains \(p^{H_p}\) times the full target, where one may take \(H_p=v_p(q_R)+\max_r v_p(q_r)\) by the two successive section maps. In a product write \(I_\tau^{[N]}\) for the *raw image of the tensor map on product primitive source cuts*, not the finite-level intersection product of nonprimitive output images.

Bumping each endpoint score to its positive part leaves the generic output flag unchanged. At positive thresholds replace a term on the negative right by its positive right section while retaining the left threshold, or replace a term on the negative left in its own right label. At nonpositive thresholds the strict section fills. The disjoint-grid convolution proof of [AP-007.24b §2](one-cut-formula-for-the-full-mixed-determinant.md#2-geometric-concentration-and-the-upper-estimate) therefore gives the same output law for the bumped sums; upper-cut atoms are kept. For fixed \(\tau>0\), put \(K_N=\lceil(2N\eta_N+N^{3/4})/\tau\rceil=o(N)\). An admitted input with more than \(K_N\) slots having an endpoint below \(-\tau\) lies in a single bumped sum tail at \(N(\alpha_R+\alpha_L)+N^{3/4}\). The output rank of that exceptional list is \(O(M_N N^{-1/2})\) by the output variance bound. All other admitted inputs lie in the join of products of the widened cuts with at most \(K_N\) relaxed slots.

Multiplying these latter images by \(p^{H_pK_N}\) puts them in \(I_\tau^{[N]}\). Replace one relaxed slot at a time, applying the [primitive-factor image rule](primitive-products-at-every-depth.md#1-statement) with the other primitive **source** slots; the replacement witnesses remain sums of products of those cuts. This also proves \(p^{NH_p}\mathrm{full}\subset I_\tau^{[N]}\). At depth \(n_N>NH_p\) the product index formula thus gives an uncapped deficit \(Nm^{N-1}\delta_p(I_\tau)\). The multiplication costs at most \(H_pK_N M_N\) in length. The exceptional list and the missing generic rank each cost \(O(n_N M_NN^{-1/2})\). After division by \(Nm^{N-1}\) all three costs vanish. This proves the lower limit \(\ge\delta_p(I_\tau)\). At the single base depth \(H_p\) the widened strips have \(O(\tau)\) rank, so \(\delta_p(I_\tau)\to\delta_p(I_0)\) as \(\tau\downarrow0\). The strict-section upper bound from §3 proves equality.

By the two successive product section maps,
\[
 \boxed{\Delta_p=2a^R_v\,v_p(q_R)
       +a^L_v\sum_r d_r^R\,v_p(q_r).}
\]
Taking the primewise limits gives a finite-support all-prime sum. This does not imply uniform summability of moving-prime errors at finite depth.

## 5. Exact example and boundary

For \((a^R_u,a^R_v)=(7/8,3/4)\), \((a^L_u,a^L_v)=(5/6,2/3)\), \(q_R=2\), and \(q_r=(2,7,2,7)\), the right profile is \((7/8,1/8,1/4,3/4)\). Thus \(\Delta_2=9/4,\ \Delta_7=7/12\), with zero at all other primes. The intermediate bands have positive rank and the left losses differ at the same prime.

The old zero-half section has endpoint mean \(\mathbb E|S|\) because its shifts average to zero, strictly below \((\mathbb E|S+u|+\mathbb E|S+v|)/2\). Chernoff bounds its retained rank in the true windows by an exponentially small fraction.

In the reverse left order, normal tail ratios make the label 4 cut larger than the sum of the other cuts at high thresholds. Quotienting by that sum leaves a positive-rank contribution on \(e_1+qe_2\), which depends on \(q\). Thus equality of the generic flags is not implied by the zero-threshold section alone.

# RA157–158 — Formal boundary splitting and the secondary common-bottom residue

**Track:** F0.5c-E, E-021 (supplements E-019/020). **Pins:** main e820404a10d9e1662a34999868559e3fcbc56354 (CP-066), E18 b48952639ba4f271c86fd97fdeea347f08dc64f2, C27 d340a8eb83fe68ee64e425bede4d2173e919942d. Inputs are AP19/20, AP34a, AP35, AP42a, AP43, AP48a, CB38–41, RA41/70/84 and RA151–156 at their stated scopes. The constructions here are on actual Tate parameter families and their formal boundary restrictions, with subsequent local specializations. They are **not** a new arithmetic specialization of the entire series ring to a number field or a proof of the absolute supported trace. In particular a relative restriction fiber is not identified with a geometric Gysin support complex.

## RA157. Both marked boundary rows select a nonzero original residual, with a precise integral distinction

Fix a primitive positive triple a+b=c>32 with three active channels, and a retained even weight k (the real comparison below uses k=4). Write U for the indexed three-dimensional space of AP19, with its Bernoulli-normalized basis g_a,g_b,g_c. Put η=g_a+g_b+g_c, ξ_a=g_b−g_c, ξ_b=g_c−g_a, ξ_c=g_a−g_b, v=a g_a+b g_b−c g_c=bξ_a−aξ_b. The two marked conditions are P=span(η,v), not just η. With e_i=η∧ξ_i, let f be CB38's functional, f(e_a)=a, f(e_b)=b, f(e_c)=−c; write n_i=f(e_i), allowing the sign for c. Thus B/K ≅ U/P and f gives a fixed rational coordinate on it. Freeze these coefficients on the following local families.

At a coefficient prime p active in channel i, take the split Tate parameter t with q=t² (use the even-weight nonsplit identification of AP19/GT7). The actual local isolated section is −1 and the moving sections are ±t. Use the actual compatible finite theta-moment constructions on the one-variable series subring of RA84, R_0=Z[[t]][1/t]⊗Q, with V=Sym^k H_{t²}(1). We use continuous cochains from the finite coefficient systems, and rationalize at p. The two relevant maps out of R_0 are to the formal Laurent field F=Q_p((t)) (here t is an indeterminate), and to Q_p by substituting the actual nonzero Tate half-nome of positive valuation. They are distinct maps; there is no claimed arithmetic specialization F→Q_p. Denote the former cohomological restriction by bdy. Its target retains the whole class, not only the valuation residue.

Let R_ref be AP42a's actual reference class on the Kummer parameter curve. Let C=C_{p,k} be the constant cyclotomic class of that formula in the bottom Tate line. AP42a gives on the formal Laurent field, for the three *raw* theta classes,
\[
 bdy(E_i)=b_kR_{\rm ref}+C,\qquad
 bdy(E_j)=b_kr_kR_{\rm ref}\quad(j\ne i).
\]
Indeed the proof of AP42a identifies the monomial classes on G_m, not just at one Q_p-point. The positive-order factors vanish in every finite Kummer coefficient after Laurent-field restriction: on their root extensions they are units congruent to 1 in the t-adic topology and hence have roots by characteristic-zero Hensel. The zero row is precisely the constant cyclotomic moment. The compatible finite reductions and the same ordinary symmetric-power normalization give the displayed identity after rationalization. This argument uses the actual finite moments, not the disputed higher-coordinate vertical specialization of AP38.

Use α_k=1/[b_k(1−r_k)] and β_k=1/[b_k(1+2r_k)] for the inverse Bernoulli eigenvalues (sum-zero plane and sum line). Both are nonzero and unequal. On the indexed coefficient vector x=Σ_j x_j g_j with s=Σ_j x_j the exact boundary is
\[
 bdy(x)= x_i R_{\rm ref}
   +\left(\alpha_k x_i+\frac{\beta_k-\alpha_k}{3}s\right) C . \tag{157.1}
\]
The two boundary terms are independent whenever C≠0 in rational cohomology. The normalized t-adic residue of R_ref is one. The constant class injects by inflation-restriction using the inertia invariants, the bottom Tate line, and hence is not a relation with R_ref. In particular
\[
 bdy(\eta)=R_{\rm ref}+\beta_k C,\qquad
 bdy(v)=n_i R_{\rm ref}+\alpha_k n_i C.
\]
Their determinant in this boundary basis is n_i(α_k−β_k)≠0. The nonvanishing hypothesis C≠0 holds at two by AP48a, including the actual 96/215 test fiber, and at p=3,k=4 by AP43. AP43/48b and the certified finite tests in later C notes give further sufficient cases. We make **no** unconditional nonvanishing claim at every odd prime. If C vanishes, these two boundary rows do not give a splitting.

**Exact boundary section.** Under C≠0, ker(bdy|U)=Q_p ξ_i and bdy|P is an isomorphism onto the boundary image. The unique representative of U/P in this kernel is
\[
 S_i(x)=x-\frac{s}{3}\eta-\frac{x_i-s/3}{n_i}v . \tag{157.2}
\]
The formula defines a projector on the indexed span, not a pure coefficient morphism. For ξ_j it gives precisely (n_j/n_i)ξ_i. Its image is an actual family class; it is nonzero after the prescribed local specialization by AP35. In particular the representative of the unit coordinate of CB38/41 is X_i/n_i, where X_i=ξ_i is the original moving-pair class in the Tate realization, up to orientation. The normalized residue subtraction of CB38 does nothing to this representative. Both original marked classes were used in defining the projector. We did not insert an auxiliary detector which vanishes on the original pure coefficient.

This has an actual derived realization on the family: set
\[
 \mathcal B(V)=\operatorname{fib}\bigl(R\Gamma(R_0,V)\to R\Gamma(F,V_F)\bigr).
\]
At rational coefficients H^0(F,V_F)=0 since every graded piece of the Kummer filtration is a positive Tate twist over the constant field Q_p. Consequently H^1 of this fiber injects into family H^1 with image the boundary-vanishing subgroup. The selected class has a unique cohomology lift to the fiber. Its specialization, by composition with the fiber map, is the actual class X_i/n_i, not just a scalar boundary symbol. This is a relative boundary construction: the full unmodified two-mark diagram and its nonzero boundary arrows remain recorded in the triangle. It is not a claim that the two marked global cups vanish.

### Exact normalized local readout

In the orientation of AP35/42, the first projected Kummer logarithm of X_i is ±u_k F_0(t), with u_k a fixed nonzero rational normalization and F_0(t)=Σ_{r>0 odd} σ_{k+1}(r)t^r/r. Its valuation is exactly d'+v_p(u_k), where d'=v_p(t)>0. This follows directly by the leading term and the strict inequalities rd'−v_p(r)>d' for odd r>1. At odd active primes v_p(n_i)=d'; at active two it equals d'+4 (retain the AP35 corrected contact).

Normalize the logarithm by log_p(1+p) at odd p and log_2(5) at two, so the integral logarithm of principal units has image Z_p. These denominators have valuations ε_p=1 (odd) and 2 (dyadic). On f-coordinate 1 the resulting functional, applied to the **boundary-split** class, has order
\[
 v_p(u_k)-4\mathbf1_{p=2}-\epsilon_p .
\]
On p times the unit coordinate it therefore has order 1+v_p(u_k)−4·1_{p=2}−ε_p. This is independent of every contact depth and includes the actual dyadic fiber. The nonzero readout is well-defined on the marked quotient via (157.2), not via a logarithm on the unsplit pure quotient (which need not annihilate the marks).

On the actual M_p=p Q_p^0 of CB41 the finite comparison with this normalized scalar lattice is two-sided with summed absolute logarithmic discrepancy O_k(1+log G_*) over the active places at which C≠0: use (41.1), u_0∈{1,3}, and the fixed nonzero u_k. CB41 compares the original CB16 exterior with M with its stated cost. This is **only a local readout**, different from a common rational comparison to an independently metrized line; in particular this estimate does not include an Archimedean norm for the scalar targets or an assertion at inactive places. Nor is the lift necessarily integral in a family or supported gauge lattice.

### A necessary linear cost for the naive *family* boundary lattice

There is a decisive difference between this local logarithmic readout and equipping the lifted family class with its actual, unmodified integral cohomology lattice before specialization. Give the boundary fiber the integral-image lattice from the integral finite-coefficient cochains (or even allow the larger integral image from ordinary H^1(R_0,T_p), on the same line). Any integral-image class in its rational span must specialize integrally at every allowed point, in particular t=p, of depth one. This follows simply by functoriality of finite étale cochains. At that test point the normalized log of X_i has order 1+v_p(u_k)−ε_p. Thus an allowed scalar h_p multiplying the family X_i necessarily satisfies
\[
 v_p(h_p)\ge \epsilon_p-1-v_p(u_k).
\]
The same necessary bound holds on a family boundary lift. At an active prime, the actual CB41 source contains pD_k/u_0 times f-coordinate 1. Its image under the unique split section is (pD_k/u_0)X_i/n_i. Therefore any forward family-lattice comparison using this section costs at least
\[
 \bigl(v_p(n_i)-2+\epsilon_p-v_p(u_k)-v_p(D_k)+v_p(u_0)\bigr)_+\log p. \tag{157.3}
\]
This test does not estimate an unidentified integral supported model; it rules out using the *unmodified* family integral-image lattice as that model. Already at fixed weight four and p=3, take a=3^{2N}, b=a+1, c=2a+1, N≥1 with c>32. All three channels are active (b has exactly one factor of 2 and a nontrivial odd factor). C_{3,4}≠0 by AP43. The lower bound (157.3) at that one prime is 2N log 3−O(1)=h−O(1), h=log c. Thus the raw family boundary splitting is not an affordable one-sided comparison even though its actual-fiber logarithm is primitive up to fixed normalization. An integral support modification accounting for that difference and a new common real realization are still needed.

The result is a nonzero readout of the original indexed line on the stated local boundary family, but not a solution of RA151/155 as global geometric support problems. In particular no algebraic divisor correction in interior parabolic cohomology is claimed.

## RA158. The full formal boundary of the synchronized secondary stencil

On the actual RA84 ring R=Z[u,u^{-1}][[t]][1/t]⊗Q use the common-bottom Kummer coefficient H with bottom Z_p(1) and independent tops e_0,e_r. Node m has q_m=(tu^m)² and maps its top to e_m=e_0+me_r. Use the original degree-k ordinary symmetric coefficient V=Sym^k H(1) with its shared bottom, and restrict to F'=Q_p(u)((t)), with u indeterminate. The restriction proof of (157.1) applies to each node with parameter tu^m (a formal unit multiple of t). Keep all tagged node injections, not just their images. Put δ_std for the connecting map of Sym^{k+1}H→Sym^{k+1} of its top quotient, identifying the kernel by multiplication by the bottom. In the normalization of AP34a/AP42a, the reference at node m is exactly
\[
 R_m=\frac{1}{2(k+1)}\,\delta_{\rm std}(e_m^{k+1}).
\]
Indeed the identification i_k in AP34a multiplies the bottom inclusion by k+1, and AP42a divides the resulting reference by two. This normalization also gives the correct top Kummer class κ(tu^m). Every zero-order bottom cyclotomic moment maps to the identical class C in the common bottom.

For fixed x in indexed label space let x_i be its isolated residue coordinate, s its coordinate sum, and x^{(m)} the genuine class at node m. Use any consecutive stencil of order k+1, c_m=(-1)^{k+1-j} binom(k+1,j) for m=m_0+j, 0≤j≤k+1 (the RA41 order-five stencil at k=4 is m_0=−2). Its formal boundary after summing the actual classes in the common coefficient is exactly
\[
 bdy\!\left(\sum_m c_m x^{(m)}\right)
     =x_i\,\frac{k!}{2}\,\delta_{\rm std}(e_r^{k+1}). \tag{158.1}
\]
Proof: the bottom constant from (157.1) cancels since Σc_m=0. Expand (e_0+me_r)^{k+1} and take the finite difference; the only surviving monomial is (k+1)! e_r^{k+1}. Use linearity and functoriality of the actual connecting map. No inference from mere vanishing of the first logarithm is made. The right-hand class lies in Sym^k H_{u²}(1) on the common top e_r and bottom. It has zero t-inertia residue; its projection on the e_r^k top Kummer line is x_i(k+1)!κ(u²)/2. This is nonzero when x_i≠0, by the u-adic valuation of u², even though its t-adic valuation is zero. Thus the uncentered stencil is **not** generally boundary-zero. Merely keeping the t-residue would erase this genuine relative-unit class.

For either zero-isolated-residue direction x (including the odd and even alternating directions on the Tate chart), (158.1) gives a genuine lift of the secondary class to the formal restriction fiber for V. The explicit correction for an uncentered direction is the indicated polynomial connecting class in the e_r-subsystem, defined already on R. Subtracting it gives a boundary-zero lift, but changes the original secondary class; keep the correction separately. At weight four the relevant fixed scalar in (158.1) is 12, and the top projected Kummer factor is 60. These factors are not units at every coefficient prime. Do not divide them away without the marked lattice cost.

The whole construction is functorial on the tagged common-bottom diagram. More precisely apply the restriction-fiber construction to the maps of cochain diagrams, **retaining the original diagram and its boundary diagram in the exact triangle**. The preexisting affine/node-relation and equal-trace kernel triangles survive by exactness of finite limits in the stable category. This is not an assertion that every H^1 kernel is unchanged by passing to the fiber; the connecting groups of the triangle remain. Any nonzero relative/curvature evaluation on the original class from RA41/70–71 continues to be its evaluation through the fiber map when the class is boundary-zero. The polynomial correction and its own curvature data must be retained for nonzero-boundary tags. No global specialization of the full synchronized ring or proof of a global nonzero residual dual is obtained.

Finally the cup of the boundary-zero class with any genuine rational constant Kummer tag from RA149 has a canonical relative cup lift at the level of cochain fibers: use the R-cochain module structure on the fiber of restriction, with twists added. Equivalently multiply the cochains and their formal boundary nullhomotopies. This implements the two paths of RA152 with the original residual representative and its actual formal boundary, not a declaration that both cup obstructions vanish. Nonvanishing of that higher cup at a fixed arithmetic specialization is not inferred (its cohomological group can vanish). It is a precise boundary-relative cochain coupling, not yet the required independent arithmetic residual pairing.

## Verification and scope

The accompanying check_e19_boundary.js was executed with exact integer arithmetic: it checks (157.2) on standard and difference generators, the finite-difference identity underlying (158.1) in weights 2–16 and eleven shifts, and the leading valuations of finite AP35 sums through odd exponent 39. The analytic tail inequality in the proof gives the full power-series claim. This computation does not calculate Galois cohomology or independently verify AP42a, RA84, or AP48. Full proofs use those named project inputs, whose exact statements and proofs at the pinned files were inspected. The new comparison is to the *actual* formal Laurent boundary with its constant bottom class, not to a normalized scalar log residue alone.

# AHE0 — Semistable integral Hodge extension: exact starting lattice and size

Coordinator launch note, CP-079. Route H (R1 of the Support rescreen), F0.7a-H / F0.5c-H. Credit Support for proposing arithmetic Hodge-extension size as a separate degree mechanism and for the elementary rank-one size identity. The underlying arithmetic extension theory is due to Jean-Benoît Bost and Klaus Künnemann. The following is a deduction from established integral de Rham theory and elementary Hodge/lattice algebra. It is not a new unconditional conductor-height bound, an actual Weierstrass lattice computation, or a supported arithmetic KS identification.

## 1. Actual integral object over Z

Let E/Q be a semistable elliptic curve with section, and X its minimal regular proper semistable model. Write W=H^0(X,omega), with omega the relative dualizing sheaf, and B=H^1(X,O_X). Use the usual cohomological flatness of this genus-one model with section. Serre duality identifies B with W^vee. Let

$$
L=\mathbb H^1(X,[\mathcal O_X\to\omega]),\qquad
U=\mathbb H^1(X,[\mathcal O_X\to\Omega^1_{X/\mathbf Z}]).
$$

The complexes have degrees 0,1. The first is Cais's dualizing complex (the differential factors through the natural map from ordinary differentials); the second is **truncated** ordinary de Rham, not an assertion about the untruncated complex. The canonical maps go to the common smooth generic de Rham space. Cais, *Canonical integral structures on the de Rham cohomology of curves*, [Ann. Inst. Fourier 59 (2009), 2255–2300](https://doi.org/10.5802/aif.2490), Proposition 5.7, Lemmas 6.4–6.5, Theorem 6.7 and Remark 6.9, gives the canonical exact Hodge sequence for L and the comparison injection for U on these models. Theorem 6.7 and (6.15) of Remark 6.9 give, locally over every Z_p,

$$
\operatorname{length}\operatorname{im}
 \bigl(d:H^1(\mathcal O_X)\to H^1(\Omega^1_{X/\mathbf Z})\bigr)
 =\operatorname{dRcond}(E/\mathbf Q_p)
  -\operatorname{Effcond}(E/\mathbf Q_p)=0 .
$$

Indeed the two conductors are equal in the semistable case. This use is restricted to regular semistable models, with no multiple fiber and the stated cohomological hypotheses. The efficient conductor at a split multiplicative fiber is one: at a regular node after an étale localization the chart has xy=p times a unit. The ordinary cotangent maps injectively to the dualizing line with image (x,y)omega (the relation y dx+x dy is retained). A generator of W restricts to a generator of the dualizing line on the fiber; on an I_n cycle this follows from the nonzero opposing residues on the normalizations of its components. Thus a global invariant differential is ordinary at the nodes exactly when its scalar is divisible by p. For nonsplit multiplicative reduction use faithfully flat unramified descent of this calculation. At a smooth fiber there is no condition. In particular with N=N_E the squarefree conductor of this semistable curve,

$$
0\to W\to L\to B\to0,\qquad
0\to NW\to U\to B\to0,\qquad L/U\simeq W/NW.
$$

The map between the two Hodge sequences is the actual natural inclusion on the left and the identity on the right. The earlier Support index J=[B:ker(d)] is therefore 1. The conductor contribution is one p-layer, regardless of the number of nodes or the discriminant depth of the fiber. This statement concerns the truncated ordinary lattice, not the entire integral de Rham comparison at an additive or wild fiber. The AT-1 curve and a general Legendre/Frey family must be checked at 2; no semistability over Q is assumed there.

## 2. Canonical splitting congruence, not an arbitrary metric

Choose a primitive invariant differential w in W, and the dual quotient generator b in B. Choose any integral lift v of b in L. Because U maps onto B, there is a unique r mod N with

$$
U=\mathbf Z Nw+\mathbf Z(v+rw).
$$

This is not an optimally selected congruence class. It is determined by the actual integral model. More intrinsically, at each bad p apply the map of hypercohomology to the quotient of dualizing by ordinary differentials, whose degree-one sheaf is supported at the regular nodes. The kernel is U_p, by the comparison of the two complexes. Since L_p/U_p has length one and w has nonzero image, the value of the map on v is a unique scalar times the value on w over F_p. Its negative is r_p. In the split node picture this scalar is obtained by evaluating the dualizing component at the node in a valid hypercohomology representative. A local representative, coboundary invariance, and the actual basis of L_p must be justified before using a Weierstrass formula. The congruences r_p determine r by CRT, but no auxiliary denominators are introduced: this is a computation of the existing sublattice, not a cheap global map asserted by CRT. A change v->v+mw changes r->r-m.

Give H^1_dR(E_C) its actual Hodge metric, compatible with the real structure, and take induced submetric on W and quotient metric on B. In the real invariant space write

$$
v=v_\perp+\alpha w,\qquad v_\perp\perp w,\qquad
u=\|w\|,\quad v_B=\|b\|.
$$

The Hodge orthogonal splitting is fixed by the geometry. By the Bost–Künnemann logarithmic size convention over Q, the integral splittings of U give the exact formula

$$
\begin{aligned}
s(U)
 &=\log(u/v_B)+\log\min_{m\equiv r\pmod N}|\alpha+m|\\
 &=\log(Nu/v_B)+\log\operatorname{dist}((\alpha+r)/N,\mathbf Z).
\end{aligned}
$$

The zero-distance case is s=-infinity, not a removable exception. The proof is simply to subtract the orthogonal lift from every integral lift v+(r+Nj)w. The admissibility condition uses the actual induced norms. With a fixed standard cup/Serre/Hodge normalization, v_B is a fixed constant times u^{-1}, and h_F=-log u up to the corresponding fixed convention. In particular

$$
2h_F-\log N+s(U)\le O(1)
$$

follows from dist<=1/2. A uniform lower estimate s(U)>=-epsilon h_F-C_epsilon, if independently established on the relevant family, would give the desired semistable conductor-height leading coefficient. A mere upper size bound, nonzero arithmetic Atiyah class, or lower bound on the **normalized distance alone** does not give that estimate, since s(U) includes log N-2 h_F. Do not prove the lower size bound by first using the desired conductor-height inequality. The quantitative magnitude of the unnormalized splitting defect u/v_B times min|alpha+m| is the target.

The decomposition also gives a safe period formula for alpha. For an oriented symplectic homology basis write Omega_i=int_gamma_i w and P_i=int_gamma_i v, using the de Rham comparison to evaluate the actual class v. Then

$$
\alpha=\frac{P_1\overline{\Omega_2}-P_2\overline{\Omega_1}}
 {\Omega_1\overline{\Omega_2}-\Omega_2\overline{\Omega_1}}.
$$

The denominator is nonzero, and alpha is real in the conjugation-compatible convention. This follows by writing v=alpha w+beta conjugate(w) in Hodge cohomology. It is independent of the symplectic basis. Express it via quasi-periods or E_2^* only after proving the actual integral basis and normalization. No numeric alpha or r for 11a1 has been calculated in this note.

## 3. Necessary guards and possible routes forward

Cais's canonical L is self-dual under the cup pairing (Proposition 5.8), and U has index N. The full determinant can thus be exactly controlled while the Hodge line still has unknown slope; an integral polarization by itself does not solve the individual height problem. This is also the negative-control interface to Support R2. The Hodge-extension route may proceed on its own actual E and N; it need not first identify the high-weight CB100 line. However any proposed transfer to the project cornerstone, arithmetic KS, or higher marked coefficient must preserve actual marks, local arrows and costs. Do not claim a positive same-object comparison until there is a theorem doing so.

A semistable conductor-height inequality for varying number fields needs the **normalized** number-field size, degree/discriminant and all integral base-change corrections. A bounded extension degree is not itself a bounded discriminant. Even the semistable curve case over Q does not automatically imply sharp abc; use the actual Frey/Legendre relation, stable model, dyadic correction and h(j) versus h_F estimates, with uniform constants. Check CM and isometric splitting cases separately; do not declare nontriviality for every model. Quantitative period or modular-form estimates must be proved with the required dependence on heights and conductor, not inferred from qualitative transcendence. See H-001 for the staged tasks and stop/go gates.

## References and evidence

- Bost–Künnemann, *Hermitian vector bundles and extension groups on arithmetic schemes I: Geometry of numbers*, [arXiv:math/0701343](https://arxiv.org/abs/math/0701343), Adv. Math. 223 (2010), 987–1106; Part II, *The arithmetic Atiyah extension*, [arXiv:0807.4374](https://arxiv.org/abs/0807.4374). Part I is the size convention and base-change theory; Part II constructs an actual arithmetic Atiyah class. They are not cited for an unproved lower size estimate.
- Künnemann's Oberwolfach Report 1/2005, printed p.56, [report page](https://ems.press/content/serial-article-files/45975#page=52) explicitly describes the semistable conductor-height/size example. Credit the classical framework; the displayed congruence and rank-one formulas here are direct deductions, not a claim of priority for an unpublished result.
- Cais, [full article](https://archive.numdam.org/articles/10.5802/aif.2490/), Prop.5.7–5.8, Lemmas 6.4–6.5, Theorem 6.7, Remark 6.9 equation (6.15). The actual relevant theorem text and hypotheses were checked in the PDF text. The attempted web page-image fetch for Cais failed in this session; no visual verification is asserted. For H-001 recheck the full proof, especially the identification of the efficient conductor, before implementing the formula on further models.

Status: AHE0 is an elementary/consequence calibration under these specified classical hypotheses, independent expert review pending. No new asymptotic size bound or central proof gate.

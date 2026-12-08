# AP63 — Rational vertical specialization by horizontal monodromy and moment contraction

> **C16 status update.** [AP67](40-ap63-audit.md) independently re-derives the key modern rational comparison and contraction in AP63 and checks its theorem hypotheses. CP-054 also audits the key source interface. No external expert approval, no historical AP47 identification or integral comparison is asserted. GT28 is a separate modern proof with its own Taylor/transport review requirement.

**Status (CP-C15, C-009):** a new proof of the explicit rational specialization of the actual classical multiplicative moments, using modern relative semistable and de Rham comparison theorems. This replaces the missing historical-ring argument AP47 *for the rational period formula*. It does not identify the historical Tsuji/Faltings ring, prove an integral horizontal comparison, or remove the genuine pure Frobenius modification. Independent review of the theorem applications and proof is required.

## AP63a. Work on a smooth unit circle, not a horizontal log boundary

Let \(K/\mathbb Q_p\) be finite, \(K_0=W(\kappa_K)[1/p]\), and fix \(w_0\in K^\times\) with \(v_p(w_0)>0\). Put
\[
 R_0=W(\kappa_K)\langle z,z^{-1}\rangle,\qquad
 R=\mathcal O_K\langle z,z^{-1}\rangle,\qquad
 \mathfrak X=\operatorname{Spf}R,\quad w=w_0z .
\]
This is a smooth formal torus over \(\mathcal O_K\), with the standard vertical log structure. Its generic fiber is the unit circle; both \(w\) and \(1-w\) are units on that generic fiber. The unramified model \(R_0\) has Frobenius \(z\mapsto z^p\). We do not try to evaluate a horizontal boundary period ring at a vertical point.

For every \(n\ge0\), use the ordinary symmetric-power Kummer moment \(P_n(w)\) of AP34a, pulled back to this circle from \(\mathbb G_m-\{1\}\). Denote its actual integral extension by
\[
 0\longrightarrow V_n=\operatorname{Sym}^n L_w(1)
 \longrightarrow E_n\longrightarrow\mathbb Z_p\longrightarrow0 .
\]
Here \(L_w\) is the Kummer extension of \(\mathbb Z_p\) by \(\mathbb Z_p(1)\). Rationalize coefficients when applying period functors. The compatible finite moments specify the integral local system (the finite \(H^0\) groups satisfy Mittag-Leffler, as in AP34/AP53). No guessed filtered module is being used.

At every classical point over a finite extension \(F/K\), \(L_w\) is semistable and its monodromy is nonzero. Its pure symmetric coefficient has strictly negative Hodge degrees and Frobenius slopes. The dimension argument of AP22a/AP53 applies over every such \(F\): the unique Frobenius-fixed top lift in a semistable extension has one possible scalar monodromy parameter and \((n+1)[F:\mathbb Q_p]\) arbitrary filtration parameters. Such strict filtered extensions are weakly admissible by the subobject degree inequalities. This dimension equals that of \(H^1(F,V_n[1/p])\) by local Tate duality and Euler characteristic: \(H^0(V_n[1/p])=0\), and the dual Tate-twisted invariants have dimension one. Hence all the actual classical stalks of \(E_n\) are semistable. Moreover the projected extension is the Kummer class of \(1-w\), by the norm of \(1-Z\) over \(Z^{p^r}=w\) at each finite level. Since \(1-w\) is a unit, its monodromy parameter is zero. In the actual filtered \((\varphi,N)\) extension the monodromy of the fixed top lift is therefore zero: it can only lie in the slope \(-1\) eigenspace and projection to the top Tate quotient is injective on that eigenspace.

**Comparison inputs and their scope.** Use Guo–Yang, *Pointwise criteria of p-adic local systems*, arXiv:2409.19742v1, Theorem 1.1 (7.2), Convention 3.11, Theorems 4.12, 4.17(ii), 4.21(ii) and 5.5(ii). These give full-rank \(D_{\mathrm{st},R_0}\) on this small smooth affine formal torus and its natural isomorphism after \(K_0\to K\) with \(D_{\mathrm{dR}}\), preserving the connection; the nilpotent monodromy is horizontal. The underlying isocrystal is actual, not a weak one in this full-rank situation. For pullback of \(N\) we will only use Frobenius-compatible maps of the unramified models (5.5(ii) and the proof's semistable version of diagram (35)). At a point the comparison is the classical one. Use Liu–Zhu, *Rigidity and a Riemann-Hilbert correspondence for p-adic local systems*, arXiv:1602.06282, Theorem 3.9(ii)–(v), for pullback, filtration by subbundles, Griffiths transversality and tensor compatibility of the de Rham functor. Exactness for the indicated sequences follows also by checking ranks and strictness at every classical point (classical de Rham comparison is exact on de Rham representations). These theorems have no small-weight Fontaine–Laffaille hypothesis. All formal models used in this application are smooth, including when \(p=2\). The Guo–Yang preprint is an explicit theorem dependency.

## AP63b. Calculate the actual de Rham connection

Use the standard compatible Kummer and cyclotomic bases \(e_0,e_1\) and \(\tau=\log[\epsilon]\) on a pro-étale root cover. Let
\[
 A=e_0-\frac{\log([w^\flat]/w)}{\tau}e_1,\qquad B=e_1/\tau.
\]
The ratio in \(\mathcal O B_{\mathrm{dR}}^+\) has theta equal to 1, so its logarithm is in filtration one. The Kummer cocycle and the action on \(\tau\) give invariance under changes of the root trivialization. These are actual sections of \(D_{\mathrm{dR}}(L_w)\) in the relative period sheaf, not the disputed historical crystalline stalk. The logarithm has derivative \(-d\log w\), since the Teichmuller root system belongs to the horizontal \(A_{\inf}\) factor. Thus
\[
 \nabla A=B\,d\log w,\qquad \nabla B=0.
\]
The frame is Hodge-adapted: \(A\) generates the filtration-zero top lift and \(B\) has degree \(-1\). This can be checked at every classical point using the same invariant vectors and the usual Kummer filtered-module calculation. It is also compatible with the standard Hodge-to-eigenframe shear \(A=a+\log_p(w)b\) in AP38.

For the rational pure coefficient use \(B_j=A^{n-j}B^j\otimes b_{\mathrm{Tate}}\) for \(0\le j\le n\), where \(b_{\mathrm{Tate}}\) is the horizontal final Tate frame. Write \(D=z\,d/dz=w\,d/dw\) on this circle. We get
\[
 \nabla_D B_j=(n-j)B_{j+1},\qquad \nabla_D B_n=0 .
\]
Its filtration zero is zero, and filtration \(-1\) is precisely the line generated by \(B_0\).

The extension \(D_{\mathrm{dR}}(E_n)\) has a unique analytic filtration-zero lift \(f\) of 1, by the strict filtered exact sequence and the filtration subbundle theorem. Griffiths transversality and the constant top quotient force \(\nabla_D f=h(z)B_0\) for an analytic function \(h\). Projection of the extension onto its top pure Tate quotient is the actual Kummer extension of \(1-w\), as observed above. The analogous explicit de Rham Kummer calculation for that parameter gives \(\nabla_D f=D\log(1-w)B_0\) after projection. Since projection identifies the filtration \(-1\) line, it determines the full derivative:
\[
                    \nabla_D f=-\frac{w}{1-w}B_0.                 \tag{63.1}
\]
In particular this connection formula does not have to be imported from the historical polylogarithm differential equation.

## AP63c. Use horizontal monodromy to recover the actual splitting coordinates

Transport the actual relative \(N\) on \(D_{\mathrm{st},R_0}(E_n)\otimes_{K_0}K\) to \(D_{\mathrm{dR}}(E_n)\) by the full-rank comparison. It is horizontal, and functorial for the pure subobject and constant quotient.

To identify \(N\) in the above frame and its value on the top lift, it suffices to specialize at \(z=\zeta\), all prime-to-\(p\) Teichmuller units in finite unramified extensions \(K'/K\). Indeed their residues run over \(\overline{\kappa_K}^{\,\times}\), and a nonzero analytic function on the unit circle, after scaling to have maximal coefficient norm 1, reduces to a nonzero Laurent polynomial with only finitely many roots. Thus these evaluations are Zariski dense for analytic identities on this affinoid. The point map comes from \(R_0\to W(\kappa_{K'})\), \(z\mapsto\zeta\), a Frobenius-equivariant map; equivalently base-change unramified first and then take this section. The hypotheses of Guo–Yang 5.5(ii) are met, and the injective \(D_{\mathrm{st}}\) base-change map is an isomorphism at the point because both dimensions are full. Its compatibility with the de Rham base-change isomorphism is the semistable version of their diagram (35) and follows from the indicated period-sheaf morphisms. The chosen uniformizer of \(K\) stays a uniformizer in \(K'\); we use the same semistable variable at these points. No ramified evaluation of a non-Frobenius-compatible horizontal chart is needed.

At such a point the Kummer module calculation gives \(NA=cB\) and \(NB=0\) with one fixed nonzero constant \(c\), the valuation of \(w_0\) up to the sign/normalization of the semistable variable. Indeed \(v_p(w_0\zeta)=v_p(w_0)\), and a change of the branch of the comparison changes the pure top by a multiple of \(B\) without changing \(N A\). Consequently by density the actual relative monodromy satisfies
\[
                N B_j=c(n-j)B_{j+1}.
\]
It kills the constant top quotient, and \(Nf\) lies in the pure subbundle. At the same points the absolute Frobenius-fixed lift \(e\) of 1 satisfies \(Ne=0\) (AP63a), so \(Nf=N(f-e)\) there. This also holds if the branch of the absolute comparison is changed: the monodromy-zero lift is unchanged under the corresponding exponential of \(N\). The coefficient of \(B_0\) in \(Nf\) is therefore zero at every such point and identically zero by density.

For \(n\ge2\) define the following genuinely analytic functions using the actual monodromy operator:
\[
        u_j=\frac{(Nf)_{j+1}}{c(n-j)},\qquad 0\le j\le n-1 .
\]
At every Teichmuller point these are exactly the first \(n\) actual filtered-minus-fixed coordinates of \(P_n(w)\), in the Hodge frame. Set \(U=\sum_{j=0}^{n-1}u_jB_j\). Then \(N(f-U)=0\). Horizontality of \(N\), (63.1), and the constant top quotient imply \(\nabla_D(f-U)\in\ker N\cap D_{\mathrm{dR}}(V_n)=K\langle z,z^{-1}\rangle B_n\). Hence
\[
  D u_0=-\frac{w}{1-w},\qquad
  D u_j=-(n-j+1)u_{j-1}\quad(1\le j\le n-1).                   \tag{63.2}
\]
We have not presumed analyticity of a family of absolute Frobenius-fixed lifts. Instead these \(n\) coordinates are recovered from the actual analytic operator \(N\) and actual analytic filtered lift.

Expand in Laurent series in \(z\). The derivative \(D\) multiplies the coefficient of \(z^m\) by \(m\), and its constant coefficient is zero. For \(j\le n-2\), the next equation forces the constant coefficient of \(u_j\) to be zero. All nonconstant coefficients are then determined by (63.2). Comparing with the convergent expansion of \(-w/(1-w)\) gives
\[
       u_j(z)=(-1)^{j+1}(n)_j\operatorname{Li}_{j+1}(w_0z),
       \qquad 0\le j\le n-2,                                  \tag{63.3}
\]
where \((n)_j=n!/(n-j)!\). Negative Laurent coefficients vanish. The last recovered coordinate may have an integration constant, and \(N\) never recovers the very last pure coordinate. Neither is silently set to zero.

## AP63d. Eliminate the two missing constants by an actual moment map

Fix the desired weight \(k\ge0\) and take \(n=k+2\) in the preceding construction. The normalized repeated contraction of symmetric powers using the actual Kummer augmentation \(L_w\to\mathbb Z_p\) is a rational coefficient morphism
\[
 \operatorname{Sym}^n L_w(1)\longrightarrow\operatorname{Sym}^k L_w(1),
\quad A^{n-j}B^j\otimes b_{\mathrm{Tate}}\longmapsto
 \frac{(k)_j}{(n)_j} A^{k-j}B^j\otimes b_{\mathrm{Tate}}
\]
for \(j\le k\), zero for \(j>k\). It sends the pure \(n\)-th power of any top-one lift to its \(k\)-th power. More precisely multiplying the morphism by \(n!/k!\) makes it integral, and on every finite moment it sends the corresponding weighted tensor to \(n!/k!\) times the lower weighted tensor. It follows by passage to the compatible finite traces that the rational map sends the actual \(P_n(w)\) to the actual \(P_k(w)\). No denominator is erased in an integral comparison; only the rational identity is needed here.

At the point \(z=1\), the semistable and filtered maps preserve the two distinguished lifts, because both the Frobenius-fixed lift and the filtration-zero lift of 1 are unique in these negative-weight extensions. Applying this contraction to (63.3) yields the full actual splitting:
\[
 \boxed{\quad s_{k,j}(w_0)=(-1)^{j+1}(k)_j
          \operatorname{Li}_{j+1}(w_0),\qquad 0\le j\le k.\quad} \tag{63.4}
\]
This works for any \(w_0\) of positive valuation in any finite \(K/\mathbb Q_p\). Thus every classical point of AP53's annuli has the claimed *actual* parameters. The displayed series are rigid analytic on the annuli and satisfy AP58's triangular derivative identity, with the normalization fixed by the actual first Kummer logarithm. In the actual relative de Rham bundle on each annulus the unique filtered lift \(f_k\) exists by Liu–Zhu, and the same Kummer-frame and top-projection argument gives its derivative (63.1). Consequently subtracting the vector (63.4) gives an analytic horizontal section whose value at every classical point is the unique absolute Frobenius-fixed monodromy-zero top lift. This proves the claimed interpolation and connection identity in the de Rham realization of the actual local system. It does not require the absolute fixed-lift functor to be a priori an analytic functor on the whole annulus.

In the eigenframe the intrinsic coordinates are the binomial shear of (63.4) by \(\log_p(w_0)\), exactly (38.1); the distinction is essential. The sign branch matches the actual top logarithm. With AP34b/AP42a, functoriality and the convergent class decomposition give the full rational AP32/AP42b positive-order period vectors, including at the bad dyadic Tate point. This is an independent replacement for the **rational specialization** requirement of AP47, with the cited modern comparison inputs, not an identification of its historical relative period ring. The annular objects remain those of AP53 (same actual étale local systems and associated point realizations). We have not proved comparison of the integral coefficient objects on a horizontal log boundary, a higher original-model log-prismatic pushforward, nor a free removal of AP36/A90's pure Frobenius factor. No AP4 claim follows.

**Source audit for this proof.** Guo–Yang arXiv:2409.19742v1, printed pp.2 (Theorem 1.1), 30–31 (Convention 3.11 and period sheaf construction), 38–40 (Theorems 4.9, 4.12), 42 (4.17 and its following remark), 44–45 (4.21), 48–50 (5.5 and diagram (35)), 58–59 (5.20); Liu–Zhu arXiv:1602.06282, pp.24–25 (3.9). Checked the relevant theorem statements, hypotheses and comparison diagrams against page images. Guo–Yang's theorem is used as stated for a finite-rank integral local system on a small smooth vertical formal model, not as a horizontal period-ring identification. The remaining proof is the actual Kummer connection, monodromy, Laurent expansion and moment contraction above. Independent expert review and kernel verification of the new argument remain pending.

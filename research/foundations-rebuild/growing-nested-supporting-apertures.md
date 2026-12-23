# A growing nested family of separately generated apertures

This extends the [fixed-third aperture comparison](an-interior-aperture-in-separately-generated-supporting-images.md) in the same original fixture, not arbitrary overlaps, moving coefficient parameters or a common real lift. Keep both fixed endpoint readings \(A,B\), their original right array, the same \(q\), and the same original Gaussian score paths as in the fixed-third proof. At slot count \(N\) let \(\mathcal A_N\) be any finite set of \(k_N\) intermediate aperture readings in \([A,B]\), where the pair-2 left aperture is the only varying item. Each \(I_{s,N}\) is generated separately from its own original right and left supporting cuts, with common tolerance \(\eta_N\to0\), \(\eta_N\ge2N^{-1/8}\), and either no frequency filter or frequency widths at least a fixed positive multiple of \(\eta_N\), centered at each reading’s true original profile. Let \(M=6^N,\ h_N=\lceil N^{5/4}\rceil,\ J_N=I_{A,N}\cap I_{B,N}\).

For each fixed prime \(p\),
\[
 C_{p,h_N}\!\left(J_N,\ J_N\cap\bigcap_{s\in\mathcal A_N} I_{s,N}\right)=o(NM)
 \quad\text{if}\quad \log(1+k_N)=o(N\eta_N^2).
\]
The bound is intrinsic in \(J_N/p^{h_N}J_N\); it does not assert that reduction commutes with the meet of the actual images. The dependence on the number of cuts enters only in one rank-deletion charge, and the approximation of the actual anchor by the strict anchor is paid once.

## Uniform primitive retention, not uniform per-reading rate asymptotics

At each \(s\) let \(S_s\) denote the strict product and \(K_s\) its image after the original supporting cuts and any frequency filter. For fixed \(N,s\), on each original name the strict source is on its original score paths, each endpoint score cut is in that same one-frame word path, and the two ends are disjoint supports. Thus \(K_s=S_s\cap U_s\) for the rational span \(U_s\) of \(K_s\), with \(K_s\subset I_{s,N}\); this is the same primitive restriction inside the strict source as in the fixed-third theorem. No single compatible choice of original word across \(s\) is asserted.

The strict unconditioned one-slot score mixture has a uniform exponential moment for \(s\in[A,B]\). For either endpoint, the expectation of \(e^{t|Y|}\) is \(1/6\) times the sum over the 24 original named strict domains of the corresponding original score integrals. Each domain is a subcut of the fixed named source, and the uncentered score shifts are bounded on the compact aperture interval. The integrals are therefore dominated uniformly by the full shifted Gaussian marginal integrals. This argument does not divide by a possibly small moving-sector rank and does not use independence between the two scores inside a moving cell. The same domination gives a uniform bound for the centered second exponential moment on a small interval of parameters, so
\[
  \mathbb{E} e^{t(Y-\mathbb E Y)}\le e^{C t^2}
\]
there, for either sign of \(t\), with \(C\) independent of \(s\). The means \(\mathbb E Y\) are the true supporting means throughout the compact interval by the strict-section calculation. Use independent slots and \(t\) proportional to \(\eta_N\) to obtain the score omission \(CMe^{-cN\eta_N^2}\), uniformly in \(s\). The optional frequency omissions have the same bound by the bounded indicators and the stated common lower bound on their widths. In particular
\[
 \operatorname{codim}_{X_N\otimes\mathbb Q} U_s\le CMe^{-cN\eta_N^2}.
\]
The proof requires the known actual rate only at the fixed anchor \(A\). It does not need a rate approximation uniform in \(s\).

## Compare to the strict meet once

Set \(S_*=\bigcap_{s\in\mathcal A_N} S_s\). At the fixed prime the strict conductor \(p^{NH_p}X_N\) is contained in every \(S_s\), hence in \(S_*\), with \(H_p=v_p(3)+\max_r v_p(q_r)\) independent of \(s,N\). The fixed-anchor outside length at depth \(h_N\) satisfies
\[
 \mathcal E_A(N,p)=\operatorname{len}\!\left(\overline{I_A}/(\overline{I_A}\cap\overline{S_A})\right)=o(NM)
\]
by its known rate equality and its retained sublattice \(K_A\). Bars mean ordinary images in the common ambient reduction at depth \(h_N\). Because \(S_*\) contains \(p^{h_N}X_N\) eventually, the image of \(J_N\) in \(X_N/S_*\) is computed from \(\overline{J_N}\subset\overline{I_A}\), without identifying actual reduced intersections. Separating its portion outside the strict anchor gives
\[
 \operatorname{len}_p\big(J_N/(J_N\cap S_*)\big)
 \le \mathcal E_A(N,p)+\operatorname{len}_p\big(S_A/(S_A\cap S_*)\big).
\]

At \(2,7\) the common original right section is invertible locally. Apply the AP26V joint chain frame to the finite ordered set of these apertures and the endpoints, with the same \(q\) on each fixed original right name. For a rank-random one-slot strict axis either the exponent is constant or it has one fair signed jump at a threshold gap. The jump exists with probability \(2r_p(a_B-a_A)/6\), where \(r_2=1/4,\ r_7=3/4\). Conditional on the original right name, jump location and the moving slots, the jump signs are equiprobable and independent across slots. Ordering the jumps, any strict exponent relative to the anchor is a partial sum (with all tied jumps taken together); the positive excess of the maximum gives the strict anchor index exactly. Doob's \(L^2\) maximum bound on the ordered partial sums, followed by Jensen, proves
\[
 \operatorname{len}_p\big(S_A/(S_A\cap S_*)\big)
 \le 2M\sqrt{2Nr_p(a_B-a_A)/6}.
\]
This bound is independent of \(k_N\) and remains valid if the apertures approach one another as \(N\) grows. At \(3\) the strict left images are onto locally, so the fixed **integral** right section gives exactly the same \(S_s\), without using its inverse. At other primes outside \(2,3,7\) the strict image is full. For all those primes the strict anchor index is zero.

## Final intrinsic truncation

Inside \(J_N\cap S_*\), impose all of the rational spans \(U_s\). Since \(\mathcal A_N\) is finite at each \(N\), this is a primitive restriction of rank loss at most \(C k_NM e^{-cN\eta_N^2}\), by the intersection codimension inequality. It is contained in every \(S_s\cap U_s=K_s\), hence lies in the desired actual ordinary meet. Its intrinsic depth-\(h_N\) length costs at most \(C h_N k_N M e^{-cN\eta_N^2}\) in addition to the just-estimated finite anchor index. Thus the complete bound has three terms: \(\mathcal E_A(N,p)\), the uniform strict \(O(M\sqrt N)\), and \(C h_N k_N M e^{-cN\eta_N^2}\). Because \(N\eta_N^2\ge 4N^{3/4}\) and \(h_N/N=O(N^{1/4})\), the displayed arity condition makes the last term \(o(NM)\).

There is no claim for an arbitrary or infinite set of actual readings at fixed \(N\), a new prime clock, an unrelated coefficient array, or an assembly of separately projected groups. On the ordinary towers the argument uses a finite list at each \(N\) and the existing exact primitive splittings; it does not claim uniformity in an external discretization mesh. The fixed-third strict two-slot digit is unchanged, and the proof gives no lower bound for such a digit in the actual supporting images.

# AP62 — Arithmetic defect of the geometric channel switches

This note responds to C-008 and the concurrent main CP-052, CB36–37. It uses their actual bounded geometric switches, not an assertion of a new arithmetic isomorphism.

Write \(\xi^{(i)}=g_j-g_l\) in the cyclic orientation of CB36, \(\eta=\sum g_i\), and \(e_i=\eta\wedge\xi^{(i)}\). The stable Hodge sections \(\sigma_i\) of CB36 give the geometric switch \(e_i\mapsto r_{ij}e_j\), \(r_{ij}=\sigma_i/\sigma_j\). Write \(W^{(i)}_p=\operatorname{res}_p(\xi^{(i)}-\rho_p(\xi^{(i)})\eta)\) for CB37's actual unscaled alternating class, in the zero-projected-valuation local cohomology space.

At an odd active prime in channel \(i\), with contact \(d=v_p(t)>0\), \(v_p(r_{ij})=d\) for \(j\ne i\). The first projected logarithms of \(W^{(i)}_p,W^{(j)}_p\) have valuations \(d+v_p(u_k)\), \(d+v_p(u_k/2)\), respectively, by AP35 and the orientations of AP42. At an odd prime these valuations agree. Consequently the arithmetic switch defect
\[
 B_{ij}=W^{(i)}_p-r_{ij}W^{(j)}_p
\]
has projected logarithm of exact valuation \(d+v_p(u_k)\): the second term has strictly greater valuation. In particular the bounded geometric switch does not directly intertwine even these two projected arithmetic logarithms.

At an odd prime \(p>k+2\) of good normalization (including unit denominators for the two marked class combinations), both classes are integral in the actual rational-image lattice. Since \(d>0\), the reduction of \(B_{ij}\) modulo \(p\) equals that of \(W^{(i)}_p\). For \(1\le d\le k+1\), CB28 implies that this is primitive with first surviving grade \(d-1\). This is a genuine residual arithmetic class that must be retained by a relative switch.

In particular, on the balanced square-numerator family \(a=p^2,\ b=a+1,\ c=2a+1\), at the selected prime \(p\) and fixed retained \(k\ge4\), take \(p\) sufficiently large for the good normalization and \(J_{k,a}=p^{-1}\mathbf Z_p e_a\) of CB30. The alternate carried line has local generator \(pe_j\), and \(r_{aj}\) has order two, so the geometric switch identifies the carried lines up to a unit. The ordinary arithmetic correction on that same source generator is \(p^{-1}B_{aj}\), of exact order \(-1\) in the integral-image lattice. Thus an intertwining correction extracted into that ordinary lattice incurs \(\log p\) per fixed retained weight. This does not contradict the active-place one-sided bound of CB37, which allows changing the local test rather than intertwining both arithmetic tests. Nor does it rule out an independently defined relative target that retains the primitive defect with a different realization. In particular no claim of a large-deficit subfamily is made.

This proof depends on the actual first logarithm, finite residual-grade theorem, and CB36–37's geometric tensor ratio, not on AP47. It supplies a test for the common arithmetic switching law requested in C-008; the law itself and its two-sided global/real cost remain open. The pure source ideal of AP36/A90 is not removed by this calculation.

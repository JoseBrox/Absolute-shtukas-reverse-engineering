# CP-052 / CB36–37 — All three collision channels and bounded geometric switching

**Track:** D/main, F0.5c. **Status:** new uniform real exterior estimate and exact rational lattice comparisons, on the pinned AP19/AP24/AP16 and CB9/CB13–16 inputs. An alternative selected-channel family and actual local forward estimates are obtained. No common global arithmetic regulator or independent lower bound, no RAG-P1, no AP4.

## CB36. Uniform nondegenerate exterior norms for every selected channel

Use a primitive positive triple \(a+b=c\), \(c>32\), with all three channels active. Relabel the two summands so \(a\le b\). Write \(h=\log c\), \(h_\infty=\log(c/a)\), \(Y=K(1-a/c)/K(a/c)\ge1\). Retain even weights \(k\ge4\) through the AP20 cutoff \(K_*\). Omitting the fixed weight two does not affect a growing-rank estimate; we do not assert the alternative real minors at weight two here.

Write \(g_{k,i}\) for the rational coordinate of the AP19 normalized class at channel \(i\in\{a,b,c\}\), and \(\eta_k=\sum_i g_{k,i}\). Choose cyclic orientations for
\[
 \xi_k^{(a)}=g_{k,b}-g_{k,c},\quad
 \xi_k^{(b)}=g_{k,c}-g_{k,a},\quad
 \xi_k^{(c)}=g_{k,a}-g_{k,b}.
\]
Put \(W_{k,i}=\mathbb Q\eta_k+\mathbb Q\xi_k^{(i)}\), \(e_k^{(i)}=\eta_k\wedge\xi_k^{(i)}\). Give each space the actual AP24 polarized real regulator metric (on its indicated real span) and each exterior line its induced metric. CB9 proves nondegeneracy and the estimate for \(i=a\). We prove for the other two choices
\[
 \log\|e_k^{(i)}\|_\infty=O(k\log(2+k+Y)),\qquad i=b,c.
 \tag{36.1}
\]
In particular the metrics on all three selected planes are positive definite. The theorem does not assert nondegeneracy of the full three-dimensional regulator.

### Proof of the alternative real minors

Use precisely the central and adjacent Hodge coordinates of CB9 (with their fixed signs removed). Set \(r=k/2+1\ge3\); write
\[
 f(m,n)=(m^2+n^2Y^2)^{-r},\qquad
 g(m,n)=\frac{m^2-n^2Y^2}{(m^2+n^2Y^2)^{r+1}}.
\]
The term \((0,0)\) is omitted. For a character \(\chi\) write \(v_\chi=(\sum\chi f,\sum\chi g)\). In the CB9 conventions the isolated character is \(\chi_I=(-1)^n\), and the colliding characters are \(\chi_M=(-1)^m,\ \chi_{MN}=(-1)^{m+n}\) in some order. The \(\eta_k\) column is, up to its nonzero known weight normalization, \(V=(S,A)=(\sum f,\sum g)\) (the sum of the three characters gives the scalar \(2^{-k}-1\)). The alternative difference columns are, up to sign and the common difference normalization, \(v_I-v_M\) and \(v_I-v_{MN}\). The two Hodge-coordinate scale factors are nonzero and common to all columns at a fixed weight; CB9 and AP24 provide their explicit factors, including \(A_{\rm area}^r=(Y/\pi)^r\), the symmetric tensor binomial factors and the weight normalizations.

Let \(s_0=2\zeta(2r)\) and \(V_0=(s_0,s_0)\), the \(n=0\) contribution to \(V\). Let \(R_n\) denote the pair of untwisted row sums over \(m\) at \(n\ne0\); let \(H_n\) denote those sums twisted by \((-1)^m\). All row sums and their sums over \(n\) converge absolutely. Write \(R_o\), \(H_o\), \(H_e\), \(H_{\rm all}\) for the sums over the indicated odd, even nonzero, or all nonzero \(n\). Since \(\sum_{m\ne0}(-1)^m m^{-2r}=-c_r s_0\) with \(c_r=1-2^{1-2r}>0\), the three characters give exactly
\[
 v_I=V-2R_o,\quad v_M=-c_r V_0+H_{\rm all},
 \quad v_{MN}=-c_r V_0+H_e-H_o.
\]
Here and below the notation \(c_r\) is a real coefficient, not the third integer of the triple.

Use CB9's proved sign \(A\ge0\), and \(A<S\) (the strict inequality follows termwise since some \(n\ne0\)); put \(\theta=A/S\in[0,1)\). For \(n\ne0\), set \(B=|n|Y\). The function whose row sums compute the negative of the central-adjacent determinant against \(V\), divided by \(S\), is
\[
 Q_{\theta,r,B}(x)=(\theta-1)(x^2+B^2)^{-r}
                      +2B^2(x^2+B^2)^{-r-1}.
\]
Although this function need not be pointwise nonnegative, its Fourier transform is positive and nonincreasing on nonnegative frequencies. To see this with the exact constants, use the standard Gamma integral and Gaussian Fourier transform as in CB9, with
\[
 I_j(B,\nu)=\int_0^\infty z^{j-3/2}
                      \exp(-B^2z-\pi^2\nu^2/z)\,dz .
\]
The Fourier transform of \((x^2+B^2)^{-r}\) is \(\sqrt\pi I_r/\Gamma(r)\). Integration by parts in \(z\) gives
\[
 B^2 I_{r+1}=(r-\tfrac12)I_r+\pi^2\nu^2 I_{r-1}.
\]
Consequently with \(C_r=\sqrt\pi/\Gamma(r)>0\),
\[
 \widehat Q(\nu)=C_r\left[
 (\theta+1-1/r)I_r+\frac{2\pi^2\nu^2}{r}I_{r-1}
 \right]>0.
\]
Differentiating for \(\nu>0\), using \(I'_j=-2\pi^2\nu I_{j-1}\), gives
\[
 \widehat Q'(\nu)=-2\pi^2\nu C_r
 \left[(\theta+1-3/r)I_{r-1}
              +\frac{2\pi^2\nu^2}{r}I_{r-2}\right]\le0 .
\]
All integrals and differentiations are justified for positive frequencies by exponential convergence; continuity at zero follows by dominated convergence (and \(r\ge3\)). This is the reason for the lower weight restriction. Evenness, absolute convergence and Poisson summation apply to these row functions and transforms, just as in CB9. In particular for each \(B\ge1\),
\[
 0\le \sum_{m\in\mathbb Z}(-1)^m Q(m)
 =\sum_{\nu\in\mathbb Z+1/2}\widehat Q(\nu)
 \le 2\sum_{\nu\in\mathbb Z}\widehat Q(\nu)
 =2\sum_{m\in\mathbb Z}Q(m).
 \tag{36.2}
\]
For the middle bound, pair the half-integers of opposite sign and use
\(2\sum_{j\ge0}\widehat Q(j+1/2)\le2\sum_{j\ge0}\widehat Q(j)
\le2\sum_{\nu\in\mathbb Z}\widehat Q(\nu)\). The last inequality uses positivity. It is not a termwise sign assertion about \(Q(m)\).

Write \(D(V,U)=S U_2-A U_1\) for the real two-coordinate determinant. Formula (36.2) says \(D(V,R_n)\le0\), \(D(V,H_n)\le0\), and \(D(V,H_n)\ge2D(V,R_n)\). Hence
\[
\begin{aligned}
 D(V,v_I-v_M)&=-2D(V,R_o)+c_rD(V,V_0)-D(V,H_{\rm all}),\\
 D(V,v_I-v_{MN})&=-2D(V,R_o)+c_rD(V,V_0)-D(V,H_e)+D(V,H_o).
\end{aligned}
\]
Both are at least
\[
 c_rD(V,V_0)=c_rs_0(S-A)\ge 4Y^{-2r}.
 \tag{36.3}
\]
For the last bound, \(c_r\ge1/2,\ s_0\ge2\) and the two terms \(m=0,n=\pm1\) give \(S-A\ge4Y^{-2r}\). Thus neither alternative exterior direction degenerates, including on the square period lattice \(Y=1\). Reversing the orientation of a class difference reverses the sign but not the absolute determinant.

The common Hodge coordinate factors in AP24/CB9 multiply this determinant by \(Y^{2r}\exp(O(k\log(2+k)))\) in absolute value: the \(\pi\) powers, binomial factors and the two different weight normalizations contribute only that error. This bounds the full exterior norm from below by \(\exp(-O(k\log(2+k)))\), using that the two-coordinate projection has norm at most one. For the upper bound every character is bounded by one and the absolute row sums of central and all other coordinates are bounded by the untwisted \(S_r(Y)\le S_r(1)\), with the Hodge factors of AP24. Equivalently use AP24a's upper bound on the individual torsion regulators. The wedge upper bound follows by the product of the column norms. This proves (36.1) with the asserted uniform logarithmic error. No new motivic regulator normalization is chosen.

## CB37. The common geometric line, exact channel switching, and a one-sided ordinary local budget

Let \(n_a=a,n_b=b,n_c=c\) denote the three channel integers, and \(R_*\) the active radical. On each \(W_{k,i}\) make **the actual CB13–16 construction with the selected channel \(i\)**: intersect the AP20 cohomology lattice, carry every active residue by one layer, and partially enlarge the difference line \(\xi_k^{(i)}\) by the geometric divisor of the corresponding Hodge tensor
\[
 \sigma_i=(z(P)-z(Q))\omega^2=\pm(n_i/c)\omega^2\in L^{\otimes2}.
\]
The pair \(P,Q\) is the torsion pair other than the selected label \(i\); the stable Hodge line, differential and norms are those of AP16. This is a geometric choice from the actual marked curve. In particular it uses the same class-level construction as CB13–16, not a rescaling of the real regulator.

In the notation of CB13 put \(m_{p,i}=\lfloor-\log_p\|\sigma_i\|_p\rfloor\) and \(A_i=\prod_p p^{m_{p,i}}\). Exactly as for the original selected channel, AP16 yields \(A_i/n_i\in\{1,2\}\) and at an active place \(m_{p,i}=v_p(n_i)\). At a place where \(m_{p,i}>0\) and the residue is active, \(\xi_k^{(i)}\) is in its kernel. The finite residue contraction, reduced modification, and CRT proof of CB13–16 therefore apply unchanged with the channel labels permuted. Write \(J_{k,i}\) for the determinant of this actual relative carrying lattice. With the common AP20 denominators \(D_k,G_*\) of CB16 we obtain
\[
 D_k^2\frac{R_*}{A_i}\mathbb Z e_k^{(i)}
   \ \subset J_{k,i}\subset\
 G_*^{-2}\frac{R_*}{A_i}\mathbb Z e_k^{(i)} .
 \tag{37.1}
\]
The lattice for \(i=a=\min(a,b)\) is exactly the original CB16 block. The others are **new alternative selected planes** in the same class space, not assertions about a changed CB16 regulator. No independent integral comparison into ordinary cohomology is implied by these geometric partial enlargements.

CB9 and CB36 give uniformly in all three choices
\[
 \log\|e_k^{(i)}\|_\infty=\log(n_i/c)+O(k\log(2+k+Y)),
\]
using \(b,c\ge c/2\) for the alternatives. It follows directly from (37.1) that
\[
 \log\operatorname{covol}(J_{k,i})=\log R_*-h+
 O(k\log(2+k+h)+\log D_k+\log G_*).
 \tag{37.2}
\]
Also \(D_k^2(R_*/A_i)e_k^{(i)}\) is an actual carried integral element of that size up to the stated weight error. Thus for any single choice of channel, all retained weights \(k\ge4\) have the CB16 full-height leading term, and full-rank shortness and bounded carrying index in its large-deficit regime. This is a matched determinant and shortness calculation, not an independent lower bound.

### One specified common geometric line

There is a useful exact identification of the three geometric targets. Take \(M_{\rm geom}=L^{\otimes2}\) with its actual stable real Hodge metric. At finite places multiply the AP16 norm by \(p^{\mathbf1_{p\ \rm active}}\), i.e. make the reduced-radical lattice modification; take the unit ball of this norm as the finite integral lattice. The latter is a usual rank-one \(\mathbb Z_p\) lattice; replacing the possible fractional dyadic norm by its unit-ball gauge changes a norm by less than a factor two. This construction is independent of the selected channel. In the rational basis \(\sigma_i\) its local lattice is exactly
\[
 p^{\mathbf1_{p\ \rm active}-m_{p,i}}\mathbb Z_p\sigma_i.
\]
Indeed if \(-\log_p\|\sigma_i\|_p=m_{p,i}+\delta\), \(0\le\delta<1\), the inequality defining the unit ball is \(v_p(r)\ge\mathbf1_{p\ \rm active}-m_{p,i}-\delta\), whose integral rounding gives the displayed exponent. Its global lattice in that basis is \((R_*/A_i)\mathbb Z\sigma_i\).

The rational maps \(e_k^{(i)}\mapsto\sigma_i\) are nonzero isomorphisms of the rational determinant lines onto this common Hodge line. Equation (37.1) gives both finite directions with total positive logarithmic cost at most \(2\log D_k+2\log G_*+O(1)\) (or the same bound without the rounding allowance when using lattice gauges). At infinity CB13 for \(\sigma_a\) and the exact ratios of the tensors give
\[
 \log\|\sigma_i\|_\infty=\log(n_i/c)+O(\log(2+h_\infty)).
\]
Together with CB36/CB9 this proves a two-sided all-place comparison of these specified metrized rational lines at cost \(O(k\log(2+k+h)+\log D_k+\log G_*)\).

Contraction through \(M_{\rm geom}\) yields strict channel switches
\[
 \Phi_{ij}:e_k^{(i)}\longmapsto(\sigma_i/\sigma_j)e_k^{(j)}
       =\pm(n_i/n_j)e_k^{(j)},\qquad
 \Phi_{j\ell}\Phi_{ij}=\Phi_{i\ell}.
 \tag{37.3}
\]
The signs use the actual oriented torsion pairs. The maps are rational on the specified indexed determinant lines and their finite/real norms in both directions have the preceding sublinear bound. Their definition uses the tensor ratio; it does not assert an isomorphism of the two full arithmetic coefficient systems or preserve all separate indexed residue tests. This is a geometric switching operation, not an arithmetic polylogarithm comparison. Its common target already has
\(\log\operatorname{covol}(M_{\rm geom})=\log R_*-h+O(\log(2+h))\).
A second calculation of that degree does not independently bound it from below, and the maps do not satisfy RAG-P1 merely by being geometric comparisons.

### A genuine one-sided active-place benefit and its limitation

At an active Tate completion use AP19's normalized residue \(\rho_{p,k}\) (divide the nonzero local residue row by its actual corrected Tate depth), so \(\rho_{p,k}(\eta_k)=1\) and \(\rho_{p,k}(\xi_k^{(i)})=0\) in the selected channel, \(+1\) or \(-1\) in the others. Define the actual unscaled class map
\[
 e_k^{(i)}\longmapsto W_{p,k}^{(i)}
   =\operatorname{res}_p(\xi_k^{(i)}-\rho_{p,k}(\xi_k^{(i)})\eta_k)
   \in H^1(\mathbb Q_p,\operatorname{Sym}^k H_q(1))[1/p].
\]
Here the restriction and Tate identification are those of AP19/AP35/GT7, using the even-weight descent at nonsplit Tate primes. Its target norm is the actual saturated intersection of its rational line with the integral-image zero-valuation cohomology lattice. It is nonzero by the first logarithm of AP35 with the channel labels permuted. There is deliberately **no extra division by \(p\)** in this map: only a forward budget is being estimated. With an additional \(1/p\) normalization the budgets must be changed.

Since the normalized residue coefficients are integral and \(D_k\) clears the actual AP20 classes, \(D_kW_{p,k}^{(i)}\) is integral. From (37.1) the local positive log forward cost is therefore at most
\[
 [\max(0,m_{p,i}-1)+2v_p(G_*)+v_p(D_k)]\log p .
\]
Summing over the active places only gives the unconditional bound
\[
 B^{+}_{k,i,\mathrm{act}}\le
   \log\!\big(n_i/\operatorname{rad}(n_i)\big)+2\log G_*+\log D_k .
 \tag{37.4}
\]
At inactive dyadic and good places the displayed Tate contraction is not being defined; the inequality is not an all-place arithmetic comparison. At unselected active places an integral image may have a factor \(p\) from reduced carrying, and hence the inverse norm need not be small. We do not infer two-sided control from (37.4).

In the large good-normalization odd prime range (where the CB16 sandwich is equality locally), the exact signed log norm at a selected prime is \((d-1-\operatorname{ord}_{\Lambda}W)\log p\), with \(d=v_p(t)\). CB28 gives \(\operatorname{ord}_{\Lambda}W=0\) for \(1\le d\le k+1\), and CB29 or A112 gives sufficient deeper divisibility. CB34 gives a new exact dyadic test in its specified normalization and depth range; its rational scalar and dyadic depth correction must be retained. No AP47-dependent higher formula is needed for (37.4).

In particular, one can **globally choose a single alternative channel for a given input triple** to minimize the repeated-prime height in (37.4), and transport the resulting local forward maps back to the original CB16 line using (37.3). The additional finite norm cost is only the stated weight error. This improves the fixed-channel obstruction test. For a concrete infinite family, fix \(D\ge2\), let \(p\) tend through large odd primes and choose a prime \(b\) with \(p^D<b<2p^D\) (Bertrand's postulate); take \(a=p^D,c=a+b\). These are primitive balanced triples with three active channels eventually. The CB30 proof at the original selected \(p\) still gives linear cost for its unscaled full-class map (the proof only uses the contact \(D\) and \(h=D\log p+O(1)\)). With the alternative selected channel \(b\), the repeated-prime height in (37.4) is zero, so the active-place forward budget of the alternative local class tests, also after the bounded rational switch from the original source, is sublinear at each retained weight. This does **not** refute CB30: the maps extract different full classes. Nor does it give a common rational global arithmetic target for these local maps.

The limitation for the actual large-deficit task is important. For balanced triples with \(\log a,\log b\ge h-O(1)\) and \(\Delta=h-\log R_*\), put \(r_i=\log\operatorname{rad}(n_i)\). Then
\[
 \log(n_i/\operatorname{rad}n_i)
 =\log n_i-h+\Delta+\sum_{j\ne i} r_j+O(1)
 \ \ge\ \Delta-O(1)
\]
for each channel, since \(R/R_*\in\{1,2\}\). Thus the *upper bound* (37.4) need not be small in the very regime where one wants to use CB16 shortness. This is not a lower bound for the actual local operator costs. Genuine deeper directional divisibility and a new arithmetic comparison/independent degree estimate are still required. In particular one may not select a different local residue row at each prime, discard the expensive components, and call the resulting family a common rational map. A global relative operation implementing such selection with the boundary and primitive residual information retained is the next question. The geometric switches alone merely identify lines of the same height deficit.

## Verification and dependencies

The proof of (36.3) is analytic with explicit positive Fourier transforms, based on the actual AP24 and CB9 Hodge coordinates and sign. The accompanying check_channel_switching.js independently certifies both real two-coordinate minor inequalities at 35 specified pairs of weights and rational period ratios by integer interval summation and rigorous lattice tail bounds. For square truncation at \(L\), the absolute missing tail in each untwisted coordinate is at most \(8L^{2-2r}/(2r-2)\) for \(Y\ge1\), by the eight-per-radius shell count \(8j\); difference characters cost at most twice that. The script includes the finite rounding error, then bounds determinants by interval products. These are finite certified real-minor cases, not computations of the actual p-adic cohomology or comparison functors. The general estimate follows from the proof, not sampling. AP16, AP19/AP20, AP24, CB9, CB13–16, CB27–30, and AP35 at their pinned scopes are essential inputs. Independent expert review remains pending. No new independent lower bound or AP4.

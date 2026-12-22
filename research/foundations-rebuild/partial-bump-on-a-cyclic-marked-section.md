# Relative score transport around a cycle

Positive *absolute* score reserves do not resolve cycles in several matched-cut models. They are also unnecessary: in the example below, transporting a negative score with a fixed fraction of its depth recovered gives an exact prime rate, even though replacing every negative score by zero strictly enlarges the generic output flag.

## 1. Two obstructions to absolute reserves

In one [common affine Gaussian frame](scalar-disintegration-from-residue-ranks.md#1-criterion), suppose the positive columns form a basis in every open chamber of the right score hyperplanes. This follows from a generic strict-section isomorphism: the output rank is at most the coefficient rank, the active count is at least that rank almost surely, and its expectation equals that rank. For each chamber, the actual right inverse is the ordinary inverse of its coefficient basis on that chamber's primitive object. A transport arrow has reserve zero if its receiving score comes arbitrarily close to zero in chambers where its coefficient is nonzero.

On a generic affine line through a chamber, every nonconstant affine hyperplane is crossed once, with coincident crossings treated together. Let \(S\) be closed under predecessors of zero-reserve arrows. At a wall, the entering-to-departing block \(D\) of the basis change is invertible. No zero arrow enters \(S\), so both \(D\) and \(D^{-1}\) preserve the outside coordinate blocks in the respective directions. The numbers of outside columns entering and departing agree. For each departing \(s\in S\), take its dual row \(f_s\) in the basis just before its wall. The rows \(f_s\) are independent: on initially active departing columns, ordered by switch, their matrix is block lower triangular with identity diagonal. Each \(f_s\) annihilates every outside column, whether active there or inactive, the latter by the zero-arrow condition. If the receiver is nonconstant, its predecessor set contains no always-active constant label, since such a label has no negative source. The common kernel of the \(f_s\) has exactly the dimension of the outside active columns, which are therefore a basis of that fixed kernel on every interval. No outside column has a nonzero coordinate in \(S\) anywhere. The line can pass through any chosen chamber, and an arrow seen arbitrarily close to a wall on the line has reserve zero in genuine Gaussian chambers. Thus full and zero-reserve reachability coincide for nonconstant receivers. In particular absolute allowances cannot loosen any comparison inside a cyclic component in this common-frame model.

There is a separate obstruction on the incompatible centered charts of [AP-007.20d](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths). Take any product of those charts and use one centered named half-cut on a designated factor for each column, with the other factors free. Choose a named complementary half-cut on that factor as negative source. In the actual graph coordinates every strict section inverse is a rational coefficient matrix between copies of the common primitive object \(A_k\). A nonzero projection thus surjects onto some receiving \(A_k\) coordinate. On that coordinate a positive score increment restricts the designated half-factor to a proper subobject by its Gaussian marginal. No such projection has a positive absolute reserve. This argument does not replace the incompatible triple by scalar events.

The obstruction is specific to *absolute* reserves. For scalar matched pairs \(\pm(X-t_r)\), on a negative source \(r\) and a positive receiver \(s\) one has
\[
 X_s-(1-\gamma)X_r
   =|X-t_s|+(1-\gamma)|X-t_r|\ge(1-\gamma)|t_s-t_r|.
\]
Thus companion shifts Lipschitz in the switch location with constant \(1-\gamma\) pass the relative test below even inside a cyclic component.

## 2. A relative transport criterion

Use right scores \(X_r\) centered at their strict cut, and a generic right section isomorphism with inverse components \(\pi_s\). In right label \(r\), let \(G_r(y)\) be the generic left flag and suppose the original left cuts at a common threshold \(c_r\) form a section. Fix \(0<\gamma<1\). On each below-zero right source, or on named pieces of it, suppose that a projection of source score at least \(x\le0\) lands at receiving right score at least
\[
 (1-\gamma)x+a_{sr},\qquad G_r(y)\subset G_s(y-a_{sr}).
\]
Here the projection condition is an inclusion of actual right cut subobjects, not a correlation claim. Replace right scores by \(X_r+\gamma(-X_r)_+\), and left scores by their maximum with \(c_r\). Bumping the left alone leaves \(G_r\) unchanged because its section fills at \(c_r\). On a negative right piece, apply its strict inverse projections and use the indicated left transport. If the necessary receiving left threshold is below \(c_s\), use the full receiving left section at \(c_s\). Terms on positive right pieces already use their own label. These steps prove equality of the generic partial-bumped, original and strict-section flags, by rectangle grids in each column and disjoint product compatibility. No left integral transport is assumed.

If a fixed \(\gamma>0\) works near the chosen endpoint scales, the same section supplies the individual shift profile. At shifts bounded by \(\epsilon\), any original term whose right score is below \(-2\epsilon/\gamma\) or whose left score is below \(c_r-2\epsilon\) is raised by at least \(2\epsilon\) on bumping. The remaining off-section terms lie in fixed bands whose output image \(K\) has rank \(O(\epsilon)\) when the endpoint marginal densities at the cuts are bounded. For shifted full and section flags \(A_\beta,F_\beta\) this gives
\[
 F_\beta(t)\subset A_\beta(t)\subset
 \big(F_\beta(t)+K\big)\cap F_\beta(t-2\epsilon).
\]
Modularity and integration bound the section deficit by \(2\epsilon r(K)=O(\epsilon^2)\), establishing the supporting derivatives in the two scales and all individual shifts.

## 3. An actual cyclic example

Take the right array \(C(q_R)=(e_1,e_2,e_1+e_2,e_1+q_Re_2)\), \(q_R\notin\{0,1\}\), with the original AP20d scores
\((S_1+u_R,S_2-u_R,S_3-v_R,S_1+v_R)\), \(u_R>v_R>0\). Write \(d=u_R-v_R\). In the [asymmetric aperture section](exact-prime-rates-for-asymmetric-marked-cuts.md), the primitive pieces \(P',H,Q\) have active pairs \(14,13,23\), and \(R=H\oplus R_0\) with \(R_0\) the graph over \(Q\). Use actual negative complements \(Q,P,P',R\) on labels \(1,2,3,4\).

The right transport has the zero-reserve cycle \(1\to2\to3\to4\to1\). The first arc projects onto \(Q\); the second onto \(H\); the third onto \(P'\); the fourth onto \((1-q_R)H\). These pieces have positive-rank bands arbitrarily near the receiving cut, by the pair laws. On source 3 the projection into the low labels \(1,2\) is only into label 1 on \(P'\), with right score at least \(d\). On source 4, its piece \(H\) projects into low label 1 by the scalar \(1-q_R\), and the receiving score is **exactly** \(X_4+d\) on that same \(S_1\) band, where \(-d\le X_4<0\). On its piece \(R_0\), \(X_4\le-d\) and every receiver is strict. The two coefficient groups \(\{1,2\}\) and \(\{3,4\}\) each span the full right coefficient plane, so this is not a one-way block decomposition.

Give low labels \(1,2\) a left companion with original scores
\((S_1+U,S_2-U,S_3-V,S_1+V)\), \(U>V>0\). On high labels \(3,4\) add the scores \((a,0,a/2,a/2)\), \(0<a<d\), retaining the original four labels in each companion. The high center is \(a/2\), with aperture \((U+a/2,V)\). Each companion can use its own \(C(q_r)\): its rational flag is independent of \(q_r\) by the nested \(S_1\) column change. Coordinatewise,
\[
 G_{\rm low}(t)\subset G_{\rm high}(t)\subset G_{\rm low}(t-a).
\]
These are unequal flags and not just translates. Normal tail ratios of the leading label 1 force any translation to be \(a\); the geometric mean increases by at most \(3a/4\). Take \(0<\gamma<1-a/d\). On source 4 in \(H\), \(d-a\ge\gamma(-X_4)\). On \(R_0\), \((-X_4)-a\ge\gamma(-X_4)\). Source 3 has right reserve at least \(d>a\). Other transfers pay no left delay and receive a nonnegative right score. Thus §2 applies, uniformly near the given scales.

**Full bump really fails here.** Choose \(K\subset H\) with \(0<X_1<\eta<a\). On this band \(X_4<0\). Full bumping source 4 produces in receiver 1 a copy of \(K\) with left flag \(G_{\rm high}(t)\); the strict flag on the same band is contained in the product with \(G_{\rm low}(t-\eta)\). The restriction to \(K\) is the original pair-frame band projection, so it commutes with the section flag on receiver 1. At large \(t\), the leading Gaussian tail makes the former strictly larger, since \(a>\eta\). This is an actual marked rank difference, not just failure of a sufficient containment. The result uses partial bumping and makes no stability claim at \(a=d\).

## 4. Exact raw rate in the true rectangular windows

Let \(I_0\) be the base strict raw image, and \(I_\tau\) its widening by \(\tau\) at both original endpoint thresholds. The two successive section maps give \(p^{H_p}\mathrm{full}\subset I_0\subset I_\tau\), at all depths, with \(H_p=v_p(q_R)+\max_r v_p(q_r)\). In powers, the support profile is \(d_r^R d_{ri}^L/4\), where \(d^R,d^L\) are the respective asymmetric section ranks. Their section score integrals give the two supporting means. The one-label strict laws are products of truncated normal laws on disjoint supports. The multinomial frequency and actual score tests in [AP-007.24c](rectangular-cuts-at-one-supporting-direction.md) therefore omit \(O(M_Ne^{-cN\eta_N^2})\) of the strict rank, \(M_N=4^N\), by their centered exponential moments. Intersect each original label with its actual input rectangle before applying the map. This yields the strict index as an upper limit at \(n_N=\lceil N^{5/4}\rceil\).

For the lower bound fix \(p,\tau>0\). Apply [AP-007.24b §2](one-cut-formula-for-the-full-mixed-determinant.md#2-geometric-concentration-and-the-upper-estimate) by disjoint grids to the partially bumped score sums. The one-slot output flag is unchanged, so their output mean and variance are those of the original scores. The left bad-slot test is relative to that label's own center (zero or \(a/2\)). An admitted word with more than
\[
 K_N=\left\lceil(2N\eta_N+N^{3/4})/(\gamma\tau)\right\rceil=o(N)
\]
slots outside the widened cuts lies in a single upper tail of the bumped output of rank \(O(M_NN^{-1/2})\). Every other word is paid by multiplying by \(p^{H_pK_N}\), replacing relaxed slots one at a time through the widened original witnesses and the [primitive-factor rule](primitive-products-at-every-depth.md#1-statement) on the other source slots. The target of this substitution is the raw image of the tensor map on product primitive input cuts, not the finite-level intersection product of nonprimitive output images. That raw image contains \(p^{NH_p}\mathrm{full}\); its deficit at \(n_N>NH_p\) is the uncapped product index. Exceptional length, the cost of multiplication and the missing generic rank are \(o(NM_N)\). First send \(N\to\infty\), then \(\tau\downarrow0\); at the fixed base depth \(H_p\) the changed strips cost only \(O(H_p\tau)\). This proves the exact rate
\[
 \Delta_p=2a^R_v\,v_p(q_R)+a^L_v\sum_{r=1}^4d_r^R\,v_p(q_r).
\]
Indeed the strict index is that of the left maps on each primitive right cut, followed by the right map on the full left factor. The claim is primewise; the resulting limit has finite prime support, without an estimate summing finite-depth errors over moving primes. The padded orbit's limiting rate follows from AP24c §4.

For \(a^R_u=7/8,\ a^R_v=3/4,\ a^L_v=2/3,\ q_R=2,\ (q_r)=(7,2,7,2)\), take \(a=d/2\) and any \(0<\gamma<1/2\). The exact rates are \(\Delta_2=25/12,\ \Delta_7=3/4\), with zero at all other primes. The companion indices really differ at the same prime. The strict inequality \(a<d\) permits a single positive \(\gamma\) on a neighborhood of the scales. No endpoint-rate conclusion at \(a=d\), or procedure for arbitrary incompatible cycles, is asserted.

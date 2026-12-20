# The exact shared raw port on the weighted Beal opposite charts

**Result (outstanding, scoped).** The actual weighted triadic Beal charts have a sharp common domain for their literal raw second input. On that domain their upper conormal marginals are individually attainable, but the joint image is a twisted diagonal modulo independent noise. Separating the two raw inputs by one hidden parameter restores marginal independence and preserves both value readings. It is not a literal shared-port descent and does not identify this comparison with a different native folded receiver.

Continue the notation of the [linked upper conormal](openai-beal-weighted-linked-upper-conormal.md). Write \(P=y_2\) for the *same* raw input in both sheets, \(\xi_0=\xi\), \(x=\theta_0P\), \(v=\theta_1P\), \(a_s=s-s^3\), \(E=-24\). For a real valuation threshold \(b\), put \(I_b=\{z:v_3(z)\ge b\}\) in the coefficient valued field. A pair \(x,v\) from a literal Witt input already satisfies \(v-x^3\in E\mathcal O\).

## Exact admissibility, including value compatibility

Before the weighting by \(T^{-1}\), each sheet needs a parameter \(y_s\in A_{\inf}\) satisfying the actual second lower and first upper zero equations:
\[
 \theta_0 y_s=-d_s x,\quad \theta_1 y_s=-u_s v,\qquad
 d_s=D_s/r,\quad u_s=a_s/(r^3 E).
\]
For a single \(y\in A_{\inf}\) with prescribed evaluations \(t_0,t_1\), the exact criterion is \(t_0\in\mathcal O\) and \(t_1-t_0^3\in E\mathcal O\). Necessity follows by subtracting \(\langle t_0\rangle\); sufficiency is the actual lift \(\langle t_0\rangle+\xi_0\varphi^{-1}\langle(t_1-t_0^3)/E\rangle\). Both lower exact equations then recover the other parameters by their established integral substitutions. Thus a Witt input \(P\) is admissible on one sheet if and only if
\[
 v_3(x)\ge13/18,\qquad v-\lambda_s x^3\in I_{13/6},
 \quad\lambda_s=ED_s^3/a_s.
\]
Indeed \(v_3(d_s)=-13/18\) and \(v_3(u_s)=-7/6\). The other sheet imposes the same congruence with \(\lambda_{s'}\).

The two terms in \(\lambda_s-\lambda_{s'}\), from changing the cube of \(D\) and from changing the denominator, have valuations \(-1/4\) and \(-7/12\). For the first use \(v_3(D_s^3-D_{s'}^3)=-3/4\), since the ratio differs from one at \(1/4<1/2\); the least term in its cubing is unique. The denominator term is uniquely least. Consequently both sheets are admissible exactly when
\[
 v_3(x)\ge11/12,\qquad v-\lambda_s x^3\in I_{13/6}.
\]
In this range the displayed congruence automatically gives the Witt compatibility \(v-x^3\in E\mathcal O\). In fact \(v_3(\lambda_s)=-1\), so the least possible \(v_3(v)\) is \(7/4\); both value thresholds are simultaneously sharp by choosing \(v=\lambda_s x^3\) at \(v_3(x)=11/12\) and using the explicit Witt lift. After restoring \(T^{-1}\) the two sharp thresholds for *physical evaluations* are \(29/36,17/12\). The inequalities alone, without the indicated congruence, are not the admissibility criterion.

## The fibre has a twisted line, not two independent copies

At any admissible \(x,v\), choose the explicit lift of \(P\) and of each \(y_s\) just described; the prior linked chart gives its actual conormal basepoint. Differences of representatives with both values fixed lie in \(\xi_0\xi_1 A_{\inf}\). Indeed if \(\xi_1 W\) has zero \(\theta_0\) then \(W\) has zero \(\theta_0\), since \(\theta_0(\xi_1)\ne0\) in a domain. Vary \(P\) by \(\xi_0\xi_1 W\) **commonly**, and \(y_s,y_{s'}\) by independent \(\xi_0\xi_1 W_s,\xi_0\xi_1 W_{s'}\). The change in the actual upper numerator before division is
\[
 \xi_0\xi_1\big[(\widetilde s_1-\langle s\rangle)W+T^2\xi_0 W_s\big],
\]
and similarly on the opposite. Divide by \(\xi_1\) and evaluate with \(\theta_1\). The joint variation module is exactly
\[
 E(a_s,a_{s'})\,\mathcal O + r^3E^2 \mathcal O^2 .
\]
This derivation uses the upper canonical lift, not a reconstruction of its conormal from residues. All three free evaluation coefficients can be prescribed by actual Witt inputs. For literally fixed \(P\) only the independent \(r^3E^2 \mathcal O^2\) term survives. In particular the literal zero section \(P=0\) is smaller than the recomputed section \(x=v=0\), which still allows \(\xi_0\xi_1 W\).

Modulo this independent noise the true joint image is the graph with twist \(a_{s'}/a_s\) on \(I_{3/2}/I_{8/3}\). Both marginals separately are that whole band. Taking their product adds exactly one cyclic visible band, measured by \((U,V)\mapsto V-(a_{s'}/a_s)U\). At the literal control \(P=\xi_0\xi_1,\ y_s=y_{s'}=0\), the conormal pair is \((Ea_s,Ea_{s'})\) with both values zero. The separate marginal pair \((Ea_s,0)\) cannot occur jointly at that profile. Varying the hidden \(\xi_0\xi_1 W\) only on the opposite side gives the missing cyclic direction while keeping the two values fixed, and necessarily changes the literal shared input. This is minimality for the visible finite quotient, not a minimum-rank theorem for alternative encodings.

In physical conormal units the signal/noise levels are \(7/6,7/3\), so the stabilized lost valuation length is \(7/6\). At ordinary depth \(h\) in a finite coefficient control of ramification index \(e\) admitting the displayed valuation steps (one may take \(36\mid e\)), its visible module has length \(e\max(0,\min(h,7/3)-7/6)\). It is invisible at \(h=1\), has length \(5e/6\) at \(h=2\), and stabilizes at \(7e/6\) for \(h\ge3\). A finite field is chosen for the finitely many specified coefficient readings to the desired depth, as in the actual linked shadow; none is asserted uniform across depths or all profiles. The [native two-port section](two-q-ports-native-ray-router.md) motivates distinguishing the literal section from separate marginals, but no intertwiner to it or whole paired integrand is claimed.

The [exact replay](openai-beal-weighted-shared-raw-port-pullback.js) checks 159 sharp gate positions and 20 mixed-characteristic twist/marginal controls, with both normalizations and depths one through five. It models the proven valuations, not the proof of the Witt lift itself.

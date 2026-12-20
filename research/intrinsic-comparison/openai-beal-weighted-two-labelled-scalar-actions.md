# Two labelled scalar actions on the shared Beal port

**Result (outstanding, scoped).** The actual weighted shared Beal port cannot descend to the original native two-q receiver with one common coefficient action, already modulo \(3\). Its lower read and its upper *conormal* see opposite actions of the same Witt scalar; the upper value alone misses the obstruction. For the marked observations at every ordinary depth, one can describe the exact smallest faithful ring of two labelled actions. This repairs the observations only, not the original native section or a full intertwiner.

## Detect the obstruction on a literal shared input

Use the [actual weighted shared port](openai-beal-weighted-shared-raw-port-pullback.md) and its [linked upper conormal](openai-beal-weighted-linked-upper-conormal.md). Write \(I_b=\{z:v_3(z)\ge b\}\), \(v_3(3)=1\), and \(\theta_1=\theta_0\varphi\). For any integer depth \(H\ge1\), measure physical outputs modulo \(I_H\) after restoring the common weight. For the raw shared \(P\), set \(x=\theta_0 P,\ v=\theta_1 P\). Its admissibility is
\[
 v_3(x)\ge11/12,\qquad v-\lambda_s x^3\in I_{13/6},\qquad v_3(\lambda_s)=-1.
\]
At either sheet the actual lifted parameter has \(\theta_1y_s=-u_s v\) with \(v_3(u_s)=-7/6\). The restored upper conormal on the same input is
\[
 \theta_1(T)^{-1}\big(\kappa_s\theta_1(y_s)+n_s\theta_1(z_1)\big),
 \qquad v_3(\kappa_s)=2/3,\quad v_3(n_s)=3/2,\quad v_3(\theta_1(T))=1/3 .
\]
Here \(z_1\) is integral and may differ by sheet. Put \(v_3(x)=11/12\) and \(v=\lambda_s x^3\). The exact lift in the shared-port theorem applies, and \(\theta_1(y_s)\) has valuation \(7/12\) on both sheets. The first conormal term before weighting has valuation \(5/4\), strictly less than the second's \(3/2\) minimum. Consequently both upper conormals have valuation \(B=11/12\), while the lower physical value has valuation \(A=29/36\). The upper physical value has valuation \(17/12\), invisible at this first depth. The same inequalities bound all admissible outputs below by these respective valuations.

Choose \(i^2=-1\) in the unramified quadratic extension of \(\mathbb Q_3\) and take the canonical Witt lift \(\iota=[(i,-i,i,\ldots)]\). The two evaluations are \((i,-i)\). The raw linked equations are linear over \(A_{\inf}\); applying a scalar multiplies the lower and upper restored readings by its corresponding evaluated scalar. Thus on the constructed common input, \(\iota\) acts by \(i\) below and by \(-i\) on both conormals. A single physical scalar \(\beta\) at depth \(1\) would satisfy simultaneously
\[
  \beta-i\in I_{7/36},\qquad \beta+i\in I_{1/12}.
\]
This is impossible because \(2i\) is a unit. The actual [two native q retractions](two-q-ports-native-ray-router.md) use one common coefficient action, also for the gauge formulas \((s,t)\mapsto s(1,q_B)\) and \((s,t)\mapsto q_B^{-1}t(1,q_B)\). A comparison identifying both marked actions with that single coefficient action therefore fails, even after common scalar base change. This does not exclude comparisons in another category with two scalar tags.

On the special fibre \(x=v=0\), the actual \(P=\xi_0\xi_1\) has conormal valuation \(7/6\) and exhibits the upper action first at ordinary depth two. Literal \(P=0\) instead has only the independently adjustable noise of valuation at least \(7/3\). These sections are not interchangeable.

## Exact faithful observation ring

The simultaneous sharp profile proves that a scalar \(c\in A_{\inf}\) is representable on the marked depth-\(H\) observations by one common coefficient exactly if
\[
              v_3(\theta_1c-\theta_0c)\ \ge H-\frac{11}{12}.
\]
Indeed the lower and upper constraints on the common coefficient are congruences with moduli \(I_{H-A}\) and \(I_{H-B}\), respectively, with \(I_{H-A}\subset I_{H-B}\). They are compatible precisely as stated; in that case one may use \(\theta_0 c\) as effective coefficient on the observed outputs. The upper value has a weaker congruence because its minimum valuation is higher. On the unramified scalar subring \(a+b\iota\), \(a,b\in\mathbb Z_3\), the criterion is \(b\in3^H\mathbb Z_3\).

The smallest faithful quotient of the raw scalar ring acting on these observations has image
\[
 G_H=
 \left\{(\bar x,\bar v)\in(\mathcal O/I_{H-A})\times(\mathcal O/I_{H-B}):
             \bar v\equiv\bar x^3\bmod I_{\min(1,H-B)}\right\}.
\]
Both projections are well defined modulo the displayed congruence. Necessity follows from \(\theta_1c-(\theta_0c)^3\in E\mathcal O\), where \(v_3(E)=1\). Conversely choose lifts obeying that exact congruence: when \(H-B<1\), one may lift the upper class to \(x^3\); otherwise the congruence already holds modulo \(I_1\). The exact two-value lifting criterion then supplies the raw scalar. Faithfulness follows by testing the sharp lower and conormal readings. At \(H=1\) the second tag is the Frobenius read of the first modulo \(I_{1/12}\), with no separate digit, but it is not the same scalar action. For \(H\ge2\) the first projection has a nonzero vertical band \(I_1/I_{H-B}\) of length \(e(H-23/12)\) at a finite coefficient level of ramification \(e\) divisible by \(36\). This is a scalar observation band, not the previous hidden shared-input band. In particular \((x,x^3)\) on arbitrary representatives does not give a characteristic-zero additive section: \(8-1-1=6\) is visible in the vertical quotient at depth two.

## Why this is not a native diagram repair

On \(\mathbb Z_3[i]\), tagging the upper action by unramified Frobenius supplies precisely the two observations \((a+bi,a-bi)\). Installing those as independent actions on the old native columns would change its actual marks. In the selected CP326 chart the original weighted hyperplane contains \(U^4(E_{01}-E_{10})\) and every member satisfies \(h_{01}+h_{10}=h_{00}+h_{11}\). Multiplying the columns by \(i,-i\) gives \(-iU^4(E_{01}+E_{10})\), breaking that equation by \(-2iU^4\). The genuine section contains \(U^5(1,-1)\otimes q\); the split column actions likewise take it out of the literal \(q\)-sheet. In the original two-root branch \(v_3(U)=1/(7N)\) with \(N\ge1\), both defects survive modulo \(3\). Thus \(G_H\) describes a typed observation of the original shared raw input. It neither replaces that input nor preserves the old native section under a split action.

The [exact replay](openai-beal-weighted-two-labelled-scalar-actions.js) checks the congruence and visibility thresholds at ramification indices 36, 72 and 108 through depth five. These are ramified valuation controls, not a reconstruction of the Witt kernel.

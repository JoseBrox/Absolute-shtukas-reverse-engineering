# AP-007 · The weak padding bit blocks a fixed-compatible price witness

This is a restriction on a specific witness class for the [finite charged-copy inequality](AP-007-charged-copy-transfer-for-literal-mixed-seed.md), not a lower bound for the unrestricted price. It rules out preserving one proposed literal weak leg while trying to establish the required uniform refunded price.

Let \(L=\log 2\). Use the same literal \(D,Y,S=D+2Y\), profiles \((w_2,w_1)\), independent uniform \(W\in\{0,\dots,2^k-1\}\), and \(k\ge e\ge2\) as in the copy inequality. Write
\[
 X=2^eS+W,\qquad q=\zeta_{(w_2,w_1)}(X,Y),\qquad
 y=\zeta_{w_1}(W),\qquad G=I(W).
\]
Here \(y\) is the same labelled weak leg, not a resampled bit. If \(P(t)=(6+t(t-1))D+[24-2(6+t(t-1))]Y\), the actual quadratic
\[
 Q_e(t)=2^eP(t)-2(t-1)(t+3)W
\]
has \(Q_e(0)=6X\). Its two weak coefficients at zero span the two raw directions \(D-2Y,W\) over \(\mathbf Q\): they are \(-2^e(D-2Y)-4W\) and \(2^e(D-2Y)-2W\). Thus reading a weak \(W\) is a real proposal in this polynomial, not an artificial independent replacement. The obstruction below applies whenever that literal leg is retained, independently of whether further osculating transformations are legal.

## Generic and fixed pairings disagree

The exact absorption identity from the copy comparison is \(q\mathbin{\dot+}G=F\mathbin{\dot+}G\), with \(F=\zeta_{(w_2,w_1)}(S,Y)\). Since \(F\) is centered on the original record and \(G,y\) are centered on the independent padding, independent product splitting gives
\[
 \langle q\mathbin{\dot+}G,y\rangle=\langle G,y\rangle.
\]
Superadditivity makes \(\langle q,y\rangle\le0\), and acuteness for the full-norm finite point \(q\) and the centered finite \(y\) makes it nonnegative. Hence \(\langle q,y\rangle=0\).

At the fixed dyadic place the original full joint read is exactly \((X\bmod4,Y\bmod2)\), and \(X\bmod2=W\bmod2\). The exact full-norm reduction criterion gives fixed
\[
 \bar q=I(X\bmod4,Y\bmod2),\qquad
 \bar y=I(W\bmod2),\qquad
 \langle\bar q,\bar y\rangle=L .
\]
The weak information point is a literal nested factor, not merely a point of the same rank. In particular the unweighted sum of the two flags has generic norm \(2\sqrt L\); the fixed sum of their individual reductions has norm \(\sqrt{6L}\). One must not replace the reduction of the generic sum by that fixed sum.

## The penalty consequence

Call a candidate witness \((\xi,c)\) compatible with this weak read if
\(\langle\bar\xi,\bar y\rangle=\langle \xi,y\rangle\). Commuting reduction with \(\xi\mathbin{\dot+}y\) would imply this condition by norm preservation and polarization, so the condition is weaker than full compatibility. The nonexpanding reduction and the ordinary inner-product Lipschitz bound in both cones give
\[
 L=\bigl|\langle\bar q,\bar y\rangle-\langle q,y\rangle\bigr|
      \le 2\sqrt L\,d(q,\xi),\qquad d(q,\xi)\ge\delta=\tfrac12\sqrt L.
\]
Set \(T_1(z)=L\beta_2(z,sG)\) and \(g=sL\sqrt{kL}\). Each actual height witness has \(c\ge0\) and \(\operatorname{Lip}(T_1)\le g\). The fixed pairing bounds \(T_1(q)\le 2sL^2\): the fixed information read of \(q\) is the independent product of the low two bits of \(W\) and the low bit of \(Y\), so its inner product with the full \(W\) information point is \(2L\). Thus, at the input penalty \(\lambda'=\Lambda+g(\sqrt m+\sqrt{m-1})\) of the copy inequality, every such compatible witness has
\[
 c-T_1(\xi)+\lambda' d(\xi,q)
 \ \ge\ -T_1(q)+(\lambda'-g)\delta
 \ \ge\ \Lambda\delta+
       sL^2\left[\frac{\sqrt k}{2}(\sqrt m+\sqrt{m-1}-1)-2\right].
\]
The bracket is nonnegative for \(m\ge5\) and \(k\ge2\). The lower price \(\Lambda\sqrt L/2\) therefore holds uniformly over \(e,k,s\) in this restricted class, including when those vary with \(\Lambda\). It rules out the uniform refunded estimate demanded by the sufficient high-\(m\) route **using only these witnesses**. It says nothing about witnesses that do not preserve the labelled weak pairing, nor about the unrestricted infimum or a different contact construction.

Paired height proof and independent check: AP-007 random-walk and source-switch reviews.

## A second fixed-place control on the original quadratic

The same issue appears without padding at the \(D\) leg of \(P\). If \(H=D-2Y\), then \(\zeta_{w_1}(H)\mathbin{\dot+}I(D)=\zeta_{w_1}(-2Y)\mathbin{\dot+}I(D)\) by exact independent absorption. Testing against \(I(D)\) as above gives generic \(\langle\zeta_{w_1}(H),I(D)\rangle=0\). At 2, the reduced weak point is \(I(D\bmod2)\) and has product \(L\) with the reduced \(I(D)\). Thus a positive weak weight and a positive value weight at this leg cannot be reduced by separately reducing both summands and adding them; the resulting fixed norm would be too large. This is a check on the proposed merge rule, not a bound for the actual modified local pairing.

Exact references at [abc-lean 6b1a33c](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16): ModP/Family/EntropyCone.lean L209–230 (independent product splitting); Lift/FullNorm/Rules.lean L247–255 (acuteness); Lift/FullNorm/Criterion.lean L52–111 (fixed lift); Lift/FiltrationCone/LocalPairing.lean L58–72, L132–159 and L295–302 (reduction, norm, preserved inner/commuting sum, and domination by the fixed pairing); src/Lib/CatZero/Basic.lean L233, L328–335 (norm sum and Lipschitz inner product); Lift/Height/Lipschitz.lean L94–112 (witness price and nonnegative cost).

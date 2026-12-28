# Scarcity near the critical opposite-word supply

This consequence of [AP-007.34m](../print/the-supply-of-opposite-words-and-relative-heights.tex#L946)
uses its single-group pivot-reference formula. Let
\(A(u)=\Pr(D_*\le u)\), \(B(u)=\Pr(G>u)\),
\(\delta=\operatorname{ess\,inf}D_*\), and \(R=B(\delta)>0\).
For a supply \(\rho=R-\epsilon\) the exact loss from the full
volume is
\[
  \mathcal L(R-\epsilon)=
    \int_0^\infty A(\delta+t)
       \big(\epsilon-[B(\delta)-B(\delta+t)]\big)_+\,dt .
\]
This follows because \(A=0\) below \(\delta\), and uses inclusive
\(A\) and strict \(B\) at the threshold. In particular no mass at
\(G=\delta\) is counted as eligible supply.

Suppose, as \(t\downarrow0\), \(A(\delta+t)\sim a t^\beta\) and
\(B(\delta)-B(\delta+t)\sim c t^\nu\), with \(a,c>0\),
\(\beta\ge0\), \(\nu>0\). Then
\[
  \mathcal L(R-\epsilon)\sim
  \frac{a\nu}{(\beta+1)(\beta+\nu+1)}
      c^{-(\beta+1)/\nu}\epsilon^{1+(\beta+1)/\nu}.
\]
For explicit two-sided bounds, replace the asymptotics on
\(0<t\le t_0\) by envelopes \(a_\pm t^\beta\) and \(c_\pm t^\nu\).
For \(0<\epsilon<c_-t_0^\nu\) there is no contribution above
\(t_0\) by monotonicity of the survival difference. The integral is
trapped between the respective integrals of
\(a_- t^\beta(\epsilon-c_+t^\nu)_+\) and
\(a_+ t^\beta(\epsilon-c_-t^\nu)_+\). Direct integration gives
the stated coefficient and the two-sided version with
\((a_-,c_+)\) and \((a_+,c_-)\). Send the envelope constants to
their limiting values for the equivalent.

Thus a positive atom of \(D_*\) at \(\delta\) and a positive
right density of \(G\) give a quadratic loss; positive right
densities of both and no such atom give a cubic loss. For an
exact law check take \(G\) uniform on \([0,1]\). If \(D_*=0\)
the loss is \(\epsilon^2/2\); if \(D_*\) is independent uniform
on \([0,1]\) it is \(\epsilon^3/6\). These are checks of the
integral, not claims that arbitrary imposed laws arise in the
original model. If the survival difference instead vanishes on
an initial interval of positive length, the first-order loss is
\(\epsilon\int_{\{t:B(\delta+t)=R\}}A(\delta+t)\,dt+o(\epsilon)\).
Divide the exact integral by \(\epsilon\) and use dominated
convergence; for \(\epsilon<R/2\) it is supported in a bounded
level set of the survival function.

**After averaging.** With the paper's sample-wise laws and a
deterministic common supply, the least supply giving zero expected
loss is \(\operatorname{ess\,sup} R_{\rm sample}\), not
\(\mathbb E R_{\rm sample}\), because each sample loss is nonnegative
and zero exactly at or above its threshold. If the above power-law
loss \(k\eta^p\) holds uniformly for shortfalls \(\eta\) in the
samples near that essential supremum, put \(S=R_*-R_{\rm sample}\)
and suppose \(\Pr(S\le t)\sim b t^q\), \(q\ge0\).
The expected loss at \(R_*-\epsilon\) is then equivalent to
\[
  kb\,\frac{\Gamma(p+1)\Gamma(q+1)}{\Gamma(p+q+1)}
            \epsilon^{p+q}.
\]
Indeed the local loss is asymptotic uniformly to \(k(\epsilon-S)_+^p\);
its expectation follows by integrating the tail of this power, or
\(p\int_0^\epsilon(\epsilon-t)^{p-1}\Pr(S\le t)\,dt\).
Without uniform local bounds there is no such quantitative
conclusion about the actual price ensemble. None of these formulas
is an estimate of the real cost for overlapping active masks, or
a comparison of original cap images.

**An exact control on the paper's normal example.** For its two
standard normals let \(\Phi,\varphi\) be the normal CDF and density,
\(\epsilon=1/2-\rho\in(0,1/2)\), and \(x=\Phi^{-1}(1/2+\epsilon)\).
Substitute \(v=\Phi(u)-1/2\) in the loss. It becomes
\[
  \int_0^\epsilon
     \frac{(1/2+v)(\epsilon-v)}
          {\varphi(\Phi^{-1}(1/2+v))}\,dv,
\]
hence lies between
\(\sqrt{2\pi}(\epsilon^2/4+\epsilon^3/6)\) and
\(e^{x^2/2}\sqrt{2\pi}(\epsilon^2/4+\epsilon^3/6)\).
In particular supply \(1/4\) has loss at least
\(7\sqrt{2\pi}/384\), even though it has a natural interpretation
as a joint positive-event frequency. This uses the paper's actual
normal instance, not a prescribed artificial law.

At any interior positive supply the right derivative of the gain is
\(\int A(u)\mathbf 1_{B(u)>\rho}\,du\); the left derivative uses
\(B(u)\ge\rho\). The integration is bounded locally by a compact
survival level set. Jumps of the survival function can produce
affine supply intervals; plateaus can give corners with exactly
the \(A\)-weighted length of the plateau. An atom of the loss
variable at its essential infimum affects the onset without
introducing a survival jump.

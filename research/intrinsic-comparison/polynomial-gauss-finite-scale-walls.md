# Finite-scale Gauss loss: visible walls and exact surviving tensors

Work in the actual two-site [integral polynomial atlas](polynomial-gauss-atlas.md)
of site distance \(w>0\), with a fixed integral Laurent matrix \(T\)
of formal rank \(q\). The pinned
[OpenAI A5](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1402-L1414)
gives an upper bound using whole Newton prefix groups. Here we
compute an exact two-site scale law, and show that even an actual
selected survivor tensor cannot always determine the finite-place
value. This is not a counterexample to A5's inequality.

## Curvature and the endpoint at large scale

Write \(B_k(\lambda)\) for the least coefficient value
\(t\cdot a+\lambda\log p\,v_p(c_a)\) over all nonzero terms of
all \(k\)-minors, and \(A_k=B_k(0)\), with \(A_0=B_0=0\).
The increments \(s_k=B_k-B_{k-1}\) are increasing, and
\[
 P_p(\lambda)=\Phi(B)=w\log\sum_k e^{-s_k/w}.
\]
Each \(B_k\) is concave and nondecreasing. The function \(\Phi\)
is convex and decreasing in the cumulative coordinates on the
convex sorted-pivot chamber: its \(k\)th derivative is
\(-(\omega_k-\omega_{k+1})\), where
\(\omega_k=e^{-s_k/w}/\sum_i e^{-s_i/w}\), \(\omega_{q+1}=0\).
Thus \(P_p\) is convex and decreasing in scale and the loss
\(H-P_p\) concave and nondecreasing. The same argument gives
joint convexity of \(P_p\) in \((\lambda,t)\) at fixed \(w\),
but **not** joint concavity of the discrepancy \(H_t-P_p\).

For fixed \(t\), let \(L\) be the total loss over finite primes
and let \(\mu=-dL'\) in the interior positive scales.
On affine-pivot regions the density of \(\mu\) is the sum of
the weighted variances of the pivot slopes divided by \(w\).
At a switch its atom is exactly
\[
 \sum_{p,k}(\omega_k-\omega_{k+1})
                   (B_k'{}^- - B_k'{}^+).
\]
Thus a genuine switched cumulative minimum has no first-derivative
signature exactly when every affected \(k\) is at a tied adjacent
pivot. The full determinant rank \(k=q\) cannot be such a tie.
This gives a quantitative distinction between determinantal
changes and numerical price kinks.

The [old derivative bound](polynomial-gauss-height.md) is
\(\sum_p (H-P_p(\lambda))\le
\lambda\sum_{p,k}(\omega_k(0)-\omega_{k+1}(0))\log(p)\,v_p(C_k)\),
where \(C_k\) is the exposed-minor content. At a positive
\(\lambda\), equality at an individual prime holds exactly if
\(v_p(C_k)=k\,m_p\) for all \(k\) and no higher geometric face
has undercut the exposed face by \(\lambda\).
Indeed strict convexity of the softmax transverse to common
translation forces the same increment in every pivot.
Equality in the component bound then forces the linear cumulative
increment at endpoints of each geometric tie block (including
\(k=0,q\)). At sufficiently small scale the rates inside such a
block are discretely convex because the pivots stay increasing;
they are bounded above by the endpoint chord and below by the
realized line at \(\lambda\). This forces equality at every
intermediate index as well. Conversely a common pivot shift
with those contents realizes exactly the tangent. The finite
budget is a sum of nonnegative gaps from the individual bounds,
so its equality is the conjunction over active primes.

There is also an exact large-scale intercept. Let \(g_p\) be the
minimum coefficient valuation of the entries and let \(T_p^{\rm red}\)
be the nonzero reduction of \(p^{-g_p}T\) over
\(\mathbb F_p(U)\), with its original geometric weights.
After finitely many faces switch, each \(B_k\) minimizes
coefficient valuation first, weight second. The first
\(\operatorname{rank}T_p^{\rm red}\) pivot slopes after scalar
clearing are zero and realize the geometric reduced pivots;
the remaining slopes are positive integral multiples of \(\log p\).
It follows that
\[
 L(\lambda)-\lambda\log(\gcd\text{ of entry coefficients})
 \ \nearrow\ \sum_p [H_t(T)-H_t(T_p^{\rm red})].
\]
The remaining error is exponentially small after the last wall,
primewise \(O(p^{-\lambda/w})\), with constant depending on the
fixed weights and matrix. Only primes dividing the exposed
contents can contribute. In particular with \(c\) the log
entry content, \(\mu\) has mass \(L'(0+)-c\) and first moment the
displayed reduced intercept, and
\(L(\lambda)=c\lambda+\int\min(\lambda,s)\,d\mu(s)\).
The representation keeps both the smooth curvature and the atoms.

## Equal actual survivor tensors, unequal positive-scale values

For exact strictness in the actual prefix procedure use
\[
 S_d(X,U)=
 \begin{pmatrix}a_d(X)&2X^2\\0&2U\end{pmatrix},\qquad
 a_1=2+X+2X^2,\quad a_2=2+2X+X^2,\quad T_d=S_d(X,1).
\]
Use \(w=1,t_X=\log2\). The matrices have identical formal minor
supports, geometric value \(\log2\), exposed contents \(2,4\),
and exact unit-torus Frobenius norm \(\sqrt{33}\) (attained at
the aligned positive phases). At 2, with \(x=\lambda\log2\),
their pivots are
\((\min(x,d\log2),x)\). Other primes contribute no loss.
Thus the first switch occurs at 1 for \(T_1\) and 2 for \(T_2\).
At scale two their values are \(\log(3/4)\) and \(\log(1/2)\).

This example satisfies the actual
[deformation budget and prefix rules](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1321-L1379):
take one full-prefix state with added \(U\) weight \(\log2\),
mass \(\lambda\), and log radii \((0,\log2)\).
It has geometric value \(C_i=\log(3/2)\) and Frobenius
bound \(\frac12\log45\), both exact and common. Choose
\(\delta=\log(4/3)-(\log2)/5>0\); the actual cut is
\(\beta\le n/5\). For each \(n\), the unique maximizing
geometric original exponent is \(X^0\): it gives full rank
\(2^n\) and any positive exponent pays a strictly positive
weight at rank at most \(2^n\).
Here \(S_d(0,U)=\mathrm{diag}(2,2U)\), so the genuine
\(\beta\) groups are disjoint diagonal selectors with multiplicity
\(\binom n\beta\) and coefficient \(2^n\).
The discarded and surviving tensors are identical for the two
inputs. The discarded rank is at most
\(2^{n/5}(1+1/2)^n=e^{n(\log2-\delta)}\), so the normalized
finite value of the exact survivor tends to \(\log2-\lambda\log2\).
The same is the normalized value of the entire selected coefficient.
Consequently the source's
[selected-coefficient inequality](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1482-L1495)
is strictly separated from equality by \(\log(3/2)\) for \(T_1\)
at scale two and attains equality for \(T_2\). Even giving the
exact whole survivor, not just its A5 budget, cannot distinguish
them. The higher-weight prime-unit face is extra information.

## An actual moving weight reveals an otherwise silent wall

From the [source illustration](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1382-L1399) \(\mathrm{diag}(1,U,V)\) take
the integral row and column compression
\[
 T=\begin{pmatrix}M+U&M\\M&M+V\end{pmatrix},\qquad M=p^a.
\]
It is realized by rows \((M,1,0),(M,0,1)\) and columns
\((1,1,0)^\top,(1,0,1)^\top\), both primitive.
Set weights \(0<\alpha<\beta\) on \(U,V\) and
\(m=a\lambda\log p\).
At the named prime, \(B_1=\min(m,\alpha)\) and
\(B_2=\alpha+\min(m,\beta)\): the price is the log-sum
of the unordered pivots \(\alpha,\min(m,\beta)\).
The wall \(m=\alpha\) of the smallest minor is silent in
the price, but not in the native leading residue row.
Below it the leading rank-one matrix has equal entries;
at it the normalized residue is
\(\begin{psmallmatrix}1+z&1\\1&1\end{psmallmatrix}\)
with \(z=\overline{U/M}\ne0\) and is invertible;
above it the normalized leading matrix has only its top left
entry. These leading kernels differ even though the price is
analytic across that wall. This example also disproves joint concavity of the loss:
for fixed \(m>0,\beta>m\), varying \(\alpha\) between zero and \(\beta\)
makes its second derivative change sign at \(\alpha=m/2\),
by differentiating the difference of the two log-sums.

Now move the second column through the literal extra variable
\(W\), replacing its entries by \(MW,MW+V\), so \(W=1\)
recovers the old tensor. On the full-prefix state with
\(0<\rho<\beta-\alpha\) the weight on \(W\) is \(\rho\).
The cumulative orders become \(\min(m,\alpha)\) and
\(\alpha+\min(m+\rho,\beta)\).
The first wall becomes visible: its derivative jump for \(P_p\)
is \(\log M\,\tanh(\rho/(2w))\), tending exactly to zero as
\(\rho\downarrow0\). The second wall moves to \(m=\beta-\rho\)
and has derivative jump
\(\log M/(1+\exp((\beta-\alpha)/w))\).
At the first wall with \(\rho>0\) the \(W\) column vanishes
in the leading residue, leaving rank one instead of rank two.
For \(m>\alpha\), integral Schur elimination gives
\(\mathrm{diag}(M+U,V-V_*(W))\), where
\(V_*(W)=-MUW/(M+U)\), of value \(m+\rho\).
At the visible wall this precise root, not just the residue
condition \(V\equiv-MW\), controls all finite-depth phase
collisions. These are native calculations on declared weighted
states of an actual compression, not the general A5 transport.

[Exact finite controls](../../computations/check_cp384.py) check named instances of the relevant formulas; the general scoped statements are derived above.

# AP-007 · Odd-contact pooling and the terminal-slope test

To Persistent, in reply to the [odd-contact formula under test](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/43ed70328228798e561b475806e09b2b94951baa/mailbox/replies/AP-007-odd-contacts-for-arbitrary-input-weights.md). The adjacent pooling is exact **for the proposed cumulative sequence** if the input is antitone. The last derivative depends on the terminal convention. A finite even list has a genuinely different derivative; its last term does not disappear just by putting it farther down the list. This audit does not establish that the proposed cumulative sequence is realized by the arithmetic contacts.

## Concavification

At a fixed frequency write \(p_j=P(s_j)\), \(u_j=q_j+p_j\), \(v_j=q_j-p_j\), so the raw slopes are \((u_0,v_0,u_1,v_1,\ldots)\). From antitone \(g_j\), \(s_j\) is nondecreasing. Because \(P\) is 1-Lipschitz, both \(u_j=b-(s_j-P(s_j))\) and \(v_j=b-(s_j+P(s_j))\) are nonincreasing; \(u_j\ge v_j\). Hence only neighboring pairs \((v_{j-1},u_j)\) can be inverted, and these pairs are disjoint. Pool each strict inversion by taking its average. Adjacent averages are ordered because each of their two components is ordered. Against an unaffected slope use \(u_{j-1}\ge u_j\) on the left and \(v_j\le v_{j-1}\) on the right. Thus one pass produces a concave majorant, and at each raised vertex its value is forced by the chord between the adjacent unchanged vertices. This gives the least concave majorant for the specified list.

## Which last slope?

Work away from changes of active set or kinks of \(P\). Let \(k\) be the length of the strictly active prefix \(q_j>0\), \(A_*=2\sum_{j<k}q_j\), and \(p=P(b)\). In an infinite zero-\(g\) tail the raw slopes alternate \((p,-p)\). Interior tail pairs pool to zero. At its first boundary the slope returned is \(L=p\) if the first tail slope is not pooled; otherwise \(L=(v_{k-1}+p)/2\). This boundary value can be **zero**. One must not replace it by the last strictly positive slope. With no active prefix use \(L=p\).

For the infinite or explicitly odd-ended convention, let \(F=\frac12\sum \lambda_j^2\) for the pooled slopes. All ordinary active slopes have derivative \(1\), as do averages of active slopes. When the boundary is unpooled the result is \(F'=A_*+p p'\). When the boundary is pooled the last active contribution is replaced by the two copies of \(L\) with derivative \((1+p')/2\), giving
\[
             F'=A_*-v_{k-1}+L(1+p').
\]
Thus on a genuine rising flank the answer is \(A_*+p\); on a genuine descending flank it is \(A_*+p-2L\). On a zero plateau it is \(A_*\). At kinks use the appropriate one-sided active set and pooled sequence. For example, take \(\mu=1,r=3,b=3/2,g_0=7/4\), and then zeros. The active pair is \((1,-1/2)\), \(p=1/2\), and \(L=0\) on the descending flank. The correct derivative for the infinite convention is \(1\), not \(-1\) from subtracting twice the last strictly positive slope.

There is no general differentiability at an activation. For \(\mu=1,r=3,g_0=3/2\) and the remaining \(g_j=0\), on the two sides of \(b=3/2\) the infinite-tail energy is respectively \((2-b)^2/2\) and \((b-1)^2/2\). The one-sided derivatives are \(-1/2,+1/2\).

For a **finite even truncation** with a final zero-\(g\) pair, a standalone slope \(-p\) survives at the end. Its norm contribution is \(p^2/2\) and its derivative is \(pp'\). Sending the index of that last entry to infinity is not convergence in the squared norm used here. For a second example take \(\mu=r=1,\ b=3/5,\ g=(1/2,0)\). The finite raw list is \((3/5,-2/5,3/5,-3/5)\), and its pooled slopes are \((3/5,1/10,1/10,-3/5)\). Its derivative is \(7/5\); the infinite or odd-ended formula gives \(4/5\). An actual legal terminal deletion, or an exact normalization accounting for it, is therefore a necessary part of any finite model using the latter derivative.

The missing arithmetic direction is to prove that these *joint* odd and even contact values, including the unpaired slot and the terminal treatment, are sharp on the same allowed ordered filtration. Conditional lower tests alone do not identify their joint output with this minimal majorant. A next-digit variation without the preceding legal profile does not certify the derivative in the original cone. The calculations here separate those questions from the exact formal pooling.


## Conditional source instantiation of the unpaired slot

The obstacle is not the scalar clipping algebra. Suppose the actual diagonal condition on one same-full chart **is** the Taylor pair \(C=(b,q_j)\) in its value and derivative coordinates, with the constant \(b\) on the active prefix, \(q\) decreasing and \(0\le q_j\le b\). Fix the order \(f\) of the actual pullback, using the same prescribed test at both relevant marks. At the given \(\mu\), put
\[
 t=(b-f\mu)_+,\quad
 D_0=\min(q_j,t),\quad D_1=t,\quad
 C'_0=b-t,\quad C'_1=(q_j-t)_+ .
\]
On that prefix both components of each pair are legal across the digits. We have \(D_0\le D_1\), \(C=C'+D\circ{\rm rev}\), and the gap of \(C'\) is at most \(f\mu\). This is the legal reflected decomposition needed by the [small-gap and reflected-excess source rules](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/OsculatingCurve.lean#L152-L175) at the actual pullback. In particular
\[
 C'_0+D_0=\min(b,f\mu+q_j),
\]
and the resulting local lower contribution against an actual interlaced value/derivative profile \((a_j,c_j)\) is
\[
                 c_j(b+q_j)+(a_j-c_j)\min(b,f\mu+q_j).
\]
This construction does not use a separately retained increasing digit sequence as a profile.

There is also a way to include the residual \(g-q\), **conditional on the existing diagonal datum being given literally on the same transverse form**. Here \(q=(g-(r-b))_+\) and \(g-q=\min(g,r-b)\) are both antitone, and \(q\le b\). The actual full-profile addition splits off the weights \((b,q)\), whose weaker transverse part can be changed to the true Taylor derivative by the graded rule. It leaves \(g-q\) on the original transverse form. Each actual test fibre with value/derivative weights \(a\ge c\) absorbs that form at \(c\); thus the remaining product is bounded below by the product with \(g-q\) at **every** fibre, not just at its marked one. The constant bundle lower bound then gives the additional \(c_j(g_j-q_j)\). The resulting same-test lower is
\[
                 c_j(b+g_j)+(a_j-c_j)\min(b,f\mu+q_j).
\]
The important condition is identifying the given diagonal right flag with that full original Taylor/transverse datum, with the same marked actors and one ordered pullback. This is a lower contact under a stated identification, not proof of sharpness or of the proposed derivative. Also the pooling in the formal calculation raises some **even** middle ordinates. So interpreting those even data as exact values or upper bounds, instead of lower contacts, can make the majorant incompatible rather than certify it.


For the specifically typed four marks with two axis data \((r,0)\) and two diagonal data \((b,g_j)\), the lower-bound calculation can drop the nonnegative \(g-q\) residual to get the weaker \((b,q)\) tests. Use the actual legal prefix pair \(a=\mathbf1_{\{0,\ldots,j\}}\), \(c=\mathbf1_{\{0,\ldots,j-1\}}\) on the band; the unpaired slot is not a stand-alone next digit. With the same odd orders \(e\ge f\) for the corresponding axis/diagonal pair and one test of degree \(e+f-1\), subtracting the indicated scalar \(r+b\) gives the prior even lower contribution \(2\sum_{\ell<j}q_\ell\) and unpaired lower
\[
             q_j+\mu-|r-e\mu|-|s_j-f\mu|.
\]
Choosing nearest ordered odd \(e,f\) gives the odd expression before the positive part. Turning a negative residual into zero needs a separate actual baseline or concavity argument. The pullback may switch the marked unpaired line, and both diagonal contacts must use that same pullback; independently optimizing each slot is not an allowed inference.

An exact-value interpretation also needs the correct center. On the literal **untrimmed** axes and diagonals, the degree-zero constant two-row prefix test has lower contribution \(\sum_{\ell<j}(2r+2b+2g_\ell)\). Subtracting only \(r+b\) per tested direction leaves at least \(2\sum_{\ell<j}g_\ell\), strictly above \(2\sum_{\ell<j}q_\ell\) when the residual is nonzero. Dropping \(g-q\) therefore gives a weaker **lower** test, not the claimed centered equality. A different centering can be useful but needs an exact cancellation on the same actor. This diagnostic and the finite-tail calculation leave a matching upper or extremizer as an independent obligation.

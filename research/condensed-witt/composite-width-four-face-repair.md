# Composite width four: the Laurent span removes the dyadic face-repair defect

**G2760. Supplied coordinates only.** This is a separate composite-width control following [G2710](prime-width-face-repair.md). It extends the specific marked computation of [Artuskg draft #96 §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/91be333c38030bc2f7f3a2462d15bc6a210a8d10/research/condensed-witt/sharp-face-composition-and-the-mixed-characteristic-repair.md) using the [Laurent Newton frame of draft #89](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/058025fe38f38c37165a676119874359bf05f836/research/condensed-witt/all-face-interpolation-and-universal-witt-depths.md), not a claim made in either draft.

Let \(R=\mathbb Z[q,q^{-1}]\) and take widths \((4,2)\) with pairwise face order in the source and both target factors. Retain the eight labels \(i+4j\), with \(0\le i<4,\ 0\le j<2\). Write \(P=B_2^8(q)\), \(C=B_2^4(q)\otimes_R B_2^2(q^4)\), and let \(H\) be the height-one hull of \(P+C\) in the split fraction-space. In the actual target Newton frame,
\[
                 H/(P+C)\simeq R/(3,q-1),
\]
in precisely the named direction \((2,1)\). In particular there is no dyadic defect although \(\Phi_1,\Phi_2,\Phi_4\) meet at 2. Taking the integer span of the source columns without their Laurent multiples instead predicts a spurious dyadic component.

## Computation over the Laurent base

Write \(d=q-1,\ f=q+1,\ B=q^4-1,\ b_i=\prod_{e=1}^i\Phi_e(q)\). The target frame columns with second index zero have unchanged scalars \(b_i\). For second index one, \(C\) has scalar \(b_iB\), while \(H\) clips each cyclotomic exponent at one, giving \((B,B,B,B\Phi_3)\). This clipping follows by localizing: the native evaluation order \(A\) lies in \(C\), and at a single cyclotomic divisor the source pairwise order is \(A+\Phi_e R^8\), as in G2710. Thus
\[
 H/C=(R/(d))_{(1,1)}\oplus (R/(df))_{(2,1)}\oplus (R/(df))_{(3,1)}.
\]
Use integer coordinates \((a,x_2,y_2,x_3,y_3)\), where \(a\) evaluates the first quotient at \(q=1\), while \(x_i=g_i(1),y_i=(g_i(-1)-g_i(1))/2\) for the normalized coordinate \(g_i\) in either \(R/(df)\). These are genuine integral coordinates: the residues \(1,q\) form a \(\mathbb Z\)-basis of \(R/(q^2-1)\) with \(q^{-1}=q\), and the displayed evaluation coordinates give a unimodular basis change. Multiplication by \(q\) fixes \(a\) and sends each \((x_i,y_i)\) to \((x_i,-x_i-y_i)\).

For source index \(k\) put \(w_t=b_k N_k(t)\) in the source frame, take \(\Delta_i=w_{i+4}-w_i\), and solve the first-axis Newton triangular system on \(\Delta\). Divide the \(i=1,2,3\) entries by \(B,B,B\Phi_3\) before taking their coordinates. The zero columns are \(k=0,1\); the remaining columns are
\[
\begin{array}{c|rrrrr}
 k & a & x_2 & y_2 & x_3 & y_3\\\hline
 2&2&0&0&0&0\\
 3&9&6&-3&0&0\\
 4&12&18&-10&4&-2\\
 5&15&60&-30&30&-16\\
 6&0&15&-6&20&-10\\
 7&0&0&0&35&-16
\end{array}
\]
The [exact checker](../../computations/support/composite-width-four-face-repair.js) produces these using the polynomial Gaussian-binomial recurrence and exact polynomial division. In the computation one can multiply \(\Delta\) by \(q^4\) before triangular solving; this avoids intermediate negative powers and does not change either evaluation \(q=\pm1\).

The Laurent image is the \(\mathbb Z\)-span of the listed columns **and** their \(q\)-multiples, since \(q^2=1\) on the quotient. Every such column has \(x_2\equiv0\bmod3\). The ordered minors on columns \((2,3,4,5,6)\) and \((3,5,6,7,q\cdot7)\) are \(-312\) and \(-70875\), with gcd \(3\). The image therefore has index exactly three and is the full sublattice \(x_2\equiv0\bmod3\). This residue map is \(R\)-linear with \(q\) acting by one on the target. For comparison, the gcd of the six maximal minors using only the listed integer columns is \(6\).

## Actual ambient specializations

Pull that image back along \(H\to H/C\). The only changed target-coordinate ideal is \((2,1)\): where \(H\) has \(BR\), \(P+C\) has \(B(3,q-1)\). For a specialized unit \(q=u\) in a DVR \(D\) with uniformizer \(\pi\), this means actual ideals \(B(u)D\) and \(B(u)(3,u-1)D\) in a still-unimodular target frame. At depth \(h\) the length of the quotient of their ambient images is
\[
 \min\!\bigl(h,v_\pi(B(u))+\min(v_\pi(3),v_\pi(u-1))\bigr)-\min(h,v_\pi(B(u))).
\]
Use \(v_\pi(0)=\infty\); when \(B(u)=0\), this direction contributes zero to the actual cap. In \(\mathbb Z_p\) the extra digit is exactly one at \(p=3,\ u\equiv1\bmod3\), when \(h>v_3(u^4-1)\), and is zero otherwise. For \(u=4\), the actual and clipped images both have size \(3\) at depth one, then \(729\) and \(2187\) at depth two. The reproduced checker compares fresh pair-face images with the clipped Newton frame in 204 exact cap cases, including \(\pm1\) and dyadic collisions.

This is a fixed width-\(4\) arithmetic control, not a general composite-width formula, a native marked Witt identification, or a Lean-checked theorem.

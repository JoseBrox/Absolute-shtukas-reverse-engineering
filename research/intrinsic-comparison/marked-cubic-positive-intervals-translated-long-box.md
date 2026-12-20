# Arbitrary positive short intervals on the marked cubic fibre

**Result (substantial, scoped).** The [three-place selector](marked-cubic-three-sibling-auxiliary-prime.md) satisfies both released source comparisons for any two named bounded positive open intervals, now including intervals across the deletion threshold. Moving the long box, rather than enlarging the first prime, enforces the released height cutoffs. The same parameter still carries every finite and real mark. The sufficient auxiliary-prime exponent is unchanged.

Let \(I_i=(a_i,b_i)\subset(0,\infty)\) have rational endpoints (allow \(a_i=0\)); put \(W=(b_1-a_1)(b_2-a_2)\). Work on the same fibre \(x=(2u+1,-2u(u+1),u(2u+1),-(u+1))\), deleting its first entry to obtain \(y\). Keep the old coset of norm \(D\), any prescribed split \(p>\max(D,C_*)\), and the previous CRT prescriptions at \(p\) and at the three places over another split prime \(q\). In particular \(p\) need not exceed the released height constant.

For a positive real value \(s\) of \(u\), the maximum on the tail and the maximum on the full tuple are respectively
\[
  B(s)=(1+s)\max(1,2s),\qquad C(s)=\max(1+2s,B(s)).
\]
Indeed \(2s(s+1)>s(2s+1)\); the remaining tail entry changes the winner at \(s=1/2\). The full tuple changes its winner from the deleted entry to the second entry at \(s=1/\sqrt2\). These identities resolve ties by value, without choosing an inconsistent frame. Set \(g_i=\sup_{s\in I_i} C(s)^{t+1}/B(s)\). Below \(1/2\) the quotient increases; between \(1/2\) and \(1/\sqrt2\) its derivative has the sign of \(2(t-1)s(1+s)-1\); above \(1/\sqrt2\) it increases as \(B(s)^t\). Hence for \(t=1\) test the two endpoints and \(1/2\) if in the closure, and for \(t\ge2\) test just the upper endpoint. The resulting \(g_i\) are exact rationals.

Let \(A\) be the larger actual released cutoff, with the [same two definitions and hypotheses as before](marked-cubic-selected-255-260-arbitrary-width.md#field-cutoffs-and-compatible-marks). Set
\[
 M=\max(2,2^{24A},b_1,b_2),\quad c=C_*D/W,\quad X=pq^3,\quad H(v)=2v(v+1).
\]
Use the translated long interval \((M,M+cX)\). Its volume with \(I_1,I_2\) is \(C_*DX\); hence the same seven equal open subboxes and six forbidden congruences give the same-order integral witness by the preceding covering proof, including all finite marks. The long value \(v>M\), rather than \(p\), clears the height and shortest-annihilator gates using the same two positive terms in the native annihilator formula. The tuple is primitive at every finite place; no proper subsum vanishes, since \(v>2\) excludes the only possible positive root of a two-term subsum, and complements cover the rest. The coordinate-plus-sum form list is unchanged.

Thus \(e^{3h_y}=H(v)B(s_1)B(s_2)\) and \(e^{3h}=H(v)C(s_1)C(s_2)\). The full finite-set and frame maximum in condition 260, and the weaker condition 255, follow as before if \(R_{\rm clip}>h-h_y/(t+1)\). The marked places give \(R_{\rm clip}\ge (2/3)\log X\). It is sufficient to impose the rational test
\[
 H(M+cX)^t g_1g_2\le X^{2(t+1)}.
\]
Strictness at the actual point follows from the open long interval. This verifies the inequalities on the same witness, rather than using either external theorem to infer them.

There is a unique positive real threshold \(X_*\) where equality holds. Indeed \(X^{2(t+1)}/H(M+cX)^t\) increases strictly from zero to infinity: write it as \(2^{-t}X^2\bigl(X/(M+cX)\bigr)^t\bigl(X/(M+1+cX)\bigr)^t\). Choose the least integer \(B_0\ge\max(8\cdot10^9,D,C_*)\) passing the test at \(X=pB_0^3\), found by exact doubling and bisection. The [same progression estimate](marked-cubic-three-sibling-auxiliary-prime.md) gives a distinct \(q\equiv1\bmod7\) in \((B_0,2B_0]\); then \(v<V=M+8cpB_0^3\). In particular \(e^{3h_y}<H(V)\prod_iB(b_i)\) and \(e^{3h}<H(V)\prod_iC(b_i)\). One can include \(p\) in \(M\) if \(v>p\) is separately required.

For widths shrinking at bounded locations with fixed \(t,D\) and cutoff, the exact threshold satisfies \(X_*/(\sqrt{g_1g_2}(\sqrt2\,c)^t)\to1\) for fixed \(t\). At equality take square roots and use \(H(M+cX_*)/(cX_*)^2\to2\); the latter follows already from \(X_*\ge \sqrt{g_1g_2}(\sqrt2\,c)^t\). This improves a sufficient construction constant, not an optimality statement about the smallest admissible prime.

[Exact controls](../../computations/check_marked_cubic_positive_intervals.py) exercise the real winner on both sides of the deletion threshold, including above 1, while retaining the same dyadic and split-place orders. They do not evaluate either released cutoff.

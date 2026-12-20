# Three places of one auxiliary prime for the same marked cubic comparison

**Result (substantial, scoped).** On the [positive cyclic cubic fibre](marked-cubic-selected-255-260-arbitrary-width.md), assign the three places over one auxiliary split prime to the three different legs \(u,u+1,2u+1\). With the old prime \(p\) fixed, this reduces the sufficient inverse-width exponent for the auxiliary prime from \(t\) to \(t/3\), and gives an explicit upper height bound. It still verifies both released source conditions on the same parameter, not on independent choices. No optimality or general source transfer is claimed.

Use the same field, constants \(t,\Gamma_t,C_*=7\cdot454\), marked coset of norm \(D\), short width product \(W\), and first split prime \(p\) above the two released cutoff gates as in the previous note. Put
\[
 B_0=\max(8\cdot10^9,D,C_*),\quad
 \beta=\bigl(\Gamma_t(4C_*D/W)^t/p\bigr)^{1/3},
 \qquad B=\max(B_0,\lceil\beta\rceil).
\]
There are at least two primes \(q\equiv1\bmod 7\) in \((B,2B]\). Indeed [Bennett, Martin, O’Bryant and Rechnitzer, Theorem 1.2](https://arxiv.org/html/1802.00085v3), even with its weaker constant \(1/160\), bounds \(|\theta(x;7,1)-x/6|\) by \(x/(160\log x)\) for \(x\ge 8\cdot10^9\). The difference over the interval exceeds \(B/6-3B/(160\log B)>B/8>\log(2B)\). Choose one different from \(p\); it need not exceed \(p\). It splits into three distinct places, since the three distinct sums of inverse pairs of primitive seventh roots of unity are already in \(\mathbf F_q\) and are the roots of \(f(X)=X^3+X^2-2X-1\).

At the selected place above \(p\) impose \(u=0\) in the residue field. At the three places above \(q\), impose \(u=0,-1,-1/2\), respectively. The CRT combines these prescriptions with the old coset, now modulo an ideal of norm \(Q=Dpq^3\). Use the same seven equal open subboxes, with long range \((C_*Q/W,2C_*Q/W)\). The six forbidden refinements are \(u=0\) modulo the square of the selected \(p\)-place, \(u=0\) at either other \(p\)-place, and one square at each \(q\)-place for its assigned leg. Each refinement is empty or a coset of norm \(pQ\) or \(qQ\); since the whole box has volume \(C_*Q\), it cannot contain two points of one such coset. The same covering argument thus produces a point satisfying the old marks and all four simple valuations simultaneously.

For \(x=(2u+1,-2u(u+1),u(2u+1),-(u+1))\), at each of these four places exactly two entries have valuation one, and the other two are units. In particular
\[
 R_{\rm clip}\ge \tfrac23\log(pq^3).
\]
The lower bound \(v>p\) on the long coordinate still clears the released height and annihilator gates in the preceding note. Indeed all its height and nonvanishing calculations are unchanged. Replacing \(pq\) there by \(pq^3\) gives
\[
 e^{3(t+1)(h-h_y/(t+1))}
 <\Gamma_t^2(4C_*D/W)^{2t}(pq^3)^{2t}
 <(pq^3)^{2t+2}.
\]
The strict inequality follows from \(q>B\ge\beta\). The all-frame maximization in that note therefore supplies the condition-260 conclusion and the weaker condition-255 conclusion without invoking either released theorem on this witness.

Finally \(v<V=16C_*DpB^3/W\). The two short factors are at most \(20/9\) for the tail height and \(7/3\) for the full height, so \(e^{3h_y}<(1600/81)V^2\) and \(e^{3h}<(196/9)V^2\). If \(\beta\ge B_0\), then \(B\le2\beta\) and
\[
 v<128 C_*D\Gamma_t(4C_*D)^t/W^{t+1}.
\]
The resulting tail-height bound has leading term \(\tfrac23(t+1)\log(1/W)\), with constant depending only on \(t,D\). If \(\beta<B_0\), use \(V=16C_*DpB_0^3/W\) instead; the dependence on \(p\) in this branch is retained.

[Exact structural replay](../../computations/check_marked_cubic_three_sibling_auxiliary_prime.py) checks one point with \(p=29,q=13\), three distinct real brackets, and the same simple finite pattern, including a dyadic mark. Those small primes do not certify the released cutoffs or the marked budget; they test the allocation and the fact that \(q<p\) is permissible. The theorem uses the proof-selected primes and point above.

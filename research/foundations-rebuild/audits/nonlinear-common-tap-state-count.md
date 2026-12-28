# A state-count obstruction for two-sided nonlinear common taps

**Absolute Shtukas · Equation-first foundations, AP‑007.34k boundary.** Proof by the Astra 6.2 Ultra native-bridge worker, checked independently by the score-projection worker and the maintainer.

On the [four-reading fixture][source], a nonlinear tap cannot have the full \(n\)-bit state space if *each state separately* leaves both complete physical hub-word alphabets available. In fact the number of states is asymptotically at most half the full alphabet, up to a lower-order fraction. This is a count of nonempty states, not a scored height bound.

## The exact model

Let \(Q=\mathbf F_2^n\), \(N=|Q|=2^n\), and \(V=Q^3\). The readings on a word \(x=(a,b,c)\) are its three coordinate strings and \(e(x)=c+a\odot b\). Take an arbitrary retained relation \(S\subseteq V\times V\) with tap map \(m:S\to T\), and put \(j=|T|\). Every state fibre \(S_t\) must project onto all of \(V\) at both endpoints. For each \(f\in\{a,b,c,e\}\) require its actual ordered pair \((f(x),f(y))\) to determine \(t\), throughout \(S\). Neither linearity nor a diagonal hypothesis nor a probability law is assumed.

Write \(R_{f,t}\subseteq Q^2\) for the corresponding paired reading images. For each \(f\), the sets \(R_{f,t}\) are disjoint, and each covers both copies of \(Q\). Hence \(j\le N\). Set \(k=N-j\).

## Deficit in the number of states

At any fixed first reading, at most \(k\) states have more than one possible second reading: the \(j\) nonempty, disjoint sets must fit in \(N\) slots. Apply this to first reading zero for \(a,c,e\). At least \(N-4k\) states have all three corresponding second readings singletons. Write those three values as \(\alpha_t,\gamma_t,\eta_t\) on such a state. The \(\alpha_t\)'s are distinct by the \(a\)-pair decoder.

On such a state use all physical first words \(x=(0,b,0)\), \(b\in Q\). Full first projection supplies a \(y\) for each. The actual readings give \(a(y)=\alpha_t,\ c(y)=\gamma_t,\ e(y)=\eta_t\), so
\[
  \alpha_t\odot b(y)=\eta_t+\gamma_t .
\]
Thus \(R_{b,t}\) has at least \(N\) pairs landing in a subset of second readings of size \(N2^{-|\alpha_t|}\), one pair for each first value. Full second projection also requires a pair for every second value outside that subset. Its total size is at least \(N+N(1-2^{-|\alpha_t|})\). All \(j\) states cost at least \(N\) pairs, and their disjoint \(b\)-pair images fit in \(N^2\) pairs. Summing the excess gives
\[
 \sum_{\text{good }t}(1-2^{-|\alpha_t|})\le k .
\]
Since distinct \(\alpha_t\)'s have total weights \(\sum 2^{-|\alpha_t|}\le (3/2)^n\), and every nonzero \(\alpha_t\) contributes at least \(1/2\) to the left, we obtain
\[
  k\ge\max\!\left\{\,\frac{N-(3/2)^n}{5},\ \frac{N-1}{6}\right\}.
\]
In particular \(j\le(4N+(3/2)^n)/5\). The bounds are real-valued inequalities for the integer deficit; no sharp coefficient is claimed.

## A more flexible packing gives the asymptotic half bound

Fix any nonnegative integer \(K\). For a state \(t\), let \(A_t,C_t,E_t\) be the allowed outgoing values when the corresponding incoming reading is zero. Keep the states with \((|C_t|-1)+(|E_t|-1)\le K\). The sum of both excesses over all states is at most \(2k\), so there are at least \(N-k-2k/(K+1)\) kept states. For one of them the possible second \(b\)-values on the same first slice \(x=(0,b,0)\) lie in the union
\[
  \bigcup_{\alpha\in A_t,\ \gamma\in C_t,\ \eta\in E_t}
       \{b':\alpha\odot b'=\gamma+\eta\}.
\]
Its cardinality is at most \(N P_K\sum_{\alpha\in A_t}2^{-|\alpha|}\), with \(P_K=\lfloor(K+2)^2/4\rfloor\) bounding \(|C_t||E_t|\). The same endpoint-coverage argument bounds the excess of \(|R_{b,t}|\) over \(N\) below by \(N\) minus this union-size bound. This remains a valid inequality if the bound on the union exceeds \(N\). The sets \(A_t\) are disjoint between states, so summing again yields
\[
 \left(2+\frac{2}{K+1}\right)k\ \ge\ N-P_K(3/2)^n.
\]
Taking \(K=\lfloor(4/3)^{n/3}\rfloor\) balances the two errors and shows
\[
 j\ \le\ \bigl(\tfrac12+O((3/4)^{n/3})\bigr)2^n .
\]
This says that a fixed fractional deficit in the alphabet persists as the word grows. It does not show that the half fraction is attainable, or that the logarithmic deficit grows substantially with \(n\).

At complete saturation there is also a direct check. All \(R_{f,t}\) are then permutation graphs, with separate rules \(A,B,C,E\) for each fixed state. Full first projection forces \(E(c+a\odot b)=C(c)+A(a)\odot B(b)\) for every \(a,b,c\). Set \(a=0\) and vary \(b\); surjectivity of \(B\) forces \(A(0)=0\). So every state uses \((0,0)\) as an \(a\)-pair, contradicting disjointness for \(n\ge1\). In fact the permutation rules are rigid: \(B(0)=0\) as well, so \(E=C\). Set \(b=1^n,c=0\). The left side \(C(a)+C(0)\) is onto, forcing \(B(1^n)=1^n\) and \(A=C+C(0)\). Symmetrically \(B=A\). The identity at \(b=1^n\) now gives additivity, and at \(c=0\) gives multiplicativity for coordinatewise product. A ring automorphism of \(\mathbf F_2^n\) permutes the coordinate idempotents. Hence \(A=B=\sigma,\ C=E=\sigma+c_0\) for one coordinate permutation \(\sigma\) and one fixed \(c_0\); these rules indeed preserve the reading.

The argument crucially needs full word projections of **each** state fibre, not just full projections of \(S\) or all separate marginal readings. The upper bound on the number of states by itself supplies only a constant-order lower bound on the number of missing bits, not a linear lower bound or a positive asymptotic price gap at the AP34k scaling. It supplements, but does not subsume, the reversible word-register or linear diagonal subgroup obstructions.

[source]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d1dbb760835ca594dd0ba0986f4db1a204778c05/research/foundations-rebuild/print/equations-on-copied-words.tex#L814-L845

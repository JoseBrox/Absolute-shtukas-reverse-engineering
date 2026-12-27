# CP-397: an integral split and a different metric split

This test uses the [ordinary marked connection](cp397-marked-connection-read.md), the [original projected word chart](global-projected-word-metric.md), and the [actual common-grade \(F/G\) stages](tag-mixed-global-grade-record.md). Use one fixed stage and all 168 original axes, with their declared orthonormal metric and all six ordered tags at each source. We compare quotients of this **same full raw metric**. A separate visible-only check is identified below.

## A fresh literal projection with a nonzero retained connection

Use the original CP-397 dyadic shape \((2,1),(2,1),(2,1),(2,0)\) in the order \(01,12,23,30\). In place of the old pair-only observation, use the union of the two-positive cuts for \(01,23,30\) and the literal singleton cut \(+---\) at site \(0\); call its last read \(H\). The singleton test prescribes all other bits negative and therefore adds no pair. Forget **only** that singleton. There is no change in \(F/G\) pins or in the full carrier. In particular the 48 original target axes on the two non-cycle words are still free but hidden; their least real coefficient is zero.

Write \(X_s\) for the aggregate of the six source tags at site \(s\), and write \(Y=(Y_{01},Y_{23},Y_{30})\). The complete observation for this test and its deletion are
\[
  M_+X=(2X_0+X_1,\ 2X_2+X_3,\ 2X_3,\ X_0),\qquad
  M_-X=P M_+X,\quad P(Y,H)=Y .
\]
These formulas are exact over every coefficient ring because an arbitrary aggregate can be placed in one actual tag. The new comparison is not the previous pair-only deletion of \(23\), which killed the terminal second-cap obstruction.

At \(2\) the two cokernels are exactly the same named \(30\)-line under \(P\). In either first-cap kernel, \(X_3=0\), so the divided \(30\)-read on a canonical lift of a kernel element is zero: \(\beta_+=\beta_-=0\). For any first-cap-admitted marked target the pair read \(23\) forces \(X_3=Y_{23}\bmod 2\), giving the same class in both observers:
\[
   \delta_+(Y,H)=\delta_-(Y)=(Y_{30}-2Y_{23})/2\bmod2 .
\]
This is a nontrivial second-cap connection. No relabelling or choice of an observer-dependent cokernel generator is being made.

There is an exact integral arithmetic section \(b_0(Y)=(Y,0)\). In the source take
\[
    a_0(X)=(0,\ 2X_0+X_1,\ X_2,\ X_3).
\]
Then \(M_+a_0=b_0 M_-\) integrally and \(P b_0=1\). This is also a map on the original tagged presentation: for every ordered tag at site \(0\), its tied generator maps to twice the tied generator at site \(1\) with the fixed transposition of literal digits \(0,1\) in its tag; all other source generators and all hidden free generators are unchanged. This pairing is fixed by the two site labels and does not depend on \(Y\) or on a selected residue. Thus an exact reverse integral diagram carrying the connection exists, even before reduction.

## Uniqueness of the simultaneous real split

The original source weights in this fixed full metric are \((3,4,4,4)/6\): the per-tag lengths are \((3,4,4,4)\), and the real minimum splits each aggregate equally among its six tags. Keeping \(Y\) fixes \(X_3=Y_{30}/2\) and \(X_2=Y_{23}/2-Y_{30}/4\), whether or not \(H\) is kept. Therefore
\[
  Q_+(Y,H)= D(Y)+\frac{3H^2+4(Y_{01}-2H)^2}{6},\qquad
  D(Y)=\tfrac23\bigl((Y_{23}/2-Y_{30}/4)^2+(Y_{30}/2)^2\bigr).
\]
Minimizing over the omitted singleton gives the same full-metric quotient on the shorter observer. Completing the square gives, with \(Q_-(Y)=D(Y)+2Y_{01}^2/19\),
\[
   114\bigl[Q_+(Y,H)-Q_-(Y)\bigr]=(19H-8Y_{01})^2.                 \tag{1}
\]
Consequently the forward marked map \(P\) is coisometric for these real quotients. The unique reverse section preserving both full quotient forms is
\[
      b_*(Y)=(Y,8Y_{01}/19).
\]
The uniqueness follows pointwise from (1), so even a set-theoretic section defined only on actual integral targets cannot evade the obstruction. For the predeclared marked basis vector \(e_{01}=(1,0,0)\), which has an original integer fill, the unique metric extension has \(H=8/19\). The least **real quotient norm evaluated at an integral target extension** is \(2/3\), at \(H=0\), versus \(2/19\) before the extension: the sharp squared excess on this mark is \(32/57\). This comparison is not the cost of an actual integer minimizer in the individual raw axes.

The original short integral image is \(\Lambda=\{Y\in\mathbf Z^3:Y_{30}-2Y_{23}\in4\mathbf Z\}\), by recovering \(X_3, X_2\) and then taking \(X_0=0\). Its literal enlarged image is \(\Lambda\times\mathbf Z\). The horizontal section is integral on exactly \(\Lambda\cap\{19\mid Y_{01}\}\), an index-19 sublattice of \(\Lambda\). No such global integral isometry exists for this specific literal reverse projection.

**Prime and metric scope.** The denominator is a unit at \(2\). Over \(\mathbf Z[1/19]\), including its reductions at every \(2^h\), the real section does have an exact commuting source lift: replace each fixed paired source-tag block \((u_0,u_1)\) by \((8,3)(2u_0+u_1)/19\), leaving every other generator unchanged. Thus this example is not an obstruction to the marked \(2\)-local observer comparison, nor does it assert that an individual equal-tag raw real minimizing vector is integral after reducing. The induced form from the **retained raw axes alone** is a different measurement. The visible weights are \((3,1,2,3)/6\) with the singleton, and \((2,1,2,3)/6\) without it. Even minimizing the first visible form over \(H\) leaves a \(Y_{01}^2/14\) contribution, against \(Y_{01}^2/18\) in the short visible form, with identical remaining terms. For that different metric, the forward projection is not coisometric and no reverse real isometry exists on all marks.

The [exact replay](../../computations/support/cp397-metric-compatible-marked-lift.js) reconstructs the original tagged generators and literal observation from the published selective pins. It checks both commuting diagrams on the generators (clearing 19 for the metric section), enumerates every short and extended image at caps \(2,3,4,5,8,16\), and verifies the unchanged second-cap relation for all lifts at \(4\). It also independently checks exact integer instances of (1). The replay does not formalize this proof in Lean or identify these original physical gauges with an abstract model.

The [paired triangle diagnostic](cp397-metric-triangle-depth-two.md) gives a genuinely local failure at 3, not just a denominator away from the test prime.

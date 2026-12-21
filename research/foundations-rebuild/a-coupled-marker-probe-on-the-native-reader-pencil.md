# A coupled-marker probe on the native reader pencil

**BSD transfer pilot · Euler team · Substantial, scoped.** The coupled-marker idea comes from [Glazer's two-marker comparison](https://github.com/elliotglazer/peano-proofs/blob/5409cb500fb799c4cde7221d4a2931ec33024d25/releases/bsd-rank-v1.0.0/rank-equality.tex#L5113-L5140). We use the idea, not the height comparison. The target is the [181-reader pencil](the-integral-pencil-of-the-181-readers.md) and its [companion real metric](one-mixed-pairing-missing-from-the-native-pencil45.md).

Let \(Y\) be the common marked 18-dimensional dual support lattice and \(\Lambda=\bigwedge^{16}Y\). Keep the old and repaired signed Pfaffians \(p_0,p_1\) in this same lattice, with the original word-induced metric. The exterior realization uses minors on increasing physical word indices. Equivalently one may use integral alternation, split by the increasing-coordinate read, and remove its known \(16!\) factor in the **real squared norm** only. The marker arms have the unnormalized orthogonal direct-sum metric.

## Integral equations and their real reading

For \(m\ge1\) take two distinct marked witnesses \(x,y\). For input \(a\), report
\[
 ((x-ap_0)^{\oplus m},\ (y-ap_1)^{\oplus m},\ x-y)
\]
modulo the reports at \(a=0\). The repeated entries use the same witnesses. This is a presentation in the [integral relation and reversal model](integral-relations-and-their-determinant-lines.md), not a claim that the sum of endpoint sections was supplied independently.

The witness image \(C(x,y)=(x^{\oplus m},y^{\oplus m},x-y)\) is split primitive: its first coordinate in each arm reads \(x\) and \(y\). With ambient report coordinates \((a_i,b_j,c)\), use the repeat differences \(a_i-a_1,b_j-b_1\) and final coordinate \(c-a_1+b_1\). These give a free quotient over every base ring and identify the visible input line in the final coordinate as \(a(p_0-p_1)\). Do not saturate that line.

Write \(\delta=p_0-p_1\). The least real representative at \(a=1\) is, up to simultaneous sign,
\[
  \frac{(1^{\oplus m},-1^{\oplus m},-m)\otimes\delta}{m+2}.
\]
It is orthogonal to the witness image: summing the first and final blocks, or the second and negative final blocks, gives zero. Its quotient coordinate is \(\pm\delta\), so uniqueness of least representative proves the formula. Its squared norm is \(m\|\delta\|^2/(m+2)\). The real normal equation needs no numerical mixed pairing as input because the same form occurs on all arms. The reported norm still needs the actual word metric. For \(m=1\) three blocks suffice. No prime-power reduction divides by \(m+2\).

## Native checks and scope

In the common integral evaluation basis of AP12b, the four nonzero coordinates of \(\delta\), indexed by the omitted pair in zero-based increasing complement order, are
\[
  (12,15):-28,\quad(12,16):-14,\quad(14,15):14,\quad(14,16):8 .
\]
Thus the image has length \((h-1)_+\) at \(2\) and \(h\) at every odd prime, in particular \(3\) and \(7\). At \(3\), the \(m=1\) real least lift has denominator \(3\) on the primitive image, although the integral graph is split before measuring the line.

For the original word metric the \(m=1\) squared report is
\[
 \frac{26373620655928175383126776901804090685309347993}
      {148371201531123046875}.
\]
One can reproduce it from the supplied word realization by forming a single Pfaffian difference and evaluating its norm by the exterior Gram; AP12b's three pairing values give an independent exact check. The companion metrics retain the two marginal norms and change the mixed pairing by \(10^{-80}\det G\) in the branch basis of their construction. The same integral graph therefore changes its real squared read by \(-\tfrac23\,10^{-80}\det G\). This is a comparison of real lifts of one arithmetic graph: a companion is not asserted to come from a second rational raw-word reversal.

The new item is an explicit integral quotient implementation and its prime-depth controls. It realizes an already identified missing mixed measurement; the original pointed word calculation already gives the pairing. It does not infer a real metric from the old scalar readings or finite image indices.

# One middle observer for the original two-and-seven carry

**Absolute Shtukas · Original marked lattices.** Proof and replay by the Astra 6.2 Ultra real-polar worker, independently verified by the cut-descent worker.

On the original four-row third cut, a single integral row on the two middle coordinates suffices to recover the marked **outer projection** and its literal depth-three to depth-two transition at both primes. The smallest absolute coefficients are \((4,49)\). The smaller row \((2,7)\) detects the carry only when the complete depth-two restriction is already known to be marked; otherwise the other genuine donor can cancel it. Neither row recovers the full middle-zero condition.

## 1. The fixed physical charts

Use the [actual third cut][cut], not a new scalar section. At \(q=14,\ b=-4441\), keep the original two pattern names \(\mathsf A,\mathsf B\), their paid columns \(q^2e_1,q^2e_4\), and their two retained cross columns in this order:
\[
 \begin{array}{c|cc}
     &s&t\\
 \mathsf A& LK=(2q,7bq,0,0)&HL=(7q,0,2q,0)\\
 \mathsf B& MH=(0,7q,0,2q)&KM=(0,0,2q,7bq).
 \end{array}
\]
The other offers are not restored. The [original score and chart][source] and [paid column data][paid] give these exact arrays with the original right threshold and unchanged old metric. No assertion about a metric for the observer is needed.

Write \(U=\langle e_1,e_4\rangle\) with its two named outer coordinates. For \(p=2,7\) and \(R_h=\mathbf Z/p^h\), let \(M_{\gamma,p,h}\) be the absolute image of these four actual columns, \(C_{\gamma,p,h}=M_{\gamma,p,h}\cap U_{R_h}\), and \(\pi\) the literal outer projection. We identify \(C_{\gamma,p,h}\) with its outer-coordinate image, without forgetting the pattern tag. The same row
\[
             \ell_{\alpha,\beta}=\alpha e_2^*+\beta e_3^*
\]
is used in each pattern. A row is primitive if \(\gcd(\alpha,\beta)=1\). This is one formula on the same pair of middle positions. It does not sum two independently tagged readings.

At \(2\) the forced donor is \(HL\) or \(KM\); at \(7\) it is \(LK\) or \(MH\). In the respective patterns call its coefficient \(u\) and the other coefficient \(v\). The held outer axis is \(e_1\) on \(\mathsf A\) and \(e_4\) on \(\mathsf B\). The forced donor has outer valuation \(1\) and middle valuation \(2\); the alternate donor has outer valuation \(2\) and its **other** middle coordinate has valuation \(1\). This uses that \(b\) is a unit at both primes. All paid entries have valuation \(2\) on their own outer axis. Thus in an actual depth-three vector, the outer read is a nonzero depth-two class exactly when \(u\) is a unit. The complete depth-two vector is literally marked if and only if \(p\mid v\).

## 2. Two distinct minimal rows

Let \(f\) be the coefficient of \(\ell\) on the forced middle coordinate, and \(a\) its coefficient on the alternate middle coordinate. The depth-three observed value of an actual donor combination has the form
\[
             p^2\eta f u+p\theta a v\pmod{p^3},
 \qquad p\nmid\eta\theta .
\]
Here \((f,a)=(\beta,\alpha)\) at \(2\) and \((f,a)=(\alpha,\beta)\) at \(7\). The \(\eta,\theta\) are the actual unit parts; no change of the original marks is being made.

**Detection with the complete depth-two mark already known.** Require the row to be nonzero on each depth-three raw lift of each nonzero held depth-two class whose complete depth-two reduction has zero middle. Equivalently, test every \(u\) unit and \(v=pw\). The displayed value is nonzero for all these coefficients exactly when \(f\) is a unit and \(p\mid a\). If \(p\mid f\), use \(v=0\) to make it zero. If \(a\) and \(f\) are both units, solve \(\eta f u+\theta a w=0\) in the residue field and choose a lift of \(w\). Thus at the two primes together the exact conditions are
\[
       2\mid\alpha,\quad 7\nmid\alpha,\qquad
       7\mid\beta,\quad 2\nmid\beta .
\]
For such rows the scalar vanishes on the already-marked depth-two chart exactly when there is no forced digit. The smallest primitive absolute coefficients are \((2,7)\), up to signs.

**Recovery from the scalar alone.** Instead require
\[
        \pi\bigl(M_{\gamma,p,h}\cap\ker\ell_{\alpha,\beta}\bigr)
                          = C_{\gamma,p,h}.
\]
At depth one or two the equality is automatic: the forced donor is already middle-zero at those caps, the alternate donor contributes no outer value, and true marks have scalar zero. At depth three it is equivalent to excluding every unit \(u\), now with every \(v\) allowed. The condition is exactly \(p\nmid f,\ p^2\mid a\). If the forced weight is a nonunit, take \(v=0\). Otherwise, if \(\nu_p(a)\le1\), the alternate image \(p\theta a R_3\) contains the forced residue \(p^2\eta f u\), so an actual alternate coefficient cancels it. When \(p^2\mid a\), the alternate term is identically zero at depth three and no such cancellation is possible. Vectors with \(p\mid u\) have outer coordinates in the two paid \(q^2R_3\) axes, all of which are attained with no middle entries, so exclusion is also sufficient. The exact simultaneous conditions are
\[
       4\mid\alpha,\quad 7\nmid\alpha,\qquad
       49\mid\beta,\quad 2\nmid\beta .
\]
Thus one primitive row suffices, with componentwise smallest absolute coefficients \((4,49)\), up to signs. These are classifications in the stated class of integral rows, not minimality claims about arbitrary nonlinear data.

For each successful strong row, the same equality holds at every greater depth: reduce any observed-zero raw vector to depth three to force its held outer coordinate divisible by \(p^2\); the other is already paid. Conversely any pair of paid outer values is represented by the two actual middle-zero paid columns. The equality at depth three and depth two therefore recovers their original transition by literal outer reduction. In particular it is zero, not made onto by calling this an ordinary quotient. This proof uses finite absolute caps, not relative depths on the paid lattice.

## 3. Exact hostile fibers and the marked numerical read

The weaker minimal row really fails the stronger test over the integers, not only after projection to a residue field. Write \(\kappa=b\) on \(\mathsf A\) and \(\kappa=1\) on \(\mathsf B\). The two printed donor coefficients \((s,t)=(1,-\kappa)\) give \(\ell_{2,7}=0\) and held outer coordinate \(q(2-7b)\), of valuation 1 at both primes. This is an allowed off-plane donor combination, not a literal depth-two marked lift.

Nor does \((4,49)\) recover the full raw middle-zero condition. Take the genuine coefficients \((s,t)=(7,-2\kappa)\) and subtract \(q^2(1-b)\) along the held paid axis. The result is the actual vector
\[
                     q\kappa(49e_2-4e_3)
\]
with both outer entries and the scalar observation exactly zero. Its multiple by \(q\) is zero at depth two but has nonzero middle at depth three at both primes. This is a hidden raw fiber over the **zero** complete depth-two class; it does not contradict exclusion of every lift of a nonzero one. For every successful strong row, \(p\) times the alternate donor likewise has zero outer projection and zero observed residue at depth three, yet nonzero middle. Thus even the outer coordinates together with a successful strong row do not recover that raw fiber. More generally the normalized two middle coordinates of the depth-three vectors whose depth-two reductions are marked range over \(\mathbf F_p^2\), from the forced donor and \(p\) times the alternate. A single scalar on them cannot test both for zero.

For \(\ell_{4,49}\), the normalized value in \(p^2R_3\simeq\mathbf F_p\) is a nonzero multiple of the normalized held outer value in \(pR_2\simeq\mathbf F_p\). With the literal axes \(p e_1,p e_4\), the slopes on \((\mathsf A,\mathsf B)\) are \((1,1)\) at \(2\) and \((1,2)\) at \(7\). These identifications are multiplication-by-\(p^2\) and multiplication-by-\(p\) on the specified residue digits, not division of arbitrary reduced classes. At \(7\) the ratio of the two slopes is \(b\) for any successful common row with the original names held fixed. Detection is simultaneous, but a common rescaling of the scalar does not make the two numerical marked readouts identical there.

The [exact replay][replay] regenerates the original tensor donors and right-score gate and exhausts observer coefficient residues mod \(p^2\), with literal raw cap checks and exact hostile witnesses. Its [receipt][receipt] records 4,834 row cases, all 12 raw projected cap images through depth three, and 33,678 full depth-three numerical checks. The result is about scalar readout of this particular original two-prime cut, not about recovering the full tagged raw fibers, about other primes, or about a common real comparison.

[cut]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b97a56bc0e73f9fddb8b4a7c4f486c2eda929bd9/research/foundations-bridges/a-third-cut-loses-the-ordinary-named-comparison-at-two-and-seven.md#L7-L56
[source]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1683a96d4d4bbb96eb865e70ddd2f61f8fab8c89/research/foundations-rebuild/unequal-supported-sums-and-removed-patterns.md#L7-L34
[paid]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1683a96d4d4bbb96eb865e70ddd2f61f8fab8c89/research/foundations-rebuild/an-all-prime-section-and-a-source-projection-obstruction.md#L5-L29
[replay]: ../../computations/support/check-two-seven-middle-observer.py
[receipt]: ../../computations/support/check-two-seven-middle-observer-output.txt

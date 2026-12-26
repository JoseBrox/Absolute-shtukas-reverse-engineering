# AP28S addendum. Only the negative signed-occupancy tail can change at the end carrier

Keep the entire genuine \(p\)-only left quotient of the primary AP28S proof, including all original left2 words and the full \(e_1\) left output. The result below sharpens its normalized rank allowance without pruning any source. It does not construct an inherited metric, widen the physical drift scale to a fixed positive width, or assert a worst-eigenvalue bound.

## Monotonicity and the actual count of possibly changing words

The literal right pattern has \(N-1\) pair-2 left positions and one pair-3 position. Write \(p_2=d_2/N\) and \(p_3=d_3/N\). For \(N\ge2000\) the last satisfies \(|p_3|\le1/2000\). Along either regular cohort the normalized coefficient in (1) of AP28S has initial expression
\[
  \frac1N\frac{d F_d}{ds}
       =\sum_i \frac{2v_i-1}{6}\frac{dV_i}{ds}
          -p_2\frac{dV_2}{ds}-p_3\frac{dV_3}{ds}
\]
because \(d_1=0\). Here every \(V_i\) is the original W compensation on the actual DC root, not an arbitrary interpolated profile. The exact directed check below proves on the whole allowed regular rectangle
\[
       \frac{dV_2}{ds}<0,\qquad
       \frac1N\frac{d F_d}{ds}>\frac1{400}
              \quad\text{when}\quad p_2\ge-3/25,\quad |p_3|\le1/2000 .
\]
Indeed the derivative is increasing in \(p_2\) by the first inequality; only its test at \(p_2=-3/25\) with the full symmetric \(p_3\) interval is needed. The directed computation uses the two literal slopes \(t'=\pm1/16\) and bounds the three inverse-normal densities separately on their actual compensation enclosures. There is no estimate based on sampled word frequencies.

Therefore every word with \(d_2\ge-3N/25\) has **identical actual left cutoff** in the full subrun and in the end carrier, since each genuine cohort maximum is its own last vertex. This includes all four labels whenever the signed count has that property. Count the remaining possible exceptional original words by giving each of the four original left labels the same *enumerating* weight, not a physical counting gauge or a probability assumption on source amplitudes. One signed contribution to \(d_2\) is \(+1,-1,0,0\) with equal weights, so for real \(t\),
\[
 \mathbb E e^{-t d_2}=\cosh^{2(N-1)}(t/2)
          \le e^{(N-1)t^2/4}.
\]
The inequality follows by integrating \(\tanh u\le u\) for \(u\ge0\), and symmetry handles both signs. With \(t=6/25\) the number of these actual left-word names is at most \(4^N e^{-9N/625}\), with the remaining pair-3 label counted. This count is only an upper, and includes every actual admitted word of the stated exceptional type.

In the primary estimate (3) one may consequently replace \(4^N\) by \(4^N e^{-9N/625}\); the finite normalized rank error \(\Delta\) is charged only on genuinely possibly changing word names. Equation (5) has the corresponding replacement \((4/\lambda)^N\mapsto(4e^{-9/625}/\lambda)^N\). The source, all prime arrows, and complete pair/full target are unmodified. In particular this exact word-resolved observation does not cure the independent normalization by the mass of the full \(L^{\boxtimes N}\) target and does not settle fixed-width uniformity. The primary's witnessed lost word is of the actual negative signed-occupancy type.

**Replay.** The sibling verifier takes exact JSON fields `a,p,s`: accepted AP28S primary proof, its exact primary verifier, and the original six-field primary input object, respectively. It validates the two AP28S bytes, runs the unchanged primary checker under those exact pins, and independently tests the added positive-derivative enclosures and exponential counting constant. No unpinned code is executed; the accepted primary verifier hash is required.


## Publication navigation

This is an addendum to [the genuine narrow comparison](narrow-drifting-original-left-least-volume.md), not another family or an endpoint extension. The tail improves only the number of possibly changing actual complete words; the source, target, original labels and prime arrows remain exact. The independent physical length normalization remains.

- Exact replay and source identities: `computations/original-w-complete-left-quotients-and-occupancy/README.md`.

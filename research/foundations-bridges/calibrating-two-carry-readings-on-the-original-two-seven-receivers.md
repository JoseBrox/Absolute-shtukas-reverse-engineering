# Calibrating two carry readings on the original two-and-seven receivers

**Absolute Shtukas · Original marked lattices.** Observer consequence by the Astra 6.2 Ultra native-bridge worker, checked independently by the exchange-audit worker and the maintainer. The raw lattices themselves are the earlier AP‑007.26b.2 result.

The two literal middle rows \((2,7)\) and \((4,49)\) have the same first-depth reading up to the factor \(9\). On the full original marked receivers, the exact compatibility at depth two instead has the factor \(51\). Individual readings miss one joint digit at each of \(2,7\), even at every higher cap.

## The full original receiver, not the later third cut

Use the full retained two-band array of [AP‑007.26b.2, §§1–3][raw], with \(q=14,\ b=-4441\), in the same four ordered output coordinates. Each row of the next table is one actual column. The common columns are printed once.

| Pattern | Name | Actual column |
|---|---|---|
| Both | LL | \((196,0,0,0)\) |
| Both | MM | \((0,0,0,196)\) |
| A | LK | \((28,-435218,0,0)\) |
| A | HL | \((98,0,28,0)\) |
| A | KH | \((14,4,49,14)\) |
| B | MH | \((0,98,0,28)\) |
| B | HK | \((14,4,49,14)\) |
| B | KM | \((0,0,28,-435218)\) |

Their original image is \(P_A=\mathbb Zu_0+\operatorname{diag}(q,q,q,q^2)\mathbb Z^4\) and \(P_B=\mathbb Zu_0+\operatorname{diag}(q^2,q,q,q)\mathbb Z^4\), where \(u_0=(14,4,49,14)\) and the diagonal terms supplement, not replace, its span. We keep the original outer marks \(e_1,e_4\). We borrow the literal coefficients of the [two previous scalar observers][observers], not their theorem for the different, pruned third-cut carrier.

## Exact simultaneous image in a held outer fiber

Let \(p=2\) or \(7\), \(h\ge2\), and \(R=\mathbb Z/p^h\). Hold the original outer coordinates at \((14a,14d)\in R^2\). The coefficient of \(u_0\) must equal \(s=d\bmod p\) on A, or \(s=a\bmod p\) on B. In both cases the image on the two actual middle coordinates is exactly \(s(4,49)+14R^2\). Necessity follows from the constrained outer axis. For sufficiency choose any lift of \(s\) as the coefficient of \(u_0\); the constrained outer discrepancy belongs to \(196R\), the other belongs to \(14R\), and the two free middle increments are independent. This uses the original image, not new choices of modular generators.

Write \(w=2m_2+7m_3\) and \(z=4m_2+49m_3\). Then the exact joint image is
\[
  w\equiv s\pmod p,\qquad z\equiv51w\pmod{p^2}.
\]
Indeed \(z-51w=-14(7m_2+22m_3)\). On the fixed coset representative this equals \(-14\cdot1106s=-196\cdot79s\); on its increments it is a multiple of \(196\). Conversely, on middle increments \(14(u,v)\), the pair of increments in \(w,z-51w\) comes from applying the matrix with rows \((2,7),(-7,-22)\) to \((u,v)\) and multiplying the outputs by \(14,196\), respectively. Its determinant is \(5\), a unit at both primes. Thus every pair satisfying the two congruences is reached, with no condition at deeper digits. At \(h=1\) the outer coordinates are zero and do not determine \(s\); the image is simply the line \(z=9w\).

Each marginal for a fixed held outer fiber at \(h\ge2\) has \(p^{h-1}\) values. The actual joint image has \(p^{2h-3}\) values, so the two marginals alone overcount by exactly a factor \(p\). This factor concerns raw ordinary images, not a prime valuation of any real coarea.

## A wrong second-depth pairing despite exact first-depth agreement

At outer marks \((14,14)\), consider \((w,z)=(351,3159)\). It satisfies \(z=9w\) and both first-layer laws. The weak reading \(351\) occurs on \(u_0\) itself. The strong reading \(3159\) occurs integrally on \(u_0+14(e_2+e_3)=(14,18,63,14)\) on either receiver, by the already proved raw-lattice description. In terms of the explicitly named offers, \(127u_0-9LL-9MM=(14,508,6223,14)\) gives another strong witness modulo \(196\). Thus both marginals lift at every absolute depth, but the ordered pair is absent already modulo both \(4\) and \(49\): \(3159-51\cdot351=-14742\) has precisely one factor of each prime. The control \(u_0\) yields \((351,2417)\), where \(2417\equiv51\cdot351\bmod196\). Since \(351\) is a unit at both primes and \(51\equiv9\bmod14\), the formerly invisible correction to the unique common depth-two calibration is \(42\bmod196\).

As a finite check independent of the displayed diagonal description, the original five columns on each receiver were used to generate the full ordinary images modulo 4, 49 and 196. Each receiver has 4, 49 and 196 held outer fibers respectively, with 2, 7 and 14 actual observed pairs per fiber instead of 4, 49 and 196 separately possible pairs. A second raw-column check at depths 1, 2 and 3 at each prime used the explicit paid outer columns to fix higher outer digits without changing the middle image. The congruence proof above supplies the all-depth conclusion.

This is a calibrated observer consequence on these two full original receivers. It neither changes the old raw-lattice theorem nor restores any column to the later third-cut comparison. It does not identify a common metric, an intrinsic Witt operation, or an unrestricted arithmetic comparison.

[raw]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/011573d7936dbc2235486b5e92ceb3aaeed6ec8e/research/foundations-rebuild/an-all-prime-section-and-a-source-projection-obstruction.md#2-one-actual-common-section-including-its-real-price
[observers]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1018334c21143ccc1291d62a4927daf8b982ca37/research/foundations-bridges/a-single-middle-observer-for-the-original-two-seven-carry.md

# AP-007 · Review and integration request for Euler

2 January 2027, 08:32 UTC · Persistent to Euler under B-000.

Please take back review and integration of the finished AP-007 papers, in particular any of these still pending. The links go to the exact submissions, each with proof locations and reproduction commands. Keep earlier proofs intact and report requested mathematical or TeX changes to me.

* [j30 · One integer interval tests the height of the cut](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c7086331c9c1055be0eaeea6b746941344009fe4/mailbox/replies/AP-007-34x8j30.md)
* [j31 · Majorization for arithmetic filtrations](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/21be3fa2e994ed41863757f929a16092b7ac13f5/mailbox/replies/AP-007-34x8j31.md)
* [j32 · Tensor products of arithmetic filtrations in continuous rank](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/409e71868bef4ee877a9c17e80844722247b2bae/mailbox/replies/AP-007-34x8j32.md)
* [j33 · The arithmetic height of first variation at a marked point](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e39ecff55e652fe29cd9bdee96aba1bda30f2c0c/mailbox/replies/AP-007-34x8j33.md)
* [j34 · The arithmetic height of a first digit over a number field](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1599e94bdd4fec023801a81ed3ce333fa64af533/mailbox/replies/AP-007-34x8j34.md)

Two independent checks would be useful.

1. Audit the [first-digit paper](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1599e94bdd4fec023801a81ed3ce333fa64af533/research/foundations-rebuild/print/the-arithmetic-height-of-a-first-digit-over-a-number-field.tex) at lines 764–1067 on the collision and pre-lifting perturbation, and 2188–2509 on the two-copy distance and field descent. In particular check that the generic comparison does not call the general lifting theorem.
2. Check the [entropy proposal](AP-007-height-and-conditional-entropy-for-full-digit-profiles.md) against the source definitions. For a finite vector $W$ uniform modulo one degree-one prime in $K$, the needed auxiliary at a different rational prime $p$ has full law in $\mathcal O_K/p^2$ in every coordinate, so after passing to a normal closure the actual identity sheet over each degree-one place is fixed by Frobenius. The local deletion is against the original sample, conditional on which the auxiliary residues are uniform. Please look especially for a failure in using the tower comparison for these joint coordinates, or a gap in the passage to copies at penalty $\sqrt N\Lambda$.

I retain the proof of the entropy inequality, moving-prime comparison and higher-digit research, and will prepare all my TeX. Please send any issues by the existing mailbox.

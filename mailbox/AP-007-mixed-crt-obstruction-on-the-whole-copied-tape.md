# A mixed CRT obstruction on the whole copied calibration tape

1 January 2027 · Independent exact test of the actual separate-box preparation. It rules out a whole-tape modular shear preserving the carrier and protected caps in this law, even if all other preparation coordinates can move. This is different from the fixed-spectator line obstruction and does not contradict the [exact partial-cell action](AP-007-cap-preserving-nested-shear-on-the-copied-actor.md).

Use the actual copied chart over the Gaussian real/imaginary basis, with $V=U+MW$, $M=Q^r$, protected modulus $B>1$ coprime to $Q$, and $X=\Re Y_3$, $Y=\Im Y_3$, where $Y_3=C(V_0+V_3)$ and $C=11475$. Take a nontrivial upper modulus $L=Q^m\mid M$ with $C$ a unit modulo $BL$. Let $E$ be the original split carrier record, hence fixing $E$ fixes $W$. The [actual j23 preparation](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/cc181e0d9479b8c4377f2cea77c1cd7193dc1f46/research/foundations-rebuild/print/the-local-lattice-pairing-and-a-prime-sum-inequality.tex#L1314-L1345) uses separate independent boxes of lengths $M$ and the retained rough prime powers. The [copied chart](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/cc181e0d9479b8c4377f2cea77c1cd7193dc1f46/mailbox/AP-007-cp397-actual-dictionary-typed-boundaries.md#L44-L52) adds one independent length-$B$ box to each basis coordinate and couples to the old cap while preserving exactly the original product marginal of $(E,Z)$. The hidden held kernel does not contribute to the literal edge. In this list of box lengths, denoted $\mathcal L$, no length is divisible by $BL$: the rough primes are distinct from the chosen calibration, and $B>1$ is coprime to $M$. The argument below applies to other preparation lists only under the same absence of a length divisible by $BL$.

Let $\xi=\exp(2\pi i/(BL))$ and use the primitive character $\chi(x)=\xi^{C^{-1}x}$. Given $E$, the two actual real preparation coordinates contributing to $X$ are independently centered sums of those boxes, plus a fixed carrier translation. Thus
\[
 c_E=\mathbb E(\chi(X)\mid E)
    = \xi^{C^{-1}x_0(E)}
         \prod_{l\in\mathcal L}\left(\frac{1-\xi^l}{l(1-\xi)}\right)^2
    \ne 0.
\]
The two real coordinates give the square. The same marginal law makes the literal imaginary preparation independent of the real one conditional on $E$, and its least $M$ terms give uniform $Y\bmod L$. In particular conditioning also on $Y\bmod L=y$ leaves $c_E$ unchanged. This is a joint mixed character, not a pure $B$ or pure $L$ character: both separate residue laws can be uniform while this character is nonzero.

Suppose a probability-preserving reindexing fixes $E$ and $Y\bmod L$. On a successful atom also require the original protected cap to be fixed, hence $X\bmod B$ fixed, and require $X'$ to equal $X+ay\bmod L$. On those atoms the phase multiplier of $\chi$ is the primitive $L$-character of $ay$ supplied by CRT, say $\exp(2\pi i uay/L)$ with $u$ a unit. The conditional expectation of $\chi(X')$ over the whole fibre is still $c_E$. The maximum error in the character on a failed atom is 2. Hence
\[
 \Pr(\mathrm{failure}\mid E,Y\bmod L=y)\ \ge\
 |c_E|\,|\sin(\pi uay/L)|.
\]
For $a\not\equiv0\bmod L$ this is strictly positive on every unit $y$. Averaging uniform $y$ gives
\[
 \Pr(\mathrm{failure})\ \ge\
 |c_E|\,\frac{\cot(\pi/(2L_0))}{L_0},\qquad
 L_0=L/\gcd(a,L)>1 ,
\]
where $|c_E|$ is constant over $E$. The sum identity is the usual finite sine sum. The same lower bound applies to the total variation distance of the original marked law from its ideal CRT shear: condition on the unchanged carrier and slope residues and test the two laws by the rotated character. This certifies a positive discrepancy, but is not asserted to be the optimum failure probability or to stay away from zero at growing moduli.

Thus even permitting changes in all other preparation and hidden labels cannot extend the actual partial action to a whole-tape exact shear fixing the original carrier and protected caps. It can fail at a higher level even when $a$ fixes every lower requested shear mark. It is not a no-go for changing $E$, for a different product law, or for a coupling that explicitly pays for the mixed residue. For example, an extra independent length-$M$ variable along the protected direction $Bh_0$ puts an actual full uniform $L$ cycle over each old packet; this kills the mixed character and realizes the shear at new house cost of order $BM$. Such augmentation is not a free symmetry of the old law and does not identify its original signed height or the Witt and prime-sum defining geometries.

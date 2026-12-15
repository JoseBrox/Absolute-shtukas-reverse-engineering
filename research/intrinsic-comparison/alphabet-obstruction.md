# CP112-X. Two obstructions on sixteen letters

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-112-gaussian-and-alphabet.md) · [Original chart](four-letter-filtrations.md)

**Conclusion.** The CP105 harmonic chart on two four-letter blocks cannot extend to arbitrary relabelings of the sixteen letters. The contradiction uses positive paths and a finite number of pair laws, before imposing any arithmetic inequality. It works even if one seeks a different ambient rank space containing the given data. We give one obstruction on three flags and another using only quarter events. Both concern the **specified** joint laws. They are not counterexamples to the existence problem of Alpöge, Anonymous and Claude or Ulam.ai.

## 1. A covariance constraint without a common splitting

Use the rank and flags of [Support I §§1–2](ulam-disjoint-heights.md), with faithful modular dimension of total mass one. For any two decreasing flags $x,y$ with finite second moments, define $\langle x,y\rangle$ by integrating $XY$ in their two-variable law, whose upper tails are the ranks of step intersections. Write $\|x\|^2=\langle x,x\rangle$. These need not be inner products in one Hilbert space. In particular a Gram determinant argument on three unrelated flags would require justification.

For two finite flags let $x*y$ have step at $t$ equal to the sum of the intersections of levels with scores adding to at least $t$. Then
$$
 \|x*y\|^2=\|x\|^2+\|y\|^2+2\langle x,y\rangle,\qquad
 \langle x*y,z\rangle\ge\langle x,z\rangle+\langle y,z\rangle.   \tag{1}
$$
Indeed, the law of $x*y$ is the sum law in the two-variable coupling. For a finite union of upper rectangles, discard redundant corners and put the rest in order of increasing first threshold and decreasing second threshold. The next intersection meets the previous sum in exactly the rectangle at the next first and previous second threshold, by both inclusions. Modularity gives the union formula. For a step $V$ of $z$, the filtration obtained by intersecting $x*y$ with $V$ contains the convolution of the two flags restricted to $V$. Within $V$ the same rectangle computation applies with total mass $r(V)$, so the first moment on the left restricted to $V$ is at least the sum of the two restricted first moments. Now write the scores of $z$ as the bottom score plus nonnegative jumps times its upper indicators. The bottom term uses equality of total first moments. This gives (1).

In particular, for any four flags one has
$$
 \sum_{x\in\{a,b\},\ y\in\{c,d\}}\langle x,y\rangle
 \ \le\
 (\|a\|^2+\|b\|^2+2\langle a,b\rangle)^{1/2}
 (\|c\|^2+\|d\|^2+2\langle c,d\rangle)^{1/2}.                    \tag{2}
$$
Here each pair is a list, counting repetitions. Apply (1) twice and Cauchy–Schwarz to the **pair** of convolutions. A zero flag may be used for $d$. For arbitrary second moments apply the finite result to monotone truncations rounded down on finer grids. Each displayed pairing converges by ordinary two-variable $L^2$ approximation. This proof needs no assertion of a joint four-variable law or convergence of a convolution operator. Strict gaps persist under sufficiently accurate finite quantization.

## 2. A three-flag contradiction

Put $h=\log 2$ and $s=H_{\rm bin}(1/4)=2h-\tfrac34\log3$. An event $E$ of probability $1/4$ gives the positive indicator path of the binary partition $\{E,E^c\}$. Denote its flag by $U_E$. Let $C$ denote a partition with proportions $1/2,1/4,1/4$, also used as an indicator path. We use the notation for its flag as well. The required action is the simultaneous move on paths by alphabet permutations, as in [M64137](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64137.lean) and [M35644](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M35644.lean). It must preserve every pair law.

In the original four-letter chart $\|U_i\|^2=s$, $\|C\|^2=3h/2$. For **any** of the four singleton events, including one in the merged pair, the pairing with $C$ is $3s/4+s/4=s$. The first term comes from the discrete-partition coordinate and the second from the shared residual coordinate. The line amplitude of $U_i$ is zero. This computation survives the harmonic powers exactly because the squared weights sum to one.

On the grid $\{0,1,2,3\}^2$ take $E$ the first row and $F$ the first column. Then $\langle U_E,U_F\rangle=0$ by the original product construction. Take $D=E\cup F\cup\{(1,1)\}$ of size eight. Split the complement into two sets of four, giving $C$. Both pairs $(E,C)$ and $(F,C)$ have precisely the contingency table of a singleton in the merged pair, repeated four times. Each pair separately is obtained by a permutation of the sixteen letters from a pair on one factor. To construct the permutation simply biject corresponding cells of the contingency table. The two permutations need not coincide. In a common action the resulting $C$ is the same flag in both comparisons.

Using (2) with the zero flag gives
$$
                  2s\le\sqrt{2s\cdot3h/2},
$$
or $s\le3h/4$. In fact $4s-3h=\log(32/27)>0$. If one changes just the two equal cross pairings, each must drop by at least $s-\sqrt{3hs/4}>0$. This also rules out convergence to the chart with errors tending to zero.

A single type of extra permutation already suffices for failure. Adjoin to the existing independent $S_4$ actions and factor swap a transposition of two cells in a common row, fixing every other cell. Its conjugates include every row and column transposition. The grid is connected and edge transpositions along a path generate the transposition of its endpoints, so they generate $S_{16}$.

## 3. Even deleting all three-class paths is insufficient

For two distinct singleton partitions on one block the pairing is
$$
       c=s^2/(2h)+(s-s^2/(2h))/2,\qquad
       \rho=c/s=1/2+s/(4h).
$$
Hence every two disjoint quarter events must have this pairing. Keep $E,F$ and partition the eight cells outside $D$ into $G,H$. All four cross pairs of $(E,F)$ with $(G,H)$ are disjoint, and $G,H$ are disjoint. Equation (2) requires $4c\le\sqrt{2s(2s+2c)}$, or $4\rho^2\le1+\rho$. But $\rho>11/16$ by §2 and $4(11/16)^2>1+11/16$. This obstruction only uses binary partitions.

There is a stronger test on four blocks. Take four independent quarter events, one from each block. Their common complement occupies $81/256$, hence contains a quarter event $G$. On the four independent inputs the sum of the four quantized flags has the ordinary independent sum law, including in the rank diagram of any extension, because the finite joins and meets have already been prescribed on the product. Equivalently use disjoint additions and the midpoint calculation of Support I. Repeating (1) gives $4c\le 2s$ in the limit. Thus **any** extension retaining the independent chart and a constant disjoint pairing must have $\rho\le1/2$.

## 4. A corrected four-letter choice and what it passes

Retain the entire balanced chart, discrete coordinate, amplitudes and orientations of CP105. Put $R=s-s^2/(2h)$ and use independent orthogonal unit coordinates $e_i$ and $e_C$ besides the discrete coordinate. Replace just the transverse vectors by
$$
 w_{U_i}=\sqrt R\,e_i,\qquad
 w_C=\frac{s}{4\sqrt R}(e_i+e_j)
             +\sqrt{h/4-s^2/(8R)}\,e_C ,
$$
where $i,j$ are the two **singleton** classes of $C$. The radicand is positive since $s<h$. Every norm and comparable pairing is the one required in CP105. In particular the extra $s/4$ is present exactly on the comparable singleton pairs. Equivariance and the recovery of the chain parameters follow by reading first the private $e_C$, then the singleton and balanced contributions. The original signed balanced Gaussian arithmetic is unchanged. For the new choice, $\rho=s/(2h)<1/2$ and the pairing with a merged singleton is $3s/4$, passing both obstructions.

There is a larger necessary test that this choice passes. Take one quarter event $E$ and mutually independent positive single-partition observations $Y_j$. For each pair with $E$ assume its contingency table is either independent or that of a four-letter chart after repetition. Include all partition types. The necessary projection inequality from (1) for nonnegative linear combinations in the independent product is
$$
                  \sum_{j:H(Y_j)>0}
             \frac{\langle U_E,Y_j\rangle_+^2}{H(Y_j)}\le s.       \tag{3}
$$
Indeed use coefficients equal to the positive pairing divided by the squared norm and Cauchy–Schwarz as in §3. Here the independent product law is required on the joint readings, as for independent chart factors.

Let $a_j$ be the mass of the smallest union of classes of $Y_j$ containing $E$. Independence gives $\prod a_j\ge1/4$. On the chart a nontrivial $Y_j$ either identifies the singleton as a class ($a_j=1/4$, pairing $s$), contains it in a half ($a_j=1/2$, pairing $s/2$ for a balanced bit and $3s/4$ for a three-class observation), or is a different singleton ($a_j=3/4$, pairing $s^2/(2h)$). Independent tables contribute zero. In all cases the summand in (3) is at most $s\log(1/a_j)/(2h)$. For the last case this uses $(s/h)^2/4\le\log(4/3)/(2h)$, which follows from $s/h<5/6$ and $\log(4/3)/h>3/8$ by integer powers ($3^9>2^{14}$ and $2^{13}>3^8$). The other cases use only $s<h$ and the displayed entropies. Summing proves (3).

This correction is a new candidate on the old domain. It passes a family of necessary tests, not the full change-of-alphabet problem. In particular no extension to mixed products has been assumed in [CP112-G](gaussian-packets.md). The lesson for the master plan is that the original scalar correlations must change even if the arithmetic bound succeeds.

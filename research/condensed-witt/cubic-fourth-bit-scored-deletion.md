# The omitted fourth-bit score has a strict cost in the cubic diagram

The exact raw terminal map for the named sixteen-letter cubic diagram preserves the divided mark. It does not preserve the named AP-007.3b score if only the actual level-two profile is kept. The lost score gives an exact centered cut-rank discrepancy and an exact one-row switch excess on the same frame and normalized count.

## 1. The unchanged profiles

Keep the named bits \(x,y,z,r\), the actual label tower, and the old-face-preserving middle lift of [Two raw cubic legs on the named sixteen-letter register, §§1–3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/136716f3b65f3efe4f50fe52b456bc0499d32b05/research/condensed-witt/two-raw-cubic-legs-on-the-sixteen-letter-register.md). In [AP-007.3b, §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ee98d22169a6ca197b3682e6e99574c4cf129976/research/foundations-rebuild/gaussian-physical-registers.md#3-physical-readings) the positive level labels read the bits whose assigned weights reach that level. Take the two actual same-frame profiles
\[
 X=(2,2,2,1),\qquad Y=(2,2,2,0).
\]
The first is exactly the raw diagram's profile with its genuine \(r\)-reading; the second pads that bit with zero temperature. The two profiles have the same weight-two tap. The tested rule retains only that tap, using its literal normalized label mean \(E_r=(R_r^0+R_r^1)/2\), and keeps the remaining scores and external shifts unchanged. In particular it presents both retained profiles as \(Y\). The rank geometry still counts the full physical-word stock with its prescribed normalization. No score chart or conditional law is fitted to the cubic data.

## 2. Exact rank obstruction, even with access to all retained scores

By the same-frame law of AP-007.3b §3, write \(c=\log 2\) and use the actual commuting-frame Gaussian coordinates \(G_x,G_y,G_z,G_r\), independent with variance \(c\). In this normalization the geometric heights are
\[
 Y=2(G_x+G_y+G_z),\qquad X=Y+G_r .
\]
These are the laws of the original score flags. They are not assignments of Gaussian values to individual finite delta words. In the actual normalized rank law each event \(X\ge0\), \(Y\ge0\) has rank \(1/2\). Put \(\theta=\arctan(1/\sqrt{12})\). The independent standard pair \((Y/\sqrt{12c},G_r/\sqrt c)\) has rotationally symmetric law, and the two half-plane normals in this pair have angle \(\theta\). Thus each of the two opposite disagreement wedges has rank
\[
 \operatorname{rk}(X\ge0,\ Y<0)=\operatorname{rk}(Y\ge0,\ X<0)=\frac{\theta}{2\pi}.
\]
In particular the original intersection rank is \(1/2-\theta/(2\pi)\), while the rule giving both retained profiles as \(Y\) would make it \(1/2\). This exact rank loss is not detected by either isolated centered cut count.

There is a stronger conditional statement inside this same-frame score comparison. Given all three retained coordinates, the probability of the full event \(X\ge0\) is \(\Phi(Y/\sqrt c)\), where \(\Phi\) is the standard normal distribution function. Pointwise majority is \(Y\ge0\); any event measurable in the retained triple has disagreement with the full event at least
\[
 \frac{\theta}{\pi}.
\]
Indeed conditionally the error of choosing either truth value is at least the smaller of the two conditional probabilities, and the stated majority attains that smaller value. The attaining event is an actual AP upper cut. This is a lower bound in the stipulated retained Gaussian score algebra, and in particular on its actual retained upper events; it is not an assertion that arbitrary measured objects in the AP geometry are exhausted by these variables.

## 3. The actual one-row switch on those labels

Use the single-row test \([1\ 1]\) and its ordinary relative shift \(s\). The common disjoint contribution \(Y\) may be added to both columns without changing the integral, as in AP-007.3b §3 and [AP-007.3a, §1, operation 3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ee98d22169a6ca197b3682e6e99574c4cf129976/research/foundations-rebuild/copied-registers-inside-wire-geometry.md#1-adding-a-generator). Applying the §1 tail identity of AP-007.3b to the remaining actual \(r\)-reading gives
\[
 J([1\ 1];(Y,X),(0,-s))=\mathbb E(G_r-s)_+ .
\]
The same test after the named deletion rule is \(J([1\ 1];(Y,Y),(0,-s))=(-s)_+\). The difference is strictly positive for every finite \(s\): for \(s\ge0\) the upper tail itself is positive, while for \(s<0\) the difference is \(\mathbb E(s-G_r)_+>0\). At equal shifts the exact excess is \(\sqrt{\log 2/(2\pi)}\). Thus the failure also occurs in the actual one-row volume observer; it does not depend on fitting a replacement threshold or comparing different word counts.

## 4. The raw divided read has not been lost

This scored counterexample retains the same arithmetic diagram. In the notation of the published raw lift, with \(k=xy\), the actual unscaled first-leg cubic word vector decomposes as
\[
 \Psi_S f(t^3)=6xyz+(1-2r)\bigl[xy+3(1-x)yz\bigr].
\]
Indeed the \(a^2\) face-\(r=0\) image is the final-interval indicator \(y\) for the actual ordered successor, its terminal image is \(2xy\), and the \(a^3\) image is \(xy(1-2r)\). These are the prescribed coordinates, not two fitted components. The same normalized full-word count splits the squared norms of the retained and odd parts into \(9/2\) and \(11/8\); the latter follows because \(xy\) and \((1-x)yz\) have disjoint supports of counts \(1/4\) and \(1/8\). The scored-volume excess above is not given by either of these finite squared norms.

For each depth \(h\) the true fresh middle vector remains \(3^{h-1}xy(1-2r)\) and the separate ordinary signal remains \(4xyz(1-2r)\) before the terminal mean. On the specified integral lift of \(3^{h-1}t^3\), the raw terminal mean gives \(6\cdot3^{h-1}xyz\). Dividing at the terminal by \(3^h\) gives exactly \(2xyz\), and the [original marked functional](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ee98d22169a6ca197b3682e6e99574c4cf129976/research/condensed-witt/witt-composition-middle-digit.md#a-shared-marked-functional) still reads \(1\). This is the actual raw lift and its inherited label count, with no interpolation of the lost score. It uses the original source lift, not arbitrary ambient lifts.

The tested rule uses the full level-two label, forgetting the \(r\)-reading at every position. It does not rule out carrying scored \(r\)-information elsewhere, or removing just a reserved coordinate while retaining its scored suffix. Nor does it assert a finite delta-basis projector for these Gaussian flags. It is an exact observer-level obstruction to using only the actual retained profile for the already valid raw two-leg map, not a general no-go for a common scored overlap.

The independent checker reconstructs the raw middle from physical word coordinates, verifies the marked arithmetic through depths 1–18, and checks the analytic constants by rational Taylor bounds, exact square-root brackets, and the Machin identity for \(\pi\). The rank and switch equalities themselves are proved above from the pinned AP inputs; no simulation or formal proof compilation is used.

Run `python3 -I -B computations/support/cubic-fourth-bit-scored-deletion-check.py` from the repository root. See the [expected transcript](../../computations/support/cubic-fourth-bit-scored-deletion-output.txt).

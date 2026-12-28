# Literal equal shifts and locally reversible shifts on three nested readings

**Absolute Shtukas · Equation-first foundations, AP‑007.34k boundary.** Proof and construction by the Astra 6.2 Ultra native-bridge worker, checked independently.

On three actual nonlinear binary profiles, every extra early bit is fair given the common late reading. That does not make one **literal equal shift** a full-rate shared fine action: it loses half of the early price. A single physical map with different, locally invertible shifts on the three residual readings does reach full rate. This separates literal equality of residual shifts from exact recovery of the same state.

## An exact lifting criterion for prescribed shifts

On a finite physical alphabet fix a joint coarse map \(F\) and a joint residual map \(G=(G_i)_i\) into binary vector coordinates. For a finite binary label group \(T\), prescribe linear maps \(d_i:T\to\) the \(i\)-th residual coordinate space, and write \(d=(d_i)_i\). There is an action on each coarse fibre with
\[
 F(A_vx)=F(x),\qquad G_i(A_vx)=G_i(x)+d_i(v)
\]
if and only if, in every coarse fibre, multiplicities of each joint \(G\)-value are invariant under the subgroup \(d(T)\). Necessity is bijectivity of the action. For sufficiency, within each orbit of \(d(T)\) in the joint residual space, number the equally sized physical fibres and translate their residual values while keeping the number fixed. This is a genuine action on the actual words. Each prescribed \(d_i\) being injective is a sufficient condition for recovering \(v\) from that arm's two residual readings. A common action seen by the joint residuals is not itself a local decoder. On one residual orbit the largest invariant subsystem has exactly the orbit size times the minimum physical fibre multiplicity: prune each fibre to that minimum and use the same numbering construction. For one prescribed group element with a state-dependent partial domain, the maximum size is instead the sum, over residual values, of the minimum of the two multiplicities at the source and shifted destination. Match the two buckets separately for each residual value. These claims are purely finite and retain the actual supplied coarse and residual maps.

## A sharp half-rate loss for the literal equal-shift class

Use the original letter \(x=(a,b,c)\in\mathbf F_2^3\), \(e=c+ab\). The three early readings are \((a,b),(a,c),(a,e)\), with **late \(a\)** in all three arms. Each early residual bit is fair conditional on \(a\), so the conditional orbit entropy of one residual alone is one bit. In a retained word pair, undo the known outer position permutation at the lower end before evaluating the fine action. Suppose the three actual residual differences must be the same binary string \(u\). In the coarse fibre \(a\),
\[
 \Delta e=\Delta c+a\odot\Delta b
 \quad\Longrightarrow\quad a\odot u=0 .
\]
Thus a fixed nonzero \(u\) is possible on at most \(2^{-\lvert u\rvert}\) of the old full word alphabet. Even allowing \(u\) to depend on the locally known \(a\) and the desired fine label, each fixed input word and coarse state has only \(2^{\#\{j:a_j=0\}}\) residual output choices, and an exact early decoder must distinguish its retained fine labels by these choices. Uniform physical words have \(n/2+O(\sqrt{n\log n})\) zeros outside a vanishing fraction. In a dense retained relation this gives
\[
 \log_2 m_E\le n/2+O(\sqrt{n\log n})
\]
for the alphabet \(m_E\) of fine labels; the late alphabet similarly cannot exceed \(2^n\) times the inverse retained density, by the literal late pair decoder. This argument assumes a joint coarse-state format with near-full retained density over input words and both state indices; it does not bound arbitrary changing supports.

The early bound is sharp in its leading term. On typical words use the first \(r=n/2-O(\sqrt{n\log n})\) zero positions of \(a\), with an integer floor and a sufficiently large trimming constant, to insert the \(r\)-bit fine label into both \(b\) and \(c\). On those positions \(e\) changes by the same label. The zero positions are readable in every arm, and the fine map is an involution for fixed \(v\). Take the usual [almost-full outer family][sparse] for late \(a\). This yields an actual dense two-site relay with \(m_E=2^r\) and nearly \(2^n\) coarse labels. With early displacement \(s/\sqrt n\) and late displacement \(t/\sqrt n\), the same wires and digit calculation as in the [two-level relay][two] show a sharp leading loss \((s/2)\sqrt n\log2\) in this equal-shift class (the displayed typical interval has an \(O(\sqrt{\ln n})\) price error). The upper for the class is by the actual two label wires of their respective alphabet sizes, not by using a Shannon entropy as a price.

## Locally reversible shifts attain the two-site price

Keep the same three actual profiles, but do not require the literal residual differences to be equal. For each fixed \(a\), separate its zero and one positions. On zero positions put \(\Delta b=\Delta c=v\), so \(\Delta e=v\). On the one positions put
\[
 \Delta b=v,\qquad \Delta c=M_a v,\qquad
 \Delta e=(I+M_a)v .
\]
Here \(M_a\) is an invertible linear map for which \(I+M_a\) is also invertible on the one-position strings. Such an \(M_a\) exists for every dimension except one: dimension zero is empty, and each dimension at least two is a sum of twos and threes. On each block use multiplication by a field element other than \(0,1\) in \(\mathbf F_4\) or \(\mathbf F_8\). Fix the block order by the named positions of \(a\). Exclude inputs with exactly one one-position, a fraction \(n/2^n\) of the original full words. This exclusion depends only on the common coarse word.

For each \(v\in\mathbf F_2^n\), the actual map holds \(a\) fixed, changes the two physical coordinates \(b,c\) by the displayed additions, and consequently changes the actual \(e\) by the indicated amount. This is one involution on the allowed physical words. Each arm reads its own residual difference and \(a\), and inverts its own map if necessary. Thus all three arms decode the **same** \(v\), not the same displayed residual string. Composing with an outer position permutation and using the late \(a\) decoder works in both orientations. Trim the coarse collisions on \(a\) independently of \(v\) as in the one-tap construction; the extra excluded weight-one words have vanishing relative mass. No hidden joint residual is required to decode.

The actual arity is \((1-o(1))D m_L2^n\), with \(D=8^n\), \(\log_2m_L=n-O(\log n)\). As in the preceding three-digit proof, an active complete hub word plus coarse/fine labels recovers the actual tuple. Using the full-pair origin, early \((T,v)\), and late \(T\), the direct upper wires and the actual-support gather therefore attain the target after the original two-positive-bit debit up to \(o(1)\). This establishes a three-profile word factor, not a simultaneous real covariance identity or a theorem for every required literal action.

## Consequence for the three-profile arithmetic comparison

At the two matched ends of each input the same actual \(a\) and its own early residual reading are used. Thus the literal origin selector, common late state, and locally inverted fine state implement both signed conversions. Reversing the hubs uses the transposed sparse relation and the same ordered-pair decoder with its inputs swapped. The original two-positive-bit debit is exactly \(-(s+t)n\log2/\sqrt n\). It pays the common word format just proved; no row-dependent hidden shift is an extra copied symbol. For unequal fixed nested times use the same paid widening as in the two-profile result, with the coarse state transported to the latest site and the fine state to the latest early site.

For the specified one group, equal heights, row score zero and original integral rank hypotheses, apply the [same pre-copy second-choice comparison][padding]. The two unreplicated centered inequalities use only the signed maps, ordinary terms, and the per-place coefficient-one word lower bound with deterministic \(o(1)\) error. They remain valid with the typed relay in both orientations. Then select the standalone middle before copying and add the independent origin pad of size \(\lceil D^2/K\rceil\) on this actual sparse support \(K\). The three-digit copy estimate and the pad give the old middle slope, and its normalized squared Frobenius mass tends to \(r\); the ordinary product slots are not masked. Thus the original AP34k second-choice arithmetic bound holds on these three literal two-level profiles, with the same constant and no subset entropy term. This is not a sharp AP34a real-cost result, a comparison of original marked reductions, or an arithmetic statement under the literal-equal-shift restriction.

The finite block replay independently checked all allowed masks and all \(v\)'s for \(n=2,3,5\), including the mixed \(3+2\) block decomposition on five one-positions. These checks use multiplication by \(x\) modulo \(x^2+x+1\) and \(x^3+x+1\); the displayed field argument gives the construction in all sizes.

[padding]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c8e3c572b599a0bc7fa2465ae3568ab33e2d0b8f/research/foundations-rebuild/audits/precopy-padding-for-the-sparse-common-word-comparison.md

[sparse]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/01edc32feb8369391ec049bd7822bfeadf6b6e09/research/foundations-rebuild/audits/almost-full-shared-word-tap-at-original-score.md
[two]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/01edc32feb8369391ec049bd7822bfeadf6b6e09/research/foundations-rebuild/audits/two-level-relay-across-nonlinear-readings.md

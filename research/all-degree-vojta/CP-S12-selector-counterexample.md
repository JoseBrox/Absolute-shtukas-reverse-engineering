# CP-S12-C — A local obstruction to the selector-cut reduction

Assignment S-009, base e05592a7a6fb3b4920572abd3effc5baac9a22b9 (CP087). This is an exact counterexample to obtaining a strict saving on a selector cut from the finite discrepancy/decoder hypotheses alone. It uses the actual array and decoder format of IR53, §9 of [55-uniform-obstruction.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/55-uniform-obstruction.md), and the fixed-cut approach of S11. It is not a counterexample to the full arithmetic theorem: in particular the signed heights and simultaneous arithmetic simulation hypotheses are not satisfied. No new all-degree theorem is asserted.

## C1. A family satisfying the local packet tests

Let $p$ be any odd prime, $0<\beta<1/2$, and choose $n,B$ as large as required, with $n\ge B$. For the discrepancy parameter $\lambda$, choose an integer $b\ge\exp(\lambda B)$, fixed independently of $p$. Write $W=\mathbf F_p^b$, $V=W\oplus W$, and $\pi:V\to W$ for projection onto the first coordinate. Choose a rank-one coordinate projection $P$ of $W$. Write

$$F_0(u)=(u,0),\qquad F_1(u)=(u,u).$$

Their images are complementary subspaces of $V$ and both are sections of $\pi$. Choose the two input sections

$$F_0^-(u)=(u,Pu),\qquad F_1^-(u)=(u,(1-P)u).$$

Use transport dimension $D=2$, with both masks the identity on the two symbols $0,1$. Their fibres have equal sizes. At every channel let the target transport be the identity and its output section at symbol $\delta$ be $F_\delta$. Let helper 1 be the transposition of the two symbols and its output section at $\delta$ be $F_{1-\delta}$. Put $r=2,d=1$ for probe dimensions, and take

$$S_1=D_1=(1,0)^{\mathsf t},\qquad S_2=(0,1)^{\mathsf t}.$$

One may include helper 2 with $D_2=S_2$, identity transport, and the same output sections as the target. All transports and probes lift to integral constant matrices; the two alternatives have disjoint support and full column rank. The symbol sizes, ratio $r/d$, and number of labels obey the local bounds for sufficiently large $B,n$. The packet dimension is $2b$, constant in $p$, so take $C_{\rm dim}=2$.

For each label/channel the discrepancy

$$(R_{ij}\otimes I_V)\mathbf F^--\mathbf F^+_{ij}(R_{ij}\otimes I_b)$$

vanishes on the *same* subspace $(\ker P)^2$ of the source of dimension $2b$. Indeed the input section equals $F_\alpha$ on $\ker P$, and the helper's transposition followed by its complementary output rule selects exactly $F_\alpha$. Thus the common quotient codimension is at most 2, which is at most $\exp(-\lambda B)Db$. Choose this discrepancy itself as $E_{ij}$ and $E'_{ij}=0$. This verifies both rank tests simultaneously with the requisite mask repetitions.

For a fixed output-symbol tuple $\delta$, decompose $V^{\otimes n}$ by the direct sum choices $F_{\delta_j}(W)\oplus F_{1-\delta_j}(W)$ in each slot. On the first probe coordinate define the decoder by projection onto summands with at most $\lfloor\beta n\rfloor$ helper-type factors, followed by $\pi^{\otimes n}$. On the second probe coordinate define it to be zero. This single linear decoder for each output tuple obeys the required conditions including arbitrary factors: a product in the target output sections except in at most $\beta n$ arbitrary slots expands into summands with at most $\lfloor\beta n\rfloor$ helper slots; the decoder thus gives its projection under $\pi^{\otimes n}$. A product in helper 1's output sections except in at most $\beta n$ arbitrary slots expands into summands with at least $n-\lfloor\beta n\rfloor>\lfloor\beta n\rfloor$ helper slots. It is killed. Helper 2, if present, is killed by the probe coordinate rule. Linearity gives the same conclusion for sums of such vectors. In particular these hypotheses hold at arbitrarily large certificate primes; no small characteristic exception is involved.

## C2. The target error is forced on every transport block

In the array of IR53 §9, the target transport has support $y=x$ with both mask tuples equal to $x$, for each $x\in\{0,1\}^n$. Fix a nonzero vector of $\operatorname{im}P$ in each packet slot. On such a vector, $F^-_\delta$ equals $F_{1-\delta}$. The actual target input product in this block is therefore a product of the output sections of helper 1 at the same output tuple. Its probe row is also the helper row $D_1=S_1$. **Every** decoder satisfying the required tests must kill it. Its ideal target output under $\pi^{\otimes n}$ is nonzero. Thus each of the $2^n$ target transport blocks has a nonzero actual-minus-ideal error. This assertion is not merely the construction of one inefficient decoder.

Consider either selector cut that keeps $A,T_0$ together and $M$ opposite (with $L$ on either side). All packet input and output indices at the test sites $A,T_0$ lie on the same side. For the target there is just one fixed block tag and the probe column has size 1. Its identity transport makes $x=y$ and both masks equal to $x$. Distinct $x$ give disjoint rows and columns on each of these cuts. On the side opposite $A,T_0$ there is exactly one coordinate for each $x$, apart from the trivial probe column. The row on the $A,T_0$ side for a fixed $x$ includes both packet indices, and, when $L$ is there, also its forced $x$. The ideal target has exactly one nonzero rank-one block for every $x$. The actual-minus-ideal error has exactly one such nonzero block for every $x$, by the forced vectors above. Hence on *both* cuts,

$$\operatorname{rank}(\operatorname{Act}(C)-C_{\rm id})
=\operatorname{rank}(C_{\rm id})=2^n.$$

There is no strict saving relative to the ideal, regardless of the choice of valid decoder. For the particular decoder constructed in C1, horizontal packet errors occur only when more than $\lfloor\beta n\rfloor$ input factors come from $\operatorname{im}P$. On each block the bad horizontal dimension is bounded by

$$\sum_{t>\beta n}\binom nt(b-1)^{n-t}.$$

Its fraction of the $b^n$ packet dimension is at most $2^n b^{-(\lfloor\beta n\rfloor+1)}$; $b$ can be made arbitrarily large. This is compatible with a very strong horizontal discrepancy estimate and does not create any selector-cut gain.

## C3. Consequence and limits

The two fixed-cut arithmetic comparisons from S11 do not by themselves yield the last selector contradiction of IR79a. One cannot derive the required selector-cut rank saving from only the local discrepancy, section, and decoder tests of IR53: the preceding family even forces failure for every valid decoder on these sections. This identifies the precise information that a new fixed-cut approach must supply. It could use additional structure of the original polynomial packets or the coupling to arithmetic simulation and signed-height inequalities. Alternatively, the existing planar comparison, with its remaining imported hypotheses, is a different method.

This example deliberately does not meet the global arithmetic conditions of IR53: the displayed alternatives have no negative signed-height sum, and the transposed helper support does not simulate the target alternative difference at the required many primes. It does not assert that the original polynomially produced packets exhibit this example. In particular it cannot refute the theorem, and does not certify the planar proof or eliminate its external comparison assumptions. Its scope is the proposed local selector reduction only.

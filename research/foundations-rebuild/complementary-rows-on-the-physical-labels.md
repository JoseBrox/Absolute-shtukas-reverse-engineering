# Complementary rows on the physical labels at every prime

*Source and credit: Persistent Astra 6.3, [original AP-007.5a packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/781edb8e100e6b291dd3bb2321733295a3a9cb49/research/intrinsic-comparison/complementary-rows-on-the-physical-labels.md). The audit adds the universal transpose-witness argument and separates samplewise mask identities from the averaged comparison.*

**AP-007.5a.** On the very arrays of [AP-007.4b](prime-volumes-on-the-full-word-space.md) the two opposite hub constructions are dual, even on signed physical labels. The identity applies to every rational matrix of full row rank. The two sides use the same physical labels, including the same permutations, and opposite **shifts**. It is important here that reversing a copied interval by a Fourier matrix would generally change the physical frame.

We use the wire duality and the mask construction of OpenAI, [*Adelic comparison for tensors and Hodge filtrations*, §§B4, B8](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L2660-L2801), as adapted in [AP-007.2b](complementary-volumes-of-wire-presentations.md) and [3a](copied-registers-inside-wire-geometry.md). We give the additional arguments for the local functionals, the prime 2, the identification of the opposite and the limit with all words. This is a paper proof.

## 1. Statement

Use $f^+$ for (1) of AP-007.4b, at one fixed prime $p$. Use $f^-$ for the same construction at the point $(0,-h)$ with the **same** horizontal cloud and scores. The laws and ultrafilter are unchanged. Use the same support sample for both hubs and the resource at finite word length and height before taking expectations, as in AP-007.4b. Pointwise mask identities do not assert the final fixed-label comparison for arbitrary independent local samples. Include the geometric case by using $J^\pm$ and the zero valuation $\nu$, and otherwise put $\nu=v_p$ with $\nu(p)=1$. All positive results of AP-007.3–4 apply to each sign separately by reflection of the input functionals.

For a rational invertible $\ell$ by $\ell$ matrix $P$ let $B$ be the first $r$ rows of $P$ and $C$ the last $\ell-r$ rows of $P^{-t}$. Empty row sets have value zero. For any full list of physical labels and real shifts,
$$
 \boxed{\quad f^+(B;X,\beta)
         =\sum_i\beta_i+f^-(C;X,-\beta)-\nu(\det P).\quad}            \tag{1}
$$
This holds on positive readings and also on the signed scores obtained by common raise. A further simultaneous limit, or common average, of normalized copies preserves (1) if both sides are taken along the same copies.

Even the positive assertion does not follow formally from complementary rows for wires. The readings copy a register to both ends of a horizontal interval. We first modify the alphabet without altering any of the test values.

## 2. Changing an exponentially small fraction of a register

Let $d=2^n$, $m_n=\lfloor\sqrt n\rfloor!$ and
$$
      q=1+m_n\left\lfloor\frac{d-1}{m_n}\right\rfloor .
$$
Thus $0\le d-q<m_n=\exp(o(n))$. The size $q$ is odd for large $n$ and a unit at every fixed prime eventually. On each of the $b$ registers keep the first $q$ symbols and identify these with $A=\mathbf Z/q\mathbf Z$. Put $D=d^b$ and $D'=q^b$.

Write each positive column as a tensor product of copied registers with endpoints $0,\sqrt2\,a_j$, followed by the hub permutation that converts back to physical words, as in [AP-007.3b §3](gaussian-physical-registers.md#3-physical-readings). At the hub use a common kept set of $D'$ words. On the kept input tuples for this column retain the permutation wherever its image lies in that set, and complete the resulting partial bijection arbitrarily to a bijection. In the new score use $\log q$ in place of $\log d$ in the interval terms. This changes every score by $o(1)$. Unused registers, including the case $b=0$, can be treated by padding.

Here is the bound for this replacement. Work at fixed $h>0$, in the common old format by relabeling and adding zero coordinates. Use the same scores for the moment. The difference array has $O(D-D')$ nonzero entries, at most $D\exp(-n\log 2+o(n))$, since the number of columns and rows is fixed. Each has scalar value at most $O(1+\sqrt n)$ uniformly over the samples at the fixed prime. The width is $h+O(1/\sqrt n)$. The [entry bound](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L299-L313) in the Gauss extension therefore gives the difference value at most
$$
                h\log D-hn\log 2+o(n).
$$
A zero difference needs no estimate. The original value is at least $h\log D-O_h(1)$ by the pivot bound of AP-007.4b §2. Apply the logarithmic sum bound to addition and subtraction of the difference array. The values differ by $o(1)$. Restoring the new scores costs $o(1)$ by the count formula, and $\log D-\log D'=o(1)$. This proves invariance in the prescribed order of limits. It applies to *any* choices of completions and to either hub. We will not require a finite group action on the kept words.

## 3. Local values of the masks

We record why the Gaussian cut calculation used in AP-007.3a §3 is still exact. For any finite abelian subgroup code $C_0\subset\prod_j A_j$, place its coordinate labels at points $x_j$ and give every word coefficient one, obtaining $T$. Then every local sample $\Pi$ in the support has $\Pi(T)=H(T)$.

The upper bound is [simultaneous comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L222-L239). For the reverse use just the gathering half of OpenAI's [projection-order proof](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7183-L7339). Here are details that avoid a diagonalization over the valuation ring. For a finite set $V$ let $T_t$ have each index $j$ copied to $x_j+tV$. Write $W$ for normalized mean width, and $M=|C_0|$. We need only
$$
                        \Pi(T_t)\le\Pi(T)+tW(V)\log M.               \tag{2}
$$
Indeed use [joint convexity](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L837-L842) on the duplicated format. Interpolate with weights $1-\epsilon,\epsilon$ between duplicating at $x_j/(1-\epsilon)$ and placing all the coordinates of the whole codeword at $tV/\epsilon$. The latter has the shared-label value since the whole tuple is present at every vertex. Let $\epsilon$ decrease to zero using continuity.

For a standard normal vector $g$, set $u_j=g\cdot x_j$ and order in decreasing $u_j$, with fixed tie breaking. After a feasible prefix the symbols at $j$ form a coset of a fixed subgroup of size $m_j$. Number each coset separately. The number of the symbol is a digit readable from this one coordinate, and the digits recover the word in order. Thus $\sum_j\log m_j=\log M$. Choose the vertex set $V$ of a zonotope whose normal chambers refine these orders, taking the sum of symmetric segments in the directions of the nonzero differences $x_i-x_j$ and coordinate axes. Dilate until $h_V(g)=\max_{v\in V}g\cdot v\ge\max_j |u_j|$.

For each $v$ gather the digits of its order at $(t+1)v$. They are already readable at $x_j+tV$. By the [ordinary tap bound](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1878-L1903), the cost for each digit is at most its log size times
$$
        \sqrt{2\pi}\ \mathbb E
        [\,t(g\cdot v-h_V(g))+g\cdot v-u_j\,]_+ .
$$
As $t\to\infty$ the integrand tends to $h_V(g)-u_j$ on the chamber of $v$ and zero on the others, with an integrable bound independent of $t$. All vertices now read the word. Erase the original indices and use the shared-label value $(t+1)W(V)\log M$. Subtract (2) and pass to the limit. The terms in $W(V)\log M$ cancel, leaving
$$
              \Pi(T)\ \ge\ \sqrt{2\pi}\ \mathbb E\sum_j u_j\log m_j
                          = H(T)
$$
by the geometric projection-order formula. The position space of dimension zero is immediate. This argument works even if $p$ divides the code size.

In particular the masks of AP-007.3a §3 over $A$ have the same values as in that proof for both hubs. For our aligned bases and the four forms below every sublist of either basis projects onto the full corresponding alphabet. Thus the split-pair and whole-pair counts there apply literally. Their scores are (4) there with $\log q$ in place of $\log d$. The resulting excess over $h\log D'$ is bounded by $O(1/h)$ uniformly in $n$ on a fixed temperature box. The copied intervals have the same bound by the width formula. In these statements a common integral invertible hub change with integral inverse costs zero.

## 4. Duality on the wires

Use registers of size $q$ from §2. Wire labels $Q(x,G)$ have horizontal temperatures $x$ and a hub matrix $G$ as in AP-007.2b, restricted here to sequences integral with integral inverses at every place over $p$ for all sufficiently large $n$. In the geometric case there is no restriction. Pair the label with $Q(x,G^{-t})$ at the other hub.

In either sign use the lattice of [AP-006.14c §3](../intrinsic-comparison/volumes-of-linear-systems.md#3-equations-and-witnesses), including also the normalized masks, intervals and their products when needed. For precision, the full rational matrix rules hold on this enlarged alphabet. The proof in AP-007.4b §§2–3 uses only the single-column bounds for the pivot and identity estimates, the bounded tags and the separate hub row index. The scores may depend on $n$, since they cancel in comparing hub heights. Section 3 gives the requisite bounds for the added columns. In taking the $n$ limit for masks one can use the ultralimit of the bounded excess at each $h$, then its vanishing as $h\to\infty$. The determinant argument with row counts applies unchanged. No vanishing hypothesis for extending integer scores is needed when using the full rules directly. Likewise the cloud restrictions and auxiliary cloud-only factors of AP-007.3a §1 still apply. In operation 1 use integral restrictions and in operation 2 use the local logarithmic sum bound. The volume and distances on the wire sublattice are unchanged by the enlargement, by the presentation formula.

On wire lists we have (1) with the just specified pairing. First take $P$ integral unimodular. Use [AP-007.2b §3](complementary-volumes-of-wire-presentations.md#3-complementary-rows) sample by sample in the Gauss extension. All contractions and the hub map $P^{-t}$ are integral. The leading coefficient restriction uses only integral coefficients. In the first sector the contractions cancel the variables and pair $G$ with $G^{-t}$. The expansion of each logarithmic sum at large $h$ after removal of the common size term is uniform by the pivot and identity bounds. Therefore one may take expectations of the expansions, obtaining (1) by the same two inequalities. For general $P$, choose an integral unimodular $P_0$ adapted to the same first row space, by extending a basis of its intersection with $\mathbf Z^\ell$. Then $PP_0^{-1}$ is lower block triangular with diagonal blocks $U,V$. The first rows change by $U$, the complementary ones by $V^{-t}$. Their two determinant corrections give exactly $-\nu(\det P)$ in (1). This is a calculation with rational row-change scalars, not an inverse in a residue quotient.

We recall the effect on presentations, following [OpenAI's dual presentations](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L2775-L2801). Complete the equation and output rows $(R,S)$ to a basis $(R,S,T)$. In the dual basis take the $T$ slots as equations and the $S$ slots as outputs, using the opposite labels with negated shifts. The new volume is the negative of the old one by subtracting (1) for $R$ from (1) for $(R,S)$. In rational coordinates the dual relation consists of the pairs $(z^*,y^*)$ with
$$
         z^*(z)=y^*(y)\qquad\text{whenever }Rz=0,\ y=Sz.
$$
This shows independence of the completion at the level of relations and gives the algebraic involution. To descend on the universal presentation lattice, one must also transpose the witnesses for an inclusion, as follows. Taking the sum of outputs with separate inputs requires the same dual output on each system. Requiring a common output instead gives their dual sum by the annihilator rule for an intersection of rational subspaces. These are equalities of relations before constraining the dual inputs. Thus the operation exchanges joins and meets, preserves direct sums and reverses shifts. It reverses order in the distance quotient and preserves $d_1$, since the join and meet volumes change sign and exchange places.

For a universal inclusion of presentations, write the original data as \(Az=0,\ y=Bz\) and the target data as \(Cz'=0,\ y=E'z'\). The witness \(Q\) in AP-006.14c §3 (5) satisfies \(CQ=RA,\ E'Q=B+HA\), and maps the constrained product of input labels \(D\) to \(D'\). Describe the opposite presentation by \(B^{\mathsf T}\eta+A^{\mathsf T}\lambda\in D^*\), with opposite labels and negated shifts. If \(E'^{\mathsf T}\eta+C^{\mathsf T}\lambda\in D'^*\), its image under \(Q^{\mathsf T}\) is
\[
  B^{\mathsf T}\eta+A^{\mathsf T}(H^{\mathsf T}\eta+R^{\mathsf T}\lambda)\in D^*.
\]
Indeed, for a nonzero entry the witness inequality \(t_i-\nu(Q_{ji})\le t'_j\) is exactly \(-t'_j-\nu(Q_{ji})\le-t_i\). This handles nonunit denominators too, without asserting a perfect pairing on each finite realization or using a nonintegral inverse in a finite quotient. Sums exchange with meets on the constrained presentations: for a sum of outputs the dual imposes the same output on both factors, while a common primal output uses opposite multipliers for the equality, so that the two dual outputs add to the specified one. The algebraic involution then gives the reverse implications.

In one row, therefore, it reflects the relative laws of [AP-006.14a §2](../intrinsic-comparison/cube-rigidity-for-the-local-volumes.md#2-metric-facts-and-the-loss-in-sorting) and preserves their second-moment metric $d$. Every wire is in the origin component for $d$. Indeed its common hub matrix can be undone against the origin, where it transfers to the coincident cloud ends. The integral switch in either order is bounded above by the geometric switch, by comparison on its count projections. The latter has finite second moment by AP-007.2b §4, valid since $\log q/n\to\log 2$. Thus duality extends to the metric completions of the wire components and takes segments to segments. We will also use its $d_1$ extension.

## 5. The opposite of a copied interval

We prove that a product of the copied intervals in §2, after padding, is in the completed wire component, paired with **the same product** at the other hub. The distinction between a permutation and a general hub change matters for this conclusion.

Use the construction of [AP-007.3a §§2–5](copied-registers-inside-wire-geometry.md#2-two-temperatures-on-one-register) with the following details.

* In the definition of $R(u,t)$ use the shared index for $u\le t$. For $u>t$ use the shared index on $[t,u]$ followed at the hub by the Fourier matrix $F=q^{-1/2}(\zeta^{ij})_{i,j\in A}$ for a primitive $q$th root $\zeta$. It and its inverse are integral at all places over $p$ eventually. Its square is inversion of the symbol. This is harmless on the untransformed shared index by a cloud permutation, also after a Fourier change since inversion commutes with $F$. Thus either $F$ or $F^{-t}$ exchanges the two endpoints. At equality the common wire absorbs the change.
* The mask identification by restrictions in AP-007.3a §4 holds. Use the character and its inverse at the two ends of each mask pair, choosing the sign so the phase is the character on the indicated form. Normalization factors are powers of $\sqrt q$, hence local units. For $t<u$ the two frequencies $i,j$ add to the already shared $z$ and the local computation is $j=z-i$. Changes of adapted bases transport frequencies by inverse transpose. Only bases over $A$ constructed below, or the aligned pairs, are needed. All other maps there are relabelings, character evaluations, erasures and equality checks, each integral. Section 3 supplies the zero limiting volumes needed to turn inclusion into equality.
* On two registers take the four forms $x,y,x+y,x-y$, the first two for the top list and the last two for the bottom list. Every pair of distinct forms has determinant a unit in $A$, since $q$ is odd. The highest top and lowest bottom thus give an adapted basis wherever the orders are strict, and ties allow either choice. As in AP-007.3a the increasing top temperatures pair with the increasing bottom ones. All adapted coordinate changes on hub symbols are permutation matrices, equal to their own inverse transpose.
* With the two bases fixed the switch of two masks is jointly convex in the two lists of temperatures and shifts, by Gauss convexity and the affine normalization on a common box. This works also for products of such masks with separate temperatures and for aligned masks. Interpolation gives segments between endpoints in the origin component by AP-007.3a §5. In detail the two oriented gains between an endpoint and the intermediate point at fraction $a$ are bounded at $as$ by $a$ times those between endpoints at $s$. Integration and then the triangle inequality give the two exact distances. Only convexity is used here, with no simultaneous scaling of a local valuation.

First work on the hyperplane of equal sums of top and bottom temperatures for the four forms. Every point is the midpoint of two points where the lists agree up to permutation, because the two corresponding linear subspaces sum to this hyperplane. The endpoints are products of wires in permuted coordinates. Their duals have the same temperatures and permutations at the opposite hub. The midpoint therefore has the same mask description there. Undoing the adapted permutation leaves the same paired intervals on both sides. A common hub permutation acts isometrically and compatibly with duality since it does so on wire generators and all their expressions.

For each desired interval take a second interval with the opposite endpoint difference, centered at $w$ far above both endpoints, so the two orders agree. The previous paragraph applies. Transform the second register at the positive hub by $F$ and at the negative hub by $F^{-t}$. These actions are compatible with duality by the wire rule, and each exchanges the second endpoints. Take the midpoint with the untransformed point, now using aligned masks. This gives the desired interval with a spare wire at $w$. Do the same below with center $-w$ and take the midpoint to leave just an unused register. All the constructions can be performed simultaneously on as many pairs as required, using products of the masks and a common $w$. Hence there is no use of interchange of general subquotients in this argument.

Finally apply the physical hub permutations from §2 on the main registers. Padded labels are thus limits in $d_1$ of wire expressions paired with expressions tending to the same physical labels at the opposite hub, since $d_1\le d$ in one row. The additional registers can be chosen common to all columns.

## 6. Returning to matrix tests

For a list of one-row wire expressions $A_i$, write $D=\bigoplus_i A_i$ and let $D^*$ denote the sum of the dual expressions. For the image $BD$ its dual is obtained from the kernel of projection $P^{-t}D^*\to CD^*$, retaining the first $r$ coordinates; it is not a kernel of the image $CD^*$. More explicitly take coordinates $P$ on the outputs of $D$ and $P^{-t}$ on those of $D^*$. Projection to the first $r$ coordinates dualizes to setting the last $\ell-r$ dual coordinates to zero and keeping the first $r$. By the projection identity of AP-006.14c,
$$
          -v(BD)=v(P^{-t}D^*)-v(CD^*)
                         =-v(D)+\nu(\det P)-v(CD^*).
$$
The rank-zero and full-rank cases follow by the same convention. A fixed spanning column sum is continuous in the input $d_1$ distances by AP-006.14c §3. Apply this equality to the approximations of §5 including the shifts. Remove padding and use §2. The individual unshifted volumes are zero. This proves (1).

For signed weights raise every column by the same large multiple of the discrete reading, leaving $\beta$ and $-\beta$ as they are. Take the ordinary limits on both sides by AP-007.4b §5. A common normalized-copy average, or an already convergent common limit, preserves this identity by linearity with the same labels on both sides. This does not construct the common limit or prove normalized-copy invariance. The original full-word partition names and permutations are recovered in the fixed-height word-length limit; there is no literal equality at finite word length. At each fixed prime the auxiliary alphabet is eventually prime to it (jointly for any finite set), not uniformly at all primes at one stage. No equality of the two opposite functionals at an unchanged hub is assumed or proved.

# The good-output quotient read after the full source

On the original four-site two-balance overlap, first take the real quotient of each **full** labelled source, and only then restrict its norm to the same good output subspace. The real metric difference between a single outside equal-name test and the joint test survives on the unchanged \(w_2\) read. Also, for each test, this order of operations gives a strictly larger squared dual norm on that read than pulling the good mask back to each original word **before** quotienting. The two comparisons are proved on the same original full finite source with the given CP105 product metric. The earlier nonexistence of a scalar calibration for the pre-restricted metrics does not imply the corresponding statement for these post-restriction metrics, and no such post-restriction statement is made here.

## 1. One marked output subspace in three actual full quotients

Use the \(d=2\) unit-entry stock of [AP-007.26d.1, §3][unit], the original two rare and ten shared sites of [AP-007.26l.1b, §§1–2][chamber], and the actual equal-name tests on designated shared pairs \(12,34\) in [AP-007.26p.1, §§1–2][cuts]. The rare labels agree with shift \(i=-1,0,1\), and the shifts of the ten shared labels sum to \(-i\). Use precisely the admitted words in the original all-high chamber with all four original endpoint conditions. The fixed extra common high lines are genuine original rank-one factors; keep them. The type \(S=12,34,J\) means retaining the first, the second, or both pair tests. In \(J\), the two common pair labels are allowed to differ.

For each type first use every **full** permitted original word block \(E_\omega\) of the native source, with the original actual injective-on-a-word synthesis map \(T_\omega\). In particular all six nondesignated shared slots still have their full original local arms at this step, not just the preimage of \(C\). Give the source the supplied finite coefficient metric of [CP105, §1][cp105], with the tensor product on copied original planes and orthogonal direct sum on the original labelled blocks, as in [AP-007.26m.2b, §2][price]. In the physical CP105 plane the original generators \(e_1,e_2,e_1+e_2\) all have squared norm \(2/\sqrt3\). Write \(\Lambda>0\) for the product of those common twelve squared generator lengths and the squared lengths of all the original common high-line generators. Thus the spectator Gram products used below omit exactly \(\Lambda\) from a full source squared norm, independently of the word and test. We state squared **dual** norms multiplied by \(\Lambda\). This only expresses quantities in common units, with no change of metric or relative labels.

Write \(F_S=\sum_\omega T_\omega:\bigoplus_\omega E_\omega\to W_S\), where \(W_S\) is the real span of its actual full output. In the unchanged ambient output \(W_J\subset W_{12},W_{34}\); equality of these full spans is neither used nor assumed. Fix the old good output subspace \(Y\): the rare and four designated slots retain \(V\), and each of the six nondesignated slots has the actual common \(C=\mathbb Z\langle w_2,w_3\rangle\) factor, with all old high-line factors. The original good-mask padding proves that even the true jointly restricted and pre-masked integral image spans \(Y\): it uses the full-rank \(R=\sum_i U_i^{\otimes2}\) in each of the rare and two designated pairs and \(C^{\otimes6}\) in the free slots. Hence \(Y\subset W_J\). The three actual good-mask raw lattices need not be equal.

Let \(q_S\) be the quotient norm on \(W_S\) of \(F_S\). Let \(p_S\) instead be the quotient norm on \(Y\) obtained by first restricting each admitted word block to its actual input preimage of \(Y\), namely its six \(C\) preimages, and then summing. The pullbacks really are these tensor products because the local word maps are injective and respect the original integral \(C/A\) output decomposition; this requires no orthogonality of that decomposition. Put
\[
 \ell=(w_2^*)^{\otimes12}|_Y,\qquad
 D_S=\Lambda\big((q_S|_Y)^*(\ell)\big)^2,\qquad
 M_S=\Lambda\big(p_S^*(\ell)\big)^2 .
\]
The dual notation means squared norm of the displayed covector for the given norm, not restriction of an already chosen ambient covector. Old high-line dual generators are included in \(\ell\). The literal full ordinary output \(y=w_2^{\otimes12}\), with those high factors, has \(\ell(y)=1\) and a primitive witness in every admitted word, including the actual joint all-zero word. These are unchanged absolute ordinary marks.

By Hilbert quotient duality and finite-dimensional extension of a linear functional,
\[
  D_S=\min_{\substack{\widetilde\ell\in W_S^*\\
                     \widetilde\ell|_Y=\ell}}\,
       \Lambda\sum_{\omega\in S}\|T_\omega^*\widetilde\ell\|^2.         \tag{1}
\]
Indeed the dual norm on the subspace \(Y\) is the minimum over extensions for the dual norm of \(W_S\), and the latter is the norm of the actual functional pulled back to the full orthogonal source sum. Extensions in (1) are arbitrary real linear functionals on the corresponding \(W_S\), subject to agreeing with \(\ell\) on all of \(Y\); no particular coordinate lift, and no independent choice on different word blocks, is imposed. The genuine site swap \((1\,3)(2\,4)\) exchanges the two separate diagrams isometrically and fixes \(Y\) and \(\ell\), so \(D_{12}=D_{34}\).

## 2. A strict real difference between single and joint after quotienting first

For every original word let \(x_\omega(y)\) be its unique full preimage of \(y\). Any extension in (1) evaluates to \(1\) on this vector after pullback. Its squared dual energy on that word is at least \(1/\|x_\omega(y)\|^2\). For all blocks in \(J\) simultaneously, on the other hand, an extension to \(W_{12}\) restricts to an admissible extension on \(W_J\). Thus the minimum in (1) gives
\[
     D_{12}-D_J\ \ge\
     \sum_{\omega\in 12\setminus J}\frac{\Lambda}{\|x_\omega(y)\|^2}.    \tag{2}
\]
The latter sum is over disjoint **original** source blocks; this inequality would not follow from independent choices of lifts on the output subspace.

For the local \(w_2\) preimages on the true maps \(P,Q,P+Q\), the three spectator vectors are \((1,1,-1,1),(1,0,0,0),(0,1,0,0)\), respectively. Their squared norms in the determinant-one spectator tensor metric of CP105 are \(16/3,4/3,4/3\), also for each transported convention for the spectator table order. Therefore the reciprocal weights in (2) are \((3/16)(1,4,4)\) on these slots. If \(a_i=(1,4,4)_i\) for \(i=-1,0,1\), put \(A=\sum_i a_it^i,\ B=\sum_i a_i^2 t^{2i},\ R_0=\sum_i a_i^2t^i\). The two rare copies use weight \(a_i^2\) but count the rare shift just once for balance. The added words pass \(12\) but fail \(34\). Thus (2), after extracting the common \((3/16)^{12}\), has exact coefficient
\[
 [t^0]R_0 A^6 B(A^2-B)=1{,}100{,}627{,}968
\]
from the 5,350 admitted added words. In particular
\[
    D_{12}-D_J=D_{34}-D_J\ \ge\
    \frac{35{,}700{,}612{,}057}{17{,}179{,}869{,}184}>0.               \tag{3}
\]
This is a certified lower bound on the actual difference, not its asserted exact value.

## 3. Why pre-restricting the source changes the result

On each full word block there is a unique minimum-energy extension \(g_\omega^0\) of the actual pulled-back \(\ell\) on its preimage of \(Y\), given by the orthogonal projection **inside that source block** onto that preimage. Any full extension \(\widetilde\ell\) in (1) therefore satisfies
\[
  \sum_{\omega\in S}\|T_\omega^*\widetilde\ell\|^2
     =\Lambda^{-1}M_S+
        \sum_{\omega\in S}\|T_\omega^*\widetilde\ell-g_\omega^0\|^2.   \tag{4}
\]
This is Pythagoras in the source dual: the differences annihilate their own preimage subspaces. It does not assume the images of their complements lie outside \(Y\) or that ordinary output masks are Hilbert-orthogonal.

Choose two original joint words \(\omega,\eta\) as follows: shared sites \(1,2,3,4\) have label \(0\) in both, free shared sites \(5,6\) have labels \((-,0)\) and \((0,-)\), respectively, shared site \(7\) has label \(+\) in both, and shared sites \(8,9,10\) and both rare sites have label \(0\). These satisfy both actual balance equations and both pair restrictions. In the same ambient output let \(v\) be the old pure \(y\) tensor with \(u=w_1\) in place of \(w_2\) only at shared site \(5\). This is an actual common integral output of the two words: \(u\) belongs to both original arms at site \(5\), with primitive preimages \((1,0,-1,1)\) for \(P\) and \((0,1,0,0)\) for \(Q\); all other sites keep the true \(w_2\) preimages. It lies outside \(Y\), but it lies in \(W_J\) and therefore in each \(W_S\). **The same full extension must have the same value \(\widetilde\ell(v)\) at both these ordinary preimages.**

To measure the conflicting individual optima, in the four spectator positions put \(G=\frac13\left(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\right)^{\otimes2}\) in lexicographic tensor order, or transport it to the table order. The actual ordered \(C\) preimages \((w_2,w_3)\) on \(P,Q,P+Q\) are the columns of
\[
 D_-=\big((1,1,-1,1),(-1,0,0,0)\big),\quad
 D_0=\big((1,0,0,0),(1,0,-1,-1)\big),\quad
 D_+=\big((0,1,0,0),(-1,1,0,0)\big).
\]
On a true local source vector \(z\) the individually optimal extension of the \(w_2^*\) read restricted to \(C\) takes the first component of \((D_i^tG D_i)^{-1}D_i^tG z\). At the other eleven sites the individually optimal extended read on the \(w_2\) preimage stays \(1\), by restriction. Thus in lexicographic spectator coordinates the values of \(g_\omega^0\) and \(g_\eta^0\) at the respective actual preimages of \(v\) are \(11/13\) and \(-1\). Their difference is \(24/13\), whereas their normalized squared preimage energies add to \(159383552/531441\).

For any admissible extension let \(b=\widetilde\ell(v)\). By Cauchy–Schwarz the two terms in (4), after multiplying by \(\Lambda\), are at least
\[
 \frac{(b-g_\omega^0(x_\omega(v)))^2}{\|x_\omega(v)\|^2/\Lambda}
   +\frac{(b-g_\eta^0(x_\eta(v)))^2}{\|x_\eta(v)\|^2/\Lambda}.
\]
Minimizing this scalar expression gives the square of the difference of the two individually optimal values divided by the sum of the two normalized energies. In the lexicographic convention, for **each** \(S=12,34,J\) this gives
\[
     D_S-M_S\ \ge\ \frac{4{,}782{,}969}{420{,}872{,}192}>0.
\]
The two other possible placements of opposite corners in the table give optimal values \((5/7,-1)\) and \((8/13,-3/4)\), respectively, and similarly positive lower bounds \(4{,}782{,}969/333{,}971{,}456\) and \(2{,}678{,}994{,}081/294{,}876{,}348{,}416\). This checks all uniform table-order conventions, not any change to the original physical metric. The standalone exact replay checks the source matrices, original word balances, the weighted coefficient against enumeration, and the two-block certificate.

Both inequalities concern the old physical CP105 form and the unchanged original ordinary output. Neither computes the full post-restriction Gram, claims an obstruction to scalar rescaling of its entire pair of metrics, or changes the known arithmetic of the actual joint image. This is not a statement on EX, the full paid right EX read, or unrestricted mixed determinants.

[unit]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/7afd9164ab1bc01e6ccc37a7b982a9bf90c2c591/research/foundations-rebuild/uniform-multi-cut-relation-loss.md#L60-L81
[chamber]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/7afd9164ab1bc01e6ccc37a7b982a9bf90c2c591/research/foundations-rebuild/rare-class-raw-loss-in-two-score-windows.md#L5-L32
[cuts]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/7afd9164ab1bc01e6ccc37a7b982a9bf90c2c591/research/foundations-rebuild/four-site-original-overlap-raw-frame.md#L5-L59
[cp105]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/7afd9164ab1bc01e6ccc37a7b982a9bf90c2c591/research/intrinsic-comparison/four-letter-filtrations.md#L18-L53
[price]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/7afd9164ab1bc01e6ccc37a7b982a9bf90c2c591/research/foundations-rebuild/exact-index-for-a-two-level-original-price.md#L56-L70

[Previous pre-restriction comparison](real-quotient-metrics-on-the-two-outer-four-site-restrictions.md). [Standalone checker](../../computations/support/the-good-output-quotient-read-after-the-full-source.py) · [Expected output](../../computations/support/the-good-output-quotient-read-after-the-full-source-output.txt). The proof and both strict bounds were also independently checked by exact finite enumeration.

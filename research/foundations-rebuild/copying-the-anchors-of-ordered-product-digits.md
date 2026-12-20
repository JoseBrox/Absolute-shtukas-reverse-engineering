# Copying the anchors of ordered product digits

**PRODUCT42.** Ordered noncommutative digits admit an exact localized replacement for the one-chain copying argument. A whole projected chart with such product registers gains at least the logarithm of its active hub size, up to the smaller of the two tag counts. This is **not** by itself a sharp determinant proof: the product anchor creates an exact second factor in the squared Frobenius budget. A common direct passive factor pays that second charge. Keeping the actual passive subgroup coordinate, a common stabilizer alone does not generally split such a factor.

The argument starts from [AP-007.11j through 11l on the audited main pin](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/2fae15bda7ad034de20615177d78acddf4351019). All comparisons in the copying lemma concern the actual finite independent word factors and actual entries, not an independence inference from equality of limiting volumes.

## 1. The finite format and the two reversals

Take a nonzero row/column-count projection in power \(N\) with active column sequences \(\mathcal I\), active row sequences \(\mathcal R\), and coefficient \(C_{li}\) on those sequences, the product of the original shared matrix entries. For each of the separate word factors let \(G_j\) be its common group, and set \(D=\prod_j|G_j|\). In each slot and register use the exact label of [AP-007.11j §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2fae15bda7ad034de20615177d78acddf4351019/research/foundations-rebuild/reversing-coset-flags-by-group-multiplication.md#1-the-comparison): a full anchor \(a_j\) at zero, distinct ordered digits \(z_{j1},\dots,z_{jd_j}\) at their designated horizontal sites, and the full hub value \(v_j=a_j z_{j1}\cdots z_{jd_j}\). Digit decompositions are bijective, with representatives allowed to vary by original column. The column tag is present at **every** cloud site and the row tag at the hub. The coefficient is kept once. Write
\[
           I=\frac{\log|\mathcal I|}{N},\qquad R=\frac{\log|\mathcal R|}{N}.
\]
The two powers should not be confused: \(N\) is the score-projection power and \(G_j\) may itself be \(S_n\) for the physical word length \(n\).

This format can be obtained with **both** original separate word factors encoded as products. Restrict both ordinary words to their actual fixed letter-count types, using [AP-007.11d §2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2fae15bda7ad034de20615177d78acddf4351019/research/foundations-rebuild/two-sided-prime-volumes-and-the-ordered-estimate.md#2-first-take-the-hub-limit-on-finite-words). Lift the two coset labels, with their own passive stabilizer factors, as in [AP-007.11k §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2fae15bda7ad034de20615177d78acddf4351019/research/foundations-rebuild/arbitrary-recodings-by-permutations-of-positions.md#3-lifting-to-one-group). Reverse the left coset label first with the right coset label held fixed. The resulting product lies on the right. Reverse the still ordinary right coset label next, leaving this first product unchanged. An individual product of the first sort is an integral label with zero scored limiting excess by 11j §3, and is therefore an allowed fixed factor of 11j §1, even though its sites now lie on the source ray of the second reversal. The second product lies on the left. Both anchors are at the common origin, both hub words are in the same hub; the digits can be on opposite rays. No one-chain condition on those digits is used below.

At fixed raise the two applications of 11j have radius \(O(n^{-1/2})\); they are uniform at all primes including two, with the original coefficient matrix and one common tag. They occur at fixed \(n\), after the hub limit, with no bound on factorial sizes required. The left/right factor change is an actual operation on the separate type words of 11k/11d and is not justified by declaring correlated finite words independent. For the copying inequality itself work on the **unscored** projected tensor \(T\). The original column scores are later added on the same projection, hence cancel when comparing prices or heights.

## 2. Exact hub-charge copying

Use the localized transitive tap inequality of [AP-007.11c (5)](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2fae15bda7ad034de20615177d78acddf4351019/research/foundations-rebuild/copying-two-chains-with-a-shared-matrix.md#2-symmetries-and-a-displacement), which is derived from the integral mixing proof of 4a. For every finite translate set \(K\), translate the set so that \(0\in K\). We claim
\[
          H(C_KT)-H(T)\ \ge\
                 N\bigl(\log D+\min(I,R)\bigr) W(K).                  \tag{A}
\]
The proof of these tap lower bounds also works for an individual local sample; only the geometric form is needed in the height comparison.

* **Tags first.** Simultaneous permutations of the \(N\) slots preserve the coefficient and all labels, in the sense of equivariant reindexing at a leg, and are transitive separately on the active column and row sequences. Append the column tag from every original cloud site to all its translates by \(K\), and the row tag from the hub to its translates by \(K\). All newly appended names are equivariant under the same action, so it remains a permitted symmetry. The union of the sites is exactly \(S+K\) when the tag steps finish, where \(S\) is the original set of visible sites. In the successive lower bounds on the tap gains the same Minkowski width change telescopes **once**. At a column or row step the coefficient is respectively \(NI\) or \(NR\), so the total gain is at least \(N\min(I,R)W(K)\).
* **Product registers next.** Fix one register \(j\). Independently in every slot apply left multiplication by \(g_j\) to \(a_j\) and to \(v_j\). The ordered digits, all column and row tags including their newly added copies, every other register, and the coefficient are fixed. The operation is valid for noncommutative \(G_j\), without moving positions or translating a digit: \(g_j(a_j z_{j1}\cdots z_{jd_j})=(g_j a_j)z_{j1}\cdots z_{jd_j}\). It is separately transitive on the \(N\)-slot anchor and hub group alphabets. The sites of **this** action are initially only the anchor and hub. Append their copies over \(K\). Its localized width increment telescopes from that segment to its Minkowski sum with \(K\), giving \(N\log|G_j|\,W(K)\). The just-added tag copies are on separate, fixed coordinates even when spatially coincident, and so are not in the action's active site set. Earlier copies of other registers are fixed as well. No copy used in a prior bound is discarded.

The full copying tensor restricts to the result by erasing only the remaining, unused digit copies. This proves (A). It is a tap statement about arbitrary finite \(K\), not a rank or small-deformation approximation. In particular it does not rely on repeated matrix volume limits making the digits into a nested chain.

## 3. Exact arithmetic budget; why (A) is not the unrestricted bound

For each active \((i,v)\) there are **exactly \(D^N\)** choices of the anchors, after which all actual digit tuples are determined. The separate cloud assignments are distinct by their tags, anchors and individual digits (coincident sites retain the ordered tuple). Each resulting column of the hub flattening is \(C_{\cdot i}\otimes e_v\), independently of the choice of anchor. Thus, for the actual projected coefficient matrix \(C\),
\[
 \operatorname{rank}(\text{hub flattening})=D^N\operatorname{rank} C,\qquad
                  \|T\|_{\rm F}^2=D^{2N}\sum_{l,i}|C_{li}|^2.         \tag{B}
\]
The first formula, together with the bounded normalized excess at fixed format and the vertical secant \(h/2\) to \(h\) of a near-optimal projection, implies
\[
               I,R\ge \log m-O(1/h),\qquad R\le \log m.
\]
Use geometric compressions of the hub for this secant. The argument does not divide group order at a prime. In particular the \(D^N\) free anchors do **not** enlarge the needed hub rank. They **do** enlarge the norm budget by that factor. Already \(G=C_2\) with one digit, one row and one column, and \(N=1\) has four assignments for a hub of size two.

The distinction persists for an actual shared coefficient. For \(G=S_3\) take two different column ladders \(S_3>C_2>1\) and \(S_3>A_3>1\), and the Walsh matrix \(\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)\). At \(N=2\) retain one of each row and column. The projected \(C\) is \(\left(\begin{smallmatrix}-1&1\\1&-1\end{smallmatrix}\right)\), of rank one. The exact hub rank is \(6^2=36\), while the squared Frobenius norm is \(6^4\cdot4=5184\). The rank-one type here comes from the actual signed coefficients; it is not assumed. Replacing the lower-right entry of the original Walsh matrix by 2 gives the full-rank projected block with rows `(2,1)` and `(1,2)`, hub rank 72 and squared Frobenius norm 12960, with the same conditional anchor multiplicity.

For a fixed finite prime set \(S\) take the arithmetic scales \(1/\log p\), including at two. Inserting prices before dropping the column-count restriction gives
\[
 \frac{\log\|T\|_{\rm F}^2}{N}
      \le 2\log D+R+\sum_l u_l\log Z_l-\theta\cdot\log z
\]
with the ordinary frequencies and weighted row norms \(Z_l\). The finite shape inequality of 11g, at width \(1/(2\sum_{p\in S}\log p)\), can deduct exactly the coefficient of \(W(K)\) in (A); this is also an input to AP-007.8g. After the cancelling score terms, (A) leaves an **extra \(\log D\)** per slot, not a sharp determinant. Fixing both hub and anchors in the slice bound moves the same factor into the slice alphabet and does not remove it. In particular no segment is substituted for the common finite shape (which need not be a segment at two).

## 4. A common passive factor that can pay twice, and when it is available

Consider the last, passive digit \(h\in H\) of one group register. In each column let \(t\) run over the normalized prefix transversal \(T\) of \(G/H\), so the multiplication is \(v=a t h\) and \(1\in T\). Ask for a literal split that retains the actual active coset pointers \(aH,vH\), allows arbitrary separate fiberwise bijections at the full anchor and full hub, and one fixed relabeling of the isolated passive digit \(h\), independent of the prefix. Require that the new passive coordinates are a multiplication tensor of \(H\), independent of the prefix and active words, while the active output is independent of the passive coordinates. This **restricted** split exists if and only if \(T\) is a subgroup complement centralizing \(H\), so \(G=H\times T\).

Here is the necessity including arbitrary fiber charts. The active condition that \(a t H\) depends on \(aH,t\) already gives \(t^{-1}Ht=H\) for all \(t\in T\), so \(H\) is normal. Let \(\Phi,\Psi:G\to H\) be the anchor and hub relabelings (bijective on each coset fiber), and let \(b:H\to H\) be the passive digit bijection. The law reads \(\Psi(a t h)=\Phi(a)b(h)\). Taking \(t=1,h=1\), then using separately \(h=1\) and \(t=1\), gives
\[
       \Psi(a t)=\Psi(a),\qquad
       \Psi(a h)=\Psi(a)\psi(h),\qquad \psi(h)=b(1)^{-1}b(h).
\]
The right multiplication law and exact fibers make \(\psi\) an automorphism. Thus \(\langle T\rangle\cap H=1\), so the subgroup \(\langle T\rangle\) maps bijectively to \(G/H\) and is exactly \(T\). Comparing \(aht=(at)(t^{-1}ht)\) in the two rules gives \(t^{-1}ht=h\). Conversely the direct-product coordinates realize the split, including nonabelian \(H\) or \(T\). This is not a classification of arbitrary cross-fiber or prefix-controlled changes at the digit site.

For example, even \(H=A_3\lhd S_3\) with a genuine transversal subgroup of order two fails because a transposition inverts a three-cycle. A proper nontrivial Young stabilizer \(H_\tau\subset S_n\) contains a transposition and is not normal, so the common stabilizer furnished by the word-type construction does not generally give this split. In contrast \(S_3\times S_3\) works noncommutatively with one \(S_3\) passive and with the other factor's prefix chain varying between \(C_2\) and \(A_3\) across columns.

When this direct passive factor is common across columns and the last-digit position is common, it is an actual independent multiplication tensor \(U_H(a,h,v)\) in the array, even after the tag projections. It pays the full **two** logarithms geometrically:
\[
      H(C_K U_H)\ge H(U_H)+2\log|H|\,W(K).
\]
Indeed \(H(U_H)=W(S_H)\log|H|\) for the three displayed sites \(S_H\) by the geometric group-algebra computation of 11j. In the finite gathering lower estimate (11j (2)), take the two labels with highest projection in each direction; any two determine the whole independent assignment. After copying, read both at a maximizing translate in \(K\). The integrated two highest projections before copying equal the support integral of the triangle, since the total projection integrates to zero and the negative of the lowest projection has the same integral as the highest. The two maximizing translates add \(2\log|H|\,W(K)\). This proof needs no Fourier inverse in any local field. For the binary XOR control the cut formula yields equality: the outer projected span gains the width of \(K\), and the interval of the middle label adds that width again. It therefore agrees with the finite-width arithmetic at \(p=2\) for arbitrary \(K\), rather than providing a counterexample to the full copying charge in general.

Factoring out all such common passive multiplications before applying (A) gives the coefficient \(\log D+\log D_{\rm common}+\min(I,R)\), where \(D_{\rm common}\) is the product of their sizes. The remaining arithmetic expense in (B) is \(\log(D/D_{\rm common})\) at the limiting row counts. This exact result controls the separated passive case and the genuine shared active coefficient separately. It supplies neither a full copying deficit for arbitrary active recodings nor a proof that such a deficit is impossible by another operation.

## Replay controls

Run `node product-digit-copying42.js`.

The self-contained [checker](product-digit-copying42.js) recomputes the projected Walsh matrix, the exact support multiplicities and left translation invariance, the Young, semidirect and direct product cases (including 2,592 passive-coordinate equalities with different prefix chains), and independent geometric checks for both tap telescoping and the binary cut formula. The numerical angular check is a control; the support and gathering formulae above establish the geometry.

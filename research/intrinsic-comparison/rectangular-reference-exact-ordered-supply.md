# Exact ordered supply with a genuinely rectangular reference

For a single compatible group in [AP-007.34l][ordered], permit \(t\) reference input columns on \(m\) output rows, \(t\ge m\), with a rank-\(m\) reference matrix \(U\). Require that every new reference input admits the **exact same paired-word conversion** as the original input group; none may change the shared pairing, retained names, or their funded wire scores. Let \(d=V(E)-V(Q)-V(W)\) for the original system, \(W=U L_W\), and assume the ordinary full-rank volume and paired-price hypotheses of that theorem. The actual gain above the original empty matching is
\[
  \min(\rho/r,1/m)\,d
\]
for rational supply \(\rho\ge0\), after the word, power, and height limits, in each price component. This extends the [one stationary reference result][scalar] to multiple differently filtered inputs without treating their surplus directions as free. Arbitrarily incompatible references are not covered.

## 1. Add the reference presentation, not a free lower supply

Write \(a=t-m\). Choose \(T\) so \(H=[U;T]\) is invertible, and write \(H^{-1}=[S,K^{\mathsf T}]\), where \(K\) has \(a\) rows. In the proof-only array append the reference **inputs** \(L_W\) to \(L\), each with its own existing shift and word profile. Use
\[
 B'=\begin{pmatrix}B&C^{\mathsf T}S^{\mathsf T}\\0&K\end{pmatrix},
 \qquad
 R'=\begin{pmatrix}R&0\\-CJ&U\end{pmatrix},
 \qquad
 J'=\begin{pmatrix}J&0\\0&T\end{pmatrix},
 \qquad C'=[C,0].
\]
Since \(US=I_m,\ UK^{\mathsf T}=0,\ TS=0,\ TK^{\mathsf T}=I_a\), one has \(R'(B')^{\mathsf T}=0\) and \(J'(B')^{\mathsf T}=I_{r+a}\). Adding \(C\) times the old \(J\)-rows to the new equation rows gives \(\det[R';J']=\pm\det[R;J]\det H\). The old and auxiliary rows are genuine distinct lower symbols. In particular \(-C'Y'\) is the old paired tensor in the old rows and zero in the auxiliary rows, using the assumed identical word conversion on the appended inputs. There is no assumption that the auxiliary rows can be chosen in an old paired slot.

The new ordinary equation block \(Q'\) is the old \(E\) up to a row sign and a reference tag sign. In \(E'\), add the new equation rows to the output rows, then subtract the duplicate reference columns. Both copies have the same words, input labels after copying, and shifts. As in the [scalar case][scalar], the forward/inverse copy of separated cloud tags costs \(O(w_n)\); ordinary volume therefore gives
\[
 V(Q')=V(E),\qquad V(E')-V(Q')=V(W).
\]
Write \(F_{\rm a}=K L_W^-\), the actual projection of the new lower inputs onto the auxiliary rows. The [complementary volume identity][dual], for the old input list, the reference presentation \([U;T]\), and the enlarged input list, gives
\[
 V(F')-V(F)-V(F_{\rm a})=d.
\]
Indeed \(V(W)=V(HL_W)+V(F_{\rm a})\), and the determinant calculation gives \(V([R';J'](L,L_W))=V([R;J]L)+V(HL_W)\). These statements are pointwise before averaging; the auxiliary determinant and shifts are included, not dropped.

## 2. Account for the auxiliary rows by an exact ordered restriction

The case \(a=0\) is the square added-reference comparison (with no auxiliary positions). For \(a>0\), run the augmented ordered array on \(j\) upper slots and \(k+k_0\) lower slots. At every cloud site retain exactly \(k_0\) **unpaired lower** slots bearing new reference-input tags, and call their position set \(I_0\). At the lower hub project onto the column-word terms whose row is auxiliary in exactly \(k_0\) positions. The two sets must be identical: auxiliary rows vanish on a paired slot and on every old unpaired tag. The cloud and lower hub can therefore both sort stably, putting the \(I_0\) slots last and maintaining the original order in each part. The upper hub is unchanged. Every surviving pair remains increasing in the original order of the \(k\) retained original lower slots. Conversely reinsert the ordered auxiliary slots at any position set \(I_0\), preserving the whole original matching and its signs. This gives exactly the old array tensored with \(k_0\) copies of the actual \(F_{\rm a}\) and the shared subset index on the cloud and lower hub. No row colors are exposed there beyond membership in \(I_0\); no slot is split.

Consequently, at finite word length its price is bounded below by the sum of those factor prices plus the shared-index width times \(\log\binom{k+k_0}{k_0}\). At the word limit that width tends to the lower height \(b\). In the centered prices of AP-007.34l this implies
\[
 p'_{j,k+k_0}\ \ge\ p_{j,k}+k_0 f_{{\rm a},b}
 +b\left[\log\binom{k+k_0}{k_0}+k\log r+k_0\log a-(k+k_0)\log(r+a)\right].
\]
Choose \(k_0/k=a/r\) (scale by a common denominator; \(k=0\) is already the empty matching). After scaling all slot counts by a common factor tending to infinity the bracket is sublinear by Stirling's formula. The word limit is taken before this power limit; the heights need not be tied. Apply the augmented [all-supply upper lemma][ordered], then the height limit, subtracting the original empty matching. The resulting upper gain is
\[
 \frac{\rho}{r}\big[V(F')-V(F_{\rm a})-V(F)\big]=\frac{\rho}{r}d.
\]
The original upper lemma also gives \(d/m\). The original lower theorem at supply \(r/m\), and stable ordered concatenation with empty slots below that supply, match the minimum. The comparison does not imply equality at finite heights, and the original lower constructions do not use \(F_{\rm a}\).

## 3. Two essential reference columns on the signed two-to-one example

Keep the [original eight inputs and \(C=(1,1)\)][old], with \(r=2,\ m=1\). Take \(W=[O[-z],X_a[-z]]\) on the same row, \(U=(1,1)\). Both profiles have the exact old conversion (the second is already one of the original product inputs). Use \(T=(1,2)\), \(S=(2,-1)^{\mathsf T}\), and \(K=(-1,1)\). Then \(\det H=1\) and the two new columns of \(B'\) are \((2,2,-1)^{\mathsf T}\) and \((-1,-1,1)^{\mathsf T}\). All the stated transformations are integral units on this example, including at the named finite caps. The auxiliary symbol is shared by the two new columns; treating them as independent lower resources would give a different array.

In the geometric component the competitor height is \(-z+(X_a)_+\). Both tags are essential: when \(X_a<0\) the stationary one wins and \(X_a>0\) uses the other. The resulting shifted positive part has an atom and a nonzero continuous tail, rather than a single ordinary stationary/Gaussian reference of this fixture. With \(M=\Delta_d+\min(\Delta_a,\Delta_e)\), the full gain is \(d(z)=\mathbb E(z-M-(X_a)_+)_+\). Its first variation is \(1/8\): among the eight equally likely sign atoms the only favorable one has \(X_a<0,\ X_e>0,\ X_d>0\); ties have probability zero. The actual small-reward slope at supply \(\rho\) is therefore \(\min(\rho/2,1)/8\), while the exact curve holds at every fixed reward. The [replay][replay] checks the signed coefficient identities, 9,840 finite stable sorting cases, and all eight sign atoms. It is not a Lean formalization or a numerical Gaussian law at a finite place.

The conversion hypothesis cannot be omitted from this proof. For example, take the old full word name \(u=x\oplus y\) on \(\mathbf F_2^3\) and let a new reference input retain only \(e=c+ab\) at its positive endpoint. Given the two \(e\)-readings, the three-bit \(u\) has seven possible values per letter: at \(u_{ab}=0\) the readings determine \(u_c\), and at all six other \(u\) they impose no such restriction. For independent uniform letters this gives \(H(u\mid e(x),e(y))=11/4\) bits, more than the two missing-bit wires budgeted by that ordinary conversion. This rules out the direct same-name forward wire at its old debit in that example. It does not rule out a different paid conversion or prove a different ordered supply curve.

**Provenance.** The score-projection worker found the stable position restriction, the Callens-audit worker supplied the incompatible-read control, and the theory-scope lane independently checked the normalization. The original ordered and compatible retained-pairing constructions are due to Persistent, with Charles Hoskinson's Theorem W used in AP-007.34n.

[scalar]: cp397-exact-shared-output-supply.md
[old]: cp397-shared-pairing-controls.md#4-a-genuinely-irreversible-two-to-one-output-that-still-has-positive-gain
[dual]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/519f76941d96c5eda270391075424c2b2e69c840/research/foundations-rebuild/print/how-many-opposite-words-are-needed.tex#L319-L331
[ordered]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/519f76941d96c5eda270391075424c2b2e69c840/research/foundations-rebuild/print/how-many-opposite-words-are-needed.tex#L427-L500
[replay]: ../../computations/support/rectangular-reference-exact-ordered-supply.js

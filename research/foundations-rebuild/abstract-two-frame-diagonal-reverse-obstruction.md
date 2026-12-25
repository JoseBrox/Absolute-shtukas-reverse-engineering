# AP27FS working companion. A two-frame obstruction to bounding the confining diagonal by a fixed list of cuts

This is an abstract integral comparison on two flags with the **same upper filtration**. It uses exactly the EX affine order of the earlier and terminal endpoints and the FG chord/anchor incidence, but freely chooses the transition between the two frames. It is **not the original W transition**, a counterexample to its arithmetic estimate, or a model of its full scalar laws. It shows why one original-strip bound per telescoping step cannot be added using one abstract fixed-format cost. In this example the whole normalized, generic-subtracted reverse cost already grows at observation depth one; nevertheless any prescribed fixed-format elementary test has a bounded ordinary deficit. There is also a lower bound on the number of named cuts needed for exact presentation in this class.

## 1. Genuine order of the thresholds in an abstract model

Let \(m\ge2,\ t=m+2,\ n=2t+1,\ l=t-1,\ k=n-t+1\), and use the exact affine EX offset rules at \(\theta=0\). One integral realization of their inequalities sets \(r=1024n\), \(\omega=64n\), \(\kappa=1/16\), \(a_\circ=100r,t_0=300r,\lambda=2\). Thus
\[
 a_i=a_\circ-3r/2+64i,\quad b_i=a_\circ+3r/2+64i,\quad
 f_i=t_0-r+4i,\quad e_i=t_0+r-4i .
\]
These values meet \(0<\omega<r/8,\ 0<\lambda<r/128\). Only the affine window geometry is imported; there is no assertion that these are physical averaged W cutoffs or that there is an original held exterior in the abstract model. Set \(A_i=(a_i,b_i],T_i=(f_i,e_i]\), \(H=(a_0,b_n]\), \(C=(a_t,b_{n-t}]\), \(T=(t_0-1,t_0+1]\). The selected old tests are \(A_0,\dots,A_l,C,A_k,\dots,A_n\), with their respective \(T_i,T\). The comparator has \(C,L_0R_l,L_kR_n,A_n\) with the actual chord head/source rectangles \(((a_0,b_l],(f_0,e_l])\) and \(((a_k,b_n],(f_k,e_n])\).

Take the ordinary unit stock \(E=\mathbb Z^{3m+2}\). For each \(1\le i\le m=l-1\) place three independent earlier-frame basis directions
\[
 r_i\ \text{at }a_i+32,\qquad
 x_i\ \text{at }\alpha_i=f_i-1,\qquad
 y_i\ \text{at }\beta_i=f_i+1 .
\]
Add \(r_*\) at \(b_{n-1}+32\) and \(e_*\) at \(t_0\). Take a positive integer \(P_i>1\) for each index. In the terminal frame use the unchanged \(r_i,r_*\) and replace \(x_i,y_i,e_*\) **at their same assigned levels** by
\[
 u_i=x_i+r_i,\qquad v_i=y_i+P_i r_i,\qquad w=e_*+r_* .
\]
These changes are unimodular and only add earlier directions. Thus the spans of earlier-frame directions up to any threshold equal the spans of terminal-frame directions up to that threshold: the common upper \(P\) is literal. In either frame a band is the span of its indicated actual basis directions; the marked projector and all ordinary/reduced layers are the projections of this primitive split. In particular \(\alpha_i<\beta_i<\alpha_{i+1}\) and all donor levels are above every earlier head. There are no independent left/right replacements of the one common source \(T\).

## 2. Exact diagonal old obstruction and reverse debit

The \(r_i\) read by \(A_j\) is present if and only if \(j\le i\), since \(a_i< a_i+32<a_{i+1}\) and every \(b_j\) covers the left band. For \(j<i\), \(T_j\) has the true unit donor \(u_i\). For \(j=i\), \(T_i\) excludes \(u_i\), and the only donor giving a nonzero \(r_i\) read is \(v_i\), at \(\beta_i\); its read on \((a_{i+1},b_i]\) is zero. For \(j>i\), neither the head nor the correction to the marked inner region sees \(r_i\). Thus the native-format one-strip group \(\Pi_{(a_i,a_{i+1}]}\ker(\Pi_{(a_{i+1},b_i]}|_{T_i})\) in this model is precisely \(P_i\mathbb Z r_i\). In fact \(T_{i+1}\) has no \(r_i\) read. Donors for different indices never interfere in the observed left receiver or its zero strips. The left chord sees \(u_i\) for every \(i\), so its entire left residual is \(\bigoplus_i\mathbb Zr_i\).

The genuine same last-right witness \(w\in T\subset T_n\) gives the nonzero right target \(r_*\). It is admitted by all the other applicable tests with its actual original head reads; it meets the whole-right zero-strip condition since its only earlier read is in \((b_{n-1},b_n]\). No other right target appears on this stock, and \(T_l\) has no left donor. Accordingly the genuine common \(\mathcal C_0=M+U_L+U_R\) is \(\mathbb Zr_*\), already primitive. In the quotient by its hull the two actual ordinary paid modules are
\[
        \bar V=\bigoplus_{i=1}^m P_i\mathbb Zr_i,\qquad
        \bar W=\bigoplus_{i=1}^m \mathbb Zr_i .
\]
The true confined part is all of \(\bar W\); the projected generic direction, outside floor, and intersection correction in the FQ identity are zero. With the unit stock normalized to rank one, the signed positive reverse debit at observation depth \(j\) and prime \(p\) is exactly
\[
           \frac{1}{3m+2}\sum_{i=1}^m \min(j,v_p(P_i)).
\]
Choose distinct primes \(P_i\) in disjoint dyadic intervals \((2^{m+i},2^{m+i+1})\), possible by Bertrand's postulate. Already at \(j=1\) the weighted sum is \(\sum_i\log P_i/(3m+2)\ge m(m+1)\log 2/(3m+2)\). This is an exact growing arithmetic deficit, not the sum of geometric capacity bounds. On the other hand a **single contiguous terminal band** can retain \(v_i\) and not \(u_i\) for at most one \(i\), since then its lower threshold must lie between \(\alpha_i,\beta_i\). Combined with any earlier read and zero strip it therefore contributes at most one such term: the disjoint coordinate structure precludes indirect donors. Its normalized charge is uniformly bounded in this construction.

## 3. Fixed-format tests do not rule this out

For a fixed PP format use only \(s\) earlier or terminal threshold cuts; complements and interval bands use the corresponding thresholds. A threshold can split the donor pair \((\alpha_i,\beta_i)\) for at most one \(i\), so at most \(s\) cells are touched by any used threshold. On an untouched cell the ordinary map
\[
   r_i\longmapsto r_i,\quad x_i\longmapsto x_i,\quad
                              y_i\longmapsto y_i+P_i x_i
\]
takes the earlier marked spans to themselves and the used terminal marks to the corresponding marks with \(P_i\) set to zero: it sends \(u_i\) to \(u_i\), \(v_i\) to \(y_i+P_i u_i\), and no terminal mark separates the two donors. It is a simultaneous marked isomorphism for this **used** list, not for unused thresholds. Every equation with ordinary integer coefficients respects it.

For fixed syntax and coefficients, a single cell uses bounded-size integer matrices, with entries bounded by \(O_\Phi(1+|P_i|)\) when touched and \(O_\Phi(1)\) after the shear when untouched. For an image with rank \(r\), its saturation index divides any nonzero \(r\)-minor, by Smith reduction. For a projected equation kernel use the stacked equation-and-read matrix and subtract its equation-coordinate projection, or apply the ordinary stacked-image deficit bound of FN §2 to that elementary finite lattice. Thus normalized ordinary all-prime output deficiency of each such fixed elementary PP format is uniformly bounded over \(m\): at most \(s\) cells cost \(O_\Phi(1+\log P_i)\), the others cost \(O_\Phi(1)\), and \(\log P_i=O(m)\). This is **not** a verification of the full AP-006.2 ordered determinant inequalities, with their sharp constants, for this constructed family.

In fact no description of \(\bar V\) with \(s\) threshold names can work on the stated model if \(m>4s+1\), even allowing nonuniform integer coefficients. After excluding the at most \(s\) touched cells, the named type of every cell with \(P_i\) removed is specified by the comparisons of \(r_i,\alpha_i,\beta_i\) with these thresholds. The three sequences increase, so there are at most \(3s+1\) blocks of equal type. Two untouched cells therefore have the same type. Interchanging them in the untwisted bases and conjugating by their two indicated shears fixes all used named subgroups, fixes the common right part, and swaps the two \(r_i\) axes. All PP formulas in the used cuts are invariant under this automorphism, but \(\bar V\) is not: distinct \(P_i\) give different sublattices on the two axes. This proves an abstract linear lower bound on the required number of threshold names.

## 4. Limits and replay

The proof deliberately leaves the actual transition between the W frames unspecified. In the actual geometry, AV's positive depth-one \(3\)-read on every genuinely separated small score rectangle and BA's two opposing radial stages with an ordinary matched Schur pivot are additional constraints. The abstract sparse per-cell construction does not realize those facts, nor does the original score and copy theory furnish these independent donors from cut labels alone. Adding arbitrary projective configurations available in one abstract row does not make them the original score projectors. Hence the growing cost and formula-size lower bound here do not answer the original EX/FG uniform reverse question. They identify a need for some further joint physical restriction, beyond the literal ordering, common upper, ordinary confinement, right anchor, and separate fixed-size cost mechanism.

The accompanying Python controls reconstruct the affine endpoint labels, true same-upper triangular columns, every observed old and comparator detector read, the right anchor and common hull, the scalar ambient/effective reduction, and the donor interlacing. The small selected primes in those checks are finite controls only; the general first-depth growth follows by the exact diagonal computation and the indicated choice of distinct primes.

Sources for the geometry being abstracted: EX §§1–2 and FG companion §§1–4 (heads, literal right anchor and common neutral); FN prefix flags §§1–4 (old diagonal one-strip presentations), FN signed arithmetic §2 (stacked image), FQ §§3–4 (true confinement and common hull). Native comparators not asserted here: *Raw crossing ranks on separated original score bands* (AP27AV) and *Triangular stages of the original cross-zero projection* (AP27BA), read at immutable project revision d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e.


## Scope and verification

The example establishes growth at observation depth one and a threshold-count lower bound in its freely chosen integral class. The exact native W source and receiver projectors, their scalar laws, and the sharp ordered tests of AP-006.2 are not proved for this class. Thus the example neither proves growth nor rules out a uniform bound for original EX/FG.

### Source navigation

- [Main article: the actual native successor witness](conditional-single-strip-factors-of-the-original-reverse-remainder.md#2-successor-witness-differences-on-the-actual-native-heads)
- [EX: the original moving roster and splice](one-crossed-pair-compresses-the-actual-moving-terminal-family.md#2-exactly-the-retained-tests-suffice-on-the-same-arbitrary-full-output)
- [FG: joint side credit and ordinary comparison](bilateral-five-edge-comparator-and-directional-native-debits.md#4-directional-comparison-and-the-coupled-common-credit)
- [FN: genuine old prefix and anchored floors](two-original-prefix-flags-for-the-bilateral-ex-comparison.md#3-typed-ambient-and-high-to-low-floors-with-a-coupled-neutral)
- [AP27AV: positive native separated crossing](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/raw-crossing-ranks-on-separated-original-score-bands.md#2-at-any-fixed-positive-gap-the-local-rank-is-at-least-quadratic-in-the-widths)
- [AP27BA: original ordinary Schur pivot](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/triangular-stages-of-the-original-cross-zero-projection.md#2-a-raw-same-window-schur-pivot-and-its-forced-return-path)

[Exact replays for both articles](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-w-conditional-single-strip-remainder/README.md)

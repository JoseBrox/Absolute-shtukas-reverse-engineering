# The first marked jet detects divisibility of a multiplicity

**Scope.** Exact finite rational one-mark test underlying AP‑005.2, and comparison of its normalized pivot with the repository's existing AKS10 marked logarithmic cones. No new global volume theorem, no Vojta claim, no binary or ternary Beal two-orbit substitution, and no assertion that a whole intrinsic arithmetic tensor model now realizes the \(A_{\inf}\) evaluator.

## 1. Two named marks on one chart, including one fixed shift

Fix a rational \(p\) and a single unimodular flag \(\alpha=(1,0),\beta=(0,1)\). For \(m>0\) take the literal row \(\lambda_m=\alpha+p^m\beta\) in the same row module. These are actual choices \((A,B)=(1,p^m)\) in the coprime triple's \(p\mid B\) flag chart. Their **local** ordinary radicals are all \(p\); we make no assertion that the full triples \(1+p^m=C\) have the same global radical. At \(p=2,3,5\) choose two named marks \(m_-=p^2-1\), \(m_+=p^2\) on this same chart.

Use the actual first conormal of the [rational-frame local comparison](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.26.0/flt.tex#L654-L716), with \(P=[p^\flat]\), evaluation \(\theta(P)=p\), and \(\xi=p-P\). Then
\[
  p^m-P^m\equiv \xi D_m\pmod{\xi^2},\qquad
  D_m=m p^{m-1},\qquad v_p(D_m)=m-1+v_p(m).
\]
Here the coefficient is evaluated: the exact quotient before evaluation is \(\sum_{j=0}^{m-1}p^{m-1-j}P^j\). This is a finite identity in the common marked ring \(J_p=\mathbf Z_p[P,\xi]/(P+\xi-p,\xi^2)\), not a fitted coefficient per row. The map \(J_p\to A_{\inf}/\xi^2\) uses the actual bracket and evaluation generator. The principal conormal is identified by its fixed generator \(\xi\); since the evaluation target \(\mathcal O_{\mathbf C_p}\) is \(p\)-torsion-free, reduction of \(0\to(\xi)/(\xi^2)\to A_{\inf}/\xi^2\to\mathcal O_{\mathbf C_p}\to0\) modulo \(p^h\) keeps it exact. The finite rational coefficient diagram injects into the corresponding evaluated degree-zero and first-conormal pieces by their ordinary \(p\)-adic valuations. This uses the source local evaluation ring only, not its volume inequality.

For the balanced shift \(x=m\log p\), use \(T\) with \(T^2=P^m\) and evaluated \(a^2=p^m\); a half-integral valuation is allowed as in the actual comparison, especially at \(2\) for the odd mark. Subtract the bracket part using the first (tied) pivot column. The first read has value \(m\log p/2\), and the second evaluated image has generators \(a\) and \(D_m/a\). Clearing that single shift by \(a\) gives the actual integral numerator row and ideal
\[
    (p^m,D_m)=p^{m-1}(p,m),\qquad
    v_p((p^m,D_m))=m-1+\min(1,v_p(m)).
\]
This is the clipped term \(\min(c,d)\) at \(x=c=m\log p\). For the two named marks one can also keep **one fixed shift** \(x=m_-\log p\). Then both use the same first pivot and the same \(T^2=P^{m_-}\): the bracket second column is \(T\) for \(m_-\), \(PT\) for \(m_+\). The cleared second pivot has image \((p^{m_-},D_m)\) on both, with valuations \(m_--1\) and \(m_-\). Thus at the common arithmetic depth \(h=m_-\) the two zeroth rows both read \((1,0)\), yet the first conormal and the fixed-shift second image are nonzero only for \(m_-\). This does not rely on refitting the flag weights per input.

## 2. First visible depths, normalized and raw

In \(\xi\)-order zero the actual and split lifts agree. The first distinction is at conormal order one, i.e. modulo \(\xi^2\). Independently, the **arithmetical** depths \(R/p^h\) are as follows for an evaluated coefficient ring with \(v_p(p)=1\).
- The raw derivative \(D_m\) first survives at \(h=m+v_p(m)\); the marked normalized coefficient \(D_m/p^{m-1}=m\) first survives at \(h=v_p(m)+1\). Its residue already distinguishes \(p\nmid m\) from \(p\mid m\), and deeper normalized depths detect the full valuation.
- The balanced cleared pivot image first survives at \(h=m+\min(1,v_p(m))\). In the marked grade \(p^{m-1}R/p^mR\) it is the full line if \(p\nmid m\) and zero if \(p\mid m\). This quotient is division **between specified lattices**, not division by \(p^{m-1}\) in \(R/p^h\). The unmarked pivot ideal cannot distinguish \(v_p(m)=1\) from \(v_p(m)=2\), or higher.
- For the two marks with the single fixed shift, at \(h<m_-\) both cleared images vanish; at \(h=m_-\) only the first is visible. The zeroth term itself first survives at \(h=m+1\).

| \(p\) | marks | raw derivative first \(h\) | balanced pivot first \(h\) | fixed-shift pivot first \(h\) |
|---|---|---|---|---|
| 2 | \(3,4\) | \(3,6\) | \(3,5\) | \(3,4\) |
| 3 | \(8,9\) | \(8,11\) | \(8,10\) | \(8,9\) |
| 5 | \(24,25\) | \(24,27\) | \(24,26\) | \(24,25\) |

In each paired row the normalized derivative first depths are \(1,3\) and the normalized balanced pivot first depths \(1,2\). The consequent AP‑005.2 contribution is genuinely multiplicity-sensitive: \(F(1-1/m_-)<F(1)=F(u_{p,m_+})\), so the first local exponent in the modified radical is strictly positive and the second is zero. This statement concerns the assigned line in that conditional radical formula, not a proof of the reality or size of the global inequality.

Over the Gaussian field used in AP‑005.2, \(p=3\) is inert unramified and \(p=5\) split unramified, so the same \(p\)-depths are uniformizer depths. At \(2\) use \(\pi=1+i\), with \(\pi^2=2i\). A coefficient of rational \(p\)-order \(k\) first survives at \(2k+1\) in \(\pi\)-depth. Hence the raw derivatives first survive at \(\pi\)-depth \(5,11\) and balanced pivot ideals at \(5,9\); \(\pi^5\) is the lowest fixed-shift separator there, with both zeroth rows still zero off their common primitive coordinate. The absolute Gaussian different is the same \(\pi^2\)-order charge for both marks. The relative-different volume correction of the source depends on the fixed **reading order two**, not on the input contact order \(m\), so it cannot mimic the separation.

An even stronger test of the mark itself keeps \(m=m_-\) fixed. Compare the rational lift \(p^m\) and the split bracket lift \(P^m\) on the same chart. Their **entire zeroth evaluation agrees at every arithmetic depth**. Relative to the marked bracket, the first conormal of the first is \(D_m\), while that of the split lift is zero. Their balanced cleared pivot ideals are \(p^{m-1}R\) and \(p^m R\). This is a prescribed-lift comparison, not a claim that the split lift is another rational input to Glazer's lemma or that \(v_p(m)\) is computationally unknowable from a known integer \(m\). It proves that forgetting the marked first conormal does not faithfully carry this comparison.

## 3. What the current category can preserve

The two-coordinate ring \(J_p/p^h\) is free over \(\mathbf Z/p^h\). Its multiplication, evaluation, and marked kernel generator give actual linear and multilinear coefficient laws in the Chapter 65 CP103-U finite coefficient-label category. These retain both named arrows without identifying them via formal residue Frobenius. The construction of the literal marked conormal on a general intrinsic object is an additional condition, not a consequence of this encoding.

There is already a substantial **native normalized comparison on the chosen AKS10 radical charts**, more than a numerical resemblance. In [AKS10](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f31a1760dd49d58d1cc78ce2d1cf8040fecc56b5/research/grh-comparison/84-ramified-prismatic-base-and-marked-log-comparison.md) the marked logarithmic cone for \(t_m=p^m\) has row
\[
 (g_n,m h_n)=h_n(-p A_n(\pi_n),m),\qquad
 g_n=\pi_n E'_n(\pi_n),\qquad g_n=-pA_n(\pi_n)h_n .
\]
Here \(A_n\) is a unit and \(h_n\ne0\). Make the **one** chosen field/prism chart, with the two coordinate marks \(t_{m_-}\) and \(t_{m_+}\), and retain their individual restrictions in the common cone (resolving either named mark with the same relation coordinate). For each \(m\) the following is an exact marked comparison over \(B_n\):
\[
\begin{array}{ccc}
 B_n^2 & \xrightarrow{(p^m,D_m)} & p^{m-1}B_n \\
 \big\downarrow{\scriptstyle\operatorname{diag}(-A_n^{-1},1)}
       &&\big\downarrow{\scriptstyle p^{m-1}b\mapsto h_n b}\\
 B_n^2 & \xrightarrow{(g_n,mh_n)} & h_n B_n .
\end{array}
\]
The right arrow is an isomorphism between the **marked target ideals** and the left only rescales the named relation input. This identifies the normalized pivot and separately the marked derivative column \(m\); it does not identify their ambient unnormalized cokernels in \(B_n\). The two maps commute with the actual tower transitions: AKS10 carries \(A_n\) to \(A_{n+1}\) and \(h_{n+1}=p h_n\), with target map multiplication by \(p\), which is the identity on the coefficient of the chosen target generator. The local controls include the dyadic Gaussian chart \(E(T)=T^2-2T+2\), \(A(T)=1-T\), \(h=1+i\), \(g=2i(1+i)\). The unramified \(p=3,5\) initial charts \(E(T)=T-p\) give \(h=1,g=p\).

A category that keeps the relation/filter, its target-ideal inclusion, the two distinct lifts, and the two **individual** marked input restrictions can thus carry the finite normalized test. A category returning only the Smith data of the **combined** cone loses it: \((p,m_-,m_+)=R\), even though the second marked individual ideal is \(pR\). Keeping only the reduced cotangent objects after both different and multiplicity collapse, retaining only ordinary radical, or silently choosing a unit normalization on a finite \(p\)-torsion group is insufficient. None of the marked diagrams supplies a natural identification with the whole evaluated prism, its real place or the global filtered volume comparison.

The exact replay ultra62-ap005-2-local-marked-pivot-depth-check.js reconstructs powers directly in the dual numbers, checks all raw depths through the first visibility at each sample, both actual pivot ideals, the fixed-shift control and the same-\(m\) split-lift control, and checks the Gaussian initial chart by exact integer arithmetic.

### Literal first-order comparison on the chosen BK charts

The marked polynomial thickening itself, not just the normalized pivot row, maps to the actual AKS10 charts. With \(E_n(T)=T^{D_n}+pA_n(T)\), localize at the existing unit \(A_n\) and put
\[
 P_n^{\rm BK}=-T^{D_n}/A_n(T),\qquad \xi_n^{\rm BK}=E_n(T)/A_n(T).
\]
Then \(P_n^{\rm BK}+\xi_n^{\rm BK}=p\) literally. The assignment \(P\mapsto P_n^{\rm BK},\ \xi\mapsto\xi_n^{\rm BK}\) gives a ring map \(J_p\to\mathfrak P_n/(E_n^2)\) into the actual first-order chart, carrying the conormal generator to a unit times \(E_n\) and the two evaluations to the constant \(p^m\) and the AKS10 marked lift \((-T^{D_n}/A_n)^m\). Its quotient evaluates to the chosen \(B_n\). It commutes with the stated adjacent ring transitions \(T_n\mapsto T_{n+1}^p\), \(E_n\mapsto E_{n+1}\), as \(A_n\) is carried literally. Thus the same first-jet test occurs in an explicitly marked chart before taking the logarithmic cone. This is a ring diagram on chosen charts, not an absolute \(\delta\)-endomorphism or a claim that \(P_n^{\rm BK}\) is the Teichmüller bracket under a common descent to the full evaluation ring.
[Exact local replay](../../computations/marked-multiplicity-pivot.js).

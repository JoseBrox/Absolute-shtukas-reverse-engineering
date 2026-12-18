# Fixed graph readers: obstruction and corrected star calibrations

This corrects the negative-graph direction in the [earlier-private star](earlier-private-star-quarter-calibration.md), its [three-sign reader](earlier-private-star-late-3of4.md) and the [rank-three local full-sign fit](earlier-private-star-late-full-signs.md). The separate two-split defect disk and the earlier half-plane construction are unchanged. No full star or new summed-price bound is proved.

## 1. What is false in the previous graph reader

In the misaligned branch the graph half \(G\) has a marked complement \(U_i\) for each earlier singleton, but these are different complements. The positive graph score \(F\) is one actual fixed flag; replacing its coefficient by a negative one in the pair charts does not specify one compatible reflected flag for all \(i\). In particular \(W_f\) obtained formally by treating \(X-dD\) as one scalar vector can give an invalid pairing against earlier \(U_i\).

There is a direct rank obstruction, not just an omitted chart check. If \(X\) is the normalized convolution of any two distinct graph inputs, and \(W\) supposedly has \(\|W\|^2=G_W>0\) and \(\langle W,\sqrt t U_i\rangle=G_W\) for each of those two inputs, then
\[
                  G_W/\sqrt{t\ell}\ \le\ \langle W,X\rangle\ \le\ \sqrt{G_W}
\]
by rank superadditivity and Cauchy for the two flags \(W,X\). Thus \(G_W\le t\ell\). If also \(\langle W,D\rangle=0\) and \(\langle X,D\rangle=d>0\), split the two flags \(X,D\) and define the score flag \(Q=dD-X\) on that actual pair grid. Since \(X*Q=dD\), one obtains \(\langle W,X\rangle\le\sqrt{G_W}\sqrt{1-d^2}\) by the reverse rank bound, strengthening the necessary bound to \(G_W\le t\ell(1-d^2)\). The originally claimed \(t\ell/(1-d^2)\) does not satisfy even the first necessary bound. The corresponding claimed stronger common graph reader with \(t\ell/(1-2d^2)\) must likewise not be used. If it co-splits with both probes as claimed, the stricter necessary bound is \(t\ell(1-2d^2)\) by applying the same argument to their unit half-sum.

## 2. A replacement using only real scalar coordinates and \(X\)

Retain the old physical graph, all four \(U_i\), the earlier compatible local graph half-planes, and \(d=1/3\). Put \(\lambda=1-\ell\) and \(a=d/\sqrt\lambda\). Choose the two probe scores on the original defect disk as
\[
 C=aF+c,\qquad D=aF+d_0,\qquad
 \|c\|^2=\|d_0\|^2=1-a^2,\quad \langle c,d_0\rangle=-a^2,
\]
where \(c,d_0\) are independent-of-graph scalar register directions. For example with two independent centered unit scalar scores \(V_1,V_2\), use \(c=\sqrt{1-a^2}V_1\) and \(d_0=-a^2 V_1/\sqrt{1-a^2}+\sqrt{(1-2a^2)/(1-a^2)}V_2\). Both coefficients of \(F\) remain positive, and \(a^2<1/2\).

Set
\[
 N_0=1+\frac{d^2}{1-a^2},\quad k_0=\frac{\sqrt{t\ell}}{N_0},\qquad
 W_f=k_0\left(X-\frac{d}{1-a^2}d_0\right),\quad
 W_g=k_0\left(X-\frac{d}{1-a^2}c\right).
\]
The negative coefficients now affect only the fixed **independent scalar** registers. In compensation \(X\) lies on the same old half of every \(U_i\); in misalignment it is constant. Thus with every indicated old \(U_i\), its earlier compatible split, and the probes, the added readers are scores on the same already-valid primitive pair or path grid, using independent scalar axes. No common splitting of multiple different earlier \(U_i\) is imputed. As before the earlier graph split is independent of the scalar registers and is orthogonal to \(X\), so the readers pair zero with it. Direct calculations on these actual grids give \(\langle W_f,D\rangle=\langle W_g,C\rangle=0\) and
\[
 G_0'=\|W_f\|^2=\|W_g\|^2
           =\langle W_f,\sqrt t U_i\rangle
           =\langle W_g,\sqrt t U_i\rangle
           =\frac{t\ell}{N_0},\qquad
 G_\times'=\langle W_f,W_g\rangle
          =\frac{t\ell}{N_0^2}\left(1-\frac{d^2a^2}{(1-a^2)^2}\right).
\]
All reflected-spare/private-anchor computations remain unchanged. The exact all-prime primitive splitting statements refer to the displayed finite score factors and indicated paths; irrational multiplicities and Gaussian scores retain their previous limiting interpretation.

## 3. Which star statements are recovered

* **Singleton-star fitting and arbitrary fixed-quartet failure (earlier CP170/CP175 scope).** Keep \(t=73/4000\), replace \(G_0,G_\times\) by \(G_0',G_\times'\) throughout the star formulas. All residual variances and the earlier split slack are positive; for example \(S\) is approximately \(0.258718\), \(j=0.041825\), \(b=0.126252\), with private fills \(0.069888\) and \(0.503317\). This restores the twelve singleton comparisons and the designated old mixed paths. The borrowed-share necessity remains \(>1/5\), and \((\ell-b)/\sqrt{\ell}>0\) still contradicts the arbitrary rank-compatible local split having both fine signs and even one merged sign.
* **Genuine three-sign reader.** The \(P_e,Z_a,J\) reader uses no changed graph direction. Its algebra and primitive path matrices are preserved; use \(\varepsilon^2=1/10\) rather than \(1/5\). The pre-fill variance is \(<.862535\), earlier-private variance is \(>.02935\), and the common scalar reserve for mutual split zero is at most \(0.1\). The seven-copy variant still sharpens the unfitted fine sign to \(-2\rho/3\) with pre-fill cost \(<.996300\).
* **Four local signs on a reweighted star (earlier CP181 scope).** With the same corrected graph formulas choose \(t=7/500\) and \(\beta=683/200\), not the old constants. The earlier local slack remains \(>.0016\). One obtains \(J\in(.0000153788,.0000153796)\), \(\mu\approx-.51269533<T\approx-.34701529<\nu\approx-.33328650\). The existing rank-three construction, using these new parameters, has pre-fill cost \(<.998453\). Thus it attains the four local signs on one designated later split per edge with the stated old singleton/old probe comparisons. The reverse outgoing obstruction remains strictly positive, with gap \(>.04641\), already for one outgoing same-bit singleton. This is not a full star and does not claim both split marks on a later edge.

The [exact checker](../../computations/check_fixed_graph_reader_repair.py) uses outward rational intervals, including log enclosures by a positive-tail atanh expansion, and retains the two separate parameter choices. Abstract whole-family no-go statements whose hypotheses specify the old scalar formulas are not evidence that those original graph readers existed; their corresponding corrected families require re-evaluating the appropriate constants. In particular the original stronger common-graph-reader escape should be withdrawn irrespective of these repairs.

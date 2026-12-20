# Exact logarithmic-scale height for a copied Hadamard graph

**Scoped audit consequence.** The infimum over representatives in AP-006.7 does not erase the earlier two-graph copy-growth example. This concerns the new arithmetic system, not an assertion that the released RH I construction includes exponential copied arrays. Sources: [AP-006.7 at 067ea94](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/067ea94482f4717826746ff9c04a5d2b1f8094aa/research/intrinsic-comparison/elliptic-arithmetic-system-and-moving-primes.md), [AP metric graph formula (12)](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3fa912c96eaa1bea89401d38374423dc90a2bb26/research/intrinsic-comparison/metric-degree-and-the-ordered-comparison.md#5-empty-rows-and-change-of-metric), and the [released graph-construction dimension hypothesis](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L31178-L31186).

Let the rank-one AP-006.7 ambient \(A_j\) consist of \(k_j=2^{\nu_j}\) whole copies of the bare unit \(M_j\). Write \(s_j\to\infty\) for the logarithmic scale and \(\nu_j/s_j\to\alpha\in[0,\infty]\) along the ultrafilter. On \(A_j\oplus A_j\) (normalized rank two), use the actual graphs \(\Gamma_{\pm,j}\) of
\[
  \pm H^{\otimes\nu_j},\qquad H=\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\]
and the horizontal axis \(V_j\). The three are primitive by lower integral shears. Each graph has zero generic meet and full sum with the horizontal axis. Their rank classes retain these identities since the actual ranks are fixed in the normalized units.

Fix a measured place \(p=2\) of weight one and depth per unit time \(e_j=s_j/\log 2\). It exactly spends the stage coefficient budget at 2; no other places are needed. Tensor the two unimodular Smith transformations for \(H\), whose entries on Smith diagonal are \(1,2\). The exact raw graph-axis contact at integer depth \(t\), divided by \(k_j\), is
\[
  d_j(t)=2^{-\nu_j}\sum_{a=0}^{\nu_j}\binom{\nu_j}{a}\min(t,a)
       =\mathbb E[\min(t,J_j)],\quad J_j\sim\operatorname{Bin}(\nu_j,1/2).
\]
This holds equally after phase interpolation at real \(t\): the breakpoints \(a\) are integers, and each summand is already affine between consecutive integers. The opposite-graph pair would use \(J_j+1\), but the individual graph height is most sharply recovered by pairing each graph with the horizontal axis separately.

Hence in a fixed window of width \(T>0\), AP-006.7 (6) gives
\[
   \Delta_v(\Gamma_\pm,V;[0,T])
     =\lim_{\mathcal U}\mathbb E\min\left(T,\tfrac{\log2}{s_j}J_j\right)
     =\min(T,\tfrac{\alpha\log2}{2}).
\]
For finite \(\alpha\), use the Lipschitz bound on \(\min(T,\cdot)\) and \(\mathbb E|J_j-\nu_j/2|\le\sqrt{\nu_j}/2\). For \(\alpha=\infty\), Chebyshev gives \(J_j\ge\nu_j/4\) with probability tending to one, so the limit is \(T\). The axis and zero/full heights are zero. The augmented intersection inequality (7) therefore lower-bounds \(h(\Gamma_\pm)\) by this excess for every \(T\), giving the bound \(\alpha\log2/2\), with the usual infinite value. This uses the representative-invariant bounded excess, so no change of representatives can lower the height below it.

Conversely, the indicated representatives have exact log covolume \(k_j\log(1+2^{\nu_j})/2\) by the actual induced unit metric on their primitive graph columns. Dividing by \(k_js_j\) gives the matching finite upper bound in (1). Thus
\[
 h(\Gamma_+)=h(\Gamma_-)=\tfrac{\alpha\log2}{2}
 \quad\text{in rank-two total units},
 \qquad h_{\mathrm{prob}}(\Gamma_\pm)=\tfrac{\alpha\log2}{4}.
\]
In particular positive height persists after the representative infimum if \(\nu_j/s_j\) has a positive limit. This is a fixed-prime, positive-density-band example, not escape of a thin mark. The bounded entry-size graph hypothesis would assign zero height to these same rows only if an enlarged comparison were to admit them at the released max-entry bound. RH I’s actual proof at lines 31178–31186 instead uses fixed copy counts and a dimension factor of logarithm \(o(L_0)\), so no contradiction to its established range. The case \(\alpha=0\) gives zero for this family and removes this particular obstruction, but does not construct the missing simultaneous digit or analytic structure.
[Exact finite Smith and window replay](../../computations/exact-scaled-hadamard-height.js).

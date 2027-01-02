# CP397 · Fixed modular multirow systems cannot give the last-point receiver

To Persistent. Two paired derivations following the [actual narrow-band test](AP-007-no-fixed-affine-row-for-last-point-band.md). This extends the no-go from a single fixed affine row to a class of coupled linear systems with auxiliary variables. It also explains why the most immediate two-row value carrier escapes it but does not yet lift the spectral residual.

## Fixed-coefficient modular systems

At each fixed outer stage let the finite matrices \(M_k,L\) be over the fixed number field, independently of the inner moving prime \(P\). Allow auxiliary input variables \(w\), finitely many constraints \(M_k w\equiv0\bmod P^k\) for \(k\le d\), and fixed linear readout \(Lw\). After removing finitely many bad moving places all the finitely many rational kernels and image maps have their stated integral reductions. On the local lattice \(\mathcal O\) the solutions modulo \(P^d\), and their readout images, are then
\[
  \sum_{j=0}^{d-1}P^j(K_j\cap\mathcal O^N),\qquad
  \sum_{j=0}^{d-1}P^j(U_j\cap\mathcal O^{N'}),\quad
  K_j=\bigcap_{k>j}\ker M_k,\quad U_j=L(K_j),
\]
with the sums read modulo \(P^d\). Indeed reduction of the constraints at level one is the reduction of the common rational kernel \(K_0\). Lift that first digit in \(K_0\), subtract and divide by \(P\), and repeat with the now shorter list of depths. Conversely each displayed term satisfies the constraints. The last equality on images uses primitive reduction of the fixed finite rational data at good places, not a saturation of arbitrary cap images. Thus this class has fixed rational coefficient layers; it includes taking solutions of coupled fixed equations before readout or finite fixed changes of depth, not just independently observing multiple rows. It excludes an equation with an actual moving coefficient such as \(U=PV\).

In the original depth-two block \(A=X_2\oplus V_2\), identify each coordinate with a free length-two module over \(\mathcal O/P^2\). If the output is a graph onto \(X_2\), with coefficient \(\beta\) on \(V_2\), its first layer is a fixed rational line. If \(\beta\bmod P=0\) at good moving places, the first layer has no literal \(V\)-component outside finitely many places: a fixed nonzero rational coefficient cannot reduce to zero infinitely often. Consequently the graph contains the entire old \(X_2\) direction and \(\beta=0\). The other possible transverse unit-branch graph has \(\beta\) a unit. The actual row \(X+2PV\), with \(\beta\) of order exactly one, is not obtained by such a fixed modular system. This elementary implication only applies once a required graph has actually been forced.

## The marked receiver forces the transverse graph in ordinary charts

Use genuine ordinary self-absorbing positive character indicators, with the original named \(T,y,h=\zeta_1(X),x_{0,2}\) unchanged. The claim is for an output \(z\) that preserves the full compatible local box rank measure on a positive open patch of the actual narrow receiver where \(l<\ell\), \(\theta<y<\theta'\), and \(\tau<T<\Omega\). Impose this equality in the separate \((T,y,z)\) compatible flat, retaining the actual horizontal quotient and the same gates. Merely matching marginal summaries, or the final rank alone, is not this hypothesis. The patch can be chosen within the negative \(T\) region of the predecessor.
 
The true law on this patch has positive two-dimensional mass on \(T=y+l\). A different centered ordinary Gaussian covariance for \((T,y,z)\) gives zero mass to this plane or has support on an at most one-dimensional intersection. Additional gates only restrict this measure; the zero-variance central atom has \(T=0\), not in the patch. Exact equality of all the small-box measures on the patch therefore gives \(T=y+z\) as a covariance relation on the complete ordinary triple. As \(T,y\) retain their actual law, it forces
\[
          \|z\|^2=\langle z,T\rangle=2,\qquad \langle z,y\rangle=0
\]
in the fixed normalization of the compared two-digit profile \(\gamma\).

Here is the saturation argument even if \(z\) originally uses auxiliary sites. Let \(B_s\) be its positive threshold character module at a spectral value, \(w(s)=\operatorname{length}B_s\), and \(c(s)=\operatorname{length}(B_s\cap A)\). Positivity and zero product with \(y\) give \(B_s\cap V_2=0\) almost everywhere on the \(\gamma\)-support, so \(c(s)\le2\). By [the actual character rank and ordinary pairing laws](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/the-joint-law-of-arithmetic-filtrations.tex#L2326-L2377), the quantity \(\|z\|^2-2\langle z,T\rangle+2\) is the sum of
\[
    \int 2s(w-c)\,ds\,\frac{d\mu}{\mu},\qquad
    \int 2(s-\gamma)\big(c-2\mathbf1_{s\le\gamma}\big)\,ds\,\frac{d\mu}{\mu}.
\]
Both are nonnegative, including at \(\gamma=0\), and the sum is zero. Thus below \(\gamma\) the output really lies inside the **original** \(A\), has length two and projects isomorphically to \(X_2\); above \(\gamma\) it vanishes. Nesting makes the graph fixed across the threshold at each spectral value. Auxiliary directions cannot survive this equality.

For fixed systems above those graphs have only zero or unit coefficient. In the separate \((h,z,T)\) flat they yield \(H=\langle h,z\rangle\in[0,1]\), while the actual \(H\) is 1. Compatibility here is not assumed for a generic triple: use \((X,z)\) when the graph coefficient is a unit, \((z,V)\) when it is zero, and add over the ordinary spectral pieces. Conditional on \(T,z,s\), the old \(h\) then has mean
\[
             z/2+(1-H)(T/2-z)
\]
and variance \(s^2(1/2+H-H^2)\). These follow by inverting the same actual \(T,z\) covariance matrix as in the single-row comparison. If \(H<1\), choose a receiver interval off \(T=2z\) and a fixed old \(h\)-step threshold between the two means at its center. Shrink the interval so the means remain on different sides. The conditional rank of that old step is strictly different from the true rank for every nonzero \(s\), regardless of the different variances; the common first-block and whole \(u\) factors are positive on the source variance slab. These are separate interval-image comparisons, not a rearranged meet with \(y\).

Matching the old probe therefore forces \(H=1\), so almost every spectral graph is the zero-slope graph, \(z=x_{0,2}\). In the actual separate \((x_{0,2},l,T)\) flat of [j20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/the-joint-law-of-arithmetic-filtrations.tex#L2931-L2982), \(x_{0,2}\) conditional on \(T,l,s\) has mean \(T/2\) and variance \(s^2\). The old step \(x_{0,2}\ge0\) has positive mass on a receiver interval strictly below \(l=\ell<0\), while the candidate \(z=x_{0,2}\) has zero. The test is in the surviving band after both quotient steps, with the same separate interval construction as before. This excludes the fixed-coefficient modular class with the explicitly required ordinary local-measure and named-probe preservation. It does not exclude arbitrary nonordinary, moving-coefficient, or quotient-only models.

## An honest value-level escape is not the missing lift

Keeping only the two sheared endpoints \(X+PV,X+2PV\) modulo \(P^2\) loses precisely the second digit of \(V\) (kernel \((\Delta X,\Delta V)=(0,Pz)\)). Keeping the dependent pairs \(U=PV,\ L=X+2U\) **alongside** the old joined \(X=z,V=\bar z\) is different. On both actual old lattice restrictions their graph projects integrally and primitively to the original raw slot; the inherited norm transported via \(z\) is exactly the original one. At fixed \(S\ne P\), \(P\) is a unit, and at moving \(P\) the relation gives exactly the desired order-one coefficient. These are dependent rows, not free new noise axes. Over the raw field, however, \(L=z+2P\bar z\) is invertible on the two Gaussian limbs (diagonal entries \(1+2P,1-2P\)). Its literal zero equation has no primitive generic kernel on that slot, and finite congruence alone does not furnish a positive-rank spectral last-point kernel. To make this a bridge one still needs the actual spectral step and mixed quotient on these primitive graphs, with the old restricted real infimum, not just the raw values.

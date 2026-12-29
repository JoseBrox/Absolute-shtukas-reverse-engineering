# Fair-coin normalization does not fix the named Gaussian step law

**G2850.** At the pinned Gaussian log-volume interface, there are two coherent choices with identical zero-profile data and with the same normalized variance on the same named fair coin, but with different normalized fourth moments on that coin. Thus even after normalization they are inequivalent under a rank-preserving map that respects the named steps. This compares choices satisfying the interface, not two outputs of the unchanged concrete Lean constructor.

## 1. Data and closure under mixing

Start with the exact source family at a fixed field \(K\), writing \(J\) for the real log volume and \(\Delta_{\mathfrak p}\) for its raw local outputs. Use the same names at every place. By [G2840](gaussian-profile-scale-slack.md), if \(999/1000\le r<1\), then precomposition on every label by \((x,\beta)\mapsto(rx,\beta)\) gives a second valid family \((J_r,\Delta^r_{\mathfrak p})\), with the original zero-profile values. Define, with the **same** \(0<\lambda<1\) at all places,
\[
J_*=(1-\lambda)J+\lambda J_r,\qquad
\Delta^*_{\mathfrak p}=(1-\lambda)\Delta_{\mathfrak p}+\lambda\Delta^r_{\mathfrak p}.
\]
All pointwise equalities and inequalities defining the interface are affine in the outputs: this includes the sandwich and order bounds, the sum-of-local-defects bounds, and the two Gaussian tail tests. Convexity, invariance, and positive homogeneity are also preserved. In particular this is a coherent alternative choice at the interface, not a choice of unrelated local ranks. The underlying rank modules for \(J,J_r,J_*\) need not be identified.

## 2. At depth one, the step dimension is affine

Let \(p=(x,-b)\) for any named profile \(x\) and threshold \(b\in\mathbb R\). For any of the three admissible log volumes \(H\), write \(P_H(q,a)=\operatorname{pairLogVolume}_H(q,a)\). At finite scaling \(t>0\), the depth-one layer is \(o\wedge(U_H(tp)\vee\pi o)\). Its valuation is exactly
\[
v_H(\operatorname{layer}_H(tp,1))=P_H(tp,-1)-P_H(tp,0).
\]
Indeed, modularity computes the valuation of the meet as the sum of the two valuations minus the valuation of the join; \(v(o)=0\), and \(\pi o\le o\). The two remaining joins are those represented by the two paired log volumes. This is the source's depth-one instance of the layer valuation identity, not an analogy with the probabilities of a Gaussian random variable.

For fixed \(t,p\) the displayed scalar is affine in \(H\). As \(t\to\infty\) the layer converges by the source step-lattice construction; valuation is continuous and its limiting value is \(S_H(x,b)-1\), where \(S_H(x,b)\) is the dimension of the threshold step in the definable model. Consequently
\[
S_{J_*}(x,b)=(1-\lambda)S_J(x,b)+\lambda S_{J_r}(x,b)
\]
for every real \(b\), including thresholds carrying atoms. This passage compares limits of scalar valuations in three spaces. It does not assert that any of the spaces or completions is a product.

Likewise \(S_{J_r}(x,b)=S_J(x,b/r)\): the finite-layer scalar for \(J_r\) at \(t(x,-b)\) is the one for \(J\) at \(rt(x,-b/r)\), with the zero-profile second-column shifts unchanged. Let \(rt\) tend to infinity. Thus the law of the named filtration under the mix is the mixture of the original scalar law and its \(r\)-dilate.

## 3. The normalized fourth moment detects the mix

The threshold dimensions are left-continuous survival probabilities, with exponential bounds in both tails, as follows from the source filtration and tail lemmas. They define a real probability law whose moments exist in degrees two and four. Equivalently, if \(\operatorname{tail}_H(b)\) is \(S_H(x,b)\) for \(b>0\) and \(1-S_H(x,b)\) otherwise, the even absolute moments are \(k\int_{\mathbb R}|b|^{k-1}\operatorname{tail}_H(b)\,db\) for \(k=2,4\). Endpoint conventions at jumps do not affect those integrals. The source norm squared is the \(k=2\) expression.

Take \(x\) to be the **same named fair coin** as in the source normalization. Its baseline second moment \(M_2\) is positive by the source variance lower bound (the coin's nominal variance is \(\log 2\)); hence its fourth moment \(M_4\) is also positive. Let \(s_k=(1-\lambda)+\lambda r^k\). The mixed raw moments are \(s_kM_k\). The source normalizing factors are \(c_J=\sqrt{\log 2/M_2}\) and \(c_*=c_J/\sqrt{s_2}\). Filtration homogeneity means these multiply the random-variable values, so both normalized second moments equal \(\log 2\), but
\[
\frac{M^{\mathrm{norm}}_{4,*}}{M^{\mathrm{norm}}_{4,J}}
=\frac{s_4}{s_2^2}
=1+\frac{\lambda(1-\lambda)(1-r^2)^2}{s_2^2}>1.
\]
For \(r=999/1000,\lambda=1/2\), the exact excess ratio is \(3996001/3992007996001\). The absolute fourth-moment increase is at least \((\log 2)^2\) times this excess by \(E(X^4)\ge(E(X^2))^2\) on the normalized baseline. In particular there is at least one normalized threshold of the same named coin at which the dimensions differ. A single global scalar change cannot account for this difference: it would have to preserve the positive second moment and so be the identity among positive scalars.

## 4. Scope

This isolates a genuine **normalized marked** ambiguity of the axioms, unlike the pure rescaling in G2840, which normalization cancels. It does not identify a privileged set of profile laws or distinguish the completed lattices after forgetting the named profiles. The [concrete rank construction](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Main.lean#L134-L156) evaluates one common admissible mean on its original global and local slope functions. If two choices already arise from admissible means on those same functions, mixing the means represents their mixture. But we have not shown that the profile-rescaled choice, or its mixture here, admits that representation. It does not transfer a step to any original CP397 profile, supply a common inherited metric, change a native cap image, or prove a mesh-uniform prime bound. No claim is made that the nominal profiles have exact Gaussian laws. The formulas use the Lean source's definitions and theorems; this new argument is not itself a Lean build.

## Source pins

- [Log-volume interface and paired log volume](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/LogVolume/Basic.lean#L65-L71), [homogeneity and tests](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/LogVolume/Basic.lean#L125-L159), and [local family constraints](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/ProductFormula/Defs.lean#L119-L158).
- [Finite layers](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/Steps.lean#L60-L80), [layer valuation in paired form](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/Steps.lean#L266-L276), [step limit](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/Steps.lean#L110-L129), [ray dimension](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/GenericFibre.lean#L35-L53), and [the same dimension in definable closure](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/OfLogVolume.lean#L68-L75).
- [Two-sided exponential tails, continuity and homogeneity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/OfLogVolume.lean#L79-L134), [norm as a second-moment integral](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/ValuedLattice/RealFiltration/Metric.lean#L220-L230), and [fair-coin normalization](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/OfLogVolume.lean#L190-L235).

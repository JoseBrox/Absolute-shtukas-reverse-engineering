# Small held-metric error and a large total determinant loss

**Absolute Shtukas · Original CHAIN45 product quotient.** Proof by the Astra 6.2 Ultra score-projection worker, independently verified. This is a fixed family of literal coordinate deletion masks, not a row-covariance theorem for AP34a.

The [one-word trim][one] gives relative sign instability but negligible determinant loss. Here a small family of deleted original words gives a sharper distinction: the two held chart metrics converge in operator norm and their exact raw cap diagrams and old tensor probes still agree, but the **total unnormalized joint log determinant loss** can grow without bound. The per-rank loss still tends to zero.

## The physical deletion and actual raw comparison

Use the original seven-coordinate held overlap with prefix \(v_0=2w_0,v_1=2w_1\) and named marks \(a,b,c,x,d\); write \(A=\langle a,c,d\rangle\), \(B=\langle b,x,d\rangle\) after the real prefix quotient. In length \(n=u+v+t\), with \(u,v\ge1\), delete all of the literal physical words
\[
 b^{\otimes u}\otimes c^{\otimes v}\otimes w,\qquad
 w\in\{b,c\}^{t}.
\]
There are \(2^t\) erased axes, a fraction \(2^t/7^n\) of the physical coordinate stock in this test. Project the actual old relation and both charts by the same coordinate map.

As in the one-word test, use the primitive free quotient on \(a,b,c,x,d\) only for detecting coefficients. Each erased word has a distinct coefficient row there, and every such row vanishes on the actual doubled tensor prefix and on both pure chart powers: the fixed beginning contains both \(b\) and \(c\), which never occur together in either chart basis. Thus the deleted coordinate submodule meets the actual chart sum only in zero over every \(\mathbb Z/p^h\). The raw prefix, both chart images, their sum and intersections, and all their quotient reductions are carried by the literal projection. No saturation replaces the raw prefix. Every deleted word is also annihilated by any tensor detector with one old probe or stable covector in a slot, since both \(b,c\) are the original probe-silent units.

Let \(q_b,q_c\) denote their real classes in the original one-factor prefix quotient \(H\), and set \(U=\langle q_b,q_c\rangle\). After re-forming the projected quotient, the actual lost real subspace is
\[
 \mathcal L=q_b^{\otimes u}\otimes q_c^{\otimes v}\otimes U^{\otimes t}.
\]
Indeed the surviving real quotient is the orthogonal complement of the projected images of the erased raw axes inside the old quotient. Those images are the displayed independent tensors. The joint old Gram loses the positive semidefinite form of the orthogonal projection onto \(\mathcal L\).

## Exact separate losses, and the total joint determinant

Write \(A_0=\langle a,c\rangle\), \(B_0=\langle b,x\rangle\) in the real quotient. The common mark \(d\) is orthogonal to the lost space; the changes below take place only in \(A_0^{\otimes n}+B_0^{\otimes n}\). The original one-slot Gram gives
\[
  \pi_Aq_b=-q_c/2,\qquad
  \pi_Bq_c=(q_x-2q_b)/4 .
\]
Thus the squared projection ratios of \(q_b\) to \(A\) and \(q_c\) to \(B\) are \(1/5\) and \(1/2\), respectively. The squared singular values of projection from \(U\) into \(A\) are \((1,0)\), since \(q_c\in A\) and \(q_b+q_c/2\perp A\). Into \(B\) they are \((1,3/8)\): \(q_b\in B\), and \(q_c+(2/5)q_b\), perpendicular to \(q_b\), has squared norm \(2/5\) and \(B\)-projection squared norm \(3/20\).

Consequently the separate held loss operators have the following exact largest eigenvalues and traces (relative to their respective old inner products):
\[
\begin{array}{c|cc}
 &\text{operator norm}&\text{trace}\\ \hline
 A^{\otimes n}&5^{-u}&5^{-u}\\
 B^{\otimes n}&2^{-v}&2^{-v}(11/8)^t .
\end{array}
\]
For the joint old metric, let \(\kappa<1\) be the largest principal cosine between the fixed transverse two-planes \(A_0,B_0\). The actual one-slot Gram gives \(\kappa^2=(17+\sqrt{193})/48\): the two squared overlaps have sum \(17/24\) and product \(1/24\). The tensor cosine is \(\kappa^n\). Hence the addition map from the orthogonal external sum of their powers has squared singular values between \(1-\kappa^n\) and \(1+\kappa^n\). Comparing the loss form through this addition map proves that its joint trace lies between the sum of the two traces divided by \(1+\kappa^n\) and by \(1-\kappa^n\). Its operator norm is at most \((5^{-u}+2^{-v})/(1-\kappa^n)\): on the external sum use the triangle inequality and then Cauchy–Schwarz for the two projected vectors. Other sectors with a \(d\)-factor are unaffected.

The lost subspace and the actual joint loss both have rank \(2^t\): projection from the lost subspace to the \(B\)-power is injective, since both \(U\)-to-\(B\) singular values and all anchor factors are nonzero. The \(B\)-term in the loss on the lost subspace has eigenvalues \(2^{-v}(3/8)^j\) with multiplicity \(\binom tj\); the \(A\)-term has rank one with eigenvalue \(5^{-u}\). The joint loss spectrum lies between this sum multiplied by \((1+\kappa^n)^{-1}\) and by \((1-\kappa^n)^{-1}\) in quadratic-form order on the lost subspace, again by the addition-map Gram. This gives the native eigenvalue tail up to one rank-one addition and those explicit factors.

Let \(G_{\rm old},G_{\rm retained}\) denote the two Gram matrices on the same joint quotient marks. As \(u,v\to\infty\), the loss eigenvalues are uniformly \(o(1)\). Summing the inequalities \(\lambda\le-\log(1-\lambda)\le\lambda/(1-\|\text{loss}\|)\) gives the sharp asymptotic
\[
 \log\frac{\det G_{\rm old}}{\det G_{\rm retained}}
   \ \sim\ 5^{-u}+2^{-v}(11/8)^t .
\]
In this regime, stability of the **total** log determinant is equivalent to \(v-t\log_2(11/8)\to+\infty\). For \(u=v=k,t=3k\) the leading second term is \((1331/1024)^k\) and diverges, while both individual held operator errors and the deleted fraction tend to zero. For \(u=v=k,t=2k\) it is \((121/128)^k\), and the determinant is stable. The loss divided by \(2^t\) still tends to zero when both operator errors vanish. The divergent joint loss does not evade the separate (B)-chart determinant, whose trace already diverges; the effect is invisible to the separate operator-norm tests, not to the separate total log determinants. For the actual covolume (rather than the squared Gram determinant) the displayed logarithm is divided by two. No claim concerns a determinant normalized per large ambient rank, preservation of every other marked datum, or a common metric on arbitrary native charts.

The reciprocal exact replay used the literal active Gram blocks and deleted-coordinate Gram, computing nine determinant examples through tensor power five and checking the raw dual coefficients on every erased coordinate in those examples. No step of the general asymptotic argument is inferred from those finite tests.

[one]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/db2d4d5a138423ff50b63498faaa5965a60df06f/research/foundations-rebuild/audits/one-deleted-word-can-reverse-a-mixed-cross.md

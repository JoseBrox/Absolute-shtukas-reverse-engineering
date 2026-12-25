# AP27ER. Physical strip leakage and a native captured-line test for the EO endpoint

On the exact original fixed-terminal EM carrier, the same-form endpoint shape factor of EO is determined by the visibility of successive neutral directions in the actual earlier strips. Its logarithmic loss controls an explicit ordered Hilbert--Schmidt leakage, and there is a sufficient upper bound using a cumulative visibility measurement and a single physical pinching energy, with a separate soft version for small singular values. A genuine ordinary anchor-neutral source on one held total/residual cell gives a nontrivial captured-line benchmark on nested original W refinements. A diffuse compatible score realization cannot keep that line's shape factor uniformly positive. No such common physical realization, actual full-image visibility bound, or favorable numerical \(\gamma\) is established.

## 1. The actual endpoint and the only real orthogonality used

Use the exact original EM companion §§1–4 fixed-terminal negative two-slot chain, with its one common terminal \(T=P(e)\cap Q(f)\), true \(K_m\) contrast in slot 2, actual \(D_1\) window \(U\) and fixed \(D_2\), actual right fillers and unchanged entire exterior. Use its first carrier head \(A=A_1\) and full earlier head \(H\); the actual missed right endpoint is \(B=H\setminus A\), and its successive new strips \(Z_i\) partition \(B\) in the genuine earlier \(P/R\) frame. This is EO primary (8)–(10) with the actual first anchor of the EM companion. Let \(F_D=\Pi_D|_T\) for the actual read to an earlier band \(D\), and \(K_A=\ker F_A\) on the **ordinary** source, not a freshly solved residue kernel. The endpoint image is
\[
                               X=F_B K_A .
\tag{1}
\]
It is the same image on the same held product, not an array of independent strip images. In particular ignored left factors may be appended by the primitive-factor rule, as in EM; they are not an additional source of rank in the right image. Its ordinary nonzero rank has a genuine input: EM companion's \(I^\circ\subset T\) is the original ordinary primitive source with the first-anchor neck killed and an actual positive first-3 \(J\)-read in \(J\subset B\). That read is already in \(F_B I^\circ\), before appending the disjoint left factor. We use this source, not a geometric intersection deduced from positive marginal projection.

For the conditional real calculation in §§2–3, suppose **one** faithful finite W realization supplies the actual source and endpoint maps in (1), with a single inherited physical form on the endpoint and with its genuine earlier strips orthogonal there, as required for EO's shape factor. All orthogonal projections in this calculation are in that same form. In particular \(P_X\) is the Hilbert projector to the genuine right image of (1). It is not a physical diagonal projector and is not presumed to commute with any score cut. Write \(P_i\) for the true orthogonal earlier strip projections on \(B\) in this supplied form; the orthogonality of those strips is a separate hypothesis, not a consequence of supplying a model. No terminal and earlier complements are orthogonalized together. This reads EO's one physical endpoint map in a form that is not reselected for smaller strips. No such finite simultaneously faithful W form follows from the original signed rank table, EK, or the real computations below.

For orientation, if \(F=F_B|_{K_A\ominus K_H}\) is the actual EO neutral endpoint map, then the actual endpoint projector used here is \(P_X=F(F^*F)^{-1}F^*\) on its actual image (with zero projector if that domain is zero). The input adjoints in this formula are in the same given representation. Equivalently one can compute \(P_X\) from a spanning matrix of the actual endpoint image in the given endpoint form, not from separately chosen or normalized strip images. Thus every trace below factors through that original measured endpoint, and the strip projectors are determined by the original earlier flags; there is no invented off-diagonal matrix standing for a W mark.

## 2. Exact ordered leakage and a sufficient physical pinching estimate

Index the ordered true new strips by \(i=1,\ldots,n\), starting just after \(A\). Let \(B_{\le i}=Z_1\sqcup\cdots\sqcup Z_i\), and in the endpoint subspace \(X\) define
\[
 L_i=\ker(P_{\le i}|_X),\qquad W_i=L_{i-1}\ominus L_i,\qquad
           L_0=X,\quad L_n=0,\quad Y_i=P_i L_{i-1}.
\tag{2}
\]
This \(L_i\) is an endpoint-space kernel in the supplied form, not the terminal \(K_{U_i}\). It consists exactly of the read of the **actual** terminal sources silent on the anchor and on the corresponding earlier prefix: any \(x\in X\) has a preimage in \(K_A\), and the additional zero equations on \(B_{\le i}\) are precisely the missing old prefix equations. Thus \(Y_i=F_{Z_i}(K_{A\cup B_{\le i-1}})\) in this faithful real model. In particular the \(Y_i\)'s are EO's **effective** strip images, not projections of an entire incompatible family or even all \(P_iX\). This observation is also true at the level of the actual ordinary reads; it does not identify a real orthogonal kernel with a directly fresh reduction.

Write \(X^{\triangle}=\bigoplus_i Y_i\), as in EO's endpoint shape, and let \(\sigma_{ij}>0\) be the singular values of \(P_i|_{W_i}:W_i\to Y_i\). This is an isomorphism by (2), and every \(\sigma_{ij}\le1\). Relative to the genuine Hilbert norm on \(X=\bigoplus W_i\) and the true strip product on \(X^{\triangle}\), the map \(P_{X^{\triangle}}|_X\) is triangular, with diagonal \(P_i|_{W_i}\). For a later \(W_j,\ j>i\), the \(i\)-th strip read is zero by its actual prior-prefix kernel condition. Therefore the exact EO shape factor is
\[
                       \gamma=\prod_{i,j}\sigma_{ij}.
\tag{3}
\]
It is a real Jacobian in these two inherited volumes. Empty \(X\) gives \(\gamma=1\); a zero-dimensional pivot is omitted.

Let
\[
 \begin{split}
 \mathcal L &=
   \sum_i {\rm tr}\big(P_i(P_X-P_{L_{i-1}})\big),\\
 \mathcal D &=
    \sum_{j<i}\|P_iP_XP_j\|_{\rm HS}^2
       =\frac14\sum_i\|[P_i,P_X]\|_{\rm HS}^2 .
 \end{split}                                                     \tag{4}
\]
These are measured in the same earlier count, using full \(P_X\), not independently normalized \(Y_i\) spaces. The first is ordered leakage: on strip \(i\) it counts the portion already exposed by past reads that still has energy there. The second is the physical pinching energy of the endpoint projector. Its commutator identity uses genuine orthogonal \(P_i\)'s summing to the identity on \(B\): for a fixed \(i\), the two off-diagonal rectangles of the commutator give twice the sum of the \(i,j\) block squares for \(j\ne i\).

There is an exact leakage identity and a one-sided unconditional comparison in the supplied model:
\[
   \mathcal L=\sum_{i,j}(1-\sigma_{ij}^2),\qquad
                   \mathcal D\le\mathcal L\le -2\log\gamma .       \tag{5}
\]
Indeed \(P_iP_{L_i}=0\) because \(L_i\) is the actual kernel of the prefix read. Hence \({\rm tr}(P_iP_{L_{i-1}})=\|P_iP_{W_i}\|_{\rm HS}^2\). Sum \({\rm tr}(P_iP_X)\) over the disjoint strips to obtain \(\dim X\), which is the sum of \(\dim W_i\). The right inequality in (5) follows from \(-\log\lambda\ge1-\lambda\) for \(\lambda=\sigma_{ij}^2\).

For the left inequality, let \(C_{<i}=P_XP_{<i}P_X|_X\), the **actual** cumulative score compression, and view its extension by zero to the whole endpoint as needed. Its support projector is \(P_X-P_{L_{i-1}}\); the spectrum on its support is in \((0,1]\). Thus \(C_{<i}\preceq P_X-P_{L_{i-1}}\). Moreover
\[
       \sum_i{\rm tr}(P_i C_{<i})
                   =\sum_{j<i}\|P_iP_XP_j\|_{\rm HS}^2 .
\]
This proves (5). In particular zero measured pinching energy means genuine strip stability of this physical \(X\); the pivot spaces are then the strip summands of \(X\) and \(\gamma=1\). Conversely \(\gamma=1\) forces \(\mathcal L=\mathcal D=0\). A nonzero measured \(\mathcal D\) yields an actual strict real shape loss on this packet. A small off-diagonal energy alone, however, has no asserted upper control: a first-exposed direction can have extremely low visibility on its first positive strip.

A first sufficient quantitative test dispenses with a singular gap when the **total ordered leakage** is small. If \(\mathcal L<1\), then
\[
                     \gamma^2\ \ge\ 1-\mathcal L .
\tag{6}
\]
Indeed \(\gamma^2=\prod_{i,j}(1-(1-\sigma_{ij}^2))\ge1-\sum_{i,j}(1-\sigma_{ij}^2)\), by the elementary product inequality for factors in \([0,1]\). Thus \(\mathcal L\le\ell_0<1\) uniformly on the actual refined diagrams suffices for a uniform \(\gamma\), without imposing a separate pivot lower bound. This is a condition on an actual common endpoint projector and past exposure kernels. In particular a bound for the **normalized** trace alone is not the hypothesis of (6); the absolute leakage must be small for that estimate.

A second sufficient test uses two independent measured physical quantities. Suppose all the nonzero singular values of the genuine cumulative restrictions \(P_{\le i}|_X\) are at least \(a\in(0,1)\) for the tested cuts. A zero cumulative image makes this condition vacuous at that cut. Then \(C_{<i}\succeq a^2(P_X-P_{L_{i-1}})\) on its support, giving \(\mathcal L\le a^{-2}\mathcal D\). Also each \(v\in W_i\) is perpendicular to \(L_i\) and has zero preceding reads, so \(\|P_i v\|=\|P_{\le i}v\|\ge a\|v\|\); therefore each \(\sigma_{ij}\ge a\). On \([a^2,1]\), convexity of \(-\log\) gives the upper secant bound \(-\log\lambda\le c(a)(1-\lambda)\) where \(c(a)=-\log(a^2)/(1-a^2)\). It follows that
\[
             \frac12\mathcal D\ \le -\log\gamma
                   \ \le\ \frac{c(a)}{2a^2}\mathcal D .           \tag{7}
\]
For \(a=1\) all pivots equal one and the comparison is zero. Thus a uniform cumulative visibility and a bound on the physical pinching energy control the whole endpoint shape uniformly, not once per added reading. These quantities are different from asserting a bound on \(\gamma\) or prescribing independently counted \(Y_i\)'s. In a finite rational supplied form (4) and the spectral support inequalities for the genuine \(C_i\) give direct matrix tests for these sufficient inputs. This says what must be measured, not that those inequalities hold in W.

There is a soft version even without a hard cumulative gap. Define \(\mathcal E_a=\sum_i{\rm tr}\big(P_i\,1_{(0,a^2)}(C_{<i})\big)\), extending each projector by zero off \(X\). The same proof gives
\[
 \mathcal D\le\mathcal L\le a^{-2}\mathcal D+\mathcal E_a .
\tag{8}
\]
For pivot threshold \(b\in(0,1)\) use the exact scalar estimate
\[
 -\log(\sigma^2)\le c(b)(1-\sigma^2)
               +1_{\{\sigma^2<b^2\}}\log\!\frac{b^2}{\sigma^2}.
\]
It follows from the secant on \([b^2,1]\), and on the complementary interval by \(1-\sigma^2>1-b^2\). In particular the actual **capped** pivot log-price satisfies
\[
 \frac12\sum_{i,j}\min\bigl\{-\log(\sigma_{ij}^2),\ -\log(b^2)\bigr\}
                \le \frac{c(b)}2\,(a^{-2}\mathcal D+\mathcal E_a).
\tag{9}
\]
The uncapped counterpart adds the displayed small-pivot logarithmic tail divided by two. This isolates genuinely small exposure eigenvalues and small local pivots: dropping that tail could not certify an uncapped volume or the worst singular value.

There is also a converse **in the same form**. A lower bound for \(\gamma\) forces the genuine cumulative visibility, not only visibility of the individual pivots. For a fixed prefix, the leading block of the actual triangular map \(P_{X^{\triangle}}|_X\) is the map from \(\bigoplus_{j\le i}W_j=L_i^\perp\) inside \(X\) to \(\bigoplus_{j\le i}Y_j\). It is a square contraction. Its absolute determinant is \(\prod_{j\le i,k}\sigma_{jk}\ge\gamma\), because the omitted factors in (3) are at most one. A square contraction has least singular value at least its absolute determinant, as all the other singular values are at most one. Since projection to this leading \(Y\)-sum only further restricts the true earlier cumulative read, for all \(v\in L_i^\perp\),
\[
                       \|P_{\le i}v\|\ \ge\ \gamma\,\|v\| .
\]
An empty prefix is vacuous. Together with (5) and (7), this proves an exact uniform-shape criterion: over any collection of the stipulated same-form comparisons, **uniformly positive** \(\gamma\) is equivalent to **bounded unnormalized** pinching energy and **uniformly positive** cumulative visibility. Necessity follows from the displayed inequality and \(\mathcal D\le-2\log\gamma\), sufficiency from (7). It is not a statement that bounded pinching alone controls visibility or that the native rank data certify either measurement. No equality of general compatible-local dimensions or a rank-to-norm argument enters (6)–(9) or this converse.

There is an actual physical simplification available before making these measurements. The original common \(D_1\) and the fixed right exterior residual cells are genuine grade projections preserving \(T,K_A\) and commuting with the earlier reads into \(B\). For \(D_1\) this is AP20f and the one-frame rule in **both** original frames, separately; the residual is a cut on the disjoint fixed right exterior, with the same conditional thresholds on each cell as in EM. Consequently \(X\) splits over any finite set of these genuine grades (ordinary and as the corresponding image on actual reductions). On the ordinary space use \(P_{\rm cell} F_B=F_B P_{\rm cell}\) and \(P_{\rm cell}K_A\subset K_A\); no claim is made for unrelated mixed-frame projections. If the **supplied** endpoint form splits those same total/exterior grades orthogonally as well, \(P_X\), the cumulative exposure kernels and the earlier-strip maps are block diagonal there. Thus the traces and pinching energy add over the actual physical cells, and the coarea factors multiply there in their inherited volumes. If the form does not make those grades orthogonal there is no Hilbert trace/product assertion across them, although the original arithmetic splitting remains. This supplies a native way to localize the correct measured operator, rather than assigning new metrics on each cell.

## 3. A captured neutral line on actual dyadic W refinements

Here is a native finite benchmark for the *same* original source and output, without postulating an endpoint Gram. In the exact EM companion family the first anchor and the full \(H\) are independent of \(m\). Its earlier right endpoint \(B=(\omega_1+\theta,\omega_m+\theta]\) is likewise unchanged. On the genuine held product let
\[
                      s=\ell-\theta
\]
on the **earlier** first-slot frame together with the actual right residual score \(\theta\) on the disjoint exterior. The two cuts of any \(s\)-strip are genuine conditional earlier cuts on this product. Their laws use just the earlier signed contrast in its own frame, the common total and the actual exterior; this is not a simultaneous scalar across earlier and terminal frames. Take \(m_k=2^k+1\) in EM companion (1)–(4). The right endpoints at \(\omega_i=L_*+\delta+(r-\delta)\,(i-1)/2^k\) give the nested half-open dyadic partitions of the **very same** conditional \(s\)-interval \((L_*+\delta,R_*]\). The lower reading endpoints also refine by the same dyadic list \(\lambda_i=L_*+\frac{\delta}{4}(i-1)/2^k\). Hence these are subsets of the genuine compensated reading family, using their actual roots and bridge edges, not arbitrary synthetic pixel partitions. All \(m_k\) have exactly the unchanged anchor, full endpoints, first and second totals and overall exterior; the bridge edge differences from one path size to another do not change these conditional geometric right strips.

Use the actual fixed ordinary primitive neutral source \(I^\circ\) of EM companion §4. Its positive first-3 \(J\)-image lies in \(B\). If desired first partition \(D_1\) and the actual exterior residual into finitely many genuine grade cells and choose **one** such cell \(\mathcal C\) where this original \(J\)-image has positive first-3 length \(\beta_{\mathcal C}\). Such a cell exists by the just described native splitting of this image (also \(J,I^\circ\) preserve these spectator/total grades); there is no transfer of data among independently chosen current totals. Work with the ordinary primitive part of the same \(I^\circ\) on this cell, and use \(\beta_{\mathcal C}>0\) in what follows. Taking the entire originally held grade is also allowed.

In each one of the true conditional \(s\)-strips of width \(\Delta_k=(r-\delta)/2^k\), the actual first-3 target capacity is at most \(\frac{2}{5\sigma}\Delta_k\,M_{\mathcal C}\), with \(M_{\mathcal C}\) the actual held population of this cell before the first-slot contrast. This is the earlier one-frame Gaussian density conditional on its disjoint exterior and independent of its own total, integrated over the **same** product. Choose one \(k_*\) so that this number is \(<\beta_{\mathcal C}/4\). Then the original neutral source has positive actual first-3 projection into at least five distinct strips of this partition. Otherwise the length of its entire earlier \(B\)-image, which is at least \(\beta_{\mathcal C}\), is at most the sum of the at most four nonzero strip image lengths, each smaller than \(\beta_{\mathcal C}/4\). The inequality is just injection of a submodule into the product of its projections in the actual disjoint earlier split, **not** an equality or a claimed lower bound for a common image from the sum of marginal ranks. Pick two of the positive strips separated by at least one other strip. Their read kernels on the **same** first-3 reduction of the ordinary kept neutral source are two proper linear subspaces. Their union is not that whole space, so there is one class with both reads nonzero. Lift that class from the already ordinary primitive source on the same \(\mathcal C\). Denote its actual ordinary representative by \(z\), with \(x=H_B z=H z\); the last equality holds because \(z\) actually kills \(A\) before reduction. This is a single carrier for both nonzero reads, not a choice to glue two distinct D1-supported witnesses from separate tests.

Take the original full \(y=(-x,0,0)\) with the unchanged full exterior and left marks. The literal integral DJ tuple (EM companion (9) with \(p=w=0\)) from the same \(z\) gives it on the **full** family, hence on every dyadic path just specified, since the strongest endpoints and \(T\) are the same. In the faithful \(3\)-local native representative the two chosen reads of \(x\) survive first depth, and their carried paid reads survive at absolute depth 9. On the single captured coefficient line generated by \(z\), each of these nonzero first-3 reads detects exactly the ordinary scalar digit at all higher depths by the actual ambient multiplication shift: the unscaled cyclic length at depth \(j\) is \(j\) and the paid length at \(3^h\) is \(j=(h-1)_+\). These are selected marked lines, not positive normalized population claims about a single vector. The integral formulas preserve their literal marks upon reduction wherever the given ordinary representatives are carried; they do not supply one finite representative simultaneously in every prime's ambient, or identify any directly fresh mixed kernel with an ordinary one.

Suppose the one finite supplied earlier form faithfully carries this \(x\) and the two genuine populated strips at \(k_*\), with the corresponding earlier strip split orthogonal. On the captured line \(X_x=\mathbf R x\subset X\), denote its **own** shape factor by \(\gamma_x(k_*)\). Its first true nonzero strip \(Z_p\) is the only nonzero pivot in (2), so
\[
                   \gamma_x(k_*)^2
                         =\frac{\|P_p x\|^2}{\|x\|^2}<1 .       \tag{10}
\]
This gives a strict genuine finite marked control in any such supplied form, no recalibration or density inference from generic rank. If \(c_1,c_2\) are the two measured nonzero squared norms of the indicated disjoint original strips, then every faithful orthogonal refinement of this fixed coarse partition in the same form has \(\gamma_x^2\le1-\min(c_1,c_2)/\|x\|^2\), since the first refined cell lies in one parent and cannot contain both. In the more specific case of a supplied **primitive unit earlier word count** in the genuine earlier strip bases, a nonzero integral projection has squared length at least \(1\), giving the explicit relative bound \(1-1/\|x\|^2\). This last statement requires those actual measured inherited units and an integral faithful representative; it is not asserted from positive raw rank alone or by picking an orthonormal basis after transport. In particular no numerical \(\|x\|^2\) is supplied here. Formula (10) is **not** a bound for the full \(X\) of (1); that image may contain compensating directions that were absent on the fixed line.

## 4. What a diffuse realization would and would not imply

EO's finite measurement does not by itself realize infinitely many strictly positive scores in one finite coordinate stock. The following implication is only for one **common compatible Hilbert model** with a spectral resolution of the actual earlier conditional score \(s\) on the held product, extending all these strip maps, or for coherent finite models with the uniform local absolute continuity stated below. It asserts no such model exists. In the Hilbert formulation use the very same captured nonzero \(x\) and its finite vector measure \(\mu_x(E)=\|P_E x\|^2\) on the actual conditional \(s\)-interval. The first nonzero cell of each dyadic partition refines the first nonzero parent, since a zero parent projection kills all its children and the orthogonal children add. Formula (10) applies to each such finite partition of the captured line. The closures of these nested first cells shrink to the leftmost support point \(s_0\). The mass of the cells decreases to \(\mu_x(\{s_0\})\): if this point has positive mass its actual half-open cell is retained, and if it has no mass the bounding closed nested intervals have zero limiting mass. Therefore
\[
                    \lim_{k\to\infty}\gamma_x(k)^2
                              =\frac{\mu_x(\{s_0\})}{\|x\|^2}.
\tag{11}
\]
A uniform positive lower on this genuine captured line over these refinements needs a positive **leading** score atom. A diffuse vector distribution forces the line's factor to zero, despite the unchanged ordinary output and the original nonzero neutral witness. Neither the AP-006.14d scalar Gaussian law nor the actual normalized primitive strip ranks imply diffuseness of this **vector** measure in a real inherited Hilbert form.

A separate finite-dimensional captured subspace statement is useful. Suppose a fixed finite-dimensional nonzero \(Y\subset X\) is faithfully carried across these refinements in such a compatible Hilbert form and every vector of \(Y\) has diffuse physical score measure. In any fixed orthonormal basis of this one \(Y\),
\(\|P_i|_Y\|_{\rm op}^2\le\sum_\ell\|P_i e_\ell\|^2\), which tends uniformly to zero over the refining cells by the finitely many nonatomic finite measures. The first nonzero pivot of \(Y\) consequently has a singular value bounded by this vanishing operator norm (all other pivot factors are at most one), so \(\gamma_Y\to0\). This remains a statement about one captured subspace and its own effective packets; it does not infer a rate or a bound for the full neutral \(X\), which may have other directions and in a putative faithful sequence can grow in dimension. Equivalently for coherent finite comparisons of the same marked line it suffices to measure uniform absolute continuity of its normalized strip energies over the models:
\[
  \sup_{\text{models in the comparison}}\ 
      \sup_{|E|\le d}
           \frac{\|P_E x_{\rm model}\|^2}{\|x_{\rm model}\|^2}
                   \ \longrightarrow\ 0 \quad(d\downarrow0)
\]
for actual conditional score intervals of length at most \(d\) which are present in those comparisons. Then the first-positive-cell formula gives decay along the actual dyadic mesh of that sequence. This is an additional metric condition, not something obtainable just by shrinking cut widths in EK's native rank estimates. A single fixed finite coordinate stock has only finitely many positive score atoms and does not model arbitrarily many independent positive primitive strip coordinates of the native continuum; the hypotheses in (11) and the coherent limit are purposefully different from asserting an exact finite orthogonal realization of all refinements.

Thus (5)–(9) give genuine same-form measurable tests on the **full** EO anchor-neutral endpoint, whereas (10)–(11) give a controlled native captured benchmark with the unchanged original \(y\). They provide neither a positive numerical full-\(X\) angle bound nor an unconditional least-volume gap on all original word lifts. In particular an earlier count that happens to realize several finite strip measurements cannot be assumed to have uniform cumulative visibility, genuine score-vector diffuseness, or small measured pinching energy on finer strips; evaluating these on a faithfully supplied common form remains necessary.

**Exact inputs and replay.** EO primary `5621452c3cabe659c6a6a8e9420b2bf1cf159eed1626498a4b179894d2c0d40f` (8)–(10) gives the actual endpoint shape on a stipulated earlier form; its comparison with full complete words is kept separate. EM companion `b9874e118c6511f4e5243dab1d1afcbe2ac0f9f78a81179b3f4c97c564b93195` §§1–4 gives exact same-envelope endpoints, fixed \(\theta,U,I^\circ\), native positive first-anchor neutral read and literal ordinary witness. EM primary `36be6eb08c5c91bba136aa1e55b5857ac4721eed57457c6a24e98881fabcb87e` proves the unchanged ordinary/fresh paid assembly on actual cuts. EK main `e734f77d09c9ae5e29ffd3369d9802ea55d4405251b2ac06c5d8f94f070dc570` separates native mesh control from a supplied-form approximation; it gives no score-vector diffuseness. DC `d0b14dd558af8ad98862e7b5b202bf85f3eae1e8f27524791df3b478306ef420`, DJ `825baf617be33d9259696deca69f985e2df9bf0069474bcca5d047acbe0a13ba` (2)–(9),(13) and W original at `a15c06d1d6b1f96e61b7942ed9d9d34381403875` blob `4ec4ba21b29038f0eb9bf2f54962922378587d44` preserve the true residual, full equations and literal admissions. AP20f common physical total blob `4e3a1450c549de641dc56305fc4ec9fce6b3b314`, AP006.14d one-frame products blob `03ccf5a67d44ae66bdc75a904572817f1fc7fb6b`, AP007.5c primitive-factor rule blob `1903cc2375ca0fea2efdc84241d3d4edaa1455d5` in immutable `d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e`. The exact replay checks original dyadic interval guards and finite algebra of genuine-strip projector identities and the leading-prefix visibility bound, not a native spectrum, common physical form, or unproved strip localization.

## Navigation and verification

With one stipulated faithful earlier endpoint form, small **absolute** ordered leakage is sufficient on its own. More generally, uniform shape is equivalent to uniform cumulative visibility together with bounded **unnormalized** pinching energy. The native captured line is a separate fixed-output test; decay on successive dyadic cuts requires the stated diffuse or uniformly absolutely continuous real model and does not decide the shape of the full endpoint.

- [Companion: actual physical recoding and the localized endpoint debit](actual-recoding-and-the-localized-endpoint-shape-debit.md)
- [Exact replay instructions and expected output](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-w-endpoint-shape-and-physical-recoding/README.md)
- [Original W columns, left compensation and actual scores](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md#1-three-moving-original-marks-and-the-compensating-profiles)
- [Original signed two-bit paths and integral directions](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths)
- [Common split total on the same physical pair](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/the-overlap-of-different-pairings-of-the-same-bits.md#1-a-projector-on-a-different-pair)
- [Physical filtration transport and preservation of the split total](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/intrinsic-comparison/one-filtration-and-three-bit-changes.md#4-physical-flags-from-the-local-relations)
- [Signed physical frames and the one-frame reconstruction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#6-recovery-of-the-balanced-comparison)
- [Exact arithmetic rule for a disjoint primitive factor](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/primitive-products-at-every-depth.md#1-statement)

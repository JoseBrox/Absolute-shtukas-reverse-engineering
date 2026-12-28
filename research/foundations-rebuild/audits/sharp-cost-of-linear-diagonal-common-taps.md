# A scored loss for linear common taps containing the diagonal

**Absolute Shtukas · Equation-first foundations, AP‑007.34k boundary.** Proof by the Astra 6.2 Ultra native-bridge worker, checked independently by the exchange-audit worker and the maintainer. This is a scored obstruction for one subgroup construction, not a result about all ways to couple the frames.

Work with the actual four readings \(a,b,c,e=c+a\odot b\) on the full word space \(V=(\mathbf F_2^3)^n\), where \(\odot\) is coordinatewise multiplication; see [AP‑007.34k, §17][four]. Let the retained support \(S\le V\times V\) be a linear subgroup containing the full literal diagonal. A single shared output tap is a surjective linear map \(m:S\to\mathbf F_2^r\). For each \(f=a,b,c,e\) require literal recovery of \(m(x,y)\) from the pair \((f(x),f(y))\) on \(S\). The maps decoding that pair need not be linear. Then
\[
 r\le\lfloor n/2\rfloor ,
\]
and this bound is sharp. This is a whole-word bound and does not assume the subgroup or the decoder is a product over letters.

## The disjoint subcubes

On the diagonal, the two readings \(a\) and \(b\) vary independently over all strings; a function recoverable from either is constant there. Linearity makes that constant zero. Thus write
\[
 S=\{(x,x+v):x\in V,\ v\in W\},\qquad m(x,x+v)=m(0,v)
\]
for a fixed linear subspace \(W\le V\). Choose a linear section \(v(z)\in W\) with \(m(0,v(z))=z\), \(z\in\mathbf F_2^r\). The map \(z\mapsto a(v(z))\) is injective, since at \(x=0\) the \(a\)-pair must recover \(z\). 

Keep \(e(x)=0\) by choosing \(a(x),b(x)\) freely and setting \(c(x)=a(x)\odot b(x)\). For fixed \(z\), the possible values of \(e(x+v(z))\) make an exact affine subcube of cardinality \(2^{s(z)}\), where
\[
 s(z)=\bigl|\operatorname{supp}a(v(z))\cup\operatorname{supp}b(v(z))\bigr|.
\]
Indeed the varying part there is \(a(x)\odot b(v(z))+b(x)\odot a(v(z))\), independent across output coordinates; a coordinate varies exactly on the stated union. The \(e\)-pair must recover \(z\), so the subcubes are pairwise disjoint inside the one \(n\)-bit output cube. Each subcube contains both \(c(v(z))\) and \(c(v(z))+a(v(z))\): choose \(a(x)=a(v(z))\) and choose \(b(x)=0^n\) or \(1^n\), respectively. Both resulting maps of \(z\) are linear and injective by subcube separation. If a value of the first map equals one of the second, separation forces the two inputs to be the same \(z\), and then \(a(v(z))=0\) forces \(z=0\). Their images are \(r\)-dimensional subspaces meeting only at zero inside the same \(n\)-bit output space, so \(2r\le n\).

## Consequence for the explicitly charged tap

In the [subgroup projection calculation][projection], use upper and lower full-word hubs at heights \(h,-b\) with \(h,b>0\), and tap at horizontal displacement \(\epsilon=M/\sqrt n>0\). Give the origin the complete retained pair \((x,y)\), which can only increase the word value compared with the construction omitting any of this observation. With uniform \(S\), each full hub is uniform and the tap is uniform of rank \(r\), independent of each hub separately: uniform \(v\in W\) is independent of \(x\) and also of \(y=x+v\).

In the directional projection formula, the standard two hubs give \((h+b)\log(8^n)\): on each half-plane the leading hub has the full rank \(3n\) and observations at the origin add at height zero. The tap gains exactly \(\epsilon r\log 2\) more in the origin-enlarged system. For \(\xi_1>0\) its projection is positive, and its rank \(r\) adds independently of whichever one hub has positive projection, regardless of their order. For \(\xi_1\le0\) the complete origin is no later than the tap, so there is no gain. The Gaussian formula is normalized by the mean positive unit projection. In particular this upper bound does not require estimating a wedge where the order of the positive hub and the tap switches.

Keeping the original paired source score \(-\epsilon n\log2\), the total falls short of the desired \((h+b)\log(8^n)\) by at least
\[
 (n-\lfloor n/2\rfloor)\frac{M}{\sqrt n}\,\log 2.
\]
The bound is at fixed positive \(h,b,M\) and uses the literal priced tap displacement and debit, not an uncharged extra channel. If one also adjoins a compensated origin-to-tap wire of alphabet size \(L\) at the same displacement, its raw gain is at most \(\epsilon\log L\), exactly its debit; such a wire cannot remove this loss.

## A genuine shared tap, but not enough rank

In each disjoint two-letter block use one free bit \(z\), with difference word \((z,z,z)\) on the first letter and \((0,0,z)\) on the second. Retain all pairs \(y=x+v\) with these differences, holding any unused last letter diagonal. The shared tap records the bits \(z\). The \(a,b,c\) paired readings recover them on the first letters; the \(e\) pairs recover them on the second, since \(a,b\) do not change there. This uses the same physical pair and tap for all rows, with no row-specific reindexing. Recording the full pair at the cloud origin gives the exact raw value above with \(r=\lfloor n/2\rfloor\), but after the debit still loses \((n-r)\epsilon\log2\). Thus the rank bound and the compensated loss are sharp in this full-diagonal class with the complete pair allowed at the origin.

Direct finite enumeration agrees with the sharp small cases: no nonzero rank-one full-diagonal tap exists for \(n=1\); for \(n=2\) four nonzero difference directions admit the rank-one decoder. The argument above supplies the general upper bound and the block construction the lower bound.

## Stability when a small part of the diagonal is missing

The leading loss persists for linear subgroups containing the diagonal of a subspace \(L\le V\) with codimension \(k=o(n)\). Put \(D_0=m(\operatorname{diag}L)\). On uniform \(L\), the variable in \(D_0\) is determined by either \(a\) or \(b\). Its dimension is at most the mutual information of \(a,b\), hence at most \(k\): their individual ranks are at most \(n\), and their joint rank is at least \(2n-k\).

Choose a section \(v(z)\) for the \(r_X\)-dimensional image of \(m(\ker\operatorname{pr}_X)\) modulo its intersection with \(D_0\). Again \(a(v(z))\) is injective. For \(x\in L\) with \(e(x)=0\), the allowed \((a(x),b(x))\) include at least \(2^{2n-2k}\) pairs. Indeed the indicator of the \(k\) linear equations of \(L\), after substituting \(c=a\odot b\), is a Boolean polynomial of degree at most \(2k\) and nonzero at zero. A nonzero multilinear Boolean polynomial of degree at most \(d\) in \(N\) variables has weight at least \(2^{N-d}\), by splitting on a variable with nonzero difference polynomial and using induction. This estimate is useful here even though these allowed pairs need not form a subspace.

For the shifted pair \((x,x+v(z))\), the output \(e(x+v(z))\) now ranges over at least \(2^{s(z)-2k}\) strings: before restriction its affine map has rank \(s(z)\), hence every fibre has size \(2^{2n-s(z)}\). These output sets are disjoint between \(z\)'s because the \(e\)-pair determines the tap, here lying in the distinct cosets \(z+D_0\). On \(r_X\) independent coordinate functions of \(a(v(z))\), the binary patterns of \(z\) run through every possibility. Thus \(\sum_z2^{s(z)}\ge\sum_{u\in\mathbf F_2^{r_X}}2^{|u|}=3^{r_X}\); disjointness now yields \(3^{r_X}\le 2^{n+2k}\). Therefore \(H(m\mid X)\), in bits under uniform \(S\), is at most \(k+(n+2k)/\log_2 3\). Swapping the endpoint roles gives the same bound on \(H(m\mid Y)\).

For the enlarged origin, the directional calculation now gives an upper bound on the tap gain of
\[
 \frac{\epsilon\log2}{2}\bigl(H(m\mid X)+H(m\mid Y)\bigr)
   +O_{h,b}(n\epsilon^2).
\]
The two main terms arise when the positive tap follows the positive hub and precedes the origin. Allowing the tap to precede the hub adds at most the rank of the tap times the difference between the projected widths of \((\epsilon,h)\) and \((0,h)\), or the analogous lower vector. Each difference is \(O_{h,b}(\epsilon^2)\); the rank is at most \(2n\) since the tap is a function of one pair of \(n\)-bit readings. The baseline hub price is at most \((h+b)\log(8^n)\) even if some hub words were removed. Thus with \(\epsilon=M/\sqrt n\) at fixed positive \(h,b,M\), the loss after the same debit is at least \((1-\log_3 2-o(1))M\sqrt n\log2\).

The result does not cover nonlinear supports or general supports without a sufficiently large diagonal, nonlinear shared taps, different originating scores, or arbitrary entangled auxiliary contractions. It is not a no-go for a common word tensor without these hypotheses.

## Sharp leading loss for a sublinear missing diagonal

The same argument with two linear images improves the preceding stability constant. Keep \(L,D_0,r_X,v(z)\) as above. Choose \(w\in\mathbf F_2^n\) with \((0,w,0)\in L\) and at most \(k\) zero coordinates. Indeed the allowed subspace for \(w\) has codimension at most \(k\). Projection onto a set of independent coordinate functions of size its dimension is surjective, so those coordinates can all be set to one.

Restrict \(z\) to the subspace \(U\) where
\[
 (a(v(z)),0,0)\in L,\qquad
 (0,0,a(v(z))\odot w)\in L .
\]
These impose at most \(2k\) linear conditions. For each such \(z\), take
\[
 x_0=(a(v(z)),0,0),\qquad
 x_1=(a(v(z)),w,a(v(z))\odot w),
 \qquad y_i=x_i+v(z).
\]
Both \(x_i\) lie in \(L\), and both physical pairs are in \(S\). Their \(e(x_i)\) are zero. Since \(a(y_i)=0\), their \(e(y_i)\) are exactly \(c(v(z))\) and \(c(v(z))+a(v(z))\odot w\). These are two linear maps of \(U\). The literal \(e\)-pair decodes the tap coset modulo \(D_0\), which is the section label \(z\), so both maps are injective. A value common to their images must use the same \(z\) and satisfy \(a(v(z))\odot w=0\). That subspace of \(z\)'s has dimension at most \(k\) because \(a\circ v\) is injective and at most \(k\) positions of \(w\) are zero. Adding their image dimensions gives \(2\dim U-k\le n\).

It follows that \(r_X\le\lfloor(n+k)/2\rfloor+2k\). Restoring the lost tap dimension in \(D_0\), and repeating with the two endpoints exchanged, gives
\[
 H(m\mid X),\ H(m\mid Y)\ \le\ \lfloor(n+k)/2\rfloor+3k.
\]
Use the preceding directional-price estimate. The same source score now loses at least
\[
 \left(\tfrac12-o(1)\right)M\sqrt n\,\log 2\qquad(k=o(n))
\]
at fixed \(h,b,M\). The \(O_{h,b}(n\epsilon^2)\) width error remains lower order. The full-diagonal two-letter construction belongs to the relaxed class and attains leading coefficient \(1/2\), so this uniform leading bound cannot be strengthened there. This is a stability supplement to the same linear-support obstruction, not a result for nonlinear contractions.

[four]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d1dbb760835ca594dd0ba0986f4db1a204778c05/research/foundations-rebuild/print/equations-on-copied-words.tex#L814-L845
[projection]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d1dbb760835ca594dd0ba0986f4db1a204778c05/research/foundations-rebuild/complementary-rows-on-the-physical-labels.md#L38-L60

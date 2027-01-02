# First variation and the arithmetic cost of nonuniform samples

**AP-007.34x8j38, 2 January 2027.** [Paper, 22 pages](print/first-variation-and-the-arithmetic-cost-of-nonuniform-samples.pdf) · [TeX](print/first-variation-and-the-arithmetic-cost-of-nonuniform-samples.tex) · [Exact finite checks](../../computations/support/graded_jet_costs_and_polygon_charts.py). Independently reviewed; see the [scope and reproduction note](../../mailbox/AP-007-34x8j38-independent-audit.md). The submitted TeX and PDF are unchanged.

## Which part of the sample must be paid for?

A bit taking value one with probability $1/M$ can be read on a uniform alphabet of size $M$. The cost of the full alphabet in squared information norm is $\log M$. The cost of the bit is only $(\log M)/M-(1-1/M)\log(1-1/M)$. In the arithmetic height estimate, we can remove information coordinates using the entropy of the actual observation.

[Theorem 7](print/first-variation-and-the-arithmetic-cost-of-nonuniform-samples.pdf#page=14) constructs a sequence of filtrations of height zero for every finite observation $T$ on finitely many original uniform sites (a finite rational law). In the limit it gives an opposite to $I(T)$ splitting **all** the centered filtrations depending on $T$. To construct it, order the elements in each fibre and encode that index together with a word of independent letters. One more output letter recovers the input prefix. This makes two weighted flags close. Taking the associated graded with respect to the uniform flag lets us remove the unused information at zero height. The opposite need only exist in the second limit.

## One variation with many directions

[Theorem 2](print/first-variation-and-the-arithmetic-cost-of-nonuniform-samples.pdf#page=4) estimates the height of a specified sum $D$ of directions tested by varying one existing mark $v$. It applies, for example, when that mark has filtration $x=rI(U)$, the observation is $T=(U,V)$ with independent components of arbitrary finite laws, and each direction adds a term depending on $U$ to one depending on $V$. Other marked filtrations $z_i$ may depend jointly on $T$.

To read the exact case, write $M(w)=\langle w,I(T)\rangle/\sqrt{\operatorname{Ent}(T)}$, $Q(w)=\|w\|^2-M(w)^2$ and $Q(w,u)=d(w,u)^2-(M(w)-M(u))^2$. Under the stated attainment condition the integrated arithmetic height satisfies
$$
 \Phi(D)\le \sum_{i\ne v}\left(\Phi(z_i)+\tfrac12 L_i Q(z_i)\right)
                       +\tfrac12 L_v Q(D,x).
$$
The theorem also gives a quantitative bound for $H_\Lambda(D)$ at every finite penalty, allowing errors in the other marks. The information coordinates can be removed separately on any finite number of independent groups.

At a jump of the old mark we read the first permitted Taylor coefficient in the corresponding quotient. Each image is taken after killing the preceding ones. This counts a diagonal line only once. [The determinant calculation](print/first-variation-and-the-arithmetic-cost-of-nonuniform-samples.pdf#page=9) charges the actual preimages of these quotient subspaces and keeps the raw finite indices. The finite approximations need no exact complement of negligible cost. The proof extends [j33](the-arithmetic-height-of-first-variation-at-a-marked-point.md).

## Four points

[Proposition 4](print/first-variation-and-the-arithmetic-cost-of-nonuniform-samples.pdf#page=7) gives $L_i=\log 2$ for the four harmonic marks over every number field, including the rationals. For a regular polygon of $2d$ vertices it gives $\log d+\sum_{p\mid d,\ p\ \mathrm{odd\ prime}}\log(p)/(p-1)$. The proof restricts the coefficient matrices to the original field. It needs no equality of heights under field extension.

[Corollary 10](print/first-variation-and-the-arithmetic-cost-of-nonuniform-samples.pdf#page=20) gives one joint price from finite variations on active groups and unchanged pairs on the remaining groups. A joint input price is used once per charged mark. The small variation deficits needed for the original digit problem are a separate geometric requirement. No new Lean certification.

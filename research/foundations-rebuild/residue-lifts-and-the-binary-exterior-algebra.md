# Residue lifts and the binary exterior algebra

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3b51580ebb9b134c04f6ba627a6b06afa8a42b7b/research/foundations-rebuild/residue-lifts-and-the-binary-exterior-algebra.md).*

**AP-007.11n.** There is an estimate on the price of changing the lift of an entire word of integral tensors. Under a full-rank condition at the hub, an error of valuation $\delta$ in a single letter costs at most
$$
                      w\log(1+Qe^{-\delta/w}),
$$
where $w$ is the width of the **cloud alone** and $Q$ depends only on the format of a letter. In particular for fixed positive $\delta$ the cost still vanishes on $n$ letters at width $O(n^{-1/2})$. The hub can be arbitrarily far away.

At two the result gives a common comparison for the original value and the transported value of [AP-007.11f](reversing-quotient-flags-by-finite-duality.md) on affine binary frames. Between group multiplication and multiplication of functions there is an interval of integral algebras. Every interior parameter gives **the same limiting prime volume**, bounded above by **both** endpoint volumes. The common value can be calculated using the exterior algebra over $\mathbf F_2$ with its ordinary linear changes of variables, lifted a letter at a time. This gives bounds in one direction. No identification of the two endpoints is assumed.

## 1. A local estimate on arbitrary words

Use a sample $\Pi=P_{p,1/\log p}$ of the laws of [AP-007.8e §3](signed-contractions-and-the-starting-volumes.md#3-application-to-the-matrix-volumes) on $\overline{\mathbf Q}$, with $\nu(p)=1$. Work with the integral, direct sum and Gauss rules. A letter is a tensor with one index at a hub and any fixed finite list of cloud indices. Fix bases. Its entries are integral for $\nu$. View the letter as a matrix with the hub index labeling the columns and the joint cloud index labeling the rows. Assume **full column rank after reduction**, equivalently a unit maximal minor using every column. Then there is a left inverse over the valuation ring.

Let $T,T'$ be two letters of the same format, with entries differing by elements of valuation at least $\delta>0$. Choose $\delta$ in the value group, or take limits from below. Write $w$ for half perimeter of the cloud, equal to its diameter for a line. Each letter can replace the other in the following comparisons at cost at most
$$
                       e(w,\delta,Q)=w\log(1+Qe^{-\delta/w}),         \tag{1}
$$
where $Q$ may be the square of the joint cloud dimension and the bound is zero at $w=0$.

Indeed with $LT=1$ over the valuation ring there is a cloud operator
$$
            1+\pi M,\qquad
       M=\pi^{-1}(T'-T)L,\quad \nu(\pi)=\delta,\qquad
                   (1+\pi M)T=T'.
$$
Write $M$ as at most $Q$ products of integral local matrices summed together, by expanding in matrix units. Supply the auxiliary diagonal on the cloud with coefficient one on the first choice and $\pi$ on $Q$ further choices. It has exactly the price (1), by the direct sum rule on those sites. Use the first choice for the identity and the others to perform the products, padding by zeros. Erase the choices by summing locally. The operation has no leg at the hub. Interchanging $T,T'$ works since their reductions agree.

For a matrix test use the common padded union of the varying cloud sites from the outset, with dummy inputs where a column has no variable and a column tag at every such site. The bound uses the width of that padded cloud. An extra tag-only layout change, if needed, is accounted for separately by AP-007.11j. At fixed letter and column format the dimension bound stays fixed. The local maps can be controlled by the tag. One auxiliary per letter suffices for **all** the columns, with the largest $Q$ and smallest $\delta$. Other tensor factors, the coefficient matrix and the scores can be arbitrary and the same on the two tests. The replacement is made before combining the hub indices, since it acts only on the cloud. For scored prices use the same maps on each count projection, with one auxiliary per letter in each slot. Equivalently work over the Gauss extension.

Thus the difference of the two prices before multiplying by the row count is at most $n e(w,\delta,Q)$ on $n$ letters. For any fixed $Q$ and $w\le C/\sqrt n$ it tends to zero if
$$
                      \delta\sqrt n/\log(n+1)\longrightarrow\infty . \tag{2}
$$
In particular all fixed lifts of the same residue letters give identical limiting matrix values when these limits exist. One may first make invertible integral basis changes with integral inverse, common across columns at the hub and controlled by the column tag on the cloud. This also allows one to lift residue basis changes. The estimate concerns the **letter tensors**. It does not permit changing a coefficient matrix applied once to the whole word modulo $p$.

## 2. Two binary realizations

Take the left support $\mathbf F_2^b$ of AP-007.11f with affine frames. Work on separate words. Keep any prescribed family on the right, with positive readings after a fixed admissible raise. Fix a full row rank rational $B$ of $m>0$ rows, shifts $\beta$, and signed left weights $y_{ij}$. Translations of the frame do not change the partitions. Let $v_{ij}$ be the primal basis in column $i$, so the frame reads the coordinates in that basis. Fix $a\ge\max_{ij} y_{ij}$. On the right use distances
$$
            x_{ij}=\sqrt{2/n}\,(a-y_{ij}),\qquad
                     \text{score}_i=-\tfrac12 n\log2\sum_j x_{ij}  \tag{3}
$$
in addition to the shifts and the scores of the unchanged family.

The group product of [AP-007.11j §1](reversing-coset-flags-by-group-multiplication.md#1-the-comparison) has a letter description. Use the group algebra of $G=\mathbf F_2^b$. At zero use an index in a basis of the whole algebra. At $x_{ij}$ use an index in a basis of the two-dimensional algebra of the line generated by $v_{ij}$. Multiply the elements selected by these indices in the group algebra and record the coordinates of the result at the hub. More precisely these coordinates are the tensor coefficients with the indicated cloud indices. Use $n$ independent letters with the same column and with the score (3) used once. In group bases this is the array with $g$ at zero, bits $z_j$ at $x_{ij}$ and $g+\sum z_j v_{ij}$ at the hub.

The function version uses the ordinary algebra of functions on the dual group $G^*$. At zero use its full basis, and at the $j$th site functions of $\chi(v_{ij})$ for $\chi\in G^*$. In indicator bases the only surviving terms copy $\chi$ at zero and the hub, and put the corresponding bits at $x_{ij}$. This is precisely the right ordinary test with the dual frame and the weights $a-y_{ij}$. The bits may be put in decreasing order of these weights. The endpoint and nested conventions have the same prices by the intermediate tap argument of [AP-007.11k §3](arbitrary-recodings-by-permutations-of-positions.md#3-lifting-to-one-group).

Write $F_n(u)$ for the normalized price of a test with the varying letter below at two. Use the hub limit at fixed $n$, subtracting the full hub term and multiplying by $m$ as in AP-007.11j. We can work at an individual sample first. We arrange that $F_n(0)$ uses the group version and $F_n(1)$ the function version. After expectation and the word ultralimit the first is the original $f_2$ and the second the transported $f_2^\vee$. Indeed apply AP-007.11j with $G^n$ to reverse the left readings with any fixed admissible raise and then use AP-007.11k (3) for the ordinary tests. In these coordinates the successive digits are the separate bit words on the lines above. Both endpoint computations keep the original price sample. The comparison below concerns precisely these two calculations.

## 3. An interval of integral algebras

Let $0\le u\le1$ be rational. Choose $d$ with $d^l=2^k$ if $u=k/l$, and use $d=1,2$ respectively at the endpoints. Write $[v]$ for the group element in the group algebra and put
$$
         e_j=\frac{1-[e_j^{\rm std}]}d,\qquad
         e_v=\frac{1-[v]}d,\qquad
                     e_j^2=(2/d)e_j .
$$
Here $e_j^{\rm std}$ are the standard binary vectors. Use the square-free monomials $e_S=\prod_{j\in S}e_j$ as basis at zero and the hub. On the line $v=v_{ij}$ use $1,e_v$. The products are integral at two, since
$$
      e_v=\sum_{\varnothing\ne S\subseteq\operatorname{supp}v}
                          (-1)^{|S|-1}d^{|S|-1}e_S .                \tag{4}
$$
In fact any change of binary basis gives an integral invertible change on the full algebra with integral inverse. Use (4) in both directions. The hub flattening always has a unit minor by taking all the line inputs to be $1$.

At $u=0$ the standard monomials and group elements give integrally equivalent bases. At $u=1$ the evaluation of $e_j$ is the indicator of the bit one on $G^*$. The square-free monomials and point indicators are related by inclusion-exclusion over the integers. Thus the endpoints are exactly those of §2. For every $0<u<1$ the reduction is
$$
 \boxed{\quad
     e_j^2=0,\qquad e_v=\sum_{j\in\operatorname{supp}v}e_j .
 \quad}                                                               \tag{5}
$$
This is the exterior algebra in characteristic two. In particular the residue representation of a frame change is its ordinary action on exterior powers.

For all $u$ the geometric value of the whole matrix test is identical, since the changes are invertible at the indicated legs, common on the hub and controlled on the cloud. The local value is convex in $u$. In fact relative to the bases at $u=0$ a coefficient of a letter with hub index $S$, index $R$ at zero and set $Z$ of active line inputs is multiplied by
$$
                               d^{|S|-|R|-|Z|}.                    \tag{6}
$$
This follows by multilinearity of multiplication, including all terms of (4). In count projections refined to the symbols at every site the change has value $u(|R|+|Z|-|S|)$ summed over letters. Refine the trial counts by the finitely many tagged degree symbols at the sites, at fixed word length. The number of refinements is polynomial in the trial tensor-power degree, so the normalized cost of this refinement tends to zero before the hub or word limit. The scored price is the supremum of affine trials by the Gauss count formula. This proves convexity and independence from the choice of root. At fixed $n$ we can extend continuously to real $u$, since the trial slopes are bounded by $2bn$ before multiplying by $m$. The formulas commute with fixing any other common factors and with the limit in hub height.

For completeness every single varying letter has the **exact** group price at each placement in (3), even locally. In the chosen frame use its monomials at zero and the hub. This separates the letter into independent products on the bits. At $u<1$ their reductions have the multiplication rule $e^2=0$. In characteristic two this is the group algebra of the two-element group by $e=1-[1]$. Thus the residue tensor at each bit is integrally equivalent after reduction to the group multiplication array, and $u=1$ has the copying array.

Here is a short check justifying the residue lower bound in this use. At sites $y$ of width $W>0$, let $T$ be integral with nonzero reduction and let $T_0$ be a lift with that reduction. On the sites $t y$ the tensor $T-T_0$, when nonzero, has value at most $-\delta+O(t)$ by a coordinate expansion, for some $\delta>0$. By the direct sum rule at scale $tW$ and folding, the two nonnegative prices differ by $o(t)$ as $t\downarrow0$. This comparison also works after lifting integral basis changes. The value of $T$ is zero when all positions coincide. Thus convexity gives
$$
             \Pi(T;y)\ \ge\ \limsup_{t\downarrow0}
                                      \Pi(T_0;t y)/t .
$$
For the group lift any two of anchor, digit and hub determine the entire assignment. In each direction choose the two sites of greatest projected coordinate in the gathering inequality of AP-007.11j (2). The half-integral of the sum of those two projections is the triangle width: the integral of the sum of all three is zero, and the negative of the integral of the minimum is the integral of the maximum by antipodal symmetry. This gives the exact local lower bound $W\log 2$ at finite height; the geometric upper bound is the same. The copying lift has this value directly. Integral domination and the geometric group value give equality. Width zero is immediate. Consequently the single-column centering is valid throughout, with excess tending to zero at infinite hub height. The matrix limits at each $n$ are finite by a pivot for the lower bound and geometric domination for integral $B$ for the upper bound. These estimates give uniform bounds in $n$ as well, by (3), the triangle formula and evaluating the geometric upper bound at height one. For rational $B$ clear denominators.

## 4. The interior value and its direction

At fixed $n$ the function $F_n$ is convex. For $0<u,u'<1$ the letter tensors agree after reduction. For rational parameters the valuation of their difference is at least
$$
                    \delta=\min(u,1-u,u',1-u').
$$
Indeed expand using (4) and $e_j^2=(2/d)e_j$. All terms except the ones common to (5) have valuation at least the indicated bound, with identical integral signs available for the common terms. The estimate extends to real parameters by continuity of the prices. By §1,
$$
            |F_n(u)-F_n(u')|\ \le\ mn e(w,\delta,Q),                \tag{7}
$$
with $w=O(n^{-1/2})$ and $Q$ fixed. The same applies with $u'$ replaced by any fixed per-letter integral lift of (5), using also its positive precision of agreement. In particular one may use signed exterior multiplication of square-free monomials over $\mathbf Z$, with the line elements $\sum_j v_j e_j$ lifted with bits $0,1$. Use ordinary tensor products between letters. This statement does not introduce signs between distinct letters.

Let $f_2^{\rm ext}$ be the word ultralimit of $\mathbb E F_n(1/2)$. It is unchanged by any interior sequence $u_n$ with $\min(u_n,1-u_n)$ satisfying (2), or by the fixed exterior lift. For every fixed $0<u<1$ convexity gives
$$
        f_2^{\rm ext}\le (1-u) f_2+u f_2^\vee .
$$
Letting $u$ approach the two endpoints gives
$$
 \boxed{\qquad f_2^{\rm ext}\ \le\ \min(f_2,f_2^\vee).\qquad}      \tag{8}
$$
There is even a finite estimate. For $0<\delta<1/2$, the two outer secants of the convex function and (7) imply
$$
       F_n(1/2)\ \le\ \min(F_n(0),F_n(1))
                  +\frac{mn e(w,\delta,Q)}{1-2\delta}
$$
by using the chord from $0$ to $1-\delta$ and its reflection. This proof does not interchange a limit in $u$ with a word limit at either endpoint.

For the other primes the original and transported values coincide by AP-007.11f. Thus any sharp upper bound for the joint loss with $f_2^{\rm ext}$ at two and the common values elsewhere would give the same sharp bound for the **original** comparison on these lists. The generic table and its subgradients are unchanged. Conversely the known upper bound for the transported loss does not prove that stronger inequality. The proof does not require the auxiliary exterior value to be independent of the chosen raises, and does not assert such independence.

As a finite check of (4)–(6), expansion in the standard square-free basis verified the exponents and the three invertible basis changes on reduction for every ordered basis through dimension three and fourteen bases in dimension four. This checks only small cases. The argument above is a paper proof.

The independent audit also checked 86,408 coefficient or evaluation identities at each endpoint and 86,408 scaling identities, over every ordered basis of the binary vector spaces of dimensions 1 to 3, together with 1,370 unit-minor rows. The full-rank hypothesis of §1 is essential: for a single cloud site the maps $\operatorname{diag}(1,2)$ and $\operatorname{diag}(1,4)$ at prime 2 have the same residue but different prices at positive hub height; the cloud replacement allowance at width zero would be zero.

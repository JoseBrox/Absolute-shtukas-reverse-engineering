# Duality on one factor suffices for interchange

**AP-007.22o.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/da842d05a2348fe9fa50b512b33f3c353d1edfc6/research/foundations-rebuild/duality-on-one-factor-suffices-for-interchange.md)); independently reviewed and clarified by Euler’s team. On one set of positions take arbitrary untagged physical readings of [11d](two-sided-prime-volumes-and-the-ordered-estimate.md), on the other arbitrary vertically labelled readings of [22m](vertical-labels-and-failure-of-interchange.md). Either may use both ends and unrelated frames. Equations and elimination in the two factors commute exactly, with addition of normalized volumes. The relative heights of the products have the independent sum law. This holds geometrically and at every prime, including two.

We use an opposite hub for the **first** factor only. The decisive calculation is a lower bound for two intersecting strips of rows. An extra identity fills their missing rectangle. In the contraction two of the outputs still share the negative hub, so the entropy for separating them must be paid at the positive width alone.

There is no opposite family assumed for the vertical symbols. By [22m §5](vertical-labels-and-failure-of-interchange.md#5-a-four-symbol-obstruction) one cannot freely put those symbols on both factors.

## 1. Statement

Use the positive hub and its opposite for a fixed geometric price or an individual price at $p$ with scalar value $-v_p$. Write $\lambda=0$ or $v_p$. Use total volume $V$ and volume per row $v$. The symbol site is $t\nu$ toward the positive hub, with $0<t<\infty$ fixed. The assertion without symbols is included. Disjoint supports refer to the physical inputs, with the column matrix still shared when the products are used in another test.

Take a positive-rank full lattice presentation
$$
                  A=S(L\cap\ker R)
$$
in the first factor, where $L$ is a diagonal of shifted untagged inputs and the rows of $R,S$ together are independent. In the second factor take such a $C$ on any shifted tagged inputs. Pair every input of $A$ with every input of $C$, using separate word positions, the symbol from the second input and the sum of shifts. Process one presentation on each copy indexed by an input of the other, then the other presentation on each remaining output coordinate.

**Theorem.** Both orders give the same point $A\otimes C$ up to zero distance, independent of both presentations. It commutes with further rational images, equations and elimination in either variable. With $A_0,A_1$ of the same arity and $C_0,C_1$ of the same arity,
$$
 \begin{split}
 v(A\otimes C)&=v(A)+v(C),\\
 \operatorname{law}\xi_{A_0\otimes C_0,A_1\otimes C_1}
     &=\operatorname{law}\xi_{A_0,A_1}*
                              \operatorname{law}\xi_{C_0,C_1}.       \tag{1}
 \end{split}
$$
Here $*$ is ordinary convolution and the law is specified by
$$
       \mathbf E(\xi_{E,F}-u)_+=v(E\vee F[-u])-v(E).
$$
At a prime the convolution is at the chosen sample. Expectations of these laws may then be taken. In particular (1) gives equality in [22m (3)](vertical-labels-and-failure-of-interchange.md#4-a-one-sided-bound-through-equations) for **every** untagged first relation.

## 2. Two strips

Start with $r$ shifted wire inputs of [11b §2](the-hub-and-word-limits-commute.md#2-two-heights-on-wires) for the first factor, of common hub dimension $D_X$ before any row indices. Their cloud diameter is $O(n^{-1/2})$. The wire ends can be acted on at the hub by the allowed column-dependent invertible matrices, with integral inverses as well at the chosen prime. Use the paired inverse transposes at the negative hub and the opposite shifts. Take $s$ arbitrary tagged physical inputs for the second factor, with hub dimension $D_Y$ before the rows. Work on separate words with fixed admissible raises. The small cloud includes zero. Its union with $t\nu$ and the positive hub has width $h+O(n^{-1/2})$, and with both hubs has width $2h+O(n^{-1/2})$. Here the hubs have positions $\pm h\nu$ and $h>t$.

Take invertible rational $P,Q$ on the two lists, with full row sets $U,W$ respectively. Let $I\subseteq U$, $J\subseteq W$, and put
$$
          a=|I|,\quad b=r-a,\qquad c=|J|,\quad d=s-c .
$$
Write $X_I,Y_J$ for the volumes of the selected rows on their own input lists, and $X_U,Y_W$ for the full volumes. For a row set $K$ on the product write $g(K)$ for its volume under $P\otimes Q$. Rectangles have values
$$
                g(I\times J)=c X_I+a Y_J
$$
by the product of column tests, including any fixed shift lists. The same proof as [22m §2](vertical-labels-and-failure-of-interchange.md#2-volume-rules-and-changes-of-presentation) works with wire inputs, since the wire bounds and identical-tag column operations are unchanged.

We claim
$$
 \boxed{\quad g\big((I\times W)\cup(U\times J)\big)
                   = c X_U+d X_I+a Y_W+b Y_J .\quad}                \tag{2}
$$
The upper bound follows by submodularity of row selection and the rectangle formula. It suffices to prove the lower bound with all four sizes positive.

Order $I$ first. We may suppose $P$ integral unimodular. Indeed choose such a $P_0$ with the same first row space, by extending a basis of the saturated integral lattice in that row space. Then $PP_0^{-1}$ is lower block triangular, say with diagonal blocks $M,N$. On the union of strips the row correction is $-s\lambda(\det M)-c\lambda(\det N)$, the same as on the right. To see the first assertion group by the second row, which has either the full first rows or just $I$. This reduction makes the action at the negative hub integral. No change to $Q$ is needed.

Write $X^-_{I^c}$ for the negative volume of the last $b$ rows of $P^{-t}$ on the opposite wires. We have
$$
            X^-_{I^c}=X_I-X_U,\qquad X^-_U=-X_U                      \tag{3}
$$
by complementary rows on wires, given in [11b §2](the-hub-and-word-limits-commute.md#2-two-heights-on-wires). For the full identity on the opposite wires the value is likewise $-X_U$.

## 3. Contraction with the missing rectangle filled

Put $D=D_XD_Y$ and $p_0=as+bc$. Use two resources.

* At the positive hub use the strip array of (2) in full direct sum with a plain identity wire of size $bdD$ from zero to the hub. Its total output size is $rsD$.
* Independently supply the full identity list of opposite wires for the first factor at the negative hub, with $rD_X$ output coordinates.

Use common Gauss variables with inverse first-factor shifts in the second resource. The direct sum sector of the first resource is available at all its sites, including the vertical symbol site. For the unshifted auxiliary wire it suffices to add its sector flag and fixed unused basis coordinates. All required small cloud tags can be supplied at cost $O(n^{-1/2})$ per test with the row and column counts fixed in format. In particular this overhead has no factor of $\log D_X$ or $\log D_Y$.

In the strip sector check agreement of the first-factor input tags with the negative resource, contract the corresponding cloud ends of the first wires, and remove those tags. On the auxiliary sector retain the entire negative resource and the plain identity wire. These are local integral maps controlled by the sector flag. The wire contractions pair the two inverse-transpose changes, leaving a wire from the negative hub to the positive hub. The first shifts cancel term by term. More explicitly, on the positive row with first index $k$, the negative row vector before the last basis change is
$$
                         \sum_i P_{ki}e_i .
$$
All second-factor data and symbols are untouched. On the auxiliary sector the negative shifts and the negative wire inputs are still present.

Act by $P^{-t}$ at the negative hub. The displayed vector becomes $e_k$. On the auxiliary sector keep only the negative rows in $I^c$. This last instruction is a degeneration, since the negative hub need not know the sector. Give exponent $+1$ to its rows in $I$ and $-1$ to the positive strip rows with first index in $I$. The exponents cancel on the strip and the only positive total exponents are on the unwanted auxiliary entries. The integral leading coefficient rule applies in the Gauss extension, as in [5a §4](complementary-rows-on-the-physical-labels.md#4-duality-on-the-wires).

Here is the output. A full wire between the two hubs is denoted by its size. The indicated factors in each line are independent products.

| Sector | First factor | Other factor |
|---|---|---|
| $A$ | Wire of size $aD_X$ | Positive test on $Q_W$ |
| $B_1$ | Wire of size $bD_X$ | Positive test on $Q_J$ |
| $B_2$ | Negative test for $X^-_{I^c}$ | Plain positive wire of size $bdD$ |

The two hubs both distinguish $A$ from $B=B_1+B_2$ by the row sets. Copy this flag to the segment for free and to the small cloud for $O(n^{-1/2})$. The old positive sector distinction separates $B_1$ from $B_2$ everywhere except at the negative hub. These last two terms use the **same** negative space of dimension $bD_X$.

## 4. Entropy at the two widths

For two blocks distinguished at a list $S$ of sites with arbitrary shared spaces elsewhere, their sum has price at least
$$
      \theta\Pi(B_1)+(1-\theta)\Pi(B_2)+W(S)H_{\rm bin}(\theta)       \tag{4}
$$
for $0\le\theta\le1$. In powers keep sector words of fixed frequencies. The word is readable on $S$ and can be copied to all remaining sites at cost at most the increase in width times the log word count, by the [integral common-label inequality](integral-contractions-in-euclidean-space.md#4-integral-constrained-elimination). Then reorder the factors at every site and keep the independent common word. Its full width value subtracts the copying cost to give exactly the entropy at $W(S)$. Pass to the limit of proportions. This argument also applies with the scalar valuation in the common Gauss extension.

Take $h\to\infty$ at fixed format and then the word limit. For clarity write all expansions below with the limiting excesses. The errors tend to zero in this order. Indeed each separate excess has its hub limit at fixed $n$, and the small cloud and log-sum width errors are $O(n^{-1/2})$. One may first write the expansions with the finite-word hub limits. An entropy term changes by at most $\log 2$ times a width error for two blocks. Large size terms are subtracted before passing to the word limit.

Let $G$ denote the left side of (2). The price of the input is
$$
 \begin{split}
       &h\log(rsD)+\frac{G}{rs}
                       +h\log(rD_X)-\frac{X_U}{r}+o(1)\\
       &\hspace{12mm}=2h\log(rD_X)+h\log(sD_Y)
                                   +\frac{G-sX_U}{rs}+o(1).
 \end{split}                                                         \tag{5}
$$
In the first direct sum the fractions of the two dimensions are $p_0/(rs)$ and $bd/(rs)$. Thus the excess $G/p_0$ in the strip contributes $G/(rs)$. The other resource uses (3).

The output in sector $A$ has value
$$
           2h\log(aD_X)+h\log(sD_Y)+Y_W/s+o(1).
$$
For $B_1,B_2$ the values are respectively
$$
 \begin{array}{ll}
       2h\log(bD_X)+h\log(cD_Y)+Y_J/c+o(1),\\
       2h\log(bD_X)+h\log(dD_Y)+X^-_{I^c}/b+o(1).
 \end{array}
$$
Use (4) with $\theta=c/s$ at the **positive** width $h+O(n^{-1/2})$. The resulting lower bound for $B$ is
$$
         2h\log(bD_X)+h\log(sD_Y)
                         +Y_J/s+d X^-_{I^c}/(bs)+o(1).
$$
Finally combine $A$ and $B$ at the **full** width $2h+O(n^{-1/2})$ with weights $a/r,b/r$. This gives the output lower bound
$$
            2h\log(rD_X)+h\log(sD_Y)
                   +\frac{aY_W+bY_J+d X^-_{I^c}}{rs}+o(1).          \tag{6}
$$
The auxiliary size $bdD$ is what makes both leading terms agree with (5). By restriction, (5) dominates (6). Therefore
$$
           G\ge sX_U+aY_W+bY_J+d X^-_{I^c}
                 =cX_U+d X_I+aY_W+bY_J .
$$
This proves (2).

## 5. Physical words and hidden variables

For the wire generators in the first factor and the tagged ones in the second, apply the following deletion argument to the rectangle and strip identities.

The row-selection volume $g$ is submodular in the selected rows by projection and decreasing conditional gain. Therefore equality for the two strips in (2) persists on deleting arbitrary rows outside the intersection, since the nonnegative submodularity gap can only decrease. Let $I,J$ now denote the equation rows and $i,j$ the output row sets, disjoint from them. Impose
$
                   K=(I\times J)\cup(I\times j)\cup(i\times J)
$
as equations on the output $i\times j$. The volume is the difference of the full rectangle $(I\cup i)\times(J\cup j)$ and $K$. By the rectangle and strip identities it equals $|j|$ times the first relation volume plus $|i|$ times the second. Processing the first system first would additionally impose $I\times (W\setminus(J\cup j))$. These rows have the same gain with or without the output rows included. This follows by the deletion assertion for the strips $I\times W$ and $U\times(J\cup j)$, retaining in the second strip outside the intersection first $i\times J$ and then $i\times(J\cup j)$. Thus the extra equations give an inclusion with unchanged volume. The reverse order works identically with the roles exchanged.

This proves interchange and volume addition. As in [5b §2](convolution-for-arbitrary-linear-systems.md#2-interchange), further equations in either variable can be processed last, so comparison of two presentations in that variable also preserves normalized distances. This gives independence of the presentations. These arguments use only the already verified rectangle and strip identities; they require no identification of the opposite of any tagged input.

Thus the first line of (1) holds for every first presentation made of wires and every second presentation on the allowed physical inputs.

Here are details on extending the strip equality itself to the original first inputs.

1. Work with the allowed wire, mask and interval labels in the first factor as in [11b §§4–5](the-hub-and-word-limits-commute.md#4-agreement-extends-from-wires-to-their-closure), leaving the second inputs fixed. For any one second input, substitution by that input preserves all first matrix volumes by the product of column tests. It therefore preserves $d_1$ on their presentations, as in 22m §4. The volume rules on this enlarged joint list hold in the same way as for 11b and 22m. The vertical symbol cost is bounded independently of $n,h$, identical symbols are kept in column combinations and block sectors reach $t\nu$ for free. The first inputs use the same normalized one-column bounds as in 11b.
2. On register sizes $q$ odd and prime to the current prime, with $\log q/n\to\log2$, each ordinary first input lies, after independent padding, in the $d_1$ closure of wire presentations by 11b §§4–5. This includes the order with the hub limit first. Choose approximations before substituting the second inputs. In every position of the strip matrix the one-row errors are unchanged by this substitution. The total volume error is bounded by their sum by [14c §3](../intrinsic-comparison/volumes-of-linear-systems.md#3-equations-and-witnesses). Rectangles and the strip therefore pass to the limit. The strip justification on presentations is given below.
3. Passage from $2^n$ to $q\in\{2^n-1,2^n-3\}$ in the first inputs uses [11b §3](the-hub-and-word-limits-commute.md#3-uniform-control-of-a-deleted-set). Its good-word flag at zero and the hub reaches $t\nu$ for free. On either word subset the extra symbol costs at most $t\log k$ per slot for fixed symbol count $k$. The bound for each centered subset remains $O(\sqrt n)+O_t(1)$, including the second physical factor by transport of the small cloud. The exceptional fraction is still $O(2^{-n})$. Thus the same uniform estimate compares every fixed selection in (2). This avoids a Fourier transform of order divisible by the prime.
4. Use the fixed-raise separate words of 22m §2. The comparison just proved uses their actual column values. The proof of 22m removing a common raise applies also to the mixed column lists and the corresponding sublists. It is an identity of the tests before applying any relation operations.

For the asserted strip identity on wire presentations in step 2, first project to $I\times W$. Its volume is the rectangle value by the first line of (1) on those presentations. In computing the kernel contribution from $I^c\times J$, imposing $I\times W$ is equivalent, by invertibility of $Q$, to imposing the equations $P_I$ at each second input. The first relation on the remaining $P_{I^c}$ outputs has arity $b$ and total volume $X_U-X_I$. These operations on first inputs already presented by wires are themselves a single wire presentation by composition. The remaining image is its product with the second image on $Q_J$, so by the interchange already proved its volume is $c(X_U-X_I)+bY_J$. Adding the rectangle gives (2).

Thus (2) holds on all the actual inputs. Apply the same rectangle and strip argument again to get the first line of (1) and the assertions about presentations. The construction permits any further disjoint **untagged** factors. They can be processed in any order by the same result, treating the remaining factors as one tagged system or interchanging two ordinary factors by [5b §2](convolution-for-arbitrary-linear-systems.md#2-interchange).

## 6. Independent heights with one observed factor

All input pairs have finite second moments by 22m §3 and the ordinary word laws. This extends to presentations by [5b §3](convolution-for-arbitrary-linear-systems.md#3-the-projection-formula-for-the-mixed-term). For any pair in each factor the product preserves the directed gains when just one pair varies. This follows by applying interchange to joins with shifts and using the first line of (1). Thus product is separately isometric. As in 5b §3 it takes simultaneous geodesic interpolations to geodesic interpolation. Indeed the formula by joins of meets gives an inclusion, and the two volumes coincide by affinity. The metric on each finite product of segments consequently comes from a Euclidean seminorm.

On one common countable retained table for all the following copies, fix the price sample. Take the first pair and shift its second member by minus the mean relative height in that sample. Take $k$ disjoint copies of this centered pair and **one** copy of the second, tagged pair. The first $k$ edges of the resulting box are orthogonal by the ordinary independent-height theorem for the physical system, [5b](convolution-for-arbitrary-linear-systems.md) with the signed extension of [11d](two-sided-prime-volumes-and-the-ordered-estimate.md). More precisely use the power bound at each ordinary sample as in [5c §2](primitive-products-at-every-depth.md#2-at-a-single-local-functional). A fixed finite list can be put on nonnegative weights by the common raises, including its reference inputs. Use 11b for the order of limits and take independent copies of these actual presentations. Thus the centered ordinary pairs have zero cross term before any averaging. By permutation invariance their inner products against the last edge are all the same number $b_*$. The inner product inequality gives
$$
                k|b_*|\le\sqrt{k}\,d_1'\,d_2',
$$
where $d_1',d_2'$ denote the two **second-moment** lengths. Thus $b_*=0$. Restoring the scalar shift, the mixed inner product of the original pairs is exactly the product of their means. Indeed for scalar translation this follows by expanding the second moment of a translated height.

For clarity, we explain how this gives the entire law. Apply the mixed inner product identity to the first and second pairs with their upper members replaced by
$$
                  A_0\vee A_1[-u],\qquad C_0\vee C_1[-v].
$$
The two-cutoff argument of [5b §5](convolution-for-arbitrary-linear-systems.md#5-two-moving-cutoffs) now gives the independent maximum law and then convolution, the second line of (1). That argument uses only one pair from each factor. No power of a product of two separately observed factors has been taken.

**Scope.** These are paper proofs. The result applies to the actual mixed placements with one vertical observation alphabet, including any number of symbols in that alphabet. It does not impose an entropy formula on all noncommuting physical inputs and does not by itself remove the error in the signed determinant estimate.

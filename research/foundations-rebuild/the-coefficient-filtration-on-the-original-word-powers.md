# The coefficient filtration on the original word powers

**AP-007.22y.** The binary word cuts of [21c](a-reading-on-the-original-word-powers.md) can be recovered as optimal filtrations of integral operator systems. The real determinant produces these filtrations in characteristic zero. The polynomial action selects the same submodules over **every commutative base ring**, including all prime-power rings. Keeping a single evaluated operator instead can lose the filtration already modulo two.

We prove the integral assertion for arbitrary representations of a split special linear group with a specified weight direction. We then apply it to the original 469 coordinates. Together with [22x](one-shear-for-real-and-integral-images.md) this gives the joint real reading and the different finite changes at 2 and 7 from the same marked inputs and their integral presentations.

## 1. Polynomial operators and the optimal flag

Let $V$ be a finite free integral representation of the group scheme $\mathrm{SL}_m$. Thus the action is algebraic over $\mathbf Z$, including on polynomial points. Choose integers $k_1,\ldots,k_m$ of sum zero and define
$$
          \lambda(t)=\operatorname{diag}(t^{k_1},\ldots,t^{k_m}).
$$
Give the torus weight spaces of $V$ their levels under $\lambda$, including low levels first. They form an integral split filtration $F$. For every $i,j$ with $k_i<k_j$ take the coefficients
$$
         \pi(I+zE_{ij})=\sum_{q\ge0} z^q D_{ij,q},
                          \qquad D_{ij,0}=I .
$$
The condition on an increasing filtration $G$ is
$$
                D_{ij,q}G_x\ \subseteq\
                    G_{x-q(k_j-k_i)}\qquad (q\ge1).                 \tag{1}
$$
This prescription and the resulting levels can be scaled by the same positive constant. Use finite exhaustive separated flags including each level at its endpoint.

**Theorem.** Over any field the unique flag minimizing the sum of the squares of all levels, with multiplicities, subject to (1), is $F$ after base change. Over any commutative ring the only flag by locally direct summands satisfying (1) with these ranks and levels is that same base change. In particular a lift of the minimum at a prime to its powers cannot be changed by a hidden shear.

The result holds for several special linear factors using one cocharacter on their product, requiring (1) on the indicated roots in each factor. The resulting flags use the ordinary sum of levels on tensor products. In a ring over $\mathbf Z_{(p)}$ it suffices to test $q=1,p,p^2,\ldots$ through the polynomial degree of each root. In characteristic zero over a field only the first coefficient is needed.

Indeed the flag $F$ is feasible by conjugation by $\lambda$. The coefficient identity
$$
                  D_{ij,q}D_{ij,l}=\binom{q+l}{q}D_{ij,q+l}
$$
follows by adding parameters. Multiplying the coefficients of $p$-power indices in the multiplicities of the base-$p$ digits of $q$ yields $D_{ij,q}$ times a unit by the multinomial valuation formula. The same proof with factorials applies in characteristic zero.

## 2. Field proof and rigidity through nilpotents

We first show that in **any** representation over a field a nonzero $\lambda$-homogeneous vector fixed by the indicated root groups as polynomial actions has level at most zero. We may extend scalars to the algebraic closure. The space fixed by those roots is stable under the full diagonal torus, so we may take a torus eigenvector $v$ with weight $\mu$, represented by an integer list up to addition of a common constant. For $k_i<k_j$ take the two by two group on coordinates $i,j$ in that order. Write $x(t),y(t)$ for upper and lower transvections, $h(t)=\operatorname{diag}(t,t^{-1})$ and $w$ for the matrix with rows $(0,-1),(1,0)$. We have
$$
          y(t)=x(1/t)h(1/t)w x(1/t).
$$
Since $x(t)$ fixes $v$, this gives
$$
              y(t)v=t^{\mu_i-\mu_j}x(1/t)w v .
$$
The left side is a nonzero polynomial. The highest exponent on the right is $\mu_i-\mu_j$, so $\mu_i\ge\mu_j$. Pairing the oppositely ordered weights gives
$$
            \sum_i k_i\mu_i
               =\frac1m\sum_{i<j}(k_i-k_j)(\mu_i-\mu_j)\le0 .
$$
This argument on each factor proves the assertion for a product too.

The sum of levels on $V$ is zero by applying this assertion to the determinant and its dual, since each root acts unipotently. If a level-graded subspace $W$ is stable under all the indicated coefficients, its determinant vector in the exterior power is fixed by the root groups. Its level is the sum of the levels on $W$, hence is nonpositive.

Take a basis splitting the torus **level flag** and any competing flag. If needed, identify that basis on the associated graded with a basis of the actual level spaces by projection. Write $z$ for the list of competing levels minus the torus levels $h$. On the associated graded for $F$, each coefficient is homogeneous of exactly the prescribed degree. Thus on every nonzero graded entry $z_{\rm out}\le z_{\rm in}$ by (1). The coordinate sublevel spaces for $z$ in the associated graded are invariant under every coefficient. Since the representation is split by the actual torus levels, these are level-graded invariant subspaces in the preceding calculation. Express $z$ as a constant minus a positive combination of sublevel indicators. It follows that $\sum h_i z_i\ge0$, giving
$$
                    \sum(h_i+z_i)^2\ \ge\ \sum h_i^2+\sum z_i^2 .
$$
This proves field uniqueness. If the simultaneous splitting basis is not homogeneous, the degree-exact entries just used are the leading blocks. Entries going strictly farther down the flag are irrelevant.

Now let $G$ have the required ranks over any commutative ring $R$. By field uniqueness every projection from a step of $G$ onto the corresponding coordinate step of $F$ along the higher levels is invertible on all residue fields, and hence is an isomorphism by localization. Therefore
$$
                    G=(I+Z)F,\qquad Z=\sum_{\Delta>0} Z_\Delta ,
$$
where $Z_\Delta$ raises level by $\Delta$. To obtain the matrix lift each homogeneous summand through the inverse projection for its own step. Order the summands by level. These lifts give an invertible triangular matrix with identity diagonal.

If $Z\ne0$, take the smallest positive $\Delta$ with $Z_\Delta\ne0$. For a coefficient $D$ of degree $-c$, (1) requires the part of degree $-c+\Delta$ of $(I+Z)^{-1}D(I+Z)$ to vanish. Thus
$$
                             [D,Z_\Delta]=0 .
$$
This is impossible. Indeed over every field the simultaneous commutator map on the space of endomorphisms of degree $\Delta$ is injective. Its kernel would be fixed by all the indicated polynomial root actions on $\operatorname{End}(V)$, contradicting the nonpositive level assertion above. The matrix of this simultaneous map is integral between finite free modules, since the level spaces are split and only finitely many coefficients occur. Injectivity over all fields gives an integral left inverse by Smith form. It remains injective after base change to $R$. This proves the claimed rigidity.

## 3. From an equality mark to an operator system

Use the original marked input of [21c §§1–2](a-reading-on-the-original-word-powers.md#1-the-input-and-the-comparison-of-two-words). Thus $Y=\mathbf Z^\Omega$ includes the **physical** coordinate, $|\Omega|=469$, and $A_j$ are the disjoint tagged 64-coordinate receivers with their own balanced binary partitions. In receiver $j$ the pair module on $A_j^2$ is the sum
$$
          V_{=}\oplus V_{\ne}
$$
of the equal and unequal class-pair summands. Only equality of the two marks is used. Each summand has rank $2048$. The algebra of all endomorphisms of the pair module preserving $V_{=}$ has, over a field, radical the full space of maps from $V_{\ne}$ into $V_{=}$, extended by zero. Indeed this square-zero ideal has quotient the two full matrix algebras. Use the integral root actions of this ideal. They are intrinsic to the indicated submodule, with the original word basis giving a list of matrix units.

Equivalently take $\mathrm{SL}(V_{=}\oplus V_{\ne})$ with weights $-1,1$ on the two summands and divide all levels by two. Its indicated root operators are precisely those just described. Extend the action by the identity off $A_j^2$. The group action is used on the pair coordinates before any of the physical equations. There is no requirement that those equations intertwine the group.

On $L$ consecutive pairs of $Y^{\otimes 2L}$ split by the positions hitting each receiver, a hit meaning that both coordinates are in $A_j$. On each summand let the **same** element of the corresponding group act in its first $n$ hits, or all if fewer occur. Use the identity elsewhere. This is a polynomial representation over $\mathbf Z$ since the summands are stable and each uses only ordinary tensor products. The stop after $n$ hits is the restriction convention of 21c. One may use the groups for all disjoint receivers on this same word lattice.

By §§1–2 the optimal level for receiver $j$ is
$$
             H_{j,n}(w)=-\tfrac12\sum_{\text{first }n\text{ hits}}
                   \left(2\,1_{\rm equal}-1\right).                 \tag{2}
$$
This follows by tensor weights in the **actual word basis**. In characteristic zero it is also the second filtration from the real determinant of [22w §5](monodromy-from-the-real-determinant.md#5-recovering-the-filtration-from-the-real-determinant). Indeed each selected root has degree $-1$ after scaling. The unipotent actions at parameter one are the exponentials of their first coefficients, since the additive group law gives the factorial identity. Thus the lowering condition by one on the first coefficients is equivalent to that on the differences from the identity. These generate a jointly nilpotent algebra, since every generator lowers the displayed filtration. Apply 22w to the list of the corresponding unipotent operators, with the identity symbol included. All $n$ occurrences use the same generator.

For this application even a single simultaneous polynomial $\mathrm{SL}_2$ action suffices. Match the unequal pairs bijectively to the equal ones, and use the standard $\mathrm{SL}_2$ on each matched pair in the indicated order, taking the **same** element on all matches. Such a matching is possible integrally, for instance by toggling the marked bit of one letter in a binary chart. The torus weights are unchanged and the proof applies with $m=2$. Consequently all choices of matching yield the same minimum, over every base. The full radical construction requires no matching choice.

With the binary calibration of 21c the score and cut are
$$
                  S_{j,n}=-2\sqrt{\log 2\,/n}\,H_{j,n},
                      \qquad S_{j,n}\ge s .                         \tag{3}
$$
The scale uses the binary entropy $\log 2$, also the unit-gap geometric value of the two-dimensional identity. The sign gives positive score to agreement. Formula (3) is a step of the increasing level flag, including the prescribed threshold. In particular it has an actual integral summand and the same reduction at every prime and depth.

## 4. Which coefficients are indispensable?

In the single simultaneous $\mathrm{SL}_2$ model through $n$ active pairs the list of $p$-power coefficients through $n$ is sufficient, by §1. It is also minimal among sublists of those coefficients when all restrictions through $n$ hits must be kept. In the 469-coordinate system these hit counts occur as literal summands.

To prove this fix $q=p^a\le n$ and use a summand with exactly $q$ active pairs. Fix one standard two-dimensional copy in each pair and the remaining basis coordinates. Start with the word $v$ of all high vectors. In characteristic $p$, the vectors $D_l v$ for $0\le l<q$ are nonzero and independent, being sums of distinct words with exactly $l$ changes. They have levels $q/2-l$. Their span is invariant under every retained $p$-power coefficient after omitting $D_q$. Indeed the ones above $q$ vanish, and in
$$
                     D_k D_l v=\binom{k+l}{k}D_{k+l}v
$$
a step from $l<q$ to $q$ with $0<k<q$ has zero coefficient modulo $p$. Larger totals vanish. The sum of levels on this invariant space is $q/2>0$. Decrease the levels there slightly, in a graded basis adapted to the space. All remaining conditions hold, as in [22w §2](monodromy-from-the-real-determinant.md#2-a-subspace-test-on-the-leading-maps), and the sum of squares strictly decreases. This proves necessity on the whole system too, by using this subspace in the direct sum.

For comparison, keeping just the value at parameter one has the synchronized square obstruction of 22w §6 at two. The full polynomial rule and its forced lifting through nilpotents explain why one should retain the coefficient data when making this reduction.

## 5. Real and unsaturated readings on the marked input

Take receivers 0 and 3. Use $L=1+\lceil 4n/\delta\rceil$ with $\delta=(64/469)^2$. Retain the **first physical letter** of $E=e_{132}$ and $H=e_{319}$ in their respective tests on the common suffix space of rank $469^{2L-1}$. These are exactly the inputs of [21a](reading-the-joint-price-on-the-original-probe-modulo-four.md) and 21c.

The entire assertion of 21c about restrictions applies now to the coefficient filtrations. In particular removing unused pairs preserves the sequence of retained hits and intertwines the stopped actions of the retained groups on each summand of that decomposition. A marked-coordinate permutation transporting the equality predicate relabels the radical list. This does not allow chart changes that fail to preserve the marked partition. A fixed number of reserved physical pairs can change the walk by only a bounded number of signs. Apart from a fraction $O(n^{-1/2})$ of the remaining words, each threshold therefore acts the same way for **all** assignments on the reserved pairs, by the largest binomial atom bound. As in 21c §3 this proves agreement in normalized rank, at every fixed integral depth and for the real and finite determinant sums for fixed diagrams. Only finitely many fixed physical matrices occur on the exceptional words.

For clarity the joint law is obtained by counting the common words. Given the receiver locations, the equality signs on the used pairs are independent fair signs, also on the first pair with its first letter specified. The two receivers use disjoint pairs. The probability of an insufficient hit count is at most $2e^{-n}$ by the binomial tail bound. Thus the limits of (3) are independent centered normals of variance $\sigma^2=\log 2$. Neither an independent relabeling of the two suffixes nor a jointly Gaussian hypothesis has been used.

Here is how to perform the measurements with the same two-gap operation. On each suffix use the actual columns with their activations. For any column array $B$ and added probe $x$ take the difference
$$
        \frac{E'_{p,[B\ x]}(h\log p)-E'_{p,B}(h\log p)}{\log p}      \tag{4}
$$
using the shear response of [22x (3)–(5)](one-shear-for-real-and-integral-images.md#3-response-and-the-individual-levels). This is the length of the image of $x$ modulo the paid columns at depth $h$. For a probe on witnesses use the stacked-equation difference of 22x (8). Either can also be evaluated on the whole direct sum before dividing by suffix rank, by the sum of the singular lists in 22x (4).

* In [21a §2](reading-the-joint-price-on-the-original-probe-modulo-four.md#2-a-raw-probe-with-two-active-cuts) pay $e_{112},e_{128}$ and all the $v_i$ except $v_{303}$. After the two unit pivots the dyadic quotient for the probe is $\mathbf Z/2^h$ modulo $4$, twice the first activated input and the second activated input. The probe $f_0$ maps to twice a unit. Thus (4) at two is zero in depth one and one in every higher depth precisely when both inputs are inactive. At seven the two named directions $f_{302},f_{303}$ retain one digit each at every depth.
* In the [asymmetric joint test](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9f1cdd80a3bba38b5dc768d21a2b5aab371f47ca/research/foundations-rebuild/asymmetric-native-input-product.md#the-dyadic-obstruction), keep the actual equations on **both** legs in the stacked difference. On the active pair at $h\ge2$ paying $v_{372}$ changes the dyadic mixed length from four to two although each marginal still has length two. Indeed the late first read is $-2f_{374}$ and the other leg kills twice its two probes. This kills the first mixed row while allowing the two tail witnesses. At seven all four mixed digits remain. The two-by-two array here is the full simultaneous solution test. From depth two on, taking just the span of individually solved products would already lose digits at seven, as proved in that note.
* For visible rational subspaces apply 22x (10) with the actual physical metric and the primitive image convention. This gives exactly the log covolume of [21d (1)](one-determinant-for-the-marked-readings-and-signed-triples.md#1-the-determinant-on-the-word-comparison) on these scalar diagrams, preserving its laws under changes of witnesses and independent products. The finite image corrections remain separately measurable.

In particular the limiting probe at two in depth two is
$$
               q(s,t)=\Phi(s/\sigma)\Phi(t/\sigma)
$$
with $\Phi$ the standard normal distribution function, so $q(0,0)=1/4$. The original shifted $e_{127}$ reading by [21a (5)](reading-the-joint-price-on-the-original-probe-modulo-four.md#3-the-exact-real-read) is
$$
        469-\int_0^1\Phi(t/\sigma)^2\,dt
                 +2\int_1^\infty(1-\Phi(t/\sigma))\,dt
                  \ \in\ (468.569902692,\ 468.569902693).
$$

**Scope.** These are paper proofs. The input specifies the receiver tags, binary equality marks, locality, hit convention and binary calibration. The optimal flag and its integral lifts are forced under those data. We have not extracted the equality marks or the sign convention from the bare unscored matrix. In particular this does not assert a common scalar model for every recoding of the original sixteen letters.

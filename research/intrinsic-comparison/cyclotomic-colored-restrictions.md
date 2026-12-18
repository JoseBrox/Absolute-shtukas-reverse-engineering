# Named quotient maps on a common cyclotomic grid

Fix a prime $p>3$, write $q=\zeta_p$, $R=\mathbb Z[q]$, and use the [saturated consecutive-node flags](cyclotomic-saturated-core.md) over $R$ at sizes $1\le n\le N\le p$. Here $n$ is the number of blocks, each of integral rank $p-1$; the rank-zero quotient can be added separately. All maps are maps on actual integral lattices, not independently chosen coordinates at each prime. No transition between different conductor fields is assumed.

## 1. Three strictly equivariant families

Use the reversed coordinate indices $k=0,\ldots,n-1$ and the matrices $H_n,D_n,J_n$ of the [three-color calculation](cyclotomic-three-color-core.md). Let $\kappa$ be an inverse of $3$ modulo $p$. Move the cube correction to the transposition that reverses the coordinates:
$$
 c_n=(-1)^{n-1}q^{-\kappa\binom{n-1}{2}},\qquad
 X_n=c_n J_n\circ\mathrm{bar},\qquad Y_n=H_nD_n\circ\mathrm{bar}.
$$
Since $c_n\bar c_n=1$ and $\bar c_n^3D_{n-1}=1$, the same calculation gives $X_n^2=Y_n^2=(Y_nX_n)^3=1$. These define actions of the *same named* $S_3$ at each size, with $X=(AB),Y=(BC)$ (in size one the resulting action need not be faithful).

For $n\ge m$ let $T^A_{n,m}:R^n\to R^m$ retain the first $m$ coordinates in this reversed indexing. The lower-triangular matrix $H_nD_n$ has $H_mD_m$ as its upper-left block, because its entries are independent of ambient size. Therefore $T^A_{n,m}Y_n=Y_mT^A_{n,m}$ exactly. Its kernel is the first $n-m$ steps of the $A$ flag. On $A_s$ its image is $A_{\max(0,s-n+m)}$; on $B_s,C_s$ the image is the step of order $\min(s,m)$. For $C$, this follows either from the Newton columns or from $Y(B)=C$.

For each other name $r$ define $T^r_{n,m}=g_m T^A_{n,m}g_n^{-1}$, where $g(A)=r$ in the named $S_3$. The choice is immaterial since $Y$ generates the stabilizer of $A$. These $R$-linear split surjections have kernel $r_{n-m}$; every named permutation intertwines them exactly, and $T^r_{m,l}T^r_{n,m}=T^r_{n,l}$. Their flag-step image laws follow by the same permutation, and all statements descend to every rational prime-power base change.

## 2. Mixed order: an exact unit, and an obstruction to removing it

For the order $A$ then $B$, write $a,b$ for the two widths removed, with $a,b\ge1$, $l=n-a-b\ge1$. Conjugating $T^A$ by $X$ gives $T^B_{n,m}=(c_m/c_n)$ times deletion of the *first* $n-m$ coordinates. Thus the two orders are the same interval projection times different units:
$$
 T^B_{n-a,l}T^A_{n,n-a}
    =q^{-\kappa ab}\ T^A_{n-b,l}T^B_{n,n-b}.
$$
Indeed the quotient is $c_nc_l/(c_{n-a}c_{n-b})$, whose signs cancel; the second difference of $\binom{n-1}{2}$ is $ab$. Even permutations of names act $R$-linearly and carry this formula to $(B,C)$ and $(C,A)$. Reversing an ordered pair inverts the displayed scalar. These identities, with composition along a single color, compare all reorderings of a multistep restriction by products of explicit units. The actual kernel of any such word, with total widths $a,b,c$, is $A_a+B_b+C_c$: by the one-step image law each of these original steps is killed after its cumulative width is removed, and they form a direct summand of rank $a+b+c$ in blocks. For the latter assertion quotient first by the coordinate steps $A_a+B_b$ and project $C_c$ to any $c$ remaining coordinates, which is an isomorphism. The stated kernel then follows by saturation and rank. Thus the quotient subspaces, normalized ranks, and Smith readings do not depend on order.

For $a=b=1$ the product of the three oriented swap scalars, for $A$ then $B$, $B$ then $C$, and $C$ then $A$, is $q^{-3\kappa}=q^{-1}$. Multiplying each one-step map $T^r_{h,h-1}$ independently by a unit $\lambda_{r,h}$ changes each ratio for $(r,s)$ by $\lambda_{s,n-1}\lambda_{r,n}/(\lambda_{r,n-1}\lambda_{s,n})$. These factors cancel in the oriented product. Thus it is impossible to make all three squares strictly commute by any such scalar renormalization on this model. The product is still different from one in $R/\ell^aR$ for every rational prime power (at $p$, the uniformizer $1-q$ has smaller valuation than $p^a$). It becomes one after reduction further to $R/(1-q)$. This obstructs more than a choice of normalization on this fixed family. At source size $n\ge5$, the two successive drop targets both have at least three blocks. Any other additive surjection satisfying the same full flag-step image law has the same primitive kernel (the forced dropped step already has the full kernel rank). It therefore differs by a target automorphism fixing each named flag, since the incoming images exhaust all three target flags. The projector algebra identifies that stabilizer with the scalar units. Consequently **no** such alternative surjections on this fixed tower can make all three mixed squares commute strictly. This is not an obstruction to changing the flag family or adopting a comparison modulo scalar units.

## 3. What happens when coordinates, not named steps, are removed?

For *every* subset of retained coordinate nodes the images of the original evaluation steps are the saturated evaluation steps on the retained nodes, cut off at their number: use a pivot subset of those nodes in the unit-ratio interpolation argument. The full three-color opposition is preserved when the retained nodes are in an ordered arithmetic progression of exponents with difference prime to $p$: common scaling of the node values does not change degree spaces, and the coefficient substitution $q\mapsto q^d$ gives precisely the same consecutive-node model. For other deletions the cyclic block test itself can fail.

On four retained ordered nodes $a,b,c,d$ put $w(x)=(x-c)(x-d)/((a-c)(a-d))$. Its evaluations span the second $A,C$ opposite block: it is supported on the first two coordinates, and is the degree-at-most-two polynomial vanishing at $c,d$ with first value one. The last such block is the constant line. Their first-two-coordinate projection has determinant up to sign
$$
     1-w(b)=\frac{(a-b)(a+b-c-d)}{(a-c)(a-d)}.
$$
The entries of the normalized vectors lie in $R$ as all node differences are associates. For $p=7,n=5$, keep exponents $1,2,3,5$, equivalent up to scaling to nodes $(1,q,q^2,q^4)$. The displayed determinant has absolute field norm $8$, not one: the norm of $1+q-q^2-q^4$ is $56$ by its polynomial resultant with $\Phi_7$, and each nonzero node difference has norm $7$. Thus a single deletion breaks cyclic opposition at rational prime $2$, despite the original five-block cyclic tests at every prime.

Already without deletion, take $p=5,n=4$ and rebuild the coordinate prefixes and suffixes in the order $(a,b,c,d)=(1,q^3,q,q^2)$. Then $a+b-c-d=(1-q)(1-q^2)$ and the determinant has absolute norm $5$. This integral square projection has index five on the underlying lattice. This is rebuilding the two coordinate flags after reordering nodes, *not* simultaneously transporting all three old flags by a permutation (the latter preserves their properties).

## Exact controls

The [integer-ring checker](../../computations/check_cyclotomic_colored_restrictions.py), run with Python 3.12.16 and SymPy 1.14.0, verifies both generating transpositions against each restriction, same-color composition and ordered mixed scalar identities at conductors $5,7,11$, up to block sizes $5,7,8$ respectively. This totals 354 equivariance identities, 303 same-color compositions and 606 oriented mixed swaps. It computes the deletion and reordered-chart determinant norms independently by polynomial resultants, obtaining $8$ and $5$ respectively. These finite controls do not replace the general proof.

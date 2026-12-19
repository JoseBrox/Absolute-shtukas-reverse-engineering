# Two tight marked flags, and an obstruction to pushing the old flags forward

**Proved and independently reviewed on the finite-mass rank-zero CP121-C quotient.** Two flags in the same ambient packet admit simultaneous tight stage representatives of their canonical intersection diagram. The common double-graded cells give the same answer in either order. Recomputing intersections in the tight ambient always suffices for the diagram below. In fact a [separate two-flag refinement](packet-strict-flag-tightening.md) shows that a larger negligible kernel can preserve the original intersections of their distributive lattice. For general fixed stage marks this can fail, as the obstruction below shows.

## Two flags in one stage ambient

Let $B$ be a finite-mass rank-zero object and let $F_i,G_j$ be two finite flags of its subobjects, both from zero to $B$. Choose a torsion stage representative of $B$. Lift the named subobjects into it by the [stage subobject argument](packet-torsion-mass-exactness.md). To enforce a finite list of inclusions among basic marks, replace each lift by the sum of those below it in the named inclusion order, including its own lift. This changes none of the quotient subobjects. In particular both flags can be made nested at every stage.

Tighten the ambient once using the [negligible truncation kernel](packet-tensor-torsion-tails.md#when-a-bounded-representative-exists), take the images of both flags, and recompute their canonical sums and intersections there. Exact localization identifies the rebuilt marks and their induced maps with the original quotient diagram: meets can be expressed as kernels on a direct sum, and joins as images. Every stage subgroup or quotient involved is tight in the sense that its raw normalized torsion height tends to its fixed-layer mass. Indeed the depth tails and the high-prime tails of subquotients of a finite torsion group are bounded by those of the group, by inclusion or surjection on the groups $p^hG_p$.

Write $I_{ij}=F_i\cap G_j$ in the new ambient. The induced flag of $G$ on $F_i/F_{i-1}$ has entries $(I_{ij}+F_{i-1})/F_{i-1}$. Its $j$-th graded quotient is canonically
$$
C_{ij}=I_{ij}\big/(I_{i-1,j}+I_{i,j-1}).
$$
Indeed, the surjection from $I_{ij}$ has kernel $I_{ij}\cap(I_{i,j-1}+F_{i-1})$. Since $I_{i,j-1}\subseteq I_{ij}$, the modular law identifies this kernel with the displayed denominator. Reversing the two flags gives the same kernel on $I_{ij}$ and therefore the same cell up to canonical isomorphism. The stage log orders add across all the cells; their limits give $M(B)=\sum_{i,j}M(C_{ij})$. This is a simultaneous representative for a diagram built from the named subobjects and canonical maps. It is not a lifting theorem for independently prescribed arrows or for arbitrary equalities between different expressions.

## Why literal pushforward is stronger

In any stage ambient, with quotient map $q:B\to B/D$ and two subgroups $A,C$, the discrepancy between the new overlap and the image of the old one is canonically
$$
\frac{q(A)\cap q(C)}{q(A\cap C)}
\simeq
\frac{D\cap(A+C)}{(D\cap A)+(D\cap C)}.
$$
For $d=a+c$ in $D\cap(A+C)$ send it to $q(a)=-q(c)$ modulo the old overlap. Different choices of the decomposition change the value by the image of $A\cap C$. This map is onto, and its kernel is exactly the sum in the denominator by subtracting an element of $A\cap C$ from $a$. The discrepancy is negligible when $D$ is, but it need not vanish stage by stage.

In fact a fixed finite set of marked intersections can obstruct **every** negligible quotient of a prescribed ambient that makes it tight. At size $n$, put
$$
B_n=E_n\oplus V_n\oplus W_n,\qquad
E_n=\mathbb Z/p^{n^2},\quad V_n=W_n=\mathbb F_p^n.
$$
Write $s_n$ for a generator of the socle (the subgroup killed by $p$) of $E_n$, $v_1$ for the first basis vector of $V_n$, $I:V_n\to W_n$ for the coordinate identity and $T:V_n\to W_n$ for the cyclic basis shift. Mark $J=\langle s_n+v_1\rangle$ and the two graphs $\Gamma_I,\Gamma_T$ in addition to $V_n,W_n$. The three intersections
$$
J\cap V_n,qquad \Gamma_T\cap W_n,qquad \Gamma_I\cap V_n
$$
are zero at every stage. The class of $B$ has finite mass $2\log p$; the tall cyclic summand is negligible.

Suppose a negligible $D$ makes $B/D$ tight and preserves these three zero overlaps on an ultrafilter-large set. The tightness forces $s_n\in D_n$ there: otherwise the restriction to $E_n$ is injective, so the normalized log order is at least $n\log p$. Then $q(J)\subset q(V_n)$, and preservation of the first overlap forces $v_1\in D_n\cap V_n$. The second overlap implies $T(D_n\cap V_n)\subset D_n\cap W_n$; the third implies $I^{-1}(D_n\cap W_n)\subset D_n\cap V_n$. Consequently the entire cyclic orbit of $v_1$ lies in $D_n\cap V_n$. This orbit spans $V_n$, contradicting negligibility at $p$. The same example can keep every named mark nonzero in the quotient: replace $J$ by $W_n+\langle s_n+v_1\rangle$. Its intersection with $V_n$ is still zero, and preserving that overlap still forces $q(v_1)=0$ because the class of $s_n+v_1$ belongs to the projected mark.

The obstruction is to pushing forward these **fixed stage marks** while keeping the literal old overlaps. It does not obstruct the positive theorem, which chooses representatives and recomputes overlaps. The [finite replay](../../computations/check_packet_tight_marked_flags.js) checks the double-cell and overlap formulas in finite vector-space examples. No Lean verification or preservation of arbitrary diagrams is asserted.

# Finite charge on an actual marked downset

**Proved and independently reviewed on two nested native flags.** The [pure-product rule](marked-packet-index-bridge.md) extends to a genuine downset of cells when the factor maps are rationally injective on the terminal marks. The exact finite charge is a sum over primitive graded cells after taking all fixed depths. Neither a fixed-depth addition rule nor the same formula for arbitrary kernels follows.

## Filter the literal map, not a replacement product

Let $S_i\subset E_{\mathbb Q}^{u}$ and $T_j\subset F_{\mathbb Q}^{v}$ be nested generated flags, with initial step zero, in independent packets of sizes $b,c$. Let $g,h$ be integral scalar matrices injective on the respective terminal rational marks at the stages. For an order ideal $I$ in the cell grid, take the actual native mark
$$
Z_I=\sum_{(i,j)\in I}S_i\boxtimes T_j.
$$
This is a finite sum of allowed pure marks. Its target for the literal $g\otimes h$ is the corresponding sum with flags $gS_i,hT_j$. Split the consecutive primitive integral lattice inclusions on source and target by choosing adapted integral bases, extended to the ambient lattices. Then $L_{Z_I}$ is exactly the direct sum of the tensor cells of the chosen source complements, and the same holds on the target. An adapted basis is only used to identify these saturated lattices; the map can have off-diagonal blocks.

Prefixes in a linear extension of $I$ are downsets. Adding a cell $(i,j)$ gives the canonical quotient $(L_{S_i}/L_{S_{i-1}})\otimes(L_{T_j}/L_{T_{j-1}})$ and its target counterpart. The quotient map is the literal product of $g_i$ and $h_j$, the induced injections on the primitive flag quotients. The previous map, the new map, and this induced map are injective. The snake lemma therefore filters the actual finite cokernel with quotients $\operatorname{coker}(g_i\otimes h_j)$.

For clarity, the charge $D(g_i)$ is an ordinary fixed-modulus packet charge: the stage cokernel is $L_{gS_i}/(gL_{S_i}+L_{gS_{i-1}})$. Its reduction length at a fixed modulus is computed by the literal native image of the scalar map $[g,I]$ on $S_i\oplus gS_{i-1}$, using the primitive target. This lies among the [CP121-U fixed-modulus tests](product-universality.md#4-infinite-depth-and-primitive-operations); all these costs are finite by the generated-family bound and passage to subquotients.

## Add the charges after taking all depths

Put $r_i=\dim(S_i/S_{i-1})/b$ and $s_j=\dim(T_j/T_{j-1})/c$, with the prescribed rank limits. By fixed-layer mass additivity on stage-exact rows and the product rule for the free-ended graded maps, the result, also prime by prime, is
$$
D(g\otimes h,Z_I)=\sum_{(i,j)\in I}
\bigl(s_jD(g_i)+r_iD(h_j)\bigr).
$$
All $D The arithmetic step is the [CP111-D truncated-length sandwich](column-degree.md#1-actual-arithmetic-data), or the equivalent rank-zero mass argument. It does not assert additivity of separate truncations, and does not replace fixed-layer limits by limits of full stage determinants. Injectivity on the terminal mark alone does not give a stage-uniform bound on escaping prime or exponent tails.

## A non-coordinate L-shape and the kernel correction

Let $U\subset V$ and $H\subset K$ have ranks 1,3 and 2,3 in independent lattices of size 4, using non-coordinate unimodular frames. In two source rows take $S_1=U\oplus0\subset S_2=V\oplus U$ and $T_1=H\subset T_2=K$. The three-cell mark has rows
$$
M=(U\otimes K)+(V\otimes H),\qquad N=U\otimes H.
$$
Use $g(x,y)=(2x+y,2y)$ and $h=2I$. The literal image on $M\oplus N$ has local Smith factors $2^2,4^5,8^2$ in multiplicity notation (two factors of 2, five of 4, two of 8); its three graded pieces altogether have nine factors of 4. In order of depths $1,2,3,4$ the actual and graded-sum truncated lengths are $(9,16,18,18)$ and $(9,18,18,18)$. Both give the same total charge $18\log2/16$. The [replay](../../computations/check_marked_downset_index.js) computes the actual modular lengths of the full matrix.

For a noninjective prefix map the exact sequence has one additional term: if $K_{\rm cell}$ is the integral kernel of the graded map and $K_{\rm new}$ is the kernel on the new prefix, then $H_0=K_{\rm cell}/\operatorname{im}(K_{\rm new})$ is finite by rational lifting in the literal image filtration. The snake sequence is
$$
0\to H_0\to Q_{\rm prev}\to Q_{\rm new}\to Q_{\rm cell}\to0.
$$
Thus the graded-sum formula loses the charge $M(H_0)$ at that step whenever the masses are finite. The same three-cell mark with $g(x,y)=2x+y$ and $h=I$ has actual charge $5\log2/16$, whereas the naive graded coimage sum is $7\log2/16$. Indeed the actual image is $2L_M+L_N$; the two mod-2 directions from $L_N$ remove the discrepancy. Injectivity or primitive lifting of the graded kernel is a genuine condition.

This is a finite-place result for the specified downsets, not a product formula for the real-valued marked height or a general mixed comparison. No Lean verification is claimed.
s use their corresponding packet sizes; the left side uses $bc$. For the three-cell L-shape the same identity is inclusion–exclusion on its three pure-product charges: $D(S_1\boxtimes T_2)+D(S_2\boxtimes T_1)-D(S_1\boxtimes T_1)$, with the same literal map restricted to each indicated subspace. The arithmetic step is the [CP111-D truncated-length sandwich](column-degree.md#1-actual-arithmetic-data), or the equivalent rank-zero mass argument. It does not assert additivity of separate truncations, and does not replace fixed-layer limits by limits of full stage determinants. Injectivity on the terminal mark alone does not give a stage-uniform bound on escaping prime or exponent tails.

## A non-coordinate L-shape and the kernel correction

Let $U\subset V$ and $H\subset K$ have ranks 1,3 and 2,3 in independent lattices of size 4, using non-coordinate unimodular frames. In two source rows take $S_1=U\oplus0\subset S_2=V\oplus U$ and $T_1=H\subset T_2=K$. The three-cell mark has rows
$$
M=(U\otimes K)+(V\otimes H),\qquad N=U\otimes H.
$$
Use $g(x,y)=(2x+y,2y)$ and $h=2I$. The literal image on $M\oplus N$ has local Smith factors $2^2,4^5,8^2$ in multiplicity notation (two factors of 2, five of 4, two of 8); its three graded pieces altogether have nine factors of 4. In order of depths $1,2,3,4$ the actual and graded-sum truncated lengths are $(9,16,18,18)$ and $(9,18,18,18)$. Both give the same total charge $18\log2/16$. The [replay](../../computations/check_marked_downset_index.js) computes the actual modular lengths of the full matrix.

For a noninjective prefix map the exact sequence has one additional term: if $K_{\rm cell}$ is the integral kernel of the graded map and $K_{\rm new}$ is the kernel on the new prefix, then $H_0=K_{\rm cell}/\operatorname{im}(K_{\rm new})$ is finite by rational lifting in the literal image filtration. The snake sequence is
$$
0\to H_0\to Q_{\rm prev}\to Q_{\rm new}\to Q_{\rm cell}\to0.
$$
Thus the graded-sum formula loses the charge $M(H_0)$ at that step whenever the masses are finite. The same three-cell mark with $g(x,y)=2x+y$ and $h=I$ has actual charge $5\log2/16$, whereas the naive graded coimage sum is $7\log2/16$. Indeed the actual image is $2L_M+L_N$; the two mod-2 directions from $L_N$ remove the discrepancy. Injectivity or primitive lifting of the graded kernel is a genuine condition.

This is a finite-place result for the specified downsets, not a product formula for the real-valued marked height or a general mixed comparison. No Lean verification is claimed.

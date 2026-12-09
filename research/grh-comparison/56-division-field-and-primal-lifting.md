# CB77. Division-field obstructions, primal torsion and global lift bounds through modulus 128

## The full division tower on the fiber

Let $E=E_{96/215}$, $L=(\operatorname{Sym}^4 T_2 E)^*$, $T=\operatorname{Sym}^4 T_2 E(1)$, and let $G$ be the actual image of the elliptic two-adic representation on the basis of CB72. The field $K_\infty=\mathbb Q(E[2^\infty])$ lies in the maximal extension unramified outside CB72's $S$. Set $\Gamma(2^a)=1+2^aM_2(\mathbb Z_2)$.

**Proposition.** As independently established in [A179](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a49737b63b82ea017ed05bde3b3e1cd353da81af/checkpoints/F0-5c-A33-direct-scalar-transfers.md), $G$ is the inverse image of the order-eight group $1+2\bigl(\begin{smallmatrix}a&b\\c&0\end{smallmatrix}\bigr)$ modulo four. For every $n\ge4$, the image of the inflation
$$
H^1(G,L/2^n)\longrightarrow H^1(G_{\mathbb Q,S},L/2)
$$
is precisely the five-dimensional reduction of global integral torsion. Consequently an integral global class with nonzero primitive free component has **nonzero restriction to $G_{K_\infty,S}$ modulo sixteen**. This applies to every global lift modulo sixteen of its residual class. The restriction need not have nonzero reduction modulo two. Rational restriction to the division-field kernel is injective on the whole global $H^1(L_{\mathbb Q_2})$.

*Proof.* By CB72 the three independent characters at level four are $\chi_{-1},\chi_{1-\lambda},\chi_\lambda$. Squares of lifts of the two elementary unipotents and their commutator give $E_{12},E_{21},I$ in $\Gamma(4)/\Gamma(8)\simeq M_2(\mathbb F_2)$. These span the trace-zero subspace. The class of 2 is independent of the three characters' squareclasses, as one sees from valuations at $3,7,2$ and sign. Thus $\sqrt2\notin \mathbb Q(E[4])$. By the Weil pairing $\det=\chi$, and an element fixing $E[4]$ and moving $\sqrt2$ has determinant $5\bmod8$. It supplies the missing trace. Squaring $1+2^a X$ induces the identity on the identified consecutive principal quotients for $a\ge2$. Closedness now gives every deeper quotient and the asserted image.

The four matrices $A=\operatorname{diag}(-1,1), B=1+2E_{12}, C=1+2E_{21}, D=\operatorname{diag}(5,1)$ topologically generate $G$ by the same test. In the closed unipotent one-parameter subgroups let
$$
H=C^{-1/5}BCB^{-1/5}=\operatorname{diag}(5,1/5),\qquad Z=D^2H^{-1}=5I .
$$
The following ten identities hold by ordinary matrix multiplication:
$$
 A^2=[A,D]=ABAB=ACAC=DBD^{-1}B^{-5}=DC^5D^{-1}C^{-1}=1,
 \qquad [Z,g]=1\quad(g=A,B,C,D).
$$
For $M=L/16$ the four five-coordinate generator values of a continuous cocycle uniquely determine it. Each lifted generator acts on $M$ by $v\mapsto g v+c(g)$. Apply the ten identities to these affine maps. For fractional unipotent powers the exponent is evaluated modulo 32; the accompanying calculation verifies the universal affine lifts have exponent dividing 32 for the required powers. The resulting 50 equations have twenty columns over $\mathbb Z/16$. Their nonzero Smith pivot valuations are fourteen copies of 1 and one copy of 3; hence their solution space reduces to dimension five modulo two. Completeness of this relation list is unnecessary for this upper bound. Conversely the five actual integral torsion classes are coboundaries of elements of $\tfrac12L$ in $L_{\mathbb Q_2}$, factor through $G$, and retain their five independent residuals by CB72. This gives equality and propagation to every $n\ge4$. Since the coefficient action is trivial on the division-field kernel, inflation-restriction gives the stated nonvanishing. On rational cohomology the central matrix $5I$ acts by $5^{-4}$; for any cocycle $c$ commutation gives $(5^{-4}-1)c(g)=(g-1)c(5I)$. This proves $H^1(G,L_{\mathbb Q_2})=0$ and rational restriction injectivity. On integral $H^1(G,L)$ the same identity also gives annihilation by sixteen before inflation.

**Sharp threshold and an explicit residual.** The dimension of the division-tower reduction at moduli four and eight is six. An additional basis vector is $e_1\chi_\lambda$. On the finite image on $E[16]$, assign the value $e_1$ to $C$ and zero to $A,B,D$, in $L/8$. The program checks the cocycle rule at all 8,192 generator edges of its 2,048-element Cayley graph, starting at zero. Thus the assignment defines a cocycle, with residual $e_1\chi_\lambda$. The five global integral torsion reductions have coordinate pairs $(-1,1),(1,-1),(\mu,1),(1,\lambda),(\lambda,\mu)$ in multiplicative notation. They are independent of this additional vector. The same relators at moduli four and eight each have fourteen nonzero Smith pivot valuations, all one, proving the upper bound six. The residual $e_1\chi_\lambda$ satisfies all A175 conditions, since $l_5(\lambda)=l_{17}(\lambda)=0$ and its third coordinate vanishes. It therefore admits a global modulus-sixteen lift, although its restriction to the division-field kernel is nonzero for **every** such lift. Overall, A175 gives a four-dimensional quotient of its modulus-sixteen residual image by the division-tower image.

## Actual primal obstruction factors in CB64

Write $F^T_n=H^1(G_{\mathbb Q,S},T/2^n)$, $I^T_n=\mathrm{im}(F^T_n\to F^T_1)$. With the ordinary primal symmetric monomials $v_j=X^{4-j}Y^j$, one has $I^T_2=Uv_0\oplus Uv_2\oplus Uv_4$, and $\dim I^T_3=18$. In fact $H^2(G_{\mathbb Q,S},T)_{\rm tors}$ has exactly fourteen cyclic factors of order two and three of order four. CB64's locally trivial and rational-image conditions still apply before drawing a marked defect conclusion.

*Proof.* The first Bockstein cancels on even monomials: on scalar Kummer input $\mu_2$ the trivial scalar connecting map is cup with $\chi_{-1}$, which cancels the cyclotomic twist in $T$. The symmetric derivative on odd $v_j$ has column
$$
\chi_{1-\lambda}v_{j-1}+\chi_{-1}v_j+\chi_{\lambda}v_{j+1}.
$$
Cup these columns with each of the seven $S$-units as in CB72. The resulting matrix has rank fourteen, the number of odd input columns, proving the first description. On each even monomial the corresponding globally specified $T/4$ lift is $v_j\kappa_4(d)$. The column $b_j=(g v_j-\chi(g)v_j)/4\bmod2$ is zero for $j=0,4$. For $j=2$ direct polynomial expansion gives
$$
 b_2=\chi_{1-\lambda}(v_0+v_1)+\chi_\lambda(v_3+v_4).
$$
Here $g v_j$ includes the indicated cyclotomic twist. Every mod-eight elliptic lift of the actual mod-four matrix gives this formula. Using the octic Kummer cochain as in CB73, the secondary obstruction is $b_2\cup\chi_{d_2}$ modulo the whole primary image. Appending these columns raises the Hilbert rank from fourteen to seventeen. Thus $\dim I^T_3=21-3=18$. As in CB73, $\dim I^T_s-\dim I^T_{s+1}$ equals the number of exact-order $2^s$ cyclic summands of $H^2(G_{\mathbb Q,S},T)_{\rm tors}$, proving both counts. In particular these are primal global torsion, and the proof leaves their individual localizations open.

**Check.** Run `python check_division_tower.py` next to CB72's `check_gt_pencil_fiber.py`. The finite calculation uses only Python's standard library. The affine congruences were independently Smith-reduced over the integers and the formula for $b_j$ was verified for all 128 elliptic matrices modulo eight over the actual mod-four image.

## A new strict class modulo 64

Use the strict primal group $S_n=\ker(H^1(G_{\mathbb Q,S},T/2^n)\to\bigoplus_{v\in S}H^1(\mathbb Q_v,T/2^n))$, and let $W_n$ be the everywhere locally liftable residual dual space of [A173](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a49737b63b82ea017ed05bde3b3e1cd353da81af/checkpoints/F0-5c-A33-strict-Selmer-and-modulus-sixteen.md). For $n\ge5$ A173 and [A175](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a49737b63b82ea017ed05bde3b3e1cd353da81af/checkpoints/F0-5c-A33-exact-global-modulus-sixteen.md) give $\dim W_n=11$ and $\dim S_n[2]=4$. Here $W_n$ stabilizes by the integral local calculation, and the latter dimension is A173's stable local invariant calculation with denominator $2^{n-1}$. Functorial finite Poitou–Tate duality gives $(W_n/I_n)^\vee=S_{n-1}/\mathrm{red}(S_n)$. Coefficient inclusion is injective on the strict groups.

**Theorem.** $8\le\dim I_6\le\dim I_5\le\dim I_4=9$. Consequently at most one cyclic summand of $H^2(G_{\mathbb Q,S},L)_{\rm tors}$ has order either 16 or 32, counted across both orders. The exact dimensions and the integral global rank remain open.

Define a specified global class in $H^1(G_{\mathbb Q,S},T/4)$ by
$$
 \alpha=v_0\kappa_4(119)+2v_0\chi_5+2v_2\chi_{15}.
$$
The global cyclotomic line mod four was verified above. We claim its coefficient inclusion $16\alpha$ is strict at modulus 64. At two, $119=-25$ modulo fourth powers since the quotient is $1\bmod16$. Also $15=-1$ modulo squares. In cohomology the first two terms combine to $v_0\kappa_4(-1)$. Choose the eighth root of unity to evaluate $\kappa_4(-1)=(\chi-1)/2$. As the untwisted $v_0$ is fixed modulo eight, this is the coboundary of $v_0/2$ with values in $T/4$. The last term $2v_2\chi_{-1}$ is the integral coboundary of $v_2$ mod four. Multiplication by sixteen therefore gives an integral coboundary at two. At infinity all three positive numbers have real fourth or square roots as required.

At the odd places use the normalized Tate Frobenius $F$ and inertia $\tau$ of CB73 and list cochain evaluations in the order $(F,\tau)$. In the Tate basis the primal coboundary matrix has upper block $\operatorname{diag}(p^{5-j}-1)_{j=0}^4$ and lower block $(\binom ji2^{j-i})_{i\le j}-1$. The toric bottoms at $3,7,17,5,43$ are $P_1,P_0,P_0,P_0+P_1,P_0+P_1$. Choose as the upper Tate vector $P_0$ at $3,5,43$ and $P_1$ at $7,17$. Any two lifts of this elliptic basis give the same change on $v_0\bmod4$ and $v_2\bmod2$, by expanding fourth powers and squares. For $p=3,7,17,5,43$ respectively let $z_p=\lambda,1-\lambda,1-\lambda,1/\lambda,1/\lambda$. By CB73 the normalized square root of the local Tate parameter is $\pm z_p/16$ times a principal unit, hence this formula determines it up to sign and fourth powers. In the normalized basis Frobenius fixes its compatible roots. The Kummer values of $d$ on inertia and Frobenius are thus $v_p(d)$ and the discrete residue logarithm of the unit part of $d/(\pm z_p/16)^{v_p(d)}$, with the corresponding choices of roots. At $p=3\bmod4$ a change of Frobenius value by $2$ is a scalar Kummer coboundary in the quartic term. At every odd place the remaining orientation ambiguities are included in the independent sign checks below. Wild inertia has no contribution in these 2-primary cochains, and the quadratic splitting twist disappears on $T$.

In the conventions of the [certificate](check_strict_sixty_four.py), literal vectors whose coboundaries equal the evaluations of $16\alpha\bmod64$ are

- $p=3\quad(0,32,16,48,24)$.
- $p=5\quad(48,32,16,16,48)$.
- $p=7\quad(8,8,0,0,0)$.
- $p=17\quad(9,8,0,0,8)$.
- $p=43\quad(0,0,0,32,8)$.

The checker directly substitutes all five witnesses. It also checks the alternative sign of the Tate square root and independent sign choices on the two Kummer values at every odd place by elimination over $\mathbb Z/64$. Thus $16\alpha\in S_6$.

Its reduction to $S_5$ equals $t=16v_0\chi_{119}$. We show $t\notin2S_5$. Suppose $2\beta=t$ in $S_5$. Then $\mathrm{red}\,\beta-8v_0\chi_{119}$ belongs to the kernel of coefficient inclusion from $H^1(T/16)$ to $H^1(T/32)$. These kernel elements are the connecting images of invariant vectors in $T/2$. Their mod-two reductions at two give the injective primal invariant Bockstein of CB72, so no nonzero such element is locally zero at two. But $8v_0\chi_{119}$ is locally trivial there, because $\chi_{119}=\chi_{-1}$ locally, and $(g-1)(4v_0)=8v_0\chi_{-1}(g)\bmod16$. Hence $\mathrm{red}\,\beta=8v_0\chi_{119}$ globally. This contradicts strictness at seventeen. Normalized Frobenius acts identically on $T/16$ there, whereas the value of the quadratic character of 119 on it is nonzero: $119/(1-\lambda)=215$ is a nonsquare unit modulo seventeen, and both possible signs of the Tate square root are squares in its residue field.

Finally $\mathrm{red}(S_6)$ contains $2S_5$ by coefficient inclusion, and the new direction $t$ gives $\dim S_5/\mathrm{red}(S_6)\le4-1=3$. The duality identity gives $\dim I_6\ge11-3=8$. The joint cyclic count follows from the dimension-drop formula and A175's exact $\dim I_4=9$. The argument uses the strict global obstruction; separate integral local tests on residual dual classes already stabilize earlier.

## The bound persists through modulus 128

**Theorem.** $8\le\dim I_7\le\dim I_6\le\dim I_5\le\dim I_4=9$. Across all three orders $16,32,64$ combined there is at most one cyclic summand of $H^2(G_{\mathbb Q,S},L)_{\rm tors}$.

For multiplicative $S$-units take
$$
 (z_0,z_2,z_4)=(4814740,-49,-249615),\qquad
 (w_0,w_1,w_2,w_3,w_4)=(-2,714,-7,1290,1).
$$
They specify the single global class
$$
 \gamma=v_0\kappa_8(119)
 +2\sum_{j=0,2,4}v_j\kappa_4(z_j)+4\sum_{j=0}^4v_j\chi_{w_j}
 \quad\in H^1(G_{\mathbb Q,S},T/8).
$$
All three coefficient maps are equivariant by the verified symmetric-power formulas. We prove that $16\gamma$ is strict at modulus 128 and that $\gamma$ is already a half-integral principal coboundary modulo eight at two.

At the odd places use the same integer coboundary matrices as above. Expanding fourth powers shows that $v_0\bmod8$ depends only on the elliptic basis modulo two; the same holds for all even $v_j\bmod4$, and plainly for all $v_j\bmod2$. On each local generator evaluate the displayed formula using the octic Kummer value $k(d)$, its mod-four reduction, and its parity. For an odd prime the principal unit relating the Tate square root to $\pm z_p/16$ is an eighth power. The admissible signs can be checked without any theta-parameter convention. For each sign compute the bits of $-1,\mu,\lambda$ on the normalized Frobenius by the unit residue rule above. The CB72 derivative matrix must agree, up to scalar splitting twist, with the conjugated derivative of $\operatorname{diag}(p,1)$, the latter depending only on the marked basis change mod two. This permits exactly the plus sign at $3,7,43$ and both at $5,17$. The [local certificate](check_strict_sixty_four.py) checks for each sign, and for all odd multipliers modulo eight on the two Kummer generator orientations, that the actual vector $16\gamma(F),16\gamma(\tau)$ lies in the column image modulo 128. There are 112 systems of ten equations in five unknowns. Changing a residue discrete logarithm by a multiple of $p-1$ changes a scalar Frobenius value by a Kummer coboundary and preserves this local membership.

At two the change to the Tate basis swaps the marked lines, as the toric line is $P_1$. Write $g=\chi(\sigma)\bmod16$, $a=\kappa_8(2)(\sigma)$ and $b=\kappa_8(5)(\sigma)$. Then $a\bmod2$ equals the nontriviality bit of the action of $g$ on $\sqrt2$, and the Tate shear $2t\bmod16$ has $t\equiv a+b\bmod2$ by the lower-left CB72 elliptic derivative in the marked basis and $\lambda=10$ in the dyadic squareclass group. The elliptic matrix on the Tate basis is $\pm\left(\begin{smallmatrix}g&2t\\0&1\end{smallmatrix}\right)$, whose scalar sign disappears in $T$. Express any input $d$ as $(-1)^s2^v5^h$ modulo eighth powers. Here $v=v_2(d)$ and the sign and $h\bmod8$ are detected by the odd unit modulo 32, since $5$ generates $1+4\mathbb Z_2$ topologically. Its Kummer class has representative $k(d)=s(g-1)/2+va+hb\bmod8$, using $\zeta_{16}$ for an eighth root of $-1$. Different local eighth-power choices change these representatives by coboundaries. For the simultaneous representatives just specified, put $b_*=(0,4,2,4,5)$ in the Tate primal basis. The checker verifies
$$
 (T(\sigma)-1)b_*=2\gamma(\sigma)\pmod {16}
$$
for **all** 1,024 tuples $(g,a,b,t)$ satisfying the two parity conditions. This proves the claimed half-integral principal coboundary, with no need to identify the local Kummer Galois group. At infinity choose the marked real eigenbasis of CB72. The only possible odd-coordinate quadratic terms have positive radicands. Every remaining cochain value is in the negative eigensublattice, hence multiplying by sixteen gives a coboundary there. This proves $16\gamma\in S_7$.

If its reduction were $2\beta$ for $\beta\in S_6$, then $\mathrm{red}\,\beta-8\gamma\in H^1(T/32)$ would lie in the kernel of coefficient inclusion into $H^1(T/64)$. Both terms are trivial at two by strictness and the half-integral certificate, respectively. As before this forces equality globally. Reduction modulo sixteen then yields the non-strict class $8v_0\chi_{119}$ at seventeen, a contradiction. Thus $\mathrm{red}(S_7)$ strictly contains $2S_6$, and the same Poitou–Tate argument yields the result. The witnesses at moduli 64 and 128 certify the dimension bound independently at their respective levels and do not specify a compatible infinite sequence of lifts.

**Concurrent primal handoff.** [C26/AP123–124](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6b7cba9a155a42a00b8c985e0654f043d2689d92/research/additive-period-geometry/68-primal-lifting-and-the-fine-boundary.md) independently recovers the first primal dimensions and computes the next one, 15 at modulus sixteen. Its primal rank interval is 9–10. The dimension bounds through 128 above are for the dual coefficient $L$.

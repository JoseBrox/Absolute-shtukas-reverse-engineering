# The strict mod-four lifting line and a local test at the next level

Take the actual Legendre fiber $\lambda=96/215$ of CB72, with
$T=\operatorname{Sym}^4T_2E(1)$ and $L=(\operatorname{Sym}^4T_2E)^*$. Denote by $S_n$ the strict kernel in $H^1(G_{\mathbb Q,S},T/2^n)$ for the localizations at $2,3,5,7,17,43,\infty$. Use the actual monomial basis $e_0,\dots,e_4$ for $T/2$ and its dual basis $d_j$. The following identifies the exact line in $S_2$ lifting to $S_3$ and gives a single-place test for one of the two remaining mod-sixteen pairings. It uses as inputs the dimension 12 of the everywhere locally mod-eight liftable residual space, the proved dimension 11 of the global mod-eight reduction, and the CB72 Kummer and Bockstein conventions.

## Finite duality and the strict class

For $\mathcal W_n$ the space of residual classes lifting locally modulo $2^n$, and $I_n$ the actual global residual image, the coefficient sequence and functorial finite Poitou–Tate yield
$$
 (\mathcal W_n/I_n)^\vee
 \simeq S_{n-1}/\operatorname{red}_{n,n-1} S_n .
$$
Indeed the boundary identifies the quotient on the left before dualization with the kernel of multiplication by two from strict $H^2(L/2^{n-1})$ to strict $H^2(L/2^n)$. The Tate-dual map is precisely reduction. Use modified local cohomology at the real place. See [Milne, Arithmetic Duality Theorems, I.4.10](https://www.jmilne.org/math/Books/ADTnot.pdf).

Since all residual squareclasses are detected by the localizations, an element of $S_2$ has the form $2w$ for $w\in H^1(T/2)$. At a place $v$ it is locally trivial exactly when $w_v=\partial^0 z_v$ for a residual vector $z_v$. For $s=\chi_{-1},x=\chi_\lambda,y=\chi_{1-\lambda}$ the only nonzero output rows of $\partial^0$ are the even rows
$$
(s z_0+y z_1,\; xz_1+s z_2+y z_3,\; xz_3+s z_4).
$$
The global image of this matrix has dimension five. The space in $H^1(T/2)$ satisfying its local image conditions has dimension seven. A basis of the quotient is represented by $w=\chi_{714}e_2$ and $w'=\chi_{15}(e_2+e_4)$.

Let $c=\chi_{34}d_3$, an everywhere locally mod-eight-liftable residual class, and use its global $\mu_4$ Kummer lift. The integral secondary obstruction for this lift has mod-two coordinates $o=(\chi_\lambda\cup\chi_{34})(d_1+d_2)$ by the weight-four defect calculation. Then $\delta_{8\to2}(c)$ is the image of $o$ by $L/2\hookrightarrow L/4$. In fact if the lifted cochain has coboundary $4o$ modulo eight, dividing by two gives exactly this image.

To pair with $2w\in S_2$, choose local lifts $\widetilde z_v$ of $z_v$ in $T/4$ with $d\widetilde z_v=2w_v$. In the compact-support cone the cocycle $(2w,\{\widetilde z_v\})$ maps upon reduction to $(0,\{z_v\})$. Compatibility of the compact-support duality pairing with coefficients shows that its pairing with $\delta_{8\to2}(c)$ is $\sum_v\operatorname{inv}_v\langle o_v,z_v\rangle$. These terms use the local trivializations of $2w$; globally pairing just the degree-one representatives would omit them. The Hilbert symbol $(\lambda,34)_v$ is nonzero only at two and 43. The following masks use bit $j$ for $z_j$.

| Representative | $z_2$ mask | $z_{43}$ mask | Contribution at $2$ | Contribution at $43$ | Sum |
|---|---:|---:|---:|---:|---:|
| $\chi_{714}e_2$ | 2 | 4 | 1 | 1 | 0 |
| $\chi_{15}(e_2+e_4)$ | 20 | 0 | 1 | 0 | 1 |

The nonzero evaluation exhibits the generator of the one-dimensional global obstruction image. Its annihilator under the displayed perfect pairing is exactly the image of $S_3$. Thus $2\chi_{714}e_2$ lifts strictly and the other two nonzero elements outside its line fail to lift.

## A single-place test modulo sixteen

The kernel of $S_3\to S_2$ is the image under $T/2\xrightarrow{4}T/8$ of classes satisfying the local images $\partial^0 H^0(T/4)\subset H^1(T/2)$, modulo the global image. The latter is still five-dimensional because the global mod-four invariants are even. At $2,3,7,43$ all invariants modulo four are even as well. At the real place complex conjugation is congruent to the identity modulo two and splits integrally by the projectors $(1\pm c)/2$. The new mod-four invariants there have invariant lifts, so they contribute no new local boundaries. At 5 and 17 the mod-four invariant reductions span $e_0,e_2,e_4$. In addition to the prior local image their three boundaries, in the full five coordinates, are
$$
 (t,0,0,0,0),\qquad (y,y,t,x,x),\qquad (0,0,0,0,t),
$$
where $t=(\chi_{\rm cyc}-1)/4\bmod 2$ is unramified with value one at 5 and zero at 17. To check the matrix, the fourth powers of the two basis vectors are fixed modulo eight by $\operatorname{Sym}^4(g)$ for $g\equiv I\bmod 2$. The change of $e_2$ divided by four has terms $y(e_0+e_1)+x(e_3+e_4)$ by the binomial expansion of the two squares. Twisting produces $t$ on the diagonal. Hence the new global preimage has dimension eight. Its quotient by the global image has basis $w,w',v=\chi_{17}e_0$. Multiplication by two embeds $S_2\to S_3$, since the five-dimensional global boundary subspaces just identified agree. A strict lift of $2w$ has double $4w\ne0$, so $S_3\simeq\mathbb Z/4\oplus(\mathbb Z/2)^2$.

Now suppose $c$ lifts globally modulo eight and locally modulo sixteen. Choose a global mod-eight lift, with mod-two obstruction $o_{16}\in H^2(L/2)$ for its further lift. The coefficient boundary of $c$ in $H^2(L/8)$ is $4o_{16}$. Its pairing with the image of $S_2$ is zero by functoriality. The representative $4v=4\chi_{17}e_0$ admits even local trivializers at every place except five, as $v$ already belongs to the preceding $\partial^0$ images there. At five $\chi_{17}$ is the unramified quadratic character, and the trivializer $e_0$ has the required boundary $4\chi_{17}e_0$. By the same compact-support calculation, its entire pairing is
$$
 \operatorname{inv}_5\langle o_{16,5},e_0\rangle .
$$
In particular the value is independent of the global mod-eight lift. Only this test and a pairing against a strict lift of $2w$ in the order-four component can further cut the locally admissible residual classes that already lift globally modulo eight. This does not evaluate either unexplored pairing for general $c$.

**Reproduction.** Run the accompanying standard-library script, check_fine_kernel.py. It constructs the local and global linear systems, checks the two quotient bases, tests all possible trivializer masks, and computes each Hilbert bit using the local norm-residue formulas.

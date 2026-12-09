# AP116. Further global restrictions on the actual dyadic fiber $E_{96/215}$

Work on [CB72's actual fiber and lattice](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6dc5482bccb8d4d33c7baf922f5de291d8227606/research/grh-comparison/50-actual-dyadic-selmer-lifting.md). Write $L=(\operatorname{Sym}^4T_2E)^*$, $F_m=H^1(G_{\mathbb Q,S}, L/2^m)$, $K=H^1(G_{\mathbb Q,S},L)$, and $B=H^2(G_{\mathbb Q,S},L)$. In the global elliptic mod-two basis let $A=(0,0)$, $B_0=(1,0)$, and let $d_j$ be dual to $A^{4-j}B_0^j$. Put $U=\langle-1,2,3,5,7,17,43\rangle$ in the global squareclasses. CB72 proves $\dim\operatorname{im}(F_2\to F_1)=15$, $K_{\rm tors}\simeq(\mathbb Z/2)^5$, and $\operatorname{im}(F_3\to F_1)\subset U d_1\oplus U d_3$ where the containing space has dimension fourteen. Its exclusion of the additional $\chi_{10}d_4$-coset at five remains essential.

**Result.** With these actual arithmetic inputs,
$$
 \dim_{\mathbb F_2}\operatorname{im}(F_3\to F_1)\le12,\quad
 \dim_{\mathbb F_2}\operatorname{im}(F_4\to F_1)\le11,\quad
                   2\le\operatorname{rk}_{\mathbb Z_2}K\le6.
$$
There are at least three cyclic factors of $B_{\rm tors}$ of exact order four, and at least four of orders four or eight combined. A unit three-row minor of the integral global marked evaluations is impossible on this fiber. These results leave the exact global rank, higher survivors, marked scalar and real metric open.

## Actual local relation

At every off-coefficient active $p=3,5,7,17,43$ the active cusp has valuation one and $v_p(q)=2$. The Tate unit is a square in the residue field, by $q/p^2\equiv(\lambda'/16p)^2\bmod p$ for the corresponding cusp coordinate $\lambda'$. Equivalently the Tate-module action is trivial modulo two up to its quadratic splitting twist, since $E[2]$ is rational. The fourth power removes that twist. With upper and bottom vectors $e_0,e_1$, choose tame inertia sending $e_0$ to $e_0+2e_1$. Choose arithmetic Frobenius $\sigma$ with $e_0\mapsto e_0,\ e_1\mapsto p e_1$ in this untwisted representation: its initial translation is even, and multiplying it by an appropriate power in the pro-two tame inertia cancels the translation. A different such choice is allowed separately at each place.

In the local basis dual to $e_0^{4-j}e_1^j$, inertia to the $t$th power and this Frobenius have matrices
$$
 D(t)_{ij}=\binom{4-i}{j-i}(-2t)^{j-i}\quad(i\le j),\qquad
 \Phi=\operatorname{diag}(1,p^{-1},p^{-2},p^{-3},p^{-4}),
$$
with other entries of $D(t)$ zero. For $w=x(\tau),\ y=x(\sigma)$, the two-generator tame cocycle equation is
$$
 (D(p)-1)y=\left(\Phi-\sum_{t=0}^{p-1}D(t)\right)w. \tag{1}
$$
Indeed $x(\sigma\tau)=x(\tau^p\sigma)$. Conversely a pair satisfying this equation gives a local cocycle. One may use the usual tame presentation, killing wild and the non-two tame inertia. These act trivially on the even Tate coefficient and have no continuous maps into its 2-primary underlying group. The chosen values extend continuously from the dense cyclic inertia and Frobenius generators. At finite precision the target semidirect product is finite (the inertia value has 2-power order), and the tame relation gives the continuous extension to the corresponding profinite presentation. The integral extension follows by reduction at every precision.

Every residual pair from $U d_1\oplus U d_3$ has all even coordinates of $y,w$ zero modulo two in **any** local Tate basis. Indeed this subspace of the dual is the annihilator of the squares of all quadratic binary forms, which span the monomials of even index in characteristic two. The mod-two action is trivial so coboundaries do not change these residual bits.

## Two equations at modulus eight and one more at modulus sixteen

If $p=5,17$, row 2 on the left of (1) is $-4p y_3+4p^2y_4$. On the right its summands are $(p^{-2}-p)w_2,\ 4(\sum t) w_3,\ -4(\sum t^2)w_4$. They all vanish modulo eight since $p\equiv1\bmod4$, $w_2,w_4$ are even, and $\sum t=p(p-1)/2$. Thus every modulus-eight lift satisfies $y_3=0\bmod2$. At $p=17$, row 0 on the left reduces to $-8p y_1\bmod16$ since $y_2$ is even. The right-hand summands have coefficients $1-p,8\sum t,-24\sum t^2,32\sum t^3,-16\sum t^4$, and $w_2$ is even. All vanish modulo sixteen. Hence $y_1=0\bmod2$ also.

At 5 the local bottom is $A+B_0$, as established in CB72. Choose the top reducing to $A$. Since $A(A+B_0)^3=A^4+A^3B_0+A^2B_0^2+AB_0^3$ in characteristic two, the first local condition on a residual class $a d_1+b d_3$ is $(a+b)(\sigma_5)=0$. At 17 the parameter reduces to one and the nodal cubic is $y^2=x(x-1)^2$; the smooth nonidentity 2-torsion is $(0,0)=A$, the mod-two multiplicative bottom. Choose the local top reducing to $B_0$. The two conditions at 17 are $a(\sigma_{17})=0$ and $b(\sigma_{17})=0$, respectively. Such choices of integral generators lift the indicated mod-two generators, and the even Frobenius translation is again cancelled.

These are three independent global bits on $U^2$. To see this without computing Frobenius choices on ramified squareclasses, use the three witnesses $(a,b)=(0,\chi_2),(\chi_3,0),(0,\chi_3)$. All are unramified at 5 and 17. The Legendre symbols satisfy $(2|5)=(3|5)=(3|17)=-1,\ (2|17)=1$. With rows ordered as the two modulus-eight tests then the modulus-sixteen test, the resulting matrix has columns $(1,0,0),(1,1,0),(1,0,1)$. This proves the asserted upper bounds on reduction images. The injection $K/2K\hookrightarrow F_1$ and its five torsion dimensions give the rank bound. From the coefficient exact sequences the drop in $\dim\operatorname{im}(F_n\to F_1)$ between $n$ and $n+1$ counts the factors of $B_{\rm tors}$ of exact order $2^n$, as in CB72. Thus the drops from 15 to at most 12 and to at most 11 prove the assertions on order four and the combined orders. They do not prove that any factor has exact order eight.

## Exact scope of these local restrictions

The [companion program](check_dyadic_lifting.py) tests each of the 16 parity quadruples $(y_1,y_3,w_1,w_3)$ in (1). Multiply (1) by the odd scalar $p^4$ to write the relation as an integer matrix $M$ on the ten coordinates. For a parity vector $r$, testing lifted coefficients modulo $2^m$ means $Mr\in 2M\mathbb Z_2^{10}+2^m\mathbb Z_2^5$. For genuine integral lifts omit the second summand. The matrix has row rank five, since $\Phi-\sum D(t)$ is triangular with nonzero diagonal $p^{-j}-p$. Integer column Hermite normal form gives a basis, and a vector belongs over $\mathbb Z_2$ exactly when its coordinates in that basis have odd denominator. This is a finite exact test also for integral lifts.

| Place | Modulo 4 | Modulo 8 | Modulo 16 and integral |
|---|---|---|---|
| 3, 7, 43 | all four bits free | all four bits free | all four bits free |
| 5 | all four bits free | $y_3=0$ | $y_3=0$ |
| 17 | all four bits free | $y_3=0$ | $y_1=y_3=0$ |

In particular the inertia bits themselves remain free. The Frobenius coordinates in (1) are essential. At 2 all localized members of the mod-four survivor image already lift integrally by CB72. At the real place complex conjugation on $T_2E$ is trivial modulo two, and $(1\pm c)/2$ split its two integral eigenlines. In this basis both odd rows of the dual fourth symmetric power have sign minus, so their mod-two classes lift integrally by the cyclic group cocycle equation. Outside $S$ unramified local classes lift unramified by cohomological dimension one for the unramified group. Consequently the dimensions of the subspaces of CB72's 15 known global mod-four survivors admitting **separate local lifts at every place** are exactly 12 modulo eight and 11 modulo sixteen and integrally. Global compatibility of those lifts has not been proved.

### Explicit description of the eleven-dimensional space

Write $\ell_p(d)\in\mathbf F_2$ for the value of the quadratic character of $d\in U$ at the normalized Frobenius. At $p=5,17$ take $\sqrt q=p r$ with $r$ a unit. The Kummer cocycle of $q$ is twice that of $\sqrt q$ upon choosing compatible roots. A change of top Tate generator adds a multiple of $p-1$ on Frobenius, and $(p-1)/2$ is even. The normalized Frobenius therefore has trivial quadratic character for $\sqrt q$. Thus $\ell_p(p)=\ell_p(r)$, while a unit is evaluated by its ordinary Legendre symbol. From $q\sim j^{-1}\sim (\lambda'/16)^2$ to leading residue at the cusp, $r\equiv\pm\lambda'/(16p)\pmod p$. At 5 take $\lambda'=1/\lambda$, giving $r\equiv\pm3$. At 17 take $\lambda'=1-\lambda$, giving $r\equiv\pm4$. The ambiguity of sign has no quadratic effect at these primes. In the ordered squareclass basis $(-1,2,3,5,7,17,43)$ this gives
$$
 \ell_5=(0,1,1,1,1,1,1),\qquad
 \ell_{17}=(0,0,1,1,1,0,0).
$$
The eleven-dimensional space consists exactly of $a d_1+b d_3$ satisfying $\ell_5(a+b)=\ell_{17}(a)=\ell_{17}(b)=0$. This also determines its entire image at two. The squareclasses $-7$ and $129=3\cdot43$ are dyadic squares and have independent images $(1,1),(0,1)$ under $(\ell_5,\ell_{17})$. Thus one can prescribe all three dyadic squareclass coordinates on each of $a,b$ and adjust both odd-prime rows to zero without changing the dyadic localization. All six residual local dimensions at two occur on this everywhere locally liftable space. Whether all six come from integral global classes remains open.

## Unit three-row minors at two

The localization at 2 of $U d_1\oplus U d_3$ has dimension six (each odd row is in the local squareclass space on $-1,2,5$). Four dimensions in this six-dimensional space come from genuine global torsion, and hence vanish in every pairing with an integral primal row. Indeed the integral Bockstein of $v\in H^0(G,L/2)$ gives these order-two global torsion classes. Its mod-two localization is $(\sigma\tilde v-\tilde v)/2\bmod2$. In CB72's actual mod-four action $\chi_{1-\lambda}=0$ at two, while $\chi_{-1}$ and $\chi_\lambda=\chi_{10}$ are independent. In the two odd coordinates the formula is
$$
        (\chi_{-1}v_1+\chi_{10}v_2,\ 
          \chi_{-1}v_3+\chi_{10}v_4).
$$
Its image has dimension four. Local integral cups against these torsion classes vanish in the torsion-free $H^2(\mathbb Q_2,\mathbb Z_2(1))$, hence so do their mod-two reductions. Consequently the mod-two evaluation on *any* integral primal rows has rank at most two on genuine integral global duals. Only the two values in $(H^1(\mathbb Q_2,\mathbb F_2)/\langle\chi_{-1},\chi_{10}\rangle)^{\oplus2}$ can contribute. In particular every integral three-row evaluation minor in CB70 has even determinant, independently of the precise global rank. If the total marked evaluation has rational rank three, its determinant valuation is at least one. Its optimized scalar exponent is the difference of the three- and two-row valuations, so this alone gives no positive lower bound for that difference.

## Off-coefficient compensation on the same fiber

Every odd active prime has $d'_p=1$ and a square residue, placing the off-coefficient valuation ideal $I_{p,2}$ in the primitive-top case of AP114. The three off-place channel minima at $\ell=2$ are exactly zero. The actual scalar rows are $f=(-334,311,23)/3$ of valuations $(1,0,0)$. For a prescribed scalar of valuation $w$, the CB57 three-equation minimum of the sum of off-place logarithmic norms is
$$
                     \big((-w-1)_+ +2(-w)_+\big)\log2 .
$$
It is zero at unit scalar and $2\log2$ at scalar valuation minus one. The higher local and global obstructions above therefore carry information beyond these three indexed compensation equations. No primitive reduced normalization is imposed here.

### A tame restriction for every even symmetric power

Let $p$ be odd and $k\ge2$ even. In a Tate frame for the dual of the ordinary $k$th symmetric power, assume that a tame generator has parameter $n$ with $a=v_2(n)\ge1$ and a lift of Frobenius acts by $\mathrm{diag}(p^{-i})_{i=0}^k$. For example, on an even symmetric power the quadratic splitting twist disappears, and the required Frobenius frame exists when the unit cocycle on Frobenius is a multiple of the inertia parameter in $\mathbf Z_2$. Let $y,w$ be the values of a lifted cocycle on this Frobenius and tame generator. Suppose both residual values annihilate the squares of the degree-$k/2$ forms. Equivalently, all even monomial coordinates of $y,w$ are even, in any integral frame. For every even $0\le i\le k-2$ put $j=v_2(k-i)$. Then
$$
 v_2(p-1)\ge a+j,\qquad
 \text{lift modulo }2^{a+j+1}
 \quad\Longrightarrow\quad y_{i+1}\equiv0\pmod2 .
$$
The assertion uses the chosen diagonal Frobenius lift. Functorial statements on global classes must retain that choice.

Indeed let $D(t)_{i,i+l}=\binom{k-i}{l}(-nt)^l$ for $l\ge0$, with zeros below the diagonal. The tame group relation gives
$$
 (D(p)-1)y=\left(F-\sum_{t=0}^{p-1}D(t)\right)w .
$$
Since $l\binom{k-i}{l}=(k-i)\binom{k-i-1}{l-1}$, the coefficient of an $l$th off-diagonal entry is divisible by $2^{al+j-v_2(l)}$ for $l\ge1$. For $l\ge3$ this is divisible by $2^{a+j+1}$. The $l=2$ term also disappears because the coordinate $i+2$ is even. The diagonal on the right is $(p^{-i}-p)w_i$, which vanishes modulo $2^{a+j+1}$ since $p\equiv1\pmod{2^{a+j}}$ and $w_i$ is even. Its $l=1$ term vanishes since $\sum_{t=0}^{p-1}t$ is even for $p\equiv1\pmod4$. On the left only $-(k-i)np\,y_{i+1}$ remains, and its coefficient has valuation exactly $a+j$. This proves the claim. With $k=4,a=1$ the entries $i=2,0$ recover the modulus-eight and modulus-sixteen restrictions above. The preceding full lattice tests determine sufficiency at the five actual odd places of that fiber.

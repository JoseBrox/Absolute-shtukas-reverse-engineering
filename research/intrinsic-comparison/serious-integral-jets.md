# CP-S18-J. Descending a Laurent restriction and retaining every odd place

16 December 2026 · Support · F0.7a / F0.7b · [Original note](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/34ca5f277db074f30787729f53ee217f60adce68/research/intrinsic-comparison/serious-integral-jets.md) · [Main audit and scope](../../checkpoints/CP-118-small-primes-and-crossings.md)

Use the four-leg cluster $C$ and the crossing $S(A,B)=I_A^{ac}\otimes I_B^{bd}$ in [Serious Integers, wave 24, audit §§1, 4](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-24/crossed_wires/audit.md). Write $T\rightsquigarrow S$ for four Laurent polynomial matrices acting separately, with output in nonnegative powers of the parameter and constant term $S$. An exact restriction uses constant matrices. All tensor powers regroup legs at their original sites. These are ordinary tensor products without conjugation.

**Results.** Let $k\ge1$ and $b_k=[z^{\lfloor9k/2\rfloor}]\,(1+z+\cdots+z^9)^k$. The entries in the second and third columns are overheads $c$ in the two different maps
$$
 C^{\otimes(4k+c)}\rightsquigarrow S(10^k,7^k),
 \qquad
 C^{\otimes(4k+c)}\longrightarrow S(b_k,7^k)\quad\text{exactly}.
$$

| Coefficient ring | Degeneration | Exact restriction |
|---|---:|---:|
| Characteristic-zero field containing $i$ | 0 | 0 |
| Any characteristic-zero field | 2 | 2 |
| Any $\mathbb Z[1/2]$-algebra with a chosen square root of $-1$ | 0 | 8 |
| Any $\mathbb Z[1/2]$-algebra | 2 | 8 |

In the last row **one set of maps works for every odd prime and every depth at once**. For exact restriction over a localization at any finite list of odd primes, six extra copies suffice. The integral arguments for the two columns are different. We also obtain a sharp rank formula for the standard field-extension catalyst in §4. None of these bounds asserts that four unaided copies work over $\mathbb Q$.

## 1. Auditing the jet over a ring

The seven-class construction is due to the cited external work. Here are the details needed to use it over a commutative ring, including rings with zero divisors. Assume $2$ invertible, $i^2=-1$ and choose units $u,v$ with
$$
 u^4-1,\ v^4-1,\ u^2-v^2,\ (uv)^2-1,\ \sigma,\ \sigma-4,\ \sigma+4
 \quad\text{units},\qquad \kappa^2=\sigma=u^2+u^{-2}+v^2+v^{-2}.
$$
Set $A=u+u^{-1}, B=u-u^{-1}, D=v-v^{-1}, E=v+v^{-1}, L=2/\kappa$. Use four-vectors indexed by the two low bits of $x\in\{0,\ldots,15\}$, writing $\chi_y(x)=(-1)^{x\cdot y}$ with binary dot product. Take
$$
 a=(LA,-LE,A,E),\qquad b=(iLD,-iLB,B,D),\qquad
 R=(EB,AD,iL^2DE,-iL^2AB).
$$
We have absorbed a common unit into $R$. Write $j=x\bmod4$, $s_j=a_j^2-2$,
$$
 t_x=(\chi_4(x)a_j+\chi_{12}(x)b_j)/2,\qquad
 \rho_x=R_j/t_x^3 .
$$
Here $a_j^2-b_j^2=4$ and the substitutions by XOR with $4,8$ act on $t$ by negation and inversion. Within each quartet all differences are units, using $a_j,b_j$ units. Across quartets use $t_x^2+t_x^{-2}=s_j$. The six differences in order $23,02,13,03,12,01$ are
$$
 D_0,\ (L^2-1)A^2,\ (L^2-1)E^2,\ -(L^2+1)D^2,\ -(L^2+1)B^2,\ L^2D_0,
 \qquad D_0=(u^2-v^2)((uv)^2-1)/(uv)^2.
$$
They are units. Thus all node differences are units, also on reduction.

For the three triples $(F,h,q(t))$ take
$$
 (R,1,1),\qquad(Ra,2,t+t^{-1}),\qquad(Rb,3,t-t^{-1}),
$$
where products of vectors are entrywise. For each sign $\eta=\pm1$ set
$$
 \alpha=F_0s_0-\eta F_hs_h,\quad \beta=-F_0+\eta F_h,\quad
 H(t)=t^3 q(t)(\alpha+\beta(t^2+t^{-2})).
$$
The seventh polynomial is $H(t)=t^5-t$. These are ordinary polynomials of degree at most six. For each of the first six,
$F_j(\alpha+\beta s_j)$ has parity $\eta$ under $j\mapsto j\mathbin{\mathrm{xor}}h$. Indeed the first pair has this parity by substitution, and for the other pair the same follows on expanding with
$$
 D_{jk}+D_{j\mathbin{\mathrm{xor}}h,k\mathbin{\mathrm{xor}}h}=0,
 \qquad D_{jk}=F_j F_k(s_j-s_k).
$$
For an explicit check, use the displayed differences for the two choices of $k\ne0,h$ with $j=0$. The paired products of the $F$'s cancel the factors in the differences using $A^2+D^2=E^2+B^2=\sigma$, $L^2\sigma=4$, $i^2=-1$. The remaining ordered pairs follow by antisymmetry or shifting. The [symbolic check](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-24/crossed_wires/symbolic.py) expands all the identities as integral Laurent polynomials after clearing powers of the unit $\sigma$. We reran it at the pin. This verification uses no division by a possible odd nonunit.

The inverse Walsh supports of $\rho_x H(t_x)$ are therefore contained in disjoint classes
$$
 \{0,2\},\{1,3\},\quad\{4,5\},\{6,7\},\quad
 \{12,15\},\{13,14\},\quad\{8,9,10,11\}.
$$
Indeed $t+t^{-1}, t-t^{-1}$ and $t^2-t^{-2}$ contribute the characters $4,12,8$ and the respective quartet factors $a,b,ab$. A parity on the two low bits restricts the transform to the compatible character pair. All this uses the invertible Walsh normalization $1/16$.

Choose a pivot $t_*$ with $t_x-t_*$ and every $H(t_*)$ units. In each class $j$ take the inverse Walsh coefficients $c_y$ for $\rho_x H_j(t_x)/H_j(t_*)$ within that class. Reuse $j$ now for one of the seven classes. Put
$$
 z_x=(t_x-t_*)^{-1},\qquad
 w_x=z_x^6\Big/\left(\rho_x\prod_{x'\ne x}(z_x-z_{x'})\right).
$$
For $0\le e\le9$ the sum
$$
 \sum_x w_x z_x^e \sum_{y\in j}\chi_y(x)c_y
      =[e=9]
$$
extracts the degree-15 coefficient of $Z^{e+6}H_j(t_*+1/Z)/H_j(t_*)$ by interpolation. The numerator after multiplying by $Z^6$ is monic of degree six. Vandermonde interpolation holds over this ring since the node differences are units. Take first and third leg columns $(z_x^a\varepsilon^a)_{0\le a\le9}$ and $(w_x z_x^{9-b}\varepsilon^{-b})_{0\le b\le9}$. The second and fourth take $y$ to its class with respective weights $1,c_y$. The $(a,j,b,j')$ entry has $j=j'$ or vanishes, and has only degree $a-b$. The moments above prove pole cancellation and the desired constant.

Over $\mathbb Q(i)$ a working choice from the source is $(u,v,\kappa,t_*)=(4/7,3/5,1073/420,2)$. The [two exact members](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-24/crossed_wires/jets.py) and [original four-copy overhead](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-24/crossed_wires/descent.py) were checked at the same pin. No real-field exclusion beyond the restricted families there is used.

## 2. Two simultaneous integral constructions

### A single jet at every odd place with no extra cost beyond quadratic descent

Put $D=\mathbb Z[1/2,i]$ and work over $D((s))$. All uses of order below refer to the least exponent of $s$. A nonzero leading coefficient which is a unit of $D$ gives a Laurent series unit. Choose
$$
 u=s,\qquad v=s^2,\qquad
 \kappa=s^{-2}\sqrt{1+s^2+s^6+s^8}
$$
where the square root with constant term one is found recursively, dividing only by two. All §1 unit conditions on $u,v,\sigma$ now follow by their leading terms. This choice avoids needing a large residue field.

Use $t_*=t_0+s^{20}$. The key observation is that every $H(t_0)$ is a unit. For the six polynomials this follows from $\alpha+\beta s_0=\eta F_h(s_0-s_h)$ and $q(t_0)=1,a_0$ or $b_0$. For the seventh use $t_0^5-t_0=t_0^3 a_0 b_0$. We record bounds to make the specialization effective.

* The orders of $a,b,R$ in order are $(1,0,-1,-2),(0,1,-1,-2),(-3,-3,0,2)$. The nodes have orders between $-2$ and $2$ by inversion, and $t_0$ has order zero. The six nonzero differences of the $s_j$ have orders $-4,-2,-4,-4,-2,0$ in the order of §1. For nodes in distinct quartets, the difference of $t^2+t^{-2}$ factors as their difference times a series of order at least $-6$. Hence the node difference has order at most six. In one quartet use $\pm 2t_x$ or $\pm a_j,\pm b_j$. In particular $t_x-t_*$ is a unit of order at most 20.
* Every coefficient of each $H$ has order at least $-9$ by the formulas for $F,s_j$. By the preceding evaluation $H(t_0)$ has order at most five. Thus replacing $t_0$ by $t_*$ changes its value by a term of order at least eleven, preserving its leading unit. This proves the pivot conditions.

Set $\varepsilon=s^{21}$. In a positive order $e=a-b>0$ the unscaled entry before multiplication by $\varepsilon^e$ is the interpolation sum with numerator
$$
 Z^{15+e}\,\frac{H_j(t_*+1/Z)}{H_j(t_*)}
    =\sum_{l=0}^6 \beta_l Z^{15+e-l}.
$$
Here $\beta_0=1$, and the other coefficients have order at least $-14$ since $t_*$ has order zero. The interpolation functional on $Z^{15+m}$ for $m\ge0$ is the complete homogeneous polynomial of degree $m$ in the sixteen $z_x$. Indeed the first sixteen moments are zero through degree fourteen and one in degree fifteen. The recurrence with characteristic polynomial $\prod_x(Z-z_x)$ then gives the generating series $1/\prod_x(1-z_x Y)$ starting at degree fifteen. Smaller degrees contribute zero. Since each $z_x$ has order at least $-20$, the unscaled entry has order at least $-20e$. Thus every positive order tends to zero after substitution in the formal sense. The exact zero and unit identities in the other orders persist.

Finally truncate the **four individual matrices**. If all entries have order at least $-B$, $B\ge0$, retaining exponents through $3B$ leaves the full output through degree zero unchanged, since each omitted term meets only three other entries. This is effective by the preceding formulas. For instance $B=500$ suffices. The $z_x$ have order at most two and $z_x-z_{x'}$ has order at most ten by the node difference formula. The orders of $\rho_x$ lie in $[-9,8]$, those of $w_x$ are at least $-278$, and those of $c_y$ are at least $-35$ by evaluation. The third-leg order is therefore at least $-278-20(9-b)-21b\ge-467$. This gives Laurent **polynomials** over $D$ for four copies. Take powers, then descend just once by [CP-S18-X](serious-quadratic-descent.md). Base change gives the first column of the table even over nonreduced rings. Evaluation of these truncated matrices at $s=1$ need not retain triangularity, which motivates the separate construction below.

### Exact triangular slices at every odd place

First take **any finite set** $B$ of odd primes. Work over $R=\mathbb Z$ localized by inverting the integers coprime to every member of $B$. For $B$ empty use the rational solution. Otherwise adjoin $i$ and then $\alpha$ with $\alpha^2=d$ where $d\in R[i]$ is chosen nonsquare in every residue field above $B$. Such an element exists by the Chinese remainder theorem at the finitely many distinct maximal ideals. In the new algebra $A=R[i,\alpha]$ (free tower by monic relations), residue fields have order $q=p^2$ or $p^4$ according as $p$ splits or stays inert in the first step. In particular $q=25$ or $q\ge49$. For a finite integral algebra over this semilocal ring every maximal ideal contracts to a maximal ideal, so checking units in these residue fields suffices.

In each residue field choose $u,v$. For $t^4\ne1$, the values $t^2+t^{-2}$ from nonzero $t$ have fibres exactly $\{\pm t,\pm t^{-1}\}$, by solving the quadratic in $t^2$. There are $(q-5)/4$ values. Once the first is chosen at most four are excluded for the second by equality and by requiring their sum outside $\{0,4,-4\}$. This suffices for $q\ge49$. At $q=25$ take the values $1,\sqrt3$, with a choice of sign of the latter. They arise from $t^2$ of orders six and twelve in the cyclic group of order 24. Indeed for a primitive twelfth root $z$, $(z+z^{-1})^2=3$. The sum $1+\sqrt3$ is nonsquare, since its norm to $\mathbb F_5$ is $-2=3$ there. All exclusions hold.

Lift these choices into $A$ by CRT. Adjoin $\kappa$ by the third monic quadratic relation $\kappa^2=\sigma$. In every resulting residue field the cardinality now exceeds $16+7\cdot6=58$. Indeed the case 25 grew to 625, and the next possible $q$ is at least 81 since 7 stays inert in $\mathbb Z[i]$. All seven polynomials are nonzero over each field. For the six parity polynomials $\alpha+\beta s_0=\eta F_h(s_0-s_h)$ is a unit, where $\alpha$ here denotes the parity coefficient. Thus we can avoid the sixteen nodes and all polynomial roots and lift a pivot by CRT. All unit conditions of §1 hold. Apply the jet and [quadratic descent](serious-quadratic-descent.md) down the three steps, **after** taking the $k$th power. This proves the assertion over $R$ with six extra copies, since two is invertible there. No field factor needs to be selected after descent.

For a global construction over $\mathbb Z[1/2]$, first use the fixed rational solution with descent and pad by scalar restrictions to $4k+6$ copies. Only a fixed finite set $B$ of odd primes divides its denominators. Indeed taking powers, descending and evaluating use only addition and multiplication and the fixed denominators, including two. Taking the second chart over the preceding $R$ avoids all of $B$. Clear odd denominators in the two sets of four maps separately, yielding images with leading terms $D_1 S,D_2 S$ for coprime positive odd integers $D_1,D_2$ depending on $k$. Each $D_j$ is the product of the four clearing integers for that chart. Use two further cluster copies to produce a common two-letter diagonal. To see the latter, for $x=(x_1,x_2)$ retain only $x_1=x_2=s$ at the first site with output $s$, and output $x_1$ at the third. The other sites sum with signs $(-1)^{y_1 t},(-1)^{y_2 t'}$ on the respective output letters. The factor $4[s=t=t']$ is normalized on one leg. Use the diagonal to select the same chart at all four sites, inserting Bézout coefficients on one leg and discarding the tags. No mixed choices occur. The leading term is $S$ and there are no negative powers. This also gives an eight-copy overhead for a jet simultaneously at **all** odd places, with the original triangular shape preserved. The Bézout coefficients concern the leading terms only.

## 3. Exact extraction without an interpolation label

In either of the two triangular charts evaluate the original jet at $\varepsilon=1$. The pair of row indices $a,b$ is lower triangular, with diagonal one at equal classes. On the $k$th power keep the sequences satisfying $\sum a_i=\lfloor9k/2\rfloor$ at the first leg and the same condition on the third. The inequalities $a_i\ge b_i$ and equality of sums force coordinatewise equality. Hence this is an **exact** restriction with sizes $b_k,7^k$. Apply the same descent and combination. More generally one may use any antichain of the product order, and any family of lower triangular slices with the desired common scalar diagonal and no off-class entries.

The central coefficient is largest, since convolution with an interval of ones preserves symmetry and unimodality by subtraction of consecutive sums. It is at least $10^k/(9k+1)$, and even of order at least $10^k/\sqrt k$ by Chebyshev on the sum of $k$ independent uniform digits. In particular every exact family in the table has limiting rate at least $\log_2(70)/8$. These concrete finite bounds improve the interpolation overhead for this construction. The small exact checker [here](../../computations/CP-S18/check.py) records first crossings of $3/4$ **within these families only**. All of these maps act on weight-one labels as in [CP110-B §2](planar-obstruction.md). Their odd-place integrality permits functorial coefficient operations on free labels there. Neither uniform Archimedean norm control nor an integral-at-two construction is claimed.

## 4. General finite extension overhead

For $m\ge2$ sites and a degree-$l$ finite separable field extension $E/K$ of an infinite field, the standard separability tensor $\Omega_m\in E^{\otimes_K m}$ used for descent has **exact ordinary tensor rank**
$$
                              (m-1)(l-1)+1.
$$
The tensor is characterized by equal actions of $E$ on every leg and multiplication to $1$. After separable splitting, it is the sum of the $m$-fold powers of the primitive idempotents. This follows by testing the leg actions with each idempotent and then multiplying. Existence over $K$ follows from the same linear equations by scalar extension and uniqueness. Under the nondegenerate trace pairing on each leg its form is $\operatorname{Tr}_{E/K}(x_1\cdots x_m)$, by the split formula.

For the upper bound write the inputs in powers of a primitive element, as polynomials of degree $<l$. Interpolate the product of the first $m-1$ polynomials at $(m-1)(l-1)+1$ distinct elements of $K$. Evaluation factors over the inputs and pairing each interpolant with the last input is linear. For the lower bound the case $m=2$ is the trace pairing. In any decomposition the first factors span the full dual, since contraction by any nonzero vector leaves a nonzero form. Kill $l-1$ independent factors by such a vector. The contracted form has the same rank as the $(m-1)$-site form by absorbing multiplication by the nonzero element at the next site. Induction proves the bound.

For four sites this replaces the simple $l^3$ diagonal size bound by $3l-2$, optimal for generating **that tensor from a diagonal by exact restriction**. Two cluster copies per binary diagonal digit give overhead $2\lceil\log_2(3l-2)\rceil$. One lifts every entry of an extension map by regular multiplication on the auxiliary leg, retaining all cancellations, and extracts a nonzero coordinate at the end for a base-defined target. A cold price also cancels this common finite tensor on both sides. This argument concerns field rank. The trace pairing and the interpolation nodes may cost denominators at finite places. The direct quadratic construction avoids those charges away from two. The proof uses the classical interpolation and substitution arguments for multiplication tensors. No priority claim is intended.

# CP108-W. Frobenius, determinant losses and placed cuts

15 December 2026 · Main/D · [Chapter 65](../../manuscript/65-witt-frobenius.md) · [CP108-D](anchored-flags.md) · [Support's finite spectra](ulam-witt-smith.md) · [CP103-T](tree-adelic-comparison.md)

We work with the integral free labels of Chapter 65, retaining the placements and the primitive lattices of the marks. All statements about the interacting flags below are on the **replacement labels**. The first three sections work for arbitrary integral coefficient maps. We give an exact reading at every positive weight and every two-site distance. In particular a finite arithmetic loss becomes the first variation of an actual placed value. No global existence theorem for placed functions is used.

## 1. Which Frobenius recovers the array?

Write $I$ for the augmentation ideal of $\Gamma(L)$ and $Q_d=(I/I^2)_d$, $d>0$. Use the covariant label convention of CP103-W. For a curve $H_x$ on a label $x$, put $h_d(x)=[t^d]H_x$. There are canonical integral identifications and formulas
$$
 \begin{aligned}
 L&\simeq Q_d,\quad x\longmapsto \overline{h_d(x)},&
 Q_d(\Gamma(B))&=B,\\
 A_m:Q_d&\longrightarrow Q_{md},\quad x\longmapsto mx,&
 V_m^*:Q_{md}&\longrightarrow Q_d,\quad x\longmapsto x,\\
 B_m(q)|_{Q_d}&=[m]_{q^d},&
 D_m(q)|_{Q_d}&=[m]_q^d.
 \end{aligned}                                                    \tag{1}
$$
Indeed $H_{x+y}=H_xH_y$ proves additivity modulo products, and polynomial generators give a basis. The logarithmic ghost $P_d(x)$ has linear part $d h_d(x)$. Apply $A_mP_d=P_{md}$ and cancel $d$ in the torsion-free quotient. The other formulas follow by substitution. In particular the divided linear map of Frobenius is canonical over the integers and compatible with composition. Reducing the undivided $A_p$ first gives zero here. On the primitive side $A_pP_d=P_{pd}$ and $P_{pd}\equiv P_d^p\bmod p$. These are distinct readings.

For a separately additive $s$-input curve law of Chapter 65, $s\ge1$, take degree $d$ in each input and quotient **each input separately** by its decomposables. On one output generator the resulting coefficient tensor is
$$
                            d^{s-1} T,                             \tag{2}
$$
where $T$ is the integral coefficient array of the law. To prove this, the law carries an output ghost to the sum with coefficients $T$ of products of the input ghosts. Every product of positive-weight output generators maps to a decomposable in every input by separate homogeneity. Thus on the quotients the equality is $d$ times the desired array equals $d^sT$. This proves (2) integrally, including at the bad primes. Equivalently substitution of the Frobenius identity at each slot gives $m$ times the result at $md$ equal to $m^s$ times the result at $d$.

The factor must be removed **before** base change to characteristic dividing $d$. After division these arrays respect all placements, basis changes, grouping, contractions and equality of laws by the multilinear identities of CP103-U. For instance composition in one slot gives $d^{s-1}d^{t-1}=d^{(s+t-1)-1}$. Contract the recovered arrays with the labeled evaluation pairing. A rational law requires its denominator. On a finite label over $\mathbb Z_p$ the primitive marks reduce from integral coordinates, so the scalar Frobenius on the residue extension preserves them and twists every matrix test. This is the numerical symmetry of [CP-S17-R](ulam-rank-frobenius.md). It neither implements fixed-threshold dilation nor supplies the higher precision descent hypotheses from residue ranks alone.

## 2. A placed formula on every cut

Regroup an integral placed array on either side of any bipartition to obtain a nonzero matrix $T$ of rational rank $r$. Use orthonormal integral bases. Let $a_{p,i}$ be its finite Smith exponents, $L_p(T)=\sum_{i=1}^r a_{p,i}$ and $w>0$ the two-site distance. With $v(p)=\log p$ the CP103-T matrix value and geometric value are
$$
 P_{p,\lambda}=w\log\sum_{i=1}^r e^{-\lambda(\log p)a_{p,i}/w},
 \qquad H=w\log r.
$$
This follows by maximizing the entropy of the Smith labels minus their mean cost, or by direct differentiation. Put $D_p=H-P_{p,\lambda}$. Differentiation gives
$$
 D_p'(0)=\frac{\log p}{r}L_p(T),\qquad
 D_p''(\lambda)=-\frac{(\log p)^2}{w}\operatorname{Var}_{\lambda}(a_{p,i}),
                                                               \tag{3}
$$
where the measure is proportional to the displayed exponentials. Thus $0\le D_p(\lambda)\le\lambda D_p'(0)$ for $\lambda\ge0$. This detects the **whole** local length at every distance. The Gibbs variance describes the exact strictness.

Let $K$ and $U$ be the saturated kernel and image lattices, and $\sigma_i$ the positive singular values in ordinary coordinates. Then
$$
 \begin{aligned}
 \sum_p D_p'(0)&=\frac{\sum_i\log \sigma_i-\log\operatorname{vol}K-
                        \log\operatorname{vol}U}{r}\\
 &\le \log\|T\|_{\rm F}-\tfrac12\log r
       -\frac{\log\operatorname{vol}K+\log\operatorname{vol}U}{r}.
 \end{aligned}                                                     \tag{4}
$$
Indeed the projection of the source lattice off its kernel has covolume $1/\operatorname{vol}K$, by extending a primitive basis. The product of singular values takes this to the actual image covolume. Compare with its saturation and apply arithmetic-geometric means to $\sigma_i^2$. Both subtracted logs are nonnegative by integral minors. Multiplication by $\lambda$ bounds the full finite-place gap, simultaneously for every cut of any fixed array. Different flattenings need not compute the value of the original multi-site tensor.

## 3. Reading the same loss in the full Hopf tower

For $d>0$ let $N_{r,d}$ count ordered $r$-tuples of partitions of total size $d$ and let $c_{r,d}$ be the sum of the lengths of their first partitions. These are positive for $r>0$. Now actually apply the pure weight functor to the recovered unary matrix. In integral bases, at every prime,
$$
    \operatorname{rk}\Gamma_d(T)=N_{r,d},\qquad
    L_p(\Gamma_d(T))=c_{r,d}L_p(T).                                \tag{5}
$$
Indeed take integral Smith bases locally. Inactive label monomials vanish and the active target is a direct summand. On the active square the ghost monomials diagonalize rationally with eigenvalues $\prod_i p^{a_{p,i}\ell(\lambda_i)}$ up to units. Taking the determinant in equal bases is legitimate, including at $p\mid d$. This argument computes the sum, without replacing an integral Smith basis by ghosts. For individual exponents use [CP-S17-W §4](ulam-witt-smith.md). The same proof in a typical sector uses the allowed digit monomials in place of partitions and their total multiplicity on the first label in place of $c_{r,d}$.

Consequently, for the two-site placement of the pure weight map, at **any** positive distance,
$$
          \frac{N_{r,d}}{c_{r,d}}D_{\Gamma_d(T),p}'(0)
                         = r D_{T,p}'(0).                         \tag{6}
$$
Take the derivative before normalization. At finite $\lambda$ the same normalized left side with $D(\lambda)/\lambda$ is bounded above by the right side, and equality of finite-temperature profiles is unnecessary. The norm calculation in CP103-M recovers a log covolume of a rank $r$ sublattice by dividing the induced positive weight log covolume at $q=1$ by $c_{r,d}$. Thus the minima and split prescriptions in CP108-D can equally be evaluated by these normalized real volumes, **on each actual part using its own rank**. Assign zero log volume for rank zero. The choice of which metrics and splittings to use is extra arithmetic structure. Hopf identities alone do not prescribe it.

## 4. A single entropy bound for the flag tests, at every weight

Work first on one of the finite labels $L$ of CP108-D, of dimension $b$. For a successive test with initial steps $U_j$ in separate rows and added integer columns $v_i$, put $S_0=\bigoplus_j U_j$, $S_i=S_{i-1}+v_i L_{\mathbb Q}$. Write $\Lambda$ for intersection with the ambient row lattice. Use the genuine integral maps
$$
             T_i:\Lambda(S_{i-1})\oplus L\longrightarrow\Lambda(S_i),
                         \quad (x,y)\mapsto x+v_i y.
$$
Their local lengths are exactly the successive saturation losses. They are defined on labels and are read by (1), even for a nontrivial kernel. Use arbitrary primitive integral bases for these two-site arrays. In the following sum omit rank-zero maps. If the last space is full, then for **every** $d>0$, all distances and $\lambda>0$,
$$
 \begin{aligned}
 \frac1b\sum_{i,p}\frac{N_{r_i,d}}{c_{r_i,d}}
          \frac{D_{\Gamma_d(T_i),p}(\lambda)}{\lambda}
 &\le \frac1b\sum_{i,p}L_p(T_i)\log p\\
 &\le \max_z\sum_{j,a}z_{ja}\log\frac{|[I\mid v]_{ja}|}{z_{ja}} .
 \end{aligned}                                                     \tag{7}
$$
Here $r_i=\operatorname{rk}T_i$. The maximum has row sums one, support in $[I\mid v]$, identity masses $\dim U_j/b$ and added masses $(\dim S_i-\dim S_{i-1})/b$. Zero entries contribute zero. The first inequality is sharp as $\lambda\downarrow0$, by (3) and (6). The second follows from [CP099-D1](parity-powers-and-entropy.md) on the ordinary integral coordinate metrics. In detail the product of successive indices is the determinant of the initial primitive bases and the successive complements of $\{y:v_i y\in S_{i-1}\}$. Orthogonal projection off these kernels and the starting steps gives the block determinant estimate there. Each starting step has ordinary log covolume at most $\frac12\log\binom b{\dim U_j}$ by the adapted minors of CP108-D. Each kernel has nonnegative log covolume. Thus the hypotheses of D1 hold, independently of the corrected degree. The optimization is exactly [Support H §3](ulam-heights.md), including the starting entropy.

For the weighted test take the integral column matrix $B$ of full row rank $r$, descending scores $\lambda_{ia}$ in the adapted bases $c_{ia}$ and greedy determinant $T$ of the $br$ selected columns $B_i\otimes c_{ia}$. With the scores already shifted, put
$$
 J=b^{-1}\max_I\sum_I\lambda_{ia},\qquad
 \Delta_p=b^{-1}\max_I\{\sum_I\lambda_{ia}-v_p(\det T_I)\}
$$
over full nonzero minors, with $v_p(p)=1$ in this display. Then
$$
 \sum_p(\log p)(J-\Delta_p)
 \ \le\ \frac{N_{br,d}}{b\,c_{br,d}}\sum_p D_{\Gamma_d(T),p}'(0)
 \ \le\ \max_z\sum_{j,i}z_{ji}\log(|B_{ji}|/z_{ji}).                \tag{8}
$$
Here the marginal vector must be a shift subgradient of $J$, with support in $B$ and unit row sums. For the first bound reuse the greedy minor in every local maximum. The middle term is exactly $b^{-1}\log|\det T|$ by (6). For the second, [CP099-D2 (4)–(5)](parity-powers-and-entropy.md) bounds **that determinant** by the budget for the greedy counts. Its score-ordered Gram–Schmidt replacement preserves the determinant since every skipped earlier column is already spanned. Any $k$ selected adapted columns in one group have product of remainder lengths at most $\binom bk^{1/2}$ by the minor bound, as required there. The greedy counts give a subgradient even at ties. The greedy determinant can depend on tie order. Neither the local maxima nor the optimized budget do.

For measured lists average **the normalized inequalities piecewise**, with their dimension masses. Average the feasible transports and use concavity, or use H's maximal budget. Restriction after splitting a piece preserves the length in (7) by (6) and additivity downstairs. The unnormalized pure-weight spectra need not split because mixed weights occur. For the finite-$\lambda$ left side (7) keep its specified decomposition, or first take the common derivative to obtain the restriction-invariant observable. The fixed templates of CP108-D have finite prime support and bounded ranks per piece, so there is no hidden prime-tail interchange. Distinct prescriptions for tie resolution in (8) need not give the same witness.

**Nonzero example.** Start with $e_1,e_2,e_1+e_2$ in separate plane rows and add $(1,1,1),(1,1,-1)$. The primitive quotient forms are $y,x,x-y$. The first column maps $(x,y)$ to $(y,x,x-y)$, a primitive plane. Applying the remaining quotient form $(1,-1,1)$ to the second gives $-2(x-y)$. The last loss is exactly $\log(2)/2$ after normalization by $b=2$. As a separate placed test take the scalar matrix with columns $(1,1,0),(0,1,1),(1,0,1)$ tensored with $I_b$. Its Smith exponents at two are $0,0,1$ each repeated $b$ times, and zero elsewhere. Thus the first variation is $\log(2)/3$, and the pure-weight length is $b c_{3b,d}$ at two.

Equations (1)–(8) connect the actual marked curve laws to matrix placements and their all-prime comparisons. They do not prove an intrinsic value for arbitrary crossing networks, a power-invariant full integral tensor product, or an arithmetic comparison solely from Frobenius covariance.

## 5. Restriction-invariant placed values at finite scale

There is a stronger answer for the actual maps of fixed row diagrams, including $T_i$ in (7). It eliminates a possible dependence on how a list is split into pieces. Use this construction for **finite** $\lambda$, as well as derivatives. For a test with nonzero mean normalized rank $\alpha$ put
$$
 \nu_p=\frac{1}{\alpha}\sum_\tau\frac{\mu_\tau}{b_\tau}
                  \sum_{j=1}^{r_\tau}\delta_{a_{p,j}(T_\tau)},\qquad
 \alpha=\sum_\tau\mu_\tau r_\tau/b_\tau,\qquad
 \mathcal D_p(\lambda)=-w\log\int e^{-\lambda(\log p)x/w}\,d\nu_p(x).
$$
Here $\tau$ runs over the finite coefficient types of the template and $\mu_\tau$ are dimension masses. Zero mean rank contributes zero after weighting. The measure is unchanged by integral splitting because the finite Smith lists concatenate. The placement takes its logarithm **after** mixing. Thus it is the limit of ordinary two-site gaps on finite direct sums with these dimension frequencies. It differs in general from averaging the individual gaps. Under deletion of marks unused by a test, (2) in CP108-D and the integral plane rule preserve this measure exactly. Independent replication preserves it by CP108-R. These assertions apply to fixed maps and their saturated images. A selected greedy minor is an auxiliary witness rather than an invariant of every way of resolving a tie.

**Whole-label theorem.** Approximate the masses by finite direct sums of the indicated integral labels with total coefficient dimension $b\to\infty$ and converging dimension frequencies. Let the corresponding map $A_b$ have rank $r$ with $r/b\to\alpha>0$. At each fixed $d>0$ the actual pure-weight two-site gaps satisfy
$$
   \lim_{b\to\infty} \frac{N_{r,d}}{b\,c_{r,d}}
                  D_{\Gamma_d(A_b),p}(\lambda)
                        =\alpha\mathcal D_p(\lambda).               \tag{9}
$$
This holds uniformly on compact scale intervals and with the first two derivatives there, simultaneously at all primes. In particular the left side of (7) for a single large coefficient has the restriction-invariant limit $\sum_{i,p}\alpha_i\mathcal D_{i,p}(\lambda)/\lambda$ when ranks are positive. Ignore any zero-density summands of bounded templates, whose normalized contribution tends to zero by (6) and concavity. The entropy witness for the limiting bound is the one for the averaged flag data.

**Proof.** Take local Smith coordinates, with the $r$ nonzero entries $p^{a_j}$ up to units. Separate by the ordered list of weights assigned to those $r$ labels. The component in which exactly $d$ different labels each have weight one contributes $\binom rd$ Smith entries, with exponents the sums of the corresponding $d$ exponents. This is an integral direct summand, by the separate-label grading, including for the image. Every other component uses at most $d-1$ labels. For fixed $d$ there are $O_d(r^{d-1})$ such basis elements, by choosing the labels and a partition on each. All their exponents are bounded independently of $b$, since at most $d$ active entries occur and the input exponents are in a fixed finite set. This last assertion also follows directly from CP-S17-W. In particular
$$
     N_{r,d}=\binom rd+O_d(r^{d-1}),\qquad
     \frac{r c_{r,d}}{N_{r,d}}=d+O_d(1/r)
$$
by counting total partition lengths. Sampling $d$ distinct labels differs from sampling with replacement in total variation by at most $\binom d2/r$ by coupling until the first collision. Hence the normalized pure-weight Smith law converges to the $d$-fold convolution of $\nu_p$. The same statements hold at any fixed typical digit depth, since the weight-one term and the bound on terms using fewer labels are unchanged.

Taking the Laplace transform gives the $d$-th power of the transform defining $\mathcal D_p$. Bounded support gives uniform convergence with two derivatives on compact intervals, and there the limiting transform is bounded away from zero. The logarithm yields $d\mathcal D_p$. Use the two counts to obtain (9). All primes outside the fixed support have only zero finite exponents, so the sums converge too. Direct sums preserve the all-prime lengths on the right of (7) and the marginal data converge. Equivalently, concavity of the mixed profile bounds it by its tangent with precisely the averaged cost. ∎

For example take $A_b$ to be the three-by-three matrix above tensored with $I_b$. Then $\nu_2=(2\delta_0+\delta_1)/3$ and the limiting weight-$d$ law is binomial with success probability $1/3$. Formula (9) gives $-3w\log((2+2^{-\lambda/w})/3)$ for every fixed $d$. This argument would fail without the integral direct grading or with uncontrolled exceptional labels. The next estimate treats weights growing with dimension.

### Growing weights

In fact (9) for **values** holds also for $d=o(r)$, uniformly on every compact subinterval of $[0,\infty)$. Here is a proof covering weights for which collisions are frequent. For a fixed prime write $x_j=p^{-\lambda a_j/w}$, $S=\sum_j x_j$. On the interval $1\ge x_j\ge c>0$. Let $Z_d$ denote the unnormalized sum of the exponentials on the weight-$d$ Smith list. It is the coefficient of $z^d$ in
$$
      \prod_{j=1}^r\big(1+x_jz+\sum_{h\ge2}u_{j,h}z^h\big),
               \qquad 0\le u_{j,h}\le 2^{h-1}.
$$
Indeed on each label one takes its own Smith list in that degree and sums the exponentials. Products correspond to tensor products, and the number of partitions is bounded by the number of compositions. This uses integrality, so every exponential is at most one. At $z=d/S=o(1)$ positivity gives
$$
        \log Z_d\le d\log(S/d)+d+O_c(d^2/r).
$$
For the lower bound keep the distinct labels. Their contribution is $S^d/d!$ times the probability of no collisions in $d$ independent draws with weights $x_j/S$. This probability is at least $\prod_{h<d}(1-h/S)$ with $h$ starting at zero. Its log is bounded below by $-O_c(d^2/r)$. Stirling's bound and the same estimates with all $x_j=1$ give
$$
        \log(Z_d/N_{r,d})=d\log(S/r)+O_c(d^2/r+\log(d+1)).
$$
For the normalizer, under the uniform partition-tuple law let $L$ be total part count. Repeat the coefficient upper bound with a monomial of length $l$ weighted by $e^{-l}$. Here $x_j=e^{-1}$ and $u_{j,h}\le 2^{h-1}$ still. Jensen gives
$$
      -\mathbb E L\le \log\mathbb E e^{-L}
                \le -d+O(d^2/r+\log(d+1)).
$$
Since $L\le d$, $r c_{r,d}/N_{r,d}=\mathbb E L\sim d$ when $d\to\infty$ and $d=o(r)$. Substitution proves the assertion. Bounded subsequences are covered by the fixed-weight proof. This also applies to the typical tower with its own normalizer, even if the positive digit depth varies, since all estimates are uniform in that depth. The hypothesis on the incoming Smith lists is unchanged. No such claim is made for weight proportional to rank or for uncontrolled changes of lattice.

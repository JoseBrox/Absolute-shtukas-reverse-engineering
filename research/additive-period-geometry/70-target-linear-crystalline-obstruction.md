# AP127–128. A target-linear obstruction on the first adjacent theta transition

Let $B=\mathcal O_L$ be the dyadic good-reduction base, $F$ its residue field, and assume the marked nonzero two-torsion section $P$ meets the origin. Write $S_a=[2^a]^{-1}P$ and take $j=h+1$, $h\ge5$, $n\le h$. On the target component specializing to the origin write $z=z_h$. The AP88 original divisors are
$$
 D_a=\operatorname{Spec}R[Z_a]/Z_a^{24},\qquad R=B/(z_P),\qquad 2R=0 .
$$
Here and below the notation is for the vertical factor, with the fixed smooth abelian product restored by the point class. Under the map to $S_h$, $z$ restricts on $D_h$ to $Z_h$ and on $D_j$ to $[2](Z_j)$. Its latter value has order at least two in $Z_j$ because the linear coefficient of the formal multiplication series is $2=0$ on $R$. In particular the actual morphism $D_j\to S_h$ factors through the regular closed subscheme
$$
 H=V(z^{12})\hookrightarrow S_h.
$$
This factorization is over $S_h$ and does not divide the norm or discard a unit component. It suffices to work on this open-and-closed target component. The theta support on source components other than the original thick support is empty. Elsewhere the ordinary trace on unit components is still the specified one.

**Statement.** At every precision $2^n$, a target-relative raw prismatic boundary morphism (4) has zero reduced-origin value on the unit. Thus a non-strict supported absolute comparison extending ordinary trace and commuting with the stated logification and Frobenius maps can realize $2^b$ times the prescribed formal theta–point transfer only if
$$
                              b\ge n.                           \tag{5}
$$
This already holds for one adjacent pair and does not require the morphisms to be compatible in precision. As a preliminary test, ordinary powers alone give
$$
 b\ \ge\ K(n):=\max\{a\ge0:a+v_2(a!)\le n\}\ \ge\ \lceil n/2\rceil .
 \tag{1}
$$ This tests the **original** source and target charts. AP117 tested the different factorization through the strict full-inverse-image chart. AP119 gives a scalar transfer over the good base; the distinction here is linearity over the target division scheme on the absolute prismatic endpoint.

## AP127. The first graded test and the actual ideal

First consider the degree-zero Nygaard specialization of the two putative oriented boundary maps, after cancelling their common Cartier shift and Breuil–Kisin twist. The result is a homomorphism
$$
  F[Z_j]/Z_j^{24}\longrightarrow F[Z_h]/Z_h^{24}
$$
linear for $F[Z_h]/Z_h^{24}$ with the source action $Z_h\mapsto u=[2](Z_j)\bmod\mathfrak m_B$. Indeed the Frobenius-pulled-back Nygaard graded zero on an ordinary boundary is the underlying ring, naturally as an algebra (Bhatt–Lurie, Remarks 5.1.2 and 5.1.5, Theorem 5.6.2). Alternatively work directly on the first graded piece of the ordinary-to-log map. The degree-zero conjugate pieces agree, and the next pieces are the ordinary and logarithmic cotangent complexes. For the universal principal pair the relative map sends $dz$ to $a\,d\log(a)$ in a chart with regular equation $a$. Cancelling the common relative cotangent complex after base change gives cofiber $\mathcal O/(a)$, with the prescribed shift and twist. This computes the same boundary. The reduction to $F$ here takes $H^0$ of the derived scalar reduction **after** computing the regular-chart boundary. It makes no regularity assumption on the naively specialized immersion.

More generally, on the special fiber of an $r$-level jump let $d=2^{sr}$ be the formal degree, where $s=1,2$ is the height. With $N=24$ the exact ideal of possible images of $1$ for such linear homomorphisms is
$$
              (Z_h^{N-\lceil N/d\rceil})\subset F[Z_h]/Z_h^N .       \tag{2}
$$
For $d<N$, write $u$ as $Z_j^d$ times a unit. The nonzero $Z_j^i u^a$ with $0\le i<d$, $i+da<N$, form a basis, triangular in the ordinary monomial basis. They split the source as cyclic $F[Z_h]$-modules, with the chain starting at $1$ of length $\lceil N/d\rceil$. Any homomorphism out of that chain can be extended by zero on the others. If $d\ge N$, $u=0$ and all chains have length one. This proves sharpness at this graded test. In the first adjacent ordinary and supersingular cases (2) is $(Z_h^{12})$ and $(Z_h^{18})$, respectively. Both miss a unit. The correspondence through the thin support in AP119 sends $1$ to $1$, so it fails target-linearity on this test.

There is an exact formula before reduction to $F$ as well. Put $D=R[t]/t^N$, $M=R[y]/y^N$, $t\mapsto u\in M$. The possible values at $1$ are exactly
$$
 \left\{\ \sum_{a=0}^{N-1}\ell(u^a)t^{N-1-a}:\ell\in\operatorname{Hom}_R(M,R)\ \right\}.       \tag{3}
$$
For a $D$-linear functional use its coefficient of $t^{N-1}$ for $\ell$. Conversely the same formula with $u^a m$ in place of $u^a$ defines a $D$-linear map on $m\in M$, by $u^N=0$. This description retains all nilpotent lower coefficients of the formal multiplication series. Formula (2) asserts sharpness for the special-fiber module problem; lifting every graded homomorphism to a gauge would be an additional assertion.

A188 independently proves the weight-one first-graded obstruction and the exact ideals $(Z_h^{12})$ and $(Z_h^{18})$ for the adjacent step, including $(j,h)=(6,5)$. Its root-nerve argument passes from Park’s filtered THH deformation to the first Nygaard graded Thom term and checks the chart unit under the syntomic-to-graded map. Its sharp ideals are computed after reduction to the residue field. Formula (2) also covers longer jumps, and (3) retains the coefficients in the original ring $B/(z_P)$. AP128 tests multipliers divisible by two on the raw prismatic endpoint. [A188, first Nygaard residue on the original vertical test](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/41aadce8ce756abe9dd20f2d4feed34e3eed5f28/checkpoints/F0-5c-A34-vertical-residue-ideal.md)

## AP128. A crystalline prism that rules out a common denominator

It is enough to test a proper boundary arrow
$$
 i_{H,*}\mathbf1/2^n\longrightarrow i_{D_h,*}\mathbf1/2^n          \tag{4}
$$
on the ordinary, unshifted absolute prismatic endpoint over $S_h$. We need only its value on the unit after evaluation at the crystalline reduced origin. That value must be $2^b$ times a unit mod $2^n$. Here is why the test is necessary.

A commuting square with ordinary logification induces a map on its oriented boundary fibers. On flat quasisyntomic tests the actual singular-Cartier residue calculation in [AP125–126](69-absolute-cartier-residue-and-base-transfer.md) identifies these with the proper boundary cochains, separately on the Rees and raw prismatic diagrams. Precompose by the pullback along $D_j\to H$ and by cup with the $k$ origin divisors of $A^k$. Postcompose by integration along $A^k$ on the target. All three are relative to $S_h$. Proper base change and the orientation of the projective point give value one on this auxiliary cup and integral. Only their composite on the prescribed point is used; arbitrary vertical transfers need not commute with integration. The AP108 scalar boundary of the actual theta–point is a unit multiple of this point class over the reduced divisor. On the full divisor it is the product of the origin classes times the universal chart residue (base change of the principal pair). Thus the normalization of the whole log transfer forces the stated value after evaluating its boundary at the reduced origin. Scalar equality in cohomology suffices on this unit: forgetting the syntomic fixed-point datum maps its weight-zero unit to the same constant in unshifted prismatic cohomology. If orientation units differ, they are odd and have no effect on (1).

One can make this reduction without commuting relative prism base change with an unrestricted root totalization. Choose a flat quasisyntomic cover of $S_h$ by a quasiregular semiperfectoid with quasiregular semiperfectoid Čech terms, refining by a perfectoid base presentation. All terms are flat over $S_h$ in the completed sense; the base is flat over $\mathbf Z_2$, and the displayed Cartier equations stay regular. Apply the preceding boundary construction **on those terms**. Naturality for Tor-independent base changes of the Cartier deformation gives compatible module maps on their affine prismatizations. Both the domain and codomain of (4) are ordinary proper closed-immersion terms. Their pullbacks on the affine charts compute precisely the corresponding proper base changes, by affineness for the closed immersions (or proper prim base change). Hence the maps descend on the ordinary prismatization, using its quasisyntomic Čech presentation. This is descent of a morphism between two specified proper terms. In particular even a proposal formulated as a functorial transfer on all the stipulated vertical tests must pass (4), provided it has the asserted target-linear crystal structure. An arbitrary collection of base-linear scalar maps need not supply (4).

**The finite test prisms.** For $m\ge1$ put $q_d=\lfloor d/24\rfloor$ and let $A_m$ be the free $W(F)$-module with basis
$$
 e_d=\frac{X^d}{2^{q_d}q_d!},\quad 0\le d\le m ,
$$
as a subring of $W(F)[1/2][X]/X^{m+1}$. These displayed fractions specify a lattice before any coefficient reduction. Multiplication is integral by the factorial formula, with an extra factor of $2(q_i+q_j+1)$ when the exponents carry past a multiple of 24. Give it the Witt-vector Frobenius on scalars and $\varphi X=X^2$. If $d<24$, $\varphi(e_d)=e_d^2$. For $q_d>0$ the square $e_d^2$ is even by the middle binomial coefficient, and $\varphi(e_d)=2^{q_d}q_d!\,e_d^2$ is also even. Thus this is a Frobenius lift. The finite free, $2$-complete ring is torsion-free; the resulting $\delta$-ring with ideal $(2)$ is a bounded crystalline prism. In $A_m/2$ one has $X^{24}=0$, so $R\to F\to A_m/2$, $Z_h\mapsto X$ gives a point of the **original target divisor**. It induces a map $\operatorname{Spf} A_m\to D_h^\Delta\to S_h^\Delta$ (Bhatt–Lurie, prismatization Construction 3.10). The target boundary therefore has a section for evaluating its pushed unit. The augmentation $X\mapsto0$ on all positive basis weights gives the crystalline point $W(F)$ of the reduced origin.

On the pullback of $H^\Delta$ along this point, a nullhomotopy of $z^{12}$ is part of the datum, because $H$ is its regular derived zero locus. In the animated Witt quotient $W(C)//2$ the element is the image of $[X^{12}]$. Here $X$ denotes the coordinate on an $A_m$-algebra test $C$, and the bracket is Teichmüller: $\delta(X)=0$ gives this identity under the canonical $\delta$-lift $A_m\to W(C)$. The additive fiber of $W(C)\to W(C)//2$ is $W(C)$ mapping by multiplication by $2$. Thus the datum is a Witt element $\alpha$ together with $2\alpha\simeq[X^{12}]$. This gives a universal function, including its specified divisibility, before taking cohomology. Equivalently this pullback is the derived $2$-completed affine chart of the animated $\delta$-polynomial algebra $A_m\{v\}_\delta$ with the single $\delta$-relation $2v=X^{12}$: by the adjunction for animated Witt vectors, its points are exactly the solutions with the specified homotopy. The argument below works in the zeroth homotopy ring of that chart. It does not infer a cochain homotopy from tests on field-valued points. The unit of the affine pushforward in (4) restricts to its structure-algebra unit.

In any $2$-typical $\delta$-ring with $2\alpha=[X^{12}]$ and $\delta([X^{12}])=0$, the identity $\delta(2a)=-a^2+2\delta(a)$ gives $\alpha^2=2\delta(\alpha)$. The following induction does not cancel 2. Set $a_0=\alpha$, $a_1=\delta(\alpha)$. From $a_i^2=2a_{i+1}$ obtain
$$
 a_{i+1}^2=2a_{i+2},\qquad a_{i+2}=\delta(a_{i+1})-a_i^2\delta(a_i)-\delta(a_i)^2 ,
$$
by applying $\delta$ to both sides. Therefore $\alpha^{2^t}=2^{2^t-1}a_t$. Binary expansion gives $\alpha^a\in 2^{a-s_2(a)}(\cdot)=2^{v_2(a!)}(\cdot)$ for every $a\ge1$, where $s_2(a)$ is the binary digit sum. The same identities hold in $\pi_0$ of the animated $\delta$-algebra. In particular, as a scalar applied to the source unit on this chart,
$$
                     X^{12a}\ \in\ 2^{A(a)}(\cdot),\qquad A(a)=a+v_2(a!).
$$

Take first $n=A(a)$ and $m=12a$. On the pullback of the source of (4), $X^m$ times the unit is zero modulo $2^n$. Its image after the map and the target section is $X^m y$ with $y\in A_m/2^n$. The augmentation of $y$ in $W(F)/2^n$ is $2^b$ times a unit whenever $b<n$. In $A_m$ every strictly positive weight is annihilated by $X^m$. Thus $X^m y=X^m\epsilon(y)$. The exact $2$-divisibility of $X^m$ in this free target lattice is $A(\lfloor a/2\rfloor)$. The difference
$$
                  A(a)-A(\lfloor a/2\rfloor)=a
$$
follows by counting the even factors of $a!$. Hence $b\ge a$, also trivially when $b\ge n$. For arbitrary $n$, reduce a proposed map to the greatest modulus exponent $A(a)\le n$. Taking $a=\lceil n/2\rceil$ gives $A(a)=2a-s_2(a)\le n$; this proves (1). For a jump $r\ge1$ one may replace $12$ by $\lceil24/2^r\rceil$ throughout, using the iterated characteristic-two multiplication series. For $n=A(a)$ the resulting lower bound becomes $n-A(\lfloor a\lceil24/2^r\rceil/24\rfloor)$.

### Divided-power target scalars force exact finite vanishing

At the first adjacent transition, in either reduction height, every relative raw boundary morphism (4) has zero reduced-origin value on the unit modulo $2^n$. In particular the necessary bound on the scalar is
$$
                         b\ \ge\ n.                            \tag{5}
$$
The argument needs no compatibility between different precisions. Bound (1) used only powers of $X$. For (5) take products of divided-power coordinates in $A_m$, ordered so that each partial product kills the torsion ambiguity of the next factor.

Write $Y=X^{24}/2\in A_m$. On the source test chart of (4), the element $\alpha$ satisfies $2\alpha=X^{12}$ and $\alpha^2=2\delta\alpha$. Thus $2(Y-2\alpha^2)=0$ and $\varphi(\alpha)=2\alpha^2$. If $2^j(u-v)=0$ for $j\ge1$ in a $\delta$-ring, then $2^{j+1}(\delta u-\delta v)=0$. Indeed put $d=u-v$. Multiplying $\delta(2^j d)=2^j\delta d+\delta(2^j)d^2=0$ by two kills the second term, since $2\delta(2^j)=2^j-2^{2j}$. The formula $\delta(v+d)=\delta v+\delta d-vd$ concludes the check. It follows that
$$
       2^{i+1}\bigl(\delta^iY-\delta^i(2\alpha^2)\bigr)=0.
$$
The second term has an explicit torsion-safe valuation. For $r\ge2$ and odd integer $c$,
$$
 \delta(2c\alpha^r)=(c-2c^2)\alpha^{2r}+c\bigl((\varphi\alpha)^r-\alpha^{2r}\bigr)
             =2c(2^{r-1}-c)\alpha^{2r}.
$$
Hence $\delta^i(2\alpha^2)=2c_i\alpha^{2^{i+1}}$ for an odd integer $c_i$. Each identity is integral in the zeroth ring of the animated source chart.

On the torsion-free **target** one can calculate rationally inside its specified lattice. Since $\varphi(Y)=2Y^2$, one has
$$
 \delta^iY=d_i\,Y^{2^i}/2^{2^i-1},\qquad d_0=1,\quad
 d_{i+1}=d_i\big(2^{2^{i+1}-1}-d_i\big).
$$
All $d_i$ are odd. Choose $e\ge0$ with $2^{e+1}-1\ge n$, and put $a=2^e-1$ and $m=12(2a+1)$. For $0\le i\le e$ write
$$
     w_i=X^{12}\prod_{\ell=0}^{i-1}\delta^\ell Y .
$$
On the source, the exact identity
$$
  w_i=2^{i+1}\Big(\prod_{\ell<i}c_\ell\Big)\alpha^{2^{i+1}-1}
$$
follows by increasing induction. For $i=0$ it is $X^{12}=2\alpha$. Given the formula for $i$, the partial product $w_i$ kills $\delta^iY-\delta^i(2\alpha^2)$, since the error is annihilated by $2^{i+1}$. Thus $w_{i+1}=w_i\cdot2c_i\alpha^{2^{i+1}}$, giving the next identity. Since $v_2((2^{e+1}-1)!)=2^{e+1}-e-2$, the divisibility of powers of $\alpha$ proved above now yields
$$
               w_e\ \in\ 2^{2^{e+1}-1}(\cdot)
$$
on the source, including all its $2$-torsion. Consequently $w_e$ kills the source unit modulo $2^n$.

On the target $w_e$ is an odd multiple of the top basis vector $e_m$. Indeed its coefficient there is $(\prod_i d_i) a!/2^{a-e}$, and $v_2(a!)=a-e$. It kills every positive weight in $A_m$ and is primitive. Thus if $y\in A_m/2^n$ is the value of the image of the unit under the target section, then $0=w_ey=w_e\epsilon(y)$ implies $\epsilon(y)=0\bmod 2^n$. This proves (5), including $n=1$ with $e=0$. Every longer jump has the same factorization through $V(z_h^{12})$ and passes the identical test. This determines the scalar image of the boundary unit at the reduced origin at finite precision. It does not construct an extension of the specified ordinary trace with zero boundary value, or determine the whole group of relative boundary morphisms.

## C-020. The first graded ideal and the continuous generic norm

For a map on the original supported coefficient with the two Frobenius comparisons, the image of the **actual oriented boundary unit** satisfies a stronger condition than membership of (2). After the Cartier twist and shift that unit belongs to weight-zero syntomic cohomology. The two comparison homotopies give a map on its syntomic fiber. Since the origin thickening $D_h$ is connected, Bhatt–Lurie, Theorem 8.1.9, gives
$$
 H^0_{\rm syn}(D_h,\mathbf Z/2^n(0))=H^0_{\acute et}(D_h,\mathbf Z/2^n)=\mathbf Z/2^n.
$$
One obtains the finite-coefficient assertion by derived reduction of the weight-zero comparison; the constant $\mathbf Z_2$ sheaf has the stated reduction. The orientation in AP125/GT37 identifies projection to the first positive Nygaard grade with the reduction of this weight-zero class to $\operatorname{gr}_N^0=\mathcal O(D_h)$. On degree zero this sends the integer class to the same constant. On the residue field its image is therefore in $\mathbf F_2\cdot1$. This line intersects (2) only in zero. In particular **no nonconstant multiplier in (2)**, including its generators $Z_h^{12}$ and $Z_h^{18}$ for the two adjacent heights, can be the first-graded image of the actual unit in an absolute morphism respecting both endpoints. Sharpness in (2) concerns the single module problem. It does not construct an absolute morphism on a class which fails the Frobenius test. [GT37, original cofiber and both endpoint maps](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bcc84d5b00e160ac4867dc9da0d136fc77a06eaf/research/grh-comparison/62-vertical-cartier-endpoints.md) · [C-020, prescribed residue multiplier](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bcc84d5b00e160ac4867dc9da0d136fc77a06eaf/mailbox/additive-geometry.md)

At continuous coefficients the entire map on weight-zero boundary units vanishes, even for one fixed stabilized adjacent pair. Indeed on the connected supported origin its value is some $c\in\mathbf Z_2$. If $c\ne0$, its reduction to every $2^n$ with $n>v_2(c)$ has reduced-origin value $2^{v_2(c)}$ times a unit. The proof of (4) uses only this value and target linearity, giving $v_2(c)\ge K(n)$ for every such $n$, an impossibility. For a continuous morphism the finite reductions here are available independently of $h$. For a family specified only at $n\le h$ apply (1) at its stipulated precisions. In fact (5) already forces the zero scalar for every separately defined finite-level morphism, without taking this inverse limit. The question of extending a specified ordinary vertex while prescribing zero scalar is separate.

This also determines the allowed multiple on the continuous generic theta test. On the base schemes $S_j,S_h$, suppose a map of period arrows for these relative supported objects acts on the **total** generic theta as $c$ times the prescribed Kato norm, including the actual ordinary-unit contributions. A155 identifies the continuous log degree-one group of each local order with the pro-two completion of its units and chart exponents, and proves injectivity into the total generic Kummer group. The determinant norm gives the target total theta. Thus the formal image on the original chart must be $c\,\kappa(\theta_h)$. Its origin residue is $c$ times the universal odd residue, while the preceding boundary-unit result makes it zero. Hence $c=0$. This implication starts with the generic normalization alone, does not assume formal theta normalization separately and does not use a finite-coefficient injectivity statement. It rules out a nonzero continuous generic multiplier on this theta input with the stated contribution from every unit component. For a marked theta–point product one may apply the same conclusion when the specified source cup and target integration recover this base period test. [A155, continuous injectivity and determinant norm](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/41aadce8ce756abe9dd20f2d4feed34e3eed5f28/checkpoints/F0-5c-A30-normalized-log-norm-middle-gauge-and-dyadic-orders.md)

At a *single* finite precision let $R_h$ be the nonunit local factor of $S_h$, put $K_h=R_h[1/2]$, and write $Q_h=K_h^\times/R_h^\times$. By A155 and the exact boundary vanishing, the formal theta image must be an ordinary unit class. Therefore a prescribed generic multiplier $c\bmod 2^n$ on the total theta must satisfy $c[\theta_h]=0$ in $Q_h/2^nQ_h$. This condition is exact for whether the generic Kummer value is represented by some ordinary unit, without yielding a morphism with that value. In particular every normalized branch valuation $v$ gives $2^n\mid c\,v(\theta_h)$. Conversely for $\theta_h=u_hz_h^{24}$ with $u_h\in R_h^\times$, whenever $2^n\mid24c$ the generic class is that of $u_h^c$ already. Thus (5) kills every nonzero *formal chart multiplier*, while a separately chosen finite generic value can coincide with that of an ordinary unit. The continuous inference above uses the injectivity proved by A155.

## Endpoints, source ideal and descent

A target-relative supported counit with the specified ordinary and generic vertices must induce maps $T^N,T^\Delta$ satisfying $T^\Delta\alpha_j\simeq\alpha_hT^N$ for **both** $\alpha=\mathrm{can},\varphi_{\rm div}$. The square with ordinary logification must retain its residue map. Formula (2) detects the failure already at the first positive Nygaard grade. Formula (5) detects it at the raw crystalline endpoint for every nonzero scalar at the specified finite precision. On the generic vertex the Kato determinant norm and the point projection formula still include every unit component. Altering the generic homotopy cannot repair an impossible formal endpoint.

For (2) the source annihilator on the reduced closed test is $(Z_h^{\lceil24/2^{sr}\rceil})$; the exact allowed image is its annihilator (2). For (1) and (5) the actual integral source ideal used is $(z_h^{12})$ over $S_h$, while the target formal divisor ideal is $(z_h^{24})$ up to its theta unit. These vertical ideals are distinct from the AP36 collision ideal $I=(t)$ on the pure coefficient. In the divided top frame AP36 retains the effective source $I^{p-1}$ on that line; at its arithmetic specialization the charge is $(p-1)v_p(t)\log p$. Tensoring a map with a common invertible line preserves the test after choosing a local frame. Evaluating a source-ideal inclusion as a vanishing scalar on the residue loses the prescribed normalization. The argument makes no identification of these two ideals.

The negative test already occurs after base change to the good model, with $h\ge\max(5,n)$ and a **single adjacent step**. Consequently an original-model comparison whose pullback has these endpoints and normalization cannot satisfy an integral or uniformly bounded descent estimate. If the marked support is empty this argument does not apply; the ordinary transfer is available. If the transfer is taken only after pushforward to $B$, the variable $z_h$ no longer acts as a base scalar and (4) is no longer forced. Scope for that different map is given in AP125–126. Bound (5) applies separately at each allowed precision and thus also to a family, without assuming compatibility as the precision changes. For a fixed cofinal adjacent pair the continuous integral Kummer class of the total theta and its point product are defined at all $2$-power precisions by A155. A single morphism between the continuous absolute objects with a bounded denominator and this continuous normalization would reduce at every such precision. The proof of (5) is independent of $h$ once the support has stabilized, so this stronger continuous formulation fails even for that fixed pair. For the project’s original varying-modulus system one only needs $n\le h$.

**Verification and sources.** The accompanying standard-library program checks multiplication and Frobenius in the finite test lattices, all torsion exponents in the ordered products, their primitive top coefficients, the factorial valuations, and the special-fiber functional ideal. The categorical argument uses [Bhatt–Lurie, The prismatization of p-adic formal schemes, §§3, 5–7](https://arxiv.org/abs/2201.06124), [Bhatt–Lurie, Absolute prismatic cohomology, Remarks 5.1.2/5 and Theorem 5.6.2](https://arxiv.org/abs/2201.06120), [Mondal, Remarks 3.2.1–3 on quasisyntomic descent](https://arxiv.org/abs/2405.12967), and [Kipp, Proposition 4.1.5 and §4.3](https://arxiv.org/abs/2608.15744). The integral starting supports, normalized scalar lift and prior strict index are [AP88](51-cartier-support-trace-and-compactified-evaluation.md), [AP108](59-scalar-boundary-and-normalized-transfer.md) and [AP117](64-strict-counit-residue-index.md).

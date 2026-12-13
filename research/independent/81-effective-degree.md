# IR79 — A conditional proof-search effective Vojta-type estimate over all number fields

We give a conditional proof-search effective version of the all-degree estimate, with the [independent review and strengthened numerical tests](81c-review-and-refinements.md). There is a single computable exceptional equation and a computable field error smaller, after division by one plus the log root discriminant, than every positive power of the degree. Computability here is by proof search. We obtain no practical running time.

**Theorem IR79.1 (conditional).** Let $X$ be smooth, proper and integral over a number field $K$, of dimension $n>0$. Let $D$ be a reduced divisor with geometric normal crossings, possibly empty, and $A$ a big line bundle. Take a finite omitted set $S$, a model for the contact test, presentations of the heights and a positive rational $\epsilon$, with the finite input conventions of [V, Theorem A](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L252-L295). Define

$$
\begin{gathered}
 d=[F:\mathbf Q],\qquad R=1+\log(2d),\qquad
 \delta_F=\frac{\log|\operatorname{disc} F|}{d},\qquad E_F=R+\delta_F,\\
 L_0(R)=R,\qquad L_{j+1}(R)=1+\log(2+L_j(R)),\qquad j_*=2n-1 .
\end{gathered}
$$

Under the inputs below one can compute a proper closed subset $Z\subset X$ over $K$ containing $D$ and positive integers $b,C$ such that **simultaneously for every finite extension $F/K$ and every $x\in(X\setminus Z)(F)$**

$$
 h_{K_X+D}(x)
 \le N_S^{(1)}(D,x;F)+\epsilon h_A(x)
          + C E_F\exp\left(\frac{R}{L_{j_*}(R)^{1/b}}\right).         \tag{1}
$$

On projective input the exceptional set may be given by one additional homogeneous equation with a union with $D$. For a general proper input one can use one equation in the specified affine chart and include its complement. Dimension zero admits a constant bound by evaluating the finitely many points.

The count is divided by $d$ and uses each prime ideal of contact once even at a crossing. For [the marked line of IR47](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/49-logarithmic-lines.md), the quantity bounded by the last two terms in (1) is

$$
                        \widehat{\deg}C^-+\delta_F .
$$

The metrics and count here use the specified presentations. There is no coefficient-one bound for $\delta_F$ in (1). Since $L_{j_*}(R)\to\infty$ at each fixed dimension, the field error is $o((1+\delta_F)d^\eta)$ for every fixed $\eta>0$ uniformly in $\delta_F$. For example, in dimension one the denominator in the exponential uses a power of $1+\log(2+R)$. Higher dimensions use further iterated logarithms. The rate in [IR77](79-growing-degree.md) remains preferable in higher dimensions if no algorithm is required. A polynomial in $\log(2d)$ times $1+\delta_F$ for arbitrary fields remains open.

**Inputs and comparison.** This uses the intermediate results of the December manuscripts identified in [IR79a](81a-transfer-models.md), including the adelic comparison for tensors, the packet and polynomial identities and the geometric constructions of sections. The pin is [CP-IR51](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/checkpoints/CP-IR51-december-audit.md). We also use resolution in characteristic zero and Abramovich–Denef–Karu's [weak toroidalization, Theorem 1.1](https://arxiv.org/html/1010.6171v3) as in [IR49](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/51-jacobian-minors.md). The new deductions have received the scoped audit recorded in CP-S05. The complete external input proofs, the inherited geometric transfer and their formalizations still require independent verification; the assertion remains conditional. Neither final Diophantine inequality of the December papers is an input. The effective theorem of [V] has a prescribed degree ceiling and obtains the sharp discriminant coefficient. Equation (1) removes the ceiling with the displayed cost. It does not establish the full effective statements in the Lean archive.

### Structure of the proof

The starting point is the [proof search of [V]](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L795-L942). A failure of the search would yield one internal point, outside all standard proper closed sets, with very large height relative to its field cost. There is no list of other violating points. The exceptional hypersurface argument of IR53 cannot be used on this one point.

[IR78](80-single-point.md) corrects simultaneous vanishing on the embedded cone by moving an equation in the parameters into the ideal of ambient derivatives. Applying that result at varying degree requires two incompatible-looking bounds. The cost of the correction increases when relations of very small height occur, whereas reproducing the point at many primes requires extremely small coefficients for its chart. We use a finite sequence of fields defined by different height thresholds. The transcendence degree of the point is the same at two successive thresholds. This lets us build the chart over the smaller field while ruling out relations over the larger one. The estimate for one such interval is proved in [IR79b](81b-simulation-scales.md). The argument below constructs the interval and brings the marked determinant into that estimate.

## 1. The search and the height of a common witness

Use the fixed recursive fragment of [IR79a](81a-transfer-models.md), with the numerical matrix exclusion, finite algebraic identities, finite arithmetic proofs and supplied-parameter geometric implication specified there and in [R79-B](81c-review-and-refinements.md#5-r79-b--a-precise-finite-fragment-proof-search-convention). The conditional soundness for standard success formulas is explained in its §1. Enumerate triples consisting of a proper cut and integers $b,C\ge1$. Take cuts given by a polynomial over $K$ as in the theorem, enumerating together with an algebraic point of the chart off the cut and off $D$. This verifies properness by finite arithmetic. Every proper closed subset can be included in such a cut after including the complement of the indicated chart if needed.

The success formula quantifies over finite extensions $F/K$ and points over $F$ outside the indicated exceptional set. The field in the formula need not be minimal. For the count it requires some finite list of distinct nonexcluded places with witnessed extensions of the point to the valuation ring reducing into the supplied boundary, sufficient to give (1). This is a formula in finite presentations as in [V, §2](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L893-L938). Over ordinary number fields, properness and finiteness of the contact support give exactly the desired inequality. One may equivalently use the stated reduction test in projective coordinates. Real comparisons are made in the success formula. Enumerating proofs does not require deciding equality of real numbers.

Search simultaneously through candidates and proofs of their success. For a finite list take the product of its equations and the maxima of $b,C$. The cut stays proper since the variety is integral. The right side increases with either integer since $L_{j_*}>1$. A failure of the combined candidate supplies a common witness, including its field. If the search does not halt, completeness, compactness and passage to a countably saturated elementary extension give a model with **one** witness to failure of every standard candidate. This is [V, the proof-search lemma](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L795-L825). Use this model below. Terms such as standard, unlimited and $o(H)$ have their ordinary external meanings. For instance $z=o(H)$ means $|z|/H$ is below every positive standard rational.

Resolve the supplied projective modification and principalize the inverse image of $D$ over standard $K$, using the original projective variety itself as input when appropriate. Let $Y\to X$ be the resulting smooth projective birational model, $E_D$ the reduced inverse image and $y$ the lift of the witness. Since the point avoids every standard proper cut, the lift exists on the isomorphism open and is generic over $K$ in the external sense. The map of logarithmic determinants gives

$$
          h_{K_X+D}(x)\le h_{K_Y+E_D}(y)+O(1).
$$

Indeed local equations pull back to units times monomials after étale localization, and the determinant is nonzero generically. At good places of $F$ each contact with $E_D$ gives a witnessed contact in the success formula. Only places over a fixed finite set have been lost, of total truncated weight $O(1)$. This follows from the finite chart identities in §2, including the map to the supplied proper model. It suffices throughout to use just these good contacts as a lower bound on the list allowed in the success test.

Let $H$ be the height of $y$ in a fixed projective embedding. The big bundle satisfies $h_A(x)\ge c H-O(1)$ with standard $c>0$, by writing a positive multiple of the pullback as ample plus effective and using genericity. Also $|h_{K_X+D}(x)|\le c' H+O(1)$. Failure for every $C$ and each standard $b$ therefore implies that $H$ is unlimited and

$$
        H\big/\left(E_F\exp(R/L_{j_*}(R)^{1/b})\right)
                  \text{ is unlimited for every standard }b\ge1 .   \tag{2}
$$

In particular $\delta_F=o(H)$. Unlike the bounded-degree application, this argument needs no appeal to Northcott for points of bounded height.

## 2. Height conventions in a model

We record the details needed for the varying coefficient fields. On an internal number field use $c_v=\log N\mathfrak p_v/[F:\mathbf Q]$ at finite places and one term per embedding divided by the degree at infinity. For a finite diagram of standard complexity over a subfield of elements of height $o(H)$, the projective height identities and support comparisons have errors $o(H)$, as in [V, height comparisons](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L1114-L1209). The proof uses only absolute normalization. We give details to clarify its applicability here.

Tensor products of generating lists add heights. After tensoring two lists of the same bundle with a common auxiliary list, one can compare both with forms of one degree in a fixed embedding. For the lower bound use homogeneous identities expressing a power of each coordinate as a combination of those forms modulo the ideal. The fixed finite lists of coefficients and identities have height sum $o(H)$ and the number of terms is standard. Taking a largest coordinate at each place and summing gives the comparison. Polynomial presentations of rational maps give image height $O(H)$ for inputs of embedding height $O(H)$ wherever the maps in use are defined. Charts, covers, generation, maps and inclusions of supports also have finite algebraic witnesses, including ideal membership for powers. All identities hold internally. Exclude the places where a required coefficient or inverse is nonintegral. Their total **truncated** weight is $o(H)$ by the product formula, and is $O(1)$ for fixed standard data. Reduction elsewhere respects the diagrams. For a supplied proper model the projective source maps into its affine charts over the good places, giving exactly the witnessed lifts used in §1.

For an effective divisor $B$ with section $s_B$ write $B=P-Q$ in bundle notation with generating lists, and include $s_B Q$ among the generators of $P$. The local log ratio of the maximum norms of $P$ and $s_B Q$ is nonnegative at every place and gives the height of $B$ up to $o(H)$ on summation. At each finite place this contributes $c_v n_v$ for some nonnegative integer $n_v$. At good places it measures the full order of contact. Thus the height dominates the good truncated count. In §4 we will also keep the entire ratio at bad places. Dropping a full contact order merely because the underlying prime has small weight would not be justified.

## 3. Finding two successive coefficient fields

We first obtain a convenient number $R'$ and an unlimited integer $u$ such that

$$
 \begin{gathered}
 R\le R'+O(1),\qquad R'\ \text{unlimited},\qquad
 u^c=o(L_{2n-1}(R'))\quad\text{for every standard }c>0,\\
                   \log(H/E_F)\ge 4R'/u .
 \end{gathered}                                                      \tag{3}
$$

If $R$ is unlimited take $R'=R$. Then $4R'/\log(H/E_F)$ is smaller than every positive standard power of $L_{2n-1}(R')$ in ratio, by (2) with $b$ arbitrarily large. If $R$ is bounded take $R'=\sqrt{\log(H/E_F)}$. In both cases take the ceiling of the maximum of $4R'/\log(H/E_F)$ and $1+\log L_{2n-1}(R')$. If $R'=R$ is unlimited, apply (2) with any standard $b>2c$ to obtain $u^c=o(L_{2n-1})$. In the bounded-$R$ case $\log(H/E_F)=(R')^2$ and the same assertion is immediate. This supplies all parts of (3), including unbounded root discriminant at bounded field degree.

Define $A_0=1$ and for $1\le i\le n$ put

$$
                  A_i=\exp\left(\sqrt{L_{2(n-i)}(R')}\right).
$$

These numbers increase strictly. For each $0\le i<n$ write $A_-=A_i$, $A_+=A_{i+1}$ and $U=u+\lceil A_i\rceil$. The identity

$$
     \log\log A_{i+1}=\tfrac12\log L_{2(n-i)-2}(R')
$$

shows that $U^c=o(\log\log A_{i+1})$ for every standard $c>0$. For $i=0$ this uses (3), and for $i>0$ it uses $\exp(c\sqrt{L_j})=o(L_{j-1})$ for unlimited $L_j$ and fixed $j\ge1$. Also $\log A_n=\sqrt{R'}=o(R'/u)$. Thus every interval satisfies (B1) of IR79b with $R'$ in place of its $R$, by (3).

Use the nested external fields

$$
        k_i=\{a\in F:h(a)=o(H/A_i)\},\qquad
        k_0\supset k_1\supset\cdots\supset k_n\supset K .
$$

The transcendence degrees $r_i=\operatorname{trdeg}_{k_i} k_i(y)$ are nondecreasing and lie in $[1,n]$. The lower bound follows because coordinates algebraic of standard degree over $k_0$ would have height $o(H)$, contradicting the choice of $H$. Hence some consecutive pair has $r_i=r_{i+1}$. Fix it. Write $k_+=k_{i+1}$, $k_-=k_i$ and $r=r_i$. The closure $W$ of $y$ in $Y_{k_+}$ is geometrically integral because $k_+$ is relatively algebraically closed in $F$ and the characteristic is zero. The point is still generic on $W_{k_-}$ because the transcendence degree remains $r$. This is the only dimension descent needed to separate the coefficient and transference scales.

## 4. The marked degree on a rational pair

We prove that for every smooth projective rational pair $(T,B)$ over $k_+$, with reduced strict normal crossings boundary, and $t\in T(F)$ generic over $k_-$ of embedding height $O(H)$,

$$
                 h_{K_T+B}(t)\le N^{(1)}(B,t;F)+o(H).                \tag{4}
$$

We use the interval selected in §3. For empty boundary this is [IR79b](81b-simulation-scales.md). For the general case we need a generic version of [IR48 §2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/50-one-coordinate.md#2-arbitrary-point-fields-with-a-uniform-auxiliary-extension).

Let $H_B$ be the sum of the nonnegative local heights for $B$ in §2, with integer orders $n_v$ at all finite places and values $k_\tau$ at embeddings. Write $R_B$ for the sum of $c_v$ over $n_v>0$. Thus

$$
 H_B=h_B(t)+o(H)=O(H),\qquad
 R_B=N^{(1)}(B,t;F)+o(H).
$$

The error in the latter identity concerns only the truncated count. For a standard integer $m_0\ge2$, principalize

$$
         \mathcal O(-B)+\mathcal O(-m_0 Z_0),\qquad
          Z_0=[0]+[\infty]
$$

on $T\times\mathbf P^1$ over $k_+$. Denote the smooth projective model by $T'$ and the resulting divisor by $B'$. The relative canonical divisor dominates $B'$ by [IR48 §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/50-one-coordinate.md#3-a-modification-over-the-whole-projective-line). At an exceptional divisor where the orders on $B,Z_0$ are $v,w>0$, logarithmic pullback of the volume form gives the lower bound $v+w-1\ge\min(v,m_0w)$.

The height of $B'$ is the sum of the local minima for $B$ and $m_0 Z_0$ up to $o(H)$, including at bad places. Indeed take the lists $P,Q$ of §2 for $B$ and the three quadratic monomials $P_0$ on the line, with $s_0$ the product of the two coordinates. In the bundle $P\boxtimes P_0^{m_0}$ use the union of the lists $s_B Q\boxtimes P_0^{m_0}$ and $P\boxtimes s_0^{m_0}$. Here powers of a list mean all products of that many members. On the modification these generate the pulled-back bundle tensored by $\mathcal O(-B')$. Their local log ratio against the full product list is exactly the minimum. In the affine coordinate $\lambda$ the second local height before multiplication by $m_0$ is the absolute log ratio, so the missed part is exactly the positive-part expression of IR48 (6). In particular this computation does not require uniform analytic metrics on a moving family.

As in [IR48, Theorem IR48.2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/50-one-coordinate.md#2-arbitrary-point-fields-with-a-uniform-auxiliary-extension), take an internal extension $J/F$ of degree eight with $\delta_J\le\delta_F+C_*$ for an absolute constant and an element $\lambda_0\in J^\times$ with

$$
 2h(\lambda_0)\le R_B+H_B/m_0+\delta_J,\qquad
                H_B-h_{B'}(t,\lambda_0)\le 2m_0\delta_J+o(H).
$$

Here the notation for $h_{B'}$ uses the lift. The arithmetic construction is internal. It divides the places over each place of $F$ into two equal groups and applies Minkowski to the two ideals of ceiling orders with complementary archimedean restrictions. The elementary abelian construction, including the unit argument when the fixed rational square classes have small rank, and the bounds on the different in IR48 are valid at any internal degree. Equivalently one can include the single universally quantified arithmetical assertions (5)–(6) of IR48 for no forbidden points among the fixed true sentences of IR79a. We take this convention for the proof search.

For $\pm$ let $k_\pm^J$ be the fields in $J$ defined by the same two height thresholds. They are algebraic over $k_\pm$ in the ordinary sense. Indeed a relative minimal polynomial of an element of $k_\pm^J$ has degree at most eight, and each coefficient has height bounded by a fixed multiple of the element's height plus a constant by the elementary symmetric formulas. Thus $t$ remains generic over $k_-^J$. We need a lift generic over that field as well.

For any fixed positive rational $\eta$ choose $0\ne z\in O_J$ with log house at most $\eta H$, transcendental over $k_-^J(t,\lambda_0)$. Use the explicit countable type of [R78-B](81c-review-and-refinements.md#3-r78-b--finite-avoidance-instead-of-homogeneous-parameter-saturation): for each standard degree bound impose avoidance for every nonzero polynomial specialization in $z$ with coefficients of sufficiently small height relative to $H/A_-$. The finite counts prove finite satisfiability, and countable saturation realizes this countable type. It uses $E_J=o(H/A_-)$. Then $\lambda=z\lambda_0$ gives a generic lift to $T'$ over $k_-^J$ of height $O(H)$ by the rational inverse on the isomorphism open. The height of $\lambda$ increases by at most $\eta H$. The missed contact increases by at most $2m_0\eta H+o(H)$ since at each place the change in the minimum is bounded by $m_0$ times the absolute log of $z$, whose normalized sum is $2m_0 h(z)$ after the multiplier.

Apply (B2) of IR79b to the rational variety $T'$ over $k_+^J$ at this lift. Condition (B1) there is unchanged up to fixed factors by the extension. The canonical comparison just proved yields

$$
 \begin{aligned}
 h_{K_T+B}(t)
  &\le h_{K_{T'}}(t,\lambda)+2h(\lambda)+H_B-h_{B'}(t,\lambda)+o(H)\\
  &\le R_B+ H_B/m_0+(2m_0+2)\eta H+o(H).
 \end{aligned}
$$

The left side, $R_B$ and $H_B$ are independent of $m_0,\eta$. Divide by $H$, take standard parts, first decrease $\eta$ to zero and then let $m_0$ increase. This proves (4) with coefficient one at a simultaneous contact.

## 5. Returning to the original variety

Resolve the locus $W$ of §3 over $k_+$ and principalize the inverse image of $E_D$, giving a smooth projective model $V$ with reduced strict normal crossings divisor $B_V$, a map $g:V\to Y_{k_+}$ and the generic lift $v$ of $y$. Its height is $O(H)$ by §2. We first show

$$
                h_{K_V+B_V}(v)\le N^{(1)}(B_V,v;F)+o(H).            \tag{5}
$$

Use a generically finite dominant rational map from $V$ to projective space of dimension $r$, resolve its graph, and apply weak toroidalization over $k_+$ with the inverse image of $B_V$ prescribed, as in [IR49 §4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/51-jacobian-minors.md#4-general-pairs-and-the-sign-of-the-extra-boundary). This gives

$$
              V\xleftarrow{\pi}(V',E')\xrightarrow{f}(T,B)
$$

where $\pi$ is birational and $T$ is rational. With $B_1=(\pi^{-1}B_V)_{\rm red}$ and $B_2=E'-B_1$ one has

$$
 K_{V'}+E'=f^*(K_T+B),\qquad E'=(f^{-1}B)_{\rm red},\qquad
 \pi^*(K_V+B_V)\longrightarrow K_{V'}+B_1
$$

with the last map nonzero. The identities use the invertible logarithmic differential matrix of a generically finite toroidal morphism in characteristic zero. Both the lift $v'$ and $f(v')$ are generic over $k_-$, since $v$ is and the maps are birational or dominant. Thus (4) and §2 give

$$
 \begin{aligned}
 h_{K_V+B_V}(v)
 &\le h_{K_T+B}(f(v'))-h_{B_2}(v')+o(H)\\
 &\le N^{(1)}(E',v';F)-N^{(1)}(B_2,v';F)+o(H)\\
 &\le N^{(1)}(B_V,v;F)+o(H).
 \end{aligned}
$$

In the last step the difference of the two indicators is at most the indicator of $B_1$, including at intersections. This proves (5).

It remains to compare the canonical lines when $r<n$. We give the argument since retaining the determinant is essential here. As in [V, descent from the small field](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L4837-L4932), descend the finite data to a finitely generated subfield $k'\subset k_+$ over $K$ and write $V_0,B_0$ for that model. The resulting morphism to $Y$ over $K$ is dominant since $y$ is generic over $K$. Its relative map over $k'$ to $Y_{k'}$ has generic rank $r$ by separability and birationality onto its image. In the exact sequence

$$
 0\to\Omega^1_{k'/K}\otimes\mathcal O_{V_0}
 \to\Omega^1_{V_0/K}(\log B_0)
 \to\Omega^1_{V_0/k'}(\log B_0)\to0
$$

the pullback of $\Omega^1_{Y/K}(\log E_D)$ maps regularly to the middle term by the monomial expressions for the inverse image. Its generic rank there is $n$ by dominance. Project its determinant to the canonical last quotient of the exterior-power filtration, $\bigwedge^{n-r}\Omega^1_{k'/K}\otimes\det\Omega^1_{V_0/k'}(\log B_0)$. This projection is nonzero: at the generic point choose $r$ image vectors projecting to a relative basis, subtract their components from the others, and retain $n-r$ independent vectors in the base differentials. No global splitting of the base-relative exact sequence is assumed. Taking a nonzero component in the constant factor $\bigwedge^{n-r}\Omega^1_{k'/K}$ and extending to $k_+$ gives a nonzero map

$$
                          g^*(K_Y+E_D)\longrightarrow K_V+B_V .
$$

The argument also handles $r=n$. The map is nonvanishing at the generic point in use. Its divisor is effective. The reduced support of the inverse image of $E_D$ is exactly $B_V$. From (5) and §2 we obtain

$$
         h_{K_Y+E_D}(y)\le N^{(1)}(E_D,y;F)+o(H).
$$

By §1 the witnessed places in the success formula suffice up to another $O(1)$ and $h_A(x)\ge cH-O(1)$. This contradicts failure at the fixed positive tolerance. The proof search therefore halts, and its output satisfies (1) under the stated intermediate assertions and finite-presentation convention. This is a conditional existence of a computable procedure, not an implemented search or an explicit value of the constants for any nontrivial input.

The argument uses two features of the marked construction. The count survives the birational and toroidal comparisons as one indicator. The trace-dual of the field, which defines the different contribution to the line, also controls short simultaneous corrections in IR78. The upper bound itself uses the arithmetic tensor comparison. No positivity theorem for an unspecialized shtuka has been assumed or proved.

[IR77 qualitative estimate](79-growing-degree.md) · [Independent review](81c-review-and-refinements.md) · [Uniform sentences and geometric verification](81a-transfer-models.md) · [The arithmetic interval](81b-simulation-scales.md) · [Checkpoint and finite checks](../../checkpoints/CP-IR79-effective-degree.md)

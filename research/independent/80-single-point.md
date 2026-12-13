# IR78 — A simultaneous one-point correction on the embedded Witt cone

The proof of [IR53](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/55-uniform-obstruction.md) takes a span of excluded points. Its degree is bounded, but recognizing the span requires information at infinitely many primes. Here we replace that step by a construction at the point itself. Even if the auxiliary section and every usable derivative vanish there, we still obtain a certificate taking the value one.

There are two difficulties. The derivatives for the different coordinate pairs agree only along the cone over the variety. Elimination has to take place in the parameters, while the height saving is measured in the embedded coordinates. Also, the omitted coordinates must be chosen separately at each place, including the different archimedean places of a large field. We give an identity that moves the elimination to the embedded coordinates at the price of two small scalars. A common product of all the coordinates then permits a single correction for every omitted pair.

The starting points are [the derivative ideal and short rows](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L3383-L3638), [the splitting of a discrepancy](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L3811-L3914) and [the multicone construction](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L8418-L8604) in the December Vojta manuscript [V]. The three arguments there address different problems. We use the first two for the multicone, over fields of unrestricted degree. We specify the intermediate inputs from that manuscript. The finite construction below does not use a final Vojta or abc inequality. This revised version incorporates the [independent audit and R78-A–B](81c-review-and-refinements.md), including the exact short-row bound and finite homogeneous-parameter avoidance.

## 1. Data and result

Use $d=[F:\mathbf Q]$, $\delta_F=d^{-1}\log|\mathrm{disc}\,F|$, $E=1+\log(2d)+\delta_F$, $O=O_F$, normalized local weights $n_v$ as in IR53, and $h_\square$ for log maximum house, truncated below at zero. Write $h$ for absolute logarithmic height. In a family of instances $H\to\infty$ is a height scale. Fixed bounds below can be arbitrary but are independent of $F,H$. We state estimates with slack so that the separation parameter may tend to zero.

Take two nonzero projective blocks of lengths $a,b\ge2$ of respective heights $h_Y,h_Z=O(H)$, with every coordinate nonzero and

$$
                       h_Y-h_Z\le-\gamma H
$$

for fixed $\gamma>0$. Use the balanced integral representatives $Y,Z$ of [IR53 §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/55-uniform-obstruction.md#3-uniform-balancing-and-digits). Their houses have logs at most $h_Y+O(E),h_Z+O(E)$, their maximum norms at each embedding are at least one, and their content ideals have log norms divided by $d$ of size $O(E)$.

Let $x\in O^m$ have $h_\square(x)=O(H)$, and suppose

$$
    Y=c_Y\theta_Y(x),\qquad Z=c_Z\theta_Z(x)
$$

with nonzero $c_Y,c_Z\in F$. The two polynomial tuples $\theta$ have bounded degrees and integral coefficients of log house at most $H_{\rm ch}=O(H)$. We allow a fixed number of polynomial nonvanishing conditions on $x$ with the same bounds. The locus of the two scaled blocks so parametrized is called the open cone here. One can use homogeneous parameters for a projective chart. Section 6 explains how to choose $x$.

At arbitrarily large completely split primes $p$, use a degree-one place to map integral data to length-$s$ Witt vectors. We allow a prescribed finite extension of $F(i)$ in this splitting requirement. Work over $\overline{\mathbf F}_p$, write $P=p^{s-1}$, and use slot weight $p^j$ and energy $jp^j$ at level $j$. Jet order refers to Witt addition. All coefficients in $\theta$ are mapped by the same place. We assume the following **polynomials before differentiation**, for fixed $s\ge2$, $\ell_0\ge2$ and $0<\delta<1$ small enough that $\delta(h_Y+h_Z)\le\gamma H/4$. For an integer $A$ taken sufficiently large and fixed, there are polynomials $P_\alpha$ in the two Witt blocks for each omitted pair $\alpha=(i,j)$, of the same weighted bidegree $(b_Y P,b_Z P)$, with

$$
\begin{gathered}
 s(2ms+1)\le\min(b_Y,b_Z),\quad
 b_Y\le A(a\ell_0+1+\delta),\quad b_Z\le A(b\ell_0-1+\delta),\\
 \left(\prod_{u\ne i}Y_{u,0}\prod_{v\ne j}Z_{v,0}\right)^{(L+2ms+1)P}
                    \mid P_\alpha,\qquad L=\ell_0 A .
\end{gathered}                                                     \tag{1}
$$

Their ambient jets on the open cone agree through weight $(2ms+2)P$. Their common restriction transforms under scaling by two Witt units $u,v$ by $u_0^{b_Y P}v_0^{b_Z P}$. The pullback

$$
                \Psi(X)=P_{11}(\theta_Y(X),\theta_Z(X))
$$

by Witt evaluation is a nonzero polynomial. These conditions concern the open cone as a variety of Witt points, with the identities valid in its coordinate rings. The target need not be outside any further hypersurface. In [V, proof of Proposition B.2](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L8452-L8616) these are the polynomials denoted by $P'_{ij}$, taking $T=A$, before selecting a target. Indeed the common restriction has the character by the base factors, clearing polynomial and character of the section. Taking a sufficiently large multiple of the fixed degree clears all denominators and supplies the margins in (1). We only require one such $A$.

Bound the degree of $\Psi$ by $a_0P$ for a fixed positive integer $a_0$ using Witt substitution. Put $a_{j+1}=a_j(1+a_j)$ and $e=a_{m(s-1)}$. Let $\mathbf a$ be the vector of all monomials $x^\nu$, $|\nu|\le e$, of fixed length $N$. The separation hypothesis, for $0<\sigma\le\min(1/16,\gamma/100)$, is

$$
  0\ne b'\in F^N,\qquad b'\cdot\mathbf a=0
        \quad\Longrightarrow\quad \max_j h(b'_j)\ge8\sigma H .       \tag{2}
$$

Only actual linear relations in $F$ are tested. The inequality includes all choices of their common scalar. One may instead impose the weaker, projectively invariant sufficient hypothesis that every such relation has projective height at least $8\sigma H$. The original affine-height condition implies it by dividing by one nonzero coordinate. See [R78-A](81c-review-and-refinements.md#1-r78-a--a-quantitative-short-row-theorem).

**Theorem IR78.1.** Subject to these inputs, let $K$ be a positive integer, and assume

$$
             1/K=o(\sigma),\qquad KE=o(\sigma H).                   \tag{3}
$$

There are constants $C,B_0,C_*>0$ depending only on the fixed bounds and choices, with $B_0,C_*\ge1$, for which the following holds. Take a rational $\rho>0$ between $\sigma/(200 C)$ and $\sigma/(100 C)$ and use $T$ any sufficiently large multiple of its denominator. One obtains the data of [IR53 §2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/55-uniform-obstruction.md#2-minimal-sufficient-one-target-hypothesis) with scale $H_{\rm obs}=B_0H$, digit parameter $K$, saving $\zeta=\sigma/B_0$ and $2ab$ alternatives, subject to the simulation sizes below. In particular there are

* one target and one helper per chosen simulation prime, each of length $f=O(K)$,
* integral $r\times D_{\rm col}$ target probes $S_i$ of full column rank, in disjoint row blocks, with

$$
  h_\square(S_i)\le3T H_{\rm obs},\qquad
  \sum_v n_v\min_i\log\|S_i\|_v\le-\sigma TH,\qquad
  \log(r/D_{\rm col})=O(K\log(2K/\rho)),
$$

* integral helper differences $D_{\ell,i}$ for $i\ne1$, with $z_\ell\equiv z_*\bmod\ell^s O$ and $D_{\ell,i}\equiv S_1-S_i\bmod\ell^{b_{\rm sim}}O$,
* for arbitrarily large chosen split $p$, one polynomial matrix $G$ over $\mathbf F_p$ of weighted degree $\le C_* TP$ with $GS_i=I$ at $z_*$ for every $i$ and $GD_{\ell,i}=0$ at $z_\ell$, through weight $\rho TP$.

The target has log house $\le H/K+O(E)$ and $\log r=O(K\log(2KT))$. We may take any finite list of simulation primes $\ell$ outside a set of total log weight $O(dH)$ and any nonnegative integer $b_{\rm sim}\le\rho T/2$. For the helpers the bounds are

$$
\begin{aligned}
 h_\square(z_\ell)&\ll K(\log\ell+E+H_{\rm ch}),\\
 h_\square(D_{\ell,i})&\ll TK^2(\log\ell+E+H_{\rm ch})
                              +b_{\rm sim}\log\ell+O(E+\log r).
\end{aligned}                                                      \tag{4}
$$

The polynomial bound on $T$ in the row count is for each fixed arithmetic instance, including its $K$ and $\rho$. Choose $T\ge H_{\rm obs}$ after that instance, with no upper bound on $T$. The constants in the displayed estimates are uniform as $\sigma$ decreases. In particular, (4) retains the cost of the chart coefficients. A small chart relative to $H$ alone may be too expensive for the simulation when the number of channels grows.

We give the proof in §§2–5. The two little-oh conditions are used only to absorb fixed multiples with strict slack.

## 2. Short rows using the absolute different

Fix $R_0$ with $h_\square(\mathbf a)\le R_0H$ and an integer $M>R_0+3$. Put

$$
 \vartheta=\lceil e^{H/K}\rceil,\qquad t=\vartheta^{KM}.
$$

Thus $MH\le\log t\le MH+O(K)$. We claim that $N$ rows $\mathbf v$ forming an invertible matrix over $F$ can be chosen with

$$
 \mathbf v=u\mathbf a+t\mathbf w,\quad
 u\in O,\quad\mathbf w\in O^N,\quad
 h_\square(\mathbf v)\le (M-5\sigma)H,\quad
 h_\square(u),h_\square(\mathbf w)=O(H).                             \tag{5}
$$

Here and below $u,\mathbf w$ may differ from row to row.

Use the exact quantitative short-row theorem [R78-A](81c-review-and-refinements.md#1-r78-a--a-quantitative-short-row-theorem). Set
$$
 D_{\rm lat}=dN,\quad \Lambda=O\mathbf a+tO^N,\quad
 A_0=h_\square(\mathbf a),\quad
 \mu=\inf_{\substack{0\ne b'\in F^N\\b'\cdot\mathbf a=0}}h([b']).
$$
It gives $N$ rows independent over $F$ of Euclidean lengths at most
$$
 D_{\rm lat}^N\max\{t\,e^{\delta_F-\mu},\ N e^{A_0+\delta_F}\}.
$$
The trace-dual description bounds the first dual minimum using the two cases of a relation and a nonrelation in the codifferent. The product of successive-minimum transference inequalities bounds $\lambda_{D_{\rm lat}-d+1}(\Lambda)$ by $D_{\rm lat}^N/\lambda_1(\Lambda^*)$. More than $d(N-1)$ independent real rows cannot lie in an $F$-hyperplane. This is precisely where the loss of a factor $d$ in the exponent is avoided; see R78-A for the full proof.

Our separation gives $\mu\ge8\sigma H$. The exact rounding bound is $0\le\log t-MH\le KM e^{-H/K}$. By (3), $N\log D_{\rm lat}+\delta_F+\log N+\log t-MH=o(\sigma H)$, with $N,M,R_0$ fixed. The second branch of the maximum is smaller than the required row bound since $M>R_0+3$. Hence the rows have log houses at most $(M-5\sigma)H$ as in (5). Reduce each coefficient $u$ modulo $tO$ using the covering bound in [IR53 §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/55-uniform-obstruction.md#3-uniform-balancing-and-digits), and solve for $\mathbf w$; both have log houses $O(H)$. This proves (5).

We also need a small integral combination of each projective block. There are integral rows $U_Y,U_Z$ of log house $O(H)$ with

$$
            g_Y=U_Y Y,\quad g_Z=U_Z Z,\qquad
            g_Yg_Z\ne0,\quad h_\square(g_Y,g_Z)=O(E).              \tag{6}
$$

For $Y$ take a nonzero $g_Y$ in the content ideal $\mathfrak a_Y$ by Minkowski, with $h_\square(g_Y)\le d^{-1}\log N\mathfrak a_Y+\delta_F/2=O(E)$. This is a bound for the actual integral element; use a limiting enlargement of the body at equality. Start from any integral expression. At each embedding there is a solution of norm $\le e^{O(E)}$ by using a largest coordinate. Choose these solutions compatibly with conjugation. The difference from the integral expression lies in the product of the kernels, with real basis given by the vectors

$$
             b_j(Y_1 e_i-Y_i e_1),\qquad i>1,\quad 1\le j\le d,
$$

where $b_j$ are the independent integers of house $\le d e^{2\delta_F}$ in [IR52 §2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/54-field-interpolation.md#2-short-generators). Subtracting the nearest integral coefficients of this basis from the original solution gives an integral row of log house at most $\max(h_\square(g_Y),h_\square(Y)+O(E))+O(1)$. The basis estimate uses only multiplication by $Y_1$, not division by it in the height bound. The same proof gives the row for $Z$. In particular no lower bound for $|Y_1|$ at every embedding is needed.

## 3. Moving an equation from the parameters to the cone

Record $x,Y,Z$, the rows and all the scalars and coefficients in (5)–(6) as entries, including the $g$'s. Expand every entry in base $\vartheta$ with integral digits of log house at most $H/K+O(E)$, using the residue and final quotient construction of IR53 §3. For $Y,Z$ use common lengths

$$
      l_Y=1+\lceil Kh_Y/H\rceil,\qquad l_Z=1+\lceil Kh_Z/H\rceil .
$$

For $g_Y,g_Z$ use one digit each. The other lengths are $O(K)$ since all log houses are $O(H)$. The label consists of the base and all digits, with separate variables. Denote the label variables by $z$ and the digit polynomials by the original names of the entries. In particular $t=\vartheta^{KM}$ as a polynomial. At a label require the two scaled-block equations, the chart nonvanishings, (5)–(6) as equalities, and $g_Y g_Z\ne0$. All label equations concern the reconstructed values. Size and rank conditions are only required at the target. We will use finitely many labels before choosing $p$.

For Witt variables $\mathcal Z$ write $U=\mathcal Z_0^P$ componentwise. Digit polynomials evaluated on $\mathcal Z$ use Witt operations, those on $U$ use ordinary operations. Denote by $\equiv$ equality through weight $P/2$ at all the labels. Every polynomial in $U$ is constant on these jets because the centers reduce to $\mathbf F_p$ and the increment of $U$ has weight $P$. The reconstructed Witt values at each center satisfy the label equations over the Witt ring, with nonzero denominators units, once $p$ is sufficiently large. Only finitely many denominators and nonzero elements have to be preserved for each instance.

Let

$$
      j_*=2ms+1,\qquad
      f_{\alpha,\beta}=(\partial^{[\beta]}P_\alpha)
                     (Y(\mathcal Z),Z(\mathcal Z)),\qquad
                        \mathrm{wt}(\beta)\le j_*P .
$$

Here $\partial^{[\beta]}$ extracts an increment coefficient for Witt addition. For a fixed $\beta$ the $f_{\alpha,\beta}$ are all congruent by (1) and the [Witt substitution and differentiation rules](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L6432-L6482). They retain the following polynomial factors:

$$
    q_\alpha(U)^L\mid f_{\alpha,\beta},\qquad
    q_\alpha=\prod_{u\ne i}Y_u\prod_{v\ne j}Z_v .                   \tag{7}
$$

Indeed at most $j_*P$ copies of any base factor can contribute a positive increment. The digit polynomials have integer coefficients, so passing from a base value to its $P$th power gives evaluation at $U$.

We prove the following identity for a **nonzero** ordinary polynomial $B$ of degree at most $e$, and multipliers $R_\beta$ independent of the omitted pair:

$$
 g_Y(U)^{b_Y}g_Z(U)^{b_Z} B(x(U))
          \equiv \sum_\beta R_\beta f_{\alpha,\beta}
                 \qquad\text{for all }\alpha .                      \tag{8}
$$

Before digit substitution, the multipliers can be taken to be polynomials of weighted degree and energy $O(P)$ in the Witt entries from the start of this section.

Apply the [derivative ideal lemma in §6 of [V]](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L3383-L3549) to $\Psi$. It gives the polynomial identity

$$
 B(X_0^P)=
 \sum_{\mathrm{wt}(\nu)\le2msP} D_\nu(X)\partial^{[\nu]}\Psi(X),
      \qquad \deg D_\nu=O(P).                                      \tag{9}
$$

We now work with independent Witt entries for $x,Y,Z,U_Y,U_Z,g_Y,g_Z$, before digit substitution. Write $X=x$, $r_Y=U_Y\theta_Y(X)$ and $r_Z=U_Z\theta_Z(X)$ using Witt operations. Both $r$'s are units at every label for all sufficiently large $p$ by (6) and proportionality. Use an independent Witt increment $\Delta$ in $X$ and set

$$
 \mathcal C(\Delta)=
 \left(\frac{g_Y}{r_Y}\theta_Y(X+\Delta),
       \frac{g_Z}{r_Z}\theta_Z(X+\Delta)\right).
$$

At $\Delta=0$ this is exactly $(Y,Z)$ at the centers. As a rational identity, the character on the cone gives

$$
  g_{Y,0}^{b_Y P}g_{Z,0}^{b_Z P}\Psi(X+\Delta)=
             r_{Y,0}^{b_Y P}r_{Z,0}^{b_Z P}P_{11}(\mathcal C(\Delta)).
                                                                    \tag{10}
$$

Here $r_Y,r_Z$ are independent of $\Delta$. The identity holds on a dense open in the variables used for the parametrization, hence in its localization. In the Taylor expansion on the right about $(Y,Z)$, retain weights through $j_*P$ in the Witt difference $\mathcal C(\Delta)-(Y,Z)$. The slot at level $j$ of this difference has order at least $p^j$ in the **joint** increments of the entries and $\Delta$ at the centers, by [V] Lemma 12.2. Therefore discarded terms cannot contribute to a coefficient of $\Delta$ of weight at most $2msP$ through weight $P/2$ in the remaining increments.

Each retained coefficient after multiplying by the two respective base powers $r_{Y,0}^{b_YP}$ and $r_{Z,0}^{b_ZP}$ is polynomial. The denominators must be cleared separately. Indeed the ideal of zero-base vectors has $s$th power zero. Thus $r\mid[r_0]^s$ in the Witt ring, as follows by expanding $(r-[r_0])^s$ modulo $r$. A slot $j$ in a fraction with denominator $r$ needs at most $r_0^{s p^j}$ to clear it. The two inequalities $b_Y,b_Z\ge sj_*$ in (1) suffice. All the cleared polynomials have weighted degree $O(P)$, since each cleared slot is a polynomial of weight at most a fixed multiple of its slot weight by the same calculation and the bounded degrees of the chart. Energy is at most $s-1$ times weighted degree.

Extract the coefficients in $\Delta$ in (10), insert in (9), substitute the digit variables and use the congruence between the derivatives for different pairs. This proves (8), including the multiplier bounds. The choice of the small $g$'s is significant. Clearing by a single coordinate of each block could leave a factor of log house of order $H$ multiplying the short rows.

## 4. A common correction for all choices at all places

Write

$$
 d_0=\left(\prod_u Y_u\prod_v Z_v\right)^L,\quad
 g=g_Y^{b_Y}g_Z^{b_Z},\quad
 D=L(a l_Y+b l_Z)/K,\quad D'=L((a-1)l_Y+(b-1)l_Z)/K .
$$

Here $d_0,g$ are ordinary digit polynomials. Thus $\deg d_0=KD$, $\deg q_\alpha^L=KD'$, $\deg g=O(1)$. Choose the fixed integer $M$ in §2 large enough that $M+D$ is bounded below by two. For every $f_{\alpha,\beta}$ we have

$$
 \deg f_{\alpha,\beta}\le(b_Y l_Y+b_Z l_Z)P\le K(D-20\sigma)P.       \tag{11}
$$

The second bound uses $A((h_Y-h_Z)+\delta(h_Y+h_Z))/H\le-3A\gamma/4$, with $O(1/K)$ absorbed by (3). The energy is $O(P)$ by substitution. All polynomials used below have weighted degree $O(KP)$ and energy $O(P)$ with fixed constants. For the degree, each reconstructed entry costs at most $O(K)$ in ring degree. For the energy, arbitrary Witt ring polynomial substitution preserves the bound.

For each $\alpha$ we produce a low-degree representative $F_{-,\alpha}$ and a representative $F_{+,\alpha}$ with an extra factor. All $2ab$ representatives agree through weight $P/2$ at every label and have a common nonzero target value. They satisfy

$$
\begin{gathered}
 q_\alpha(U)^L\mid F_{-,\alpha},\qquad
 t(U)q_\alpha(U)^L\mid F_{+,\alpha},\\
                 \deg F_{-,\alpha}\le K(M+D-3\sigma)P .             \tag{12}
\end{gathered}
$$

If any $f_{\alpha,\beta}$ is nonzero at the target, take $t(U)f_{\alpha,\beta}$ for both representatives at each pair, using that same $\beta$. The chosen derivative (or the chosen short row in the second case) may depend on the certificate prime. All integral row lists, degree bounds, digit labels and probes were fixed before this choice. Otherwise $B(x(U))$ vanishes there by (8), since $g(U)$ is nonzero there. For $p$ large the matrix of (5) remains invertible. Choose a row pairing nontrivially with the coefficient vector $(\lambda_\nu)$ of $B$. Write

$$
       V(U)=\sum_\nu\lambda_\nu v_\nu(U),\qquad
       W(U)=\sum_\nu\lambda_\nu w_\nu(U)
$$

using the corresponding digit polynomials. For the short entries in (5) use at most $K(M-5\sigma)+O(1)$ digits, rounding up. Then $V$ is nonzero at the target, and by the row equations

$$
       V(U)\equiv u(U)B(x(U))+t(U)W(U).
$$

Multiply by $d_0(U)g(U)$ and use (8). Divide the monomials of $d_0(U)u(U)R_\beta$ into two sets:

$$
 d_0(U)u(U)R_\beta=A_\beta+t(U)C_\beta,\qquad
                   \deg_{\vartheta_0}A_\beta<KMP .
$$

Here $t(U)=\vartheta_0^{KMP}$. The cutoff gives $\deg A_\beta\le KMP+O(P)$. Indeed positive slots of the base contribute only $O(P)$ by energy. With the base slots treated as coefficients the reconstructed entries are Witt linear in the digits, so their slots have digit weight at most their own weight. The pre-substitution bound in §3 and the fixed number of factors in $d_0u$ give $O(P)$ in the digit slots together. This proof applies even with growing $K$.

Take the polynomials

$$
 \begin{aligned}
 F_{-,\alpha}&=d_0(U)g(U)V(U)-\sum_\beta A_\beta f_{\alpha,\beta},\\
 F_{+,\alpha}&=t(U)\left(d_0(U)g(U)W(U)+
                                    \sum_\beta C_\beta f_{\alpha,\beta}\right).
 \end{aligned}                                                      \tag{13}
$$

They agree as asserted by (8), and their common value at the target is $d_0 g V\ne0$. The factors are immediate from (7). The first term of the low-degree polynomial has degree at most $K(M+D-5\sigma)P+O(P)$, and the sum at most $K(M+D-20\sigma)P+O(P)$ by (11). This proves (12). The additional factor $d_0$ in (13) provides every prescribed product at once. Its excess over $q_\alpha^L$ is precisely the power of the two omitted coordinates.

## 5. From the corrected polynomials to the matrices

Choose an integer $C$ larger than ten times each of $1$, $M+D$, and the fixed bounds for the degree divided by $KP$ and energy divided by $P$ of the representatives. Increase it to absorb the fixed constants below as needed, and take $\rho$ as in the theorem. Let $J=\rho T$, $j_0=\lfloor J/2\rfloor$. For $i=(\pm,\alpha)$ write

$$
     Q_{-,\alpha}=q_\alpha^L,\qquad Q_{+,\alpha}=t q_\alpha^L,\qquad
     d_-=M+D-2\sigma,\qquad d_+=C .
$$

Choose any one representative $F_1$ as reference and put

$$
        \Phi_i=\sum_{l=0}^{2J}\binom Tl F_i^{T-l}(F_1-F_i)^l .
$$

Then $\Phi_i$ agrees with $F_1^T$ through weight $JP$ on all labels since every omitted term uses more than $2J$ differences of index $>P/2$. Its degree is $\le Kd_{\pm}TP$ by (12) and $2\rho C\le\sigma$, its energy is $\le CTP$, and $Q_i(U)^{T-2J}$ divides it.

For ordinary variables $w$ take row polynomials

$$
  H_i(w)w^I,\qquad H_i=Q_i^{T-4J},\qquad
  |I|\le L_i=\lceil Kd_{\pm} T\rceil+J-\deg H_i .
$$

Each $L_i\ge J$ since $D\ge D'$ and $M>3$. At any label $z$ take the matrix $S_{z,i}$, supported on its own row block, of the coefficients of $u^R$ in $H_i(z+u)(z+u)^I$, $|R|\le J$. At the target restrict to $|R|\le j_0$ to obtain $S_i$. Invertibility of multiplication by the nonzero constant-term series $H_i(z_*+u)$ in the truncated Taylor ring, and translation of ordinary monomials, give full column rank. The counts

$$
          D_{\rm col}=\binom{j_0+f}{f},\qquad r=\sum_i\binom{L_i+f}{f}
$$

give the claimed bounds using $T\ge f$ and $J\ge4$.

**The saving.** At each real or complex embedding use the minus block with a largest coordinate omitted from each of $Y,Z$. Extract $q_\alpha(z_*)^{L(T-5J)}$ from its Taylor coefficients. In each term at most $J$ copies of $Q_i$ receive a positive Taylor order. After extraction the remaining degree is at most

$$
          Kd_-T+1+J-(T-5J)KD'.
$$

The log coefficient sum is $O(KT)$ even after translation in formal variables. Indeed each coordinate has $O(K)$ monomials of coefficient one, $t$ is a monomial, and the binomial sums after translation cost $\le 2^{O(KT)}$. The same bound after extraction follows by expanding the $Q_i$ factors separately and retaining the indicated number of unchanged factors. Use $\log^+\|z_*\|_\square\le H/K+O(E)$ for this remaining degree. At each finite place use the plus block omitting a largest coordinate of each block there, and extract the power $T-5J$ of $t q_\alpha^L$. The rest is integral. By the product formula

$$
  \sum_v n_v\log|q_{\alpha_v}(z_*)|_v=-h_Y-h_Z,\qquad
           \sum_{v\ \mathrm{finite}}n_v\log|t|_v=-\log t.
$$

This works even when no one coordinate is largest at all embeddings. Dividing the signed sum by $TH$ gives the upper bound

$$
\begin{aligned}
 &d_--(1-5\rho)\{D'+L(h_Y+h_Z)/H+M\}
                     + O(1/K+KE/H)\\
 &\hspace{20mm}\le -2\sigma+5\rho(D+M)+O(1/K+KE/H)\le-\sigma
\end{aligned}
$$

by (3). The separate house bounds for all alternatives follow from total degree and the coefficient sums, taking for example $B_0=10C$. This calculation explains why a single short-row correction can serve all choices at infinity.

**The helpers.** Exclude primes below poles or required nonzero values of the parameter chart, the two scalars, the $g$'s and any denominators and nonvanishings required for the open. Their total log weight is $O(dH)$ by the product formula because the fixed list has heights $O(H)$. For every other chosen $\ell$ take small integral lifts modulo $\ell^s$ of $x,c_Y,c_Z$, the digit base, each $U_Y,U_Z$ and each $u,\mathbf w$ in (5), using IR53 §3. They have log house $\le s\log\ell+O(E)$. Recompute $Y,Z$ by the scaled chart, $g_Y,g_Z$ by (6) and $\mathbf v$ by (5) with the new base. These satisfy the equations exactly and all required nonzero elements remain units at places over $\ell$. Lift all digits of positive index in the same manner and determine each units digit by subtraction. This gives the first estimate in (4) by the fixed chart degrees, the coefficient bound and the bound $KM=O(K)$ for the exponent of the base. The reconstructed entries are congruent to their targets modulo $\ell^s O$, so the units digits are also congruent.

From the columns through $J$ at $z_\ell$ take

$$
       D_{\ell,i}=(S_{z_\ell,1}-S_{z_\ell,i})M_\ell ,
$$

where $M_\ell[R,S]$ for $|S|\le j_0$ lifts
$\binom RS(z_*-z_\ell)^{R-S}$ modulo $\ell^{b_{\rm sim}} O$ if $R\ge S$ componentwise and is zero otherwise. Use lifts of log house at most $b_{\rm sim}\log\ell+O(E)$. Ordinary Taylor translation is accurate to this modulus because $s(J+1-j_0)> b_{\rm sim}$. This proves the required probe congruence, and the row size and coefficient bounds give the second estimate of (4).

**The decoder polynomial.** Use the product of Witt jets through $JP$ and ordinary jets through $J$ at each label. The split in [IR53 §7](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/55-uniform-obstruction.md#7-a-single-certificate-over-the-split-prime-field) applies as follows. Write $\Phi_i$ as a sum of $m_0(\mathcal Z)Q(U)$ with every base exponent in $m_0$ less than $P$. The coefficient polynomials are divisible by $Q_i^{T-2J}$ since these reduced monomials give a free basis over the ring in $U$. Each $Q$ has degree at most $Kd_{\pm}T$. Each $m_0$ has weight $\le CTP+f(P-1)\le(C+1)TP$ by the energy bound. Expand $Q(U)$ at $w$ through ordinary order $2J$ in $U-w$. On the product jets the latter difference equals $\xi_0^P-u$ for the Witt increment $\xi$ and ordinary increment $u$. This proves agreement for the truncation. Every retained term contains $H_i(w)$, and after dividing it out the result $\Psi_i(\mathcal Z,w)$ has ordinary degree $\le L_i-J$ and Witt degree $\le(C+1+2\rho)TP$.

Invert the common target jet in Witt increments and translate the inverse back to a polynomial $A_*(\mathcal Z)$ of weight $\le JP$. For $|S|\le j_0$ put

$$
 G_{S,(i,I)}=[w^I]\,
          A_*(\mathcal Z)(w-\bar z_*)^S\Psi_i(\mathcal Z,w).
$$

All needed columns are present. Pairing with $S_{z,i}$ on the Witt jet at $z$ gives the ordinary coefficients through order $J$ of
$A_*(\mathcal Z)(\bar z+u-\bar z_*)^S\Phi_i(\mathcal Z)$.
They are independent of $i$ there, and the restricted coefficients give the identity at the target. Thus $GD_{\ell,i}=0$ as required. Take $C_*=C+4$. The joint identities for $G$ are affine linear over $\mathbf F_p$ and descend by rank. This proves Theorem IR78.1.

## 6. Choosing the homogeneous parameter

Only finite avoidance up to the fixed elimination degree $e$ is needed for (2). The sharpened finite lemma [R78-B](81c-review-and-refinements.md#3-r78-b--finite-avoidance-instead-of-homogeneous-parameter-saturation) proves the following. Suppose that the affine parameter ratios are algebraically independent over a subfield $k_1$ of $F$, and choose an integral homogeneous representative $\widetilde x$ of log house $O(H)$ with nonzero first coordinate. If all scalar coefficients of height at most $L$ belong to $k_1$, every nonzero polynomial of degree at most $e$ with such coefficients has nonzero specialization in $z$ on $z\widetilde x$. Otherwise a nonzero homogeneous component would give a relation of the affine ratios over $k_1$.

There are at least $\exp(d(H-O(E)))-1$ nonzero integral scalars $z$ of log house at most $H$, by the short integral basis. The number of elements of $F$ of height at most $L$ is at most $\exp(2d(L+O(E)))$, by balancing $[1:a]$ and counting its two integral coordinates. Thus for $N_e$ monomials the excluded values of $z$ number at most $e\exp(2dN_e(L+O(E)))$. Whenever the former lower bound exceeds the latter upper bound, choose $z$ outside them. This is finite avoidance, not a transcendence assertion about the chosen representative.

In the model application let $k_1=\{a:h(a)=o(H_1)\}$, with $E=o(H_1)$ and $H_1\le H$. If $\sigma H=o(H_1)$, take $L=8\sigma H$. The required coefficient condition and strict count hold since $e,N_e$ are standard and $L+E=o(H)$. The resulting $x=z\widetilde x$ satisfies (2) and has log house $O(H)$. No saturation is needed for this step of IR79b.

The full transcendence perturbation used for the **auxiliary boundary coordinate** in IR79 §4 is separate. Its precise countable type and proof of finite satisfiability are also in R78-B. It does not impose extra independent scalings of the balanced projective blocks.

[Checkpoint and exact tests](../../checkpoints/CP-IR78-single-point.md)

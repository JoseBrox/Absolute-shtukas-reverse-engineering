# IR77-U — Uniform transport through polynomial masks and the full integer ring

Independent consolidation and strengthening of [IR77](79-growing-degree.md), whose reviewed input is commit [270534f](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/270534f7fbd422b7e55f006fb1e8a28285e9fc56/research/independent/79-growing-degree.md), blob d78e9d551c859bf4b50ffc9f033f729ce50d2488. This note replaces the distributed transport proof of its §§2–4. It makes the common refinement, ring change, simultaneous estimates, and parameter order explicit. The companion [IR77 review and improvements](79b-transport-review.md) records the further changes and review scope.

**Status.** The transport and geometric-data deductions below are proofs on the specified inputs. The external Witt-packet and polynomial-witness theorems remain hypotheses of the conditional application. We do not independently certify the full December manuscripts, their Lean formalizations, or the final arithmetic tensor functional. In particular the transport lemma does not itself prove a Diophantine inequality. No use is made of the final abc or Vojta assertions as premises.

## 1. Inputs, parameters and statement

All constants that may depend on the fixed geometry, tolerance, packet constants and Witt length are called fixed constants. They never depend on the growing generator count, field, discriminant, height, auxiliary degree, or testing prime. We use $\ll$ and $O$ with this convention throughout.

Let $F$ be a number field of degree $d$, with integer ring $O_F$, and set
$$
 \delta=d^{-1}\log|\operatorname{disc}F|,\quad
 R=1+\log(2d),\quad E=R+\delta .
$$
For an integer $u\ge u_0$ set
$$
 V_0=(1+u)^{s-1},\quad v=\lceil d^{1/u}\rceil,\quad
 M_0=32s,\quad m=\max(M_0,u(2v+1)),\quad r_0=1+\frac1{8s}.
$$
Here $s\ge2$ is fixed. Write $G=\mathrm{UT}_{s+1}$, $e_a(t)=1+tE_{a,a+1}$, and $\iota(t)=1+tE_{1,s+1}$. The symbol $V_0$ is the scale associated with the number of generators; it is **not** the residue packet space below. An entry on the $w$-th superdiagonal has step $w$. Use $A=\mathbf Z[X_1,\ldots,X_u]$ as the formal coefficient ring, evaluation $\phi:A\to O_F$ at the tuple supplied by §2, and the maximum coefficient norm on formal polynomials. Houses are maximum absolute values at all infinite embeddings, with their logarithms truncated below at zero.

Fix the geometric constants $C_*,\rho,\zeta>0$ and the packet constants
$$
 \gamma=\min(1,10^{-4}/(4C_*)),\quad
 a_0=\tfrac14\min(1,\rho\gamma),\quad
 L_0=4s^2,\quad W_0=\binom{s+2}{3},\quad
 \beta=a_0/L_0,\quad C_{\rm dim}=(2L_0/a_0)^{W_0}.
$$
We can decrease $\rho$ to be at most $1/4$. Take $J_0=1000$ and $\kappa=10J_0/\beta$. The external inputs used in the lemma are the following specific statements of [W], the December abc manuscript:

* equivariant polarization and the sign matrix ([W] Lemmas 5.1–5.2);
* the normal form and packet-coordinate statements ([W] §6), including equivariance of packet **spaces**, the common projection, and the degree and dimension estimates;
* the elementary-line polynomial interpolation statement ([W] Lemma 7.2).

See the exact source links in §10. We state their necessary consequences below, and prove the transport, Hermite-matrix bounds, and decoding deduction from them. They are used at arbitrarily large rational primes split completely in $F$; all fixed data are chosen first. No uniform error in the residue-prime limit is needed.

Choose fixed positive constants in the following order. First fix $C_1$ for the exterior mask counts and the constants in the elementary formal transport estimates of §4. Fix a sufficiently small $c_2>0$ and then $c_1>0$ small compared with $c_2$. Choose $C_2$ sufficiently large for the leakage allowance after the upper alphabet, then $C_7,C_8>\kappa+10$ sufficiently large for the schedules in §§5–6. Choose $C_6$ **after** $C_7,C_8$, large enough to dominate their node and strip costs. None of these constants depends on $D_0$ below. Choose the geometric ordinate constant and then $D_0$ sufficiently large for the activated-error argument of IR77 §5 (or any further fixed increase). Finally take $C_3,C_4,C_5$ sufficiently large, and $u_0$ sufficiently large. Thus there is no circular choice of $C_6$ from a node count fixed only afterward.

Use the IR77 scales
$$
 \begin{split}
 L_-&=D_0 V_0,\qquad B=C_1V_0 L_-,\\
 C_2B&\le L_+<r_0 C_2 B,\qquad
 C_{\rm mask}=r_0 C_1 C_2 V_0,\quad
 \lambda=c_1/(C_1 V_0),\\
 k&=\lceil e^{C_3 B}\rceil,\quad
 Q=\text{least power of two at least }\max(2,C_4 k),\quad
 n=Q^2,\quad X=nB,\quad q=\lfloor T/(\gamma n)\rfloor .
 \end{split}                                                    \tag{U1}
$$
Here $L_+$ is the first point on the grid $L_-r_0^{\mathbf N}$ at least $C_2B$. The exterior lists at scales $L_-,L_+$ are all formal masks with integer coefficients, total degree at most $w-1$ at step $w$, each coefficient in $[-\lfloor e^{wL}\rfloor,\lfloor e^{wL}\rfloor]$. Their sizes are $m_-,m_+$, with
$$
 \log m_-\le B,\qquad \log m_+\le C_{\rm mask}B.
$$
Different formal masks are different symbols even if their evaluations coincide.

Define
$$
 K=C_K((1+u)^2v E+B),\quad l_0=\left\lceil C_l(1+u+\log(2m))\right\rceil,\qquad
 \Xi=E v(1+u)^8(1+R)^3 e^{C_5 X}.                              \tag{U2}
$$
The constants $C_K,C_l$ depend only on the fixed data; they are chosen to dominate the interpolation and degree-step counts below. The improved quadratic dependence in $K$ is proved in §2.

**Lemma U (uniform transport and simultaneous decoder).** Suppose $H\ge\Xi$ after the fixed constants are enlarged as specified. Take $f\le Q$ integer input slots (in the geometric application $f\le C_4 k$). Take one target label $z_*\in O_F^f$ and a finite set of helper labels $z_i\in O_F^f$, each assigned a rational prime $\ell_i$. All simulation primes are in
$$
 e^{-400X}H\le \log\ell\le e^{-399X}H.                            \tag{U3}
$$
There are at most $e^{999X}$ helper tags, allowing repeated labels or more than one tag at a prime. Assume the actual congruences $z_i\equiv z_*\pmod{\ell_i^sO_F}$. Take the sign matrix $\mathcal A=(a_{j\nu})$ of [W] with $n=Q^2$, and write $y_{ij}=(\mathcal A z_i)_j$. Suppose
$$
 h_\square(y_{*j})\le3H/k,\qquad h_\square(y_{ij})\le e^{-389X}H\quad(i\ne *) .
                                                                    \tag{U4}
$$
All labels, primes and field presentation are chosen before $T$. The integer $T\ge H$ can be required to exceed any given finite bound and to be a multiple of any fixed positive integer.

For every sufficiently large such $T$, put $b_s=\lfloor e^{-10X}T\rfloor$. There exist one length $D$, literally common input/output symbol maps $m^\pm$ from the indices of length $D$ to the two exterior alphabets, with equal fibers within each alphabet, and matrices $R_{ij}\in\mathrm{GL}_D(F)$ such that:

1. All matrices are integral at **every** place above every simulation prime, and
$$
 R_{ij}\equiv R_{*j}\pmod{\ell_i^{b_s}O_{F,w}}\quad(w\mid\ell_i).
$$
No invertibility modulo simulation primes is asserted or needed.
2. With the joint row height
$$
 h_{\rm row}(\mathcal M)=\sum_{w\mid\infty} n_w\log^+\max_{A\in\mathcal M}\|A\|_{\infty,\mathrm{rows}}
       +\sum_{w\nmid\infty}n_w\log^+\max_{A\in\mathcal M}\|A\|_w ,
$$
where $n_w$ are the usual normalized local-degree weights, the following bounds hold:
$$
 \begin{split}
 \sum_j h_{\rm row}(R_{*j})
 &\ll T e^{C B}\big(K(1+l_0)^2+L_b\big)+C' T e^{C_8B}H/k,\\
 \sum_j h_{\rm row}(\{R_{ij}:i\ne *\})
 &\ll T e^{C B}\big(K(1+l_0)^2+L_b\big)+C' T X e^{-369X}H,       \tag{U5}
 \end{split}
$$
where $L_b$ is the grid scale at least $e^{-300X}H$ defined in §6. The constants $C,C'$ are fixed. In particular these two sums are at most $\zeta TH/4$ and $e^{-200X}TH$, respectively.
3. For each fixed arithmetic instance, there is a finite constant $C_{\rm inst}$, independent of $T$ and the certificate prime, such that $\log D\le C_{\rm inst}(1+\log(2T))$. In the geometric application $r$, the common row dimension of the probes, also satisfies such a bound. Thus one may impose
$$
 \log(rD)\le e^{-500X}TH.                                       \tag{U6}
$$
This is a permitted **lower** requirement on $T$, not an upper restriction. In particular no assertion such as $\log D\le H$ is needed.
4. At all sufficiently large certificate primes $p$ split completely in $F$, let $\mathcal V$ be the packet space, with dimension $d_{\mathcal V}$, packet dimension $b_{\rm pkt}>0$, common projection $\pi:\mathcal V\to\mathbf F_p^{b_{\rm pkt}}$, and $d_{\mathcal V}/b_{\rm pkt}\le C_{\rm dim}$. Define the block sections $\mathbf F^-,\mathbf F^+_{ij}$ by the evaluated input symbols and by the evaluated output symbols left-translated by $\iota(y_{ij})$. Then
$$
 \begin{split}
 \Delta_{ij}&=(R_{ij}\otimes I_{\mathcal V})\mathbf F^-
              -\mathbf F^+_{ij}(R_{ij}\otimes I_{b_{\rm pkt}})
              =E_{ij}+E'_{ij},\\
 \operatorname{codim}\bigcap_i\ker E_{ij}&\le e^{-\lambda B}D b_{\rm pkt},\qquad
 \operatorname{rank}E'_{ij}\le e^{-\kappa B}D b_{\rm pkt}.         \tag{U7}
 \end{split}
$$
These are simultaneous estimates for the entire stack of labels, not just individual ranks. All spaces and matrices here are over the residue field and all omitted bad certificate primes form a finite set for each fixed instance.
5. Suppose the geometric certificate is a $D_{\rm col}\times r$ matrix $G_{\rm cert}$ of scalar Witt polynomials of weighted degree at most $C_*Tp^{s-1}$. It gives the identity on the target probe $S_1$ and zero on all helper probes $D_i$, at the respective centers, through weight $\rho Tp^{s-1}$. Then for every output symbol tuple there is the **same decoder** on $\mathcal V^{\otimes n}\otimes\mathbf F_p^r$ for all labels, recovering $\pi^{\otimes n}(v)\otimes x$ from $v\otimes S_1x$ on the target and killing $v\otimes D_i x$ at every helper, whenever all but at most $\beta n$ factors lie in the prescribed output packets. No scalar multiplier from the field interpolation appears in its final central readout.

Part 5 is conditional only on the stated packet/polarization inputs and certificate identities. Part 1–4 use the elementary-line input, not the global adelic inequality. The hypotheses permit $F,H,u$ to vary in any sequence with $H/\Xi\to\infty$. The threshold $H\ge\Xi$ can be obtained by increasing the fixed $C_5,u_0$, since all margins below are exponential; alternatively it suffices to read all such inequalities eventually along that sequence.

The geometric witness construction of §8 supplies the data of this lemma on the hypotheses of IR53 §§1, 4–7, uniformly in $u,d$. In particular it establishes the probe ranks and saving, the required simulations, and the common exceptional set. In combination with the conditional activated-error argument of IR77 §5, this proves the required uniform comparison at the cost of (U2).

## 2. Field presentation and the improved common multiplier (R77-A)

Use the short-integral-basis construction of [IR52 §2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/54-field-interpolation.md). For completeness, with Euclidean length the product of successive minima divided by $\sqrt d$ in each factor is at most $e^{d\delta/2}$ (Minkowski's second theorem and the inscribed coordinate cube); each minimum is at least $\sqrt d$ by the norm. More than half the dimension is spanned by integers of length $\le\sqrt d e^\delta$. Products of pairs span $F$, since otherwise a nonzero rational functional on $F$ would make this subspace totally isotropic for the nondegenerate pairing $(x,y)\mapsto b(xy)$. Select $d$ such products of house $\le d e^{2\delta}$.

Take $u$ linear combinations of that basis. The determinant for the $d$ monomials encoding $0,\ldots,d-1$ in base $v+1$ at the conjugate points is a nonzero polynomial in their coefficients: over $\mathbf C$ the embedding matrix allows prescribing values independently, and a Vandermonde choice gives full rank. Its degree in each coefficient is at most $dv$. Evaluation on the integer grid $0,\ldots,dv$ therefore supplies a tuple $\xi$ whose monomials of separate degrees $\le v$ span $F$, with $h_\square(\xi)\ll E$.

Let $N=(2v+2)^u$ be the size of the relation rectangle with separate bounds $2v+1$. Its monomials have log houses at most $L_{\rm ev}\ll uvE$, and $\log N\ll u+R$. In Minkowski coordinates the evaluation map $\mathbf R^N\to\mathbf R^d$ is onto. Its integral kernel lattice has successive minima in the central cube section with product at most $(\sqrt2 N e^{L_{\rm ev}})^d$, by the covolume and central-section argument of [IR52 §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/54-field-interpolation.md): project the cube onto its image, use the maximal central section (Brunn–Minkowski), then Minkowski's second theorem. The image is a full sublattice of $O_F$, whose covolume is at least one, so this estimate has no hidden exponential in $N$. All minima are at least one. Thus relations of coefficient norm at most $\sqrt2 N e^{L_{\rm ev}}$ span a space of codimension less than $2d$ in the coefficient space. If their gradients at $\xi$ failed to span $F^u$, an annihilating direction and its conjugates would give $2d$ independent evaluation and directional derivative constraints. To see independence use the squares of the cardinal polynomials in the original rectangle, and multiply by a linear form vanishing at the chosen point and of derivative one there. Both fit in the enlarged rectangle. Contradiction.

Choose $u$ relations with independent gradients and form their divided-difference matrix, telescoping the variables one by one as in IR52 §4. Its determinant $B(X,Y)$ equals the nonzero Jacobian $\tau$ at $(\xi,\xi)$ and vanishes on distinct conjugate pairs. Define $C(y)=\operatorname{Tr}_{F/\mathbf Q}(yB(X,\xi))$ coefficientwise. For integral $y$ this is integral, additive, of separate degrees $\le u(2v+1)$, and $\phi(C(y))=\tau y$. Neither a ring section nor an integral power basis is being asserted.

For each relation the logarithmic coefficient bound is $O(uvE+u+R)$. For a divided difference, coefficient-sum conversion, taking a difference quotient and evaluating $Y=\xi$ add $O(\log N+\log(2v+1)+uvE)$. The determinant takes $u$ such factors and contributes $\log(u!)$; the trace adds $\log d$. All these terms are $O((1+u)^2v E)$. Evaluation on polynomials of separate degrees $\le sm$ adds at most $su m h_\square(\xi)+u\log(1+sm)$, of the same order. With $K$ as in (U2), we have the improved IR77 (Q5):
$$
 h_\square(\tau)\le K,\quad
 \log^+|C(y)|_c\le h_\square(y)+K,\quad
 h_\square(\phi(P))\le\log^+|P|_c+K\quad(\deg_i P\le sm).          \tag{U8}
$$

The same short integral basis gives a covering radius $C_F\le\exp(O(E))$ for the integer lattice in the house norm (round in that basis). In particular:

* modulo $a O_F$, $a$ a positive rational integer, each residue has an integral representative of house at most $a C_F$;
* the fraction of a house ball of radius $S$ of lattice points within a relative outer strip $\epsilon$ is at most $O(d(\epsilon+C_F/S))$, or the trivial bound one. Indeed compare the volumes of balls of radii $S+C_F,(1-\epsilon)S-C_F,S-C_F$ using the rounded-basis fundamental cells of the short-basis sublattice and counting each of its cosets in $O_F$ separately. Enlarging $C_F$ by a fixed factor if necessary bounds the radius of those cells. The real dimension is $d$;
* an integer of house $\le b^w$, with integer $b\ge2$, is $\sum_{j=0}^{w-1}b^j c_j$ with $|c_j|_\square\ll b C_F$, by successive division using those representatives; the last quotient has the same bound.

These estimates concern the entire order and are uniform even when $\delta$ is large. In particular no estimate on a regulator is used.

## 3. Packet transport, denominators, and a common indexed refinement

For a fixed certificate prime write $P=p^{s-1}$. The external normal-form input gives a space $\mathcal V$ dual to polynomials of Carnot degree at most $L_0qP$ in normal-form slots (slot $a$ on step $w$ has Carnot weight $wp^a$ and increment weight $p^a$). At a mask $g$ use the span of increment coefficient functionals through weight $a_0qP$. The common projection $\pi$ tests the low-weight normal-form monomials; it restricts to an isomorphism on each packet with inverse section $F_g$. Its dimension $b_{\rm pkt}$ is independent of $g$. The dimension ratios, including the enlarged aperture, satisfy
$$
 \frac{d_{\mathcal V}}{b_{\rm pkt}}\le C_{\rm dim},\qquad
 \frac{b(a_0+\sigma)}{b_{\rm pkt}}\le
   \left(1+\frac{\sigma+W_0/q}{a_0}\right)^{W_0}.
$$
We use $q\sigma\ge 2W_0+2$ and $\sigma\le\min(1/4,a_0/(2W_0))$. In the elementary direction $g e_a(t)$ the packet depends only on the base of $t$. The line input gives a vector polynomial of degree $\le L_0q$ passing through any prescribed vector of the packet at any base, with its Taylor coefficients of order $h$ in the packet enlarged by $(h+1)/q$. These properties, together with left equivariance of the packet spaces, are the precise residue hypotheses used below.

**Hermite block.** For an aperture $\sigma$ fixed independently of $T$, use
$$
 \nu=\lfloor\sigma q\rfloor,\qquad M=\lceil 3L_0/\sigma^2\rceil .
$$
Here $M$ denotes the **node count**, not a packet dimension. Sample Taylor coefficients of orders $0,\ldots,\nu-1$ at $0,\ldots,M-1$ on polynomials of degree less than $M\nu$. Let $\Phi$ be the sampling matrix and $R_t=\Phi\,\mathrm{trans}_t\,\Phi^{-1}$. Its entries are polynomials in $t$ of degree $\le M\nu-1$, with common denominator dividing $(M!)^{2\nu}$. This follows from the cardinal polynomials obtained by multiplying
$$
 \prod_{i\ne j}\left(\frac{Z-i}{j-i}\right)^\nu
$$
by the truncated reciprocal correction at node $j$. The first denominator is cleared by $(M!)^\nu$; at order $a<\nu$ the truncated inverse factors have denominators dividing $(M!)^a$. This proves the claimed common denominator including every coefficient of $R_Z$ before specializing $Z$.

Reserve $\lceil L_0q/\nu\rceil$ of the nodes. Multiply the vector polynomials of the elementary-line input by scalar Hermite polynomials supported on the remaining nodes. As in the triangular Taylor argument in [W] Lemma 7.3, the input columns are independent and their outputs under $R_t\otimes I$ lie in the enlarged packets: the order $\nu-1$ samples use aperture at most $a_0+\sigma$. Returning to the original apertures loses at most $M\nu(b(a_0+\sigma)-b_{\rm pkt})$ dimensions on each side. Consequently the normalized leakage (rank of the packet discrepancy divided by the input dimension $D b_{\rm pkt}$) is
$$
 \frac{\lceil L_0q/\nu\rceil}{M}
    +2\frac{b(a_0+\sigma)-b_{\rm pkt}}{b_{\rm pkt}}\ll \sigma.     \tag{U9}
$$
This proof allows our slightly larger, $T$-independent $M$, since $\nu\ge\sigma q/2$ and $M\ge L_0q/(\sigma\nu)$. No particular equality in the formula for the node count is required. The height of the block, or its inverse, uniformly over integral shifts of log house at most $L$, is
$$
 h_{\rm row}\ll (q/\sigma)(1+L+\log(2+M)).                       \tag{U10}
$$
Indeed the coefficient sums of the cardinal polynomials are at most $\exp(O(M\nu\log(2+M)))$ by the binomial formula; substitution $Z=j+t+U$ adds at most $(M\nu)\log(2+M+|t|_\square)$ to the logarithm; row sums add $\log(M\nu)$. The common rational denominator handles all finite places simultaneously. With the normalized local weights, this proves the bound over any $F$, and for the maximum over an entire block diagonal layer.

For a move with shift $a\,c$ and offsets $j c$, where $a\in O_F$ and $c\in O_F$, use $R_a$. The line proof is unchanged by scaling the base variable by the reduction of $c$; if that reduction is zero, every packet on the line is identical, and the leakage is zero. In formal masks one can therefore use monomial offsets for a monomial move with an integer coefficient. In a ring-changing step with integral shift $t$, offsets $\tau j$ and nonzero $\tau$, use instead
$$
 A_t=\tau^{M\nu-1}R_{t/\tau}.                                   \tag{U11}
$$
This is polynomial in $t,\tau$ with only the common rational factorial denominator. It has height bounded by (U10) with $L$ enlarged by $h_\square(\tau)$; no bound on the inverse house of $\tau$ is needed. The reverse block is the same scalar multiple of $R_{-t/\tau}$; their product is a nonzero scalar times the identity. At good certificate primes it is legitimate to compute normalized ranks after division by this scalar. At simulation primes we do **not** divide by it. This distinction removes any unit hypothesis on $\tau$ at those primes.

**Common-list principle.** We record the exact indexing construction used at every stage. A finite list has its indexed empirical law, possibly with repeated masks. Repeating every index the same number of times, or permuting indices, does not alter its empirical law. For a path step from a uniform list $\mathscr A$ to a uniform list $\mathscr B$, work on the product indices of the two lists and $M\nu$ copies for each move. Start by repeating the first list, use a padded word of elementary moves for the independent second mask, and finish by matching to repetitions of the second list. For a single move insert/remove the node offsets by conditional partial bijections, completed arbitrarily to permutations on the boundary. Since the matched parts are injective between finite sets of equal size, the completion exists. Unmatched fractions bound leakage. One may alternatively use a common product of the node multiplicities of all the moves, holding the unused factors fixed. All these operations are uniform repetitions or permutations. The resulting endpoints are equal-fiber lists over their respective formal symbols, **before** evaluating the symbols. Equal laws are identified by an exact permutation on repeated symbolic indices; coincident evaluated values do not require identifying distinct symbols.

For a finite family of paths and layers, first fix a common schedule of stages, node counts, words padded by zero shifts, and auxiliary factors for all labels and channels. The words are carried out block diagonally: the number of distinct blocks is irrelevant to the height of a layer. Each stage length is a product of finitely many prescribed box cardinalities and factors $M\nu$; after the data other than $T$ are fixed these cardinalities and the number of stages are fixed, while each $\nu=O(T)$. Take one common length divisible by every stage length and by the two alphabet sizes, for example their product. Repeat every layer to that length. At interfaces identify equal-fiber lists by a fixed bijection respecting the **symbolic** labels. Fix all common bijections once. In particular the entire initial transport is a single matrix $P_0$, with its actual ordering fixed for every label and channel. For translated common paths keep the underlying index order, attach the central translation to the evaluated masks only, and use the same matrices. For the simulation paths the common skeleton indices and all their permutation matrices are fixed at the target, and then used at every helper; the only additional layers are the explicitly padded repairs of §6.5. The common length includes their node factors at the target as well, even when the target repair is the identity. This guarantees congruence in the **same matrix coordinates**, not merely after label-dependent conjugacies. It also proves $\log D\le C_{\rm inst}(1+\log(2T))$. No multiplication over individual blocks, whose number might grow with $T$, is necessary.

For clarity, normalized leakage is the codimension of the intersection of the transported direct sum of input packets with the direct sum of output packets, divided by $D b_{\rm pkt}$; the common $\pi$ supplies unique output coordinates. It is unchanged by inverse transport, repetition, invertible scalar multiplication or simultaneous left translation, by the intersection interpretation and equivariance of the spaces. For composition,
$$
 \Delta_{z,x}(SR)=(S\otimes I_{\mathcal V})\Delta_{y,x}(R)
                       +\Delta_{z,y}(S)(R\otimes I_{b_{\rm pkt}}).
                                                                    \tag{U12}
$$
Thus the losses are subadditive. Row height is also subadditive for products; repetitions and permutations do not change it. These observations justify all refinements and summations below.

## 4. Formal masks: one-step estimates with variable count

Write $e_i(P)$ for an elementary move with a formal polynomial parameter. For steps of coefficient scale $L\mapsto r_0 L$, take the two independent masks $g,h$ of the old and new laws and move $g$ to $gh$. A word for $h$ is obtained by inserting its entries in decreasing row order (no cross terms) and using nested commutators along consecutive simple roots. A step-$w$ product of $w$ factors is realized by a word of length bounded in $s$; a sum of products is realized by multiplying such words at the given entry. Split the coefficient of a monomial into $w$ signed base-$\lceil e^{r_0L}\rceil$ digits (with a final quotient); distributing powers of this integer among the other $w-1$ factors bounds every elementary coefficient by $2e^{r_0L}$.

We require three forms of formal profiles.

* The outside-to-full step takes total degree $\le w-1$ to $\le w$. Split each target monomial into $w$ factors of degree at most one. The word length and number of coefficients are $O((1+u)^{C_s})$.
* In a balanced simple-root profile, give each root $j$ allowance $a_j\ge1$, all differing by at most one. At the interval $I$ of length $w$, allow total degree $\le\sum_{j\in I}a_j$ and every individual degree $\le wM_0$. Increase one allowance by one, keeping balance. In a target monomial group the occurrences of each variable consecutively, then distribute the full string cyclically among the roots of $I$ ordered by decreasing new allowance. The total counts differ by at most one and do not exceed the allowances. The count of any one variable at a root is $\le M_0$ because its total multiplicity is $\le wM_0$. There are at most $(sM_0+1)^u$ allowed monomials. Thus the padded word length is $\exp(O_s(u))$, even as the total allowances grow.
* In the rectangular step, separate degree bounds are $wM'$ in the new profile and $wM$ in the old, with $M'\le r_0M$. Divide the exponents in each variable into $w$ blocks starting at multiples of $M'$, with the final endpoint in the last block. Group coefficients by these blocks and their $w$ scalar digits. Factor the offsets of the blocks and the scalar base powers among $w-1$ factors and put the remaining polynomial into the last factor. This is the construction of [IR54 §4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/56-polynomial-masks.md). It uses at most $w^{u+1}$ products per entry; thus the word length is $\exp(O_s(u))$, **not** a power of the total monomial count with exponent depending on the degree. Each elementary parameter has separate degree at most $M'$ and bounded coefficient norm as above.

For an elementary move at prefix $P$ of a word, the offsets are inserted by right translation of the original mask by $P e_a(j)P^{-1}$ (ordinary integer offsets), or by $P e_a(jX_b)P^{-1}$ in the fixed full-degree monomial expansion. The same matching works at the start and end because the offset and the move commute. Every path term in a step-$w$ entry of a unitriangular product uses each root of that interval at most once. The statement also holds for the inverse prefix, written as the inverse elementary moves in reverse order. Thus an ordinary scalar offset conjugate uses parameters only from the roots other than its occupied root.

In the first profile its total degree is at most $w-1$. For the second, on any translation subinterval $I'$ containing the offset root $a$,
$$
 \sum_{j\in I'}a'_j-a'_a\le\sum_{j\in I'}a_j
$$
since the increase is at most one and $a'_a\ge1$. In a multiplication by the old mask add the old bound on the disjoint prefix. All the old total-degree bounds are preserved, and all separate caps are preserved by path length. For the rectangular step, $(w-1)M'\le w M$ (use $w\le s$); for a product with an old step, apply this on the translation subinterval. This proves that insertion and removal really use partial permutations of the **old formal coefficient box**. Final left multiplication by the old mask, conditioned on it, preserves the new degree profile, since the profiles are additive on adjacent intervals and the old allowances do not exceed the new ones. The fixed full-degree expansions use elementary monomial parameters of degree at most one; monomial offsets restore the full step-$w$ degree bound and require only an integer translation matrix. Scaling by the evaluated monomial is allowed by §3.

For the boundary and height estimates, put $A_m=(1+sm)^u$. An entry of a prefix or its inverse has at most $(2N_{\rm word})^w$ path products if the word has length $N_{\rm word}$; each coefficient of a product is bounded by the product of its coefficient norms times at most $A_m^{O_s(1)}$. Thus the relative displacement of a coefficient at step $w$, after inserting a node offset, is bounded by
$$
 M\exp\big(O_s(u\log(2m)) - 3L/4\big).                           \tag{U13}
$$
Indeed its terms use at most $j-1$ destination first-step parameters in a translation subinterval of length $j$, and an old positive entry of step $w-j$ or the constant diagonal entry. The exponent in the product is at most $(w-j)L+(j-1)r_0 L$, at least $3L/4$ below $wL$. The same estimate applies to monomial offsets in the initial full-degree profile. For final left matching at least one old positive step occurs, giving relative loss with exponent $-(r_0-1)L$ after the same convolution factors. A coefficient translation is injective; summing the boundary strips over all old coefficients bounds the mismatch probability. The factor $A_m^{O_s(1)}$ and the word count absorb all such sums. For the first outside/full and fixed full-degree steps replace $u\log(2m)$ in this estimate by $O_s(\log(2+u))$, since only degrees $\le s$ occur, regardless of the eventual rectangle.

Combining with (U9)–(U10) proves the step estimates used in IR77. For the small profiles the leakage is
$$
 O_s((1+u)^{C_s})\{\sigma+(1+M)e^{-c_s L}\},                    \tag{U14}
$$
and height is at most
$$
 O_s((1+u)^{C_s})\frac q\sigma
       (L+E+\log(2+1/\sigma)).                                  \tag{U15}
$$
Here $c_s>0$ is fixed. The $E$ term can be omitted for fixed full-degree coefficient expansions with the scaled monomial offsets. It is retained for the first outside/full transitions. In the later growing profiles the interpolation term has coefficient $\exp(O_s(1+u))$, while the boundary term is
$$
 (1+M)\exp(O_s(u\log(2m))-c_sL).
$$
The height then is $\exp(O_s(1+u))(q/\sigma)(L+K+\log(2+M))$ by (U8). These bounds are for the complete padded move layer and joint row heights, not sums over all choices of masks.

## 5. From the exterior masks to the full ring

**Common first path.** At $L_-$ take the first outside/full transition to $r_0 L_-$, increase coefficients at full degrees on the grid to $r_0L_+$, and reverse the first transition at $L_+$. Use $\sigma=e^{-c_2L_-}$ at all these steps and choose $c_2$ smaller than $c_s/8$. There are $O_s(1+\log(2V_0))$ steps. By (U14) the total loss is $\le e^{-c_1 L_-}=e^{-\lambda B}$, since $L_-=D_0V_0$ dominates every fixed multiple of $\log(2+u)$. Its height by (U15) is $\ll q E e^{O(B)}$, since both $L_+$ and $-\log\sigma$ are $O(B)$. Construct and order this path **once** as $P_0$ by §3.

**Common enlargement after $P_0$.** At $L_+$ take the outside/full transition and increase full-degree coefficients to the first grid point $L_*$ at least $C_6 K$, chosen so $L_*\ge r_0 L_+$. For the first transition use $e^{-c_2L_+}$. For subsequent steps use
$$
 \sigma_L=e^{-c_2L}+e^{-c_2L_+}\sqrt{L/L_*}.                      \tag{U16}
$$
The node count is $\ll e^{2c_2L}$; summing both the strip exponentials and the square roots geometrically in (U14) bounds leakage by $e^{-(\kappa+6)B}$ after choosing $C_2$ large. Heights are $\ll q K e^{O(B)}$: the single unscaled transition pays the $E$ term, and all following fixed-degree steps use monomial offsets, removing that term. In particular
$\sum_L L/\sigma_L\ll e^{c_2L_+}L_*$.
This last distinction is required to avoid an extra $\log E$ multiplying $E$ for arbitrarily large root discriminant.

Now increase balanced allowances from $1$ to $uM_0$ in rounds, one root at a time, keeping the cap $wM_0$. They end at the full rectangular profile with first-step separate bound $M_0$, since the total bounds are redundant. Increase the rectangular bounds from $M_0$ to $m$ by replacing $M$ by $\min(m,\lfloor r_0 M\rfloor)$; this increases by a factor bounded below by $1+1/(16s)$ when not at the endpoint, since $M\ge32s$. For each degree change go from $L_*$ to $r_0 L_*$, then reverse a same-profile coefficient expansion to return to $L_*$. There are at most $l_0$ steps including returns and the coming ring change (enlarge the fixed $C_l$ if necessary). Choose
$$
 \sigma=e^{-C_7B}/(1+l_0).
$$
Their interpolation losses sum to at most $e^{-(\kappa+6)B}$ because the padded word count is $\exp(O_s(u))$. The sum of boundary costs is at most
$$
 l_0(1+M)\exp(O_s(u\log(2m))-c_s L_*).
$$
Here $\log M=O_s(C_7B+\log(2+l_0))$, and $K$ dominates $u\log(2m),E,B,\log(2+l_0)$. Choose $C_6$ after $C_7,C_8$ so this cost is also $\le e^{-(\kappa+6)B}$. The total height is $\ll qK(1+l_0)^2 e^{O(B)}$. In contrast to (U16), the count $l_0$ depends on $d,u$ but not on the root discriminant.

**The ring change.** The destination law is the uniform full-ring box $G(O_F)$ at $L_A=r_0L_*$, with step-$w$ houses bounded by $e^{wL_A}$. The word from §2's digit decomposition has length bounded in $s$, with first-step log houses at most $L_A+O(E)$. For each integral shift $t$ and prefix $P\in G(O_F)$ use offsets $\tau j$ and (U11). In the *formal* old mask box translate by the polynomial matrix $1+(C(jPE_{a,a+1}P^{-1}))_{\mathrm{strict\ upper}}$, applying the additive $C$ to its strictly upper entries. This matrix evaluates to $P e_a(\tau j)P^{-1}$, exactly. Its entries have separate degree at most $m$, and a step-$w$ entry has log coefficient norm at most
$$
 (w-1)L_A+O_s(E+K+\log(2+M)).
$$
The path expansion proves the factor $w-1$; (U8) then gives the coefficient bound. Multiplication by the old rectangular mask preserves its degree profile because the added entry occupies a positive step. The formal translation is injective, being a right multiplication by an invertible unitriangular polynomial matrix. Thus the same node matching at both ends is valid, including if different symbols have equal evaluated values. The relative boundary loss is bounded by
$$
 \exp(-3L_*/4+O_s(E+K+\log(2+M)+u\log(2m))).
$$
At the final matching condition on the evaluated old mask: its step-$w$ log house is $\le wL_*+K$, so left multiplication displaces the destination by a relative amount at most $\exp(O_s(K)-(r_0-1)L_*)$. Apply the house-ball strip bound, costing a factor $O_s(d)$ and the covering-radius term. Our choice of $C_6$ absorbs all of these as well as $\log d$. The ring change has loss $\le e^{-(\kappa+6)B}$ and height within the bound for the later degree steps.

Collecting these common paths after $P_0$, each forward or reverse traversal costs
$$
 \mathrm{height}\ll q K(1+l_0)^2 e^{O(B)},\qquad
 \mathrm{leakage}\ll e^{-(\kappa+6)B}.                           \tag{U17}
$$
The matrices of the reverse common paths use actual inverses for ordinary blocks and the cleared reverse (U11) for ring-changing blocks. Their scalar multiples are common at all labels. In particular they are integral at simulation primes even when $\tau$ is not a unit. We translate the **evaluated** masks on this reverse path by the desired central element in $G(O_F)$. There is no need to represent that element by a polynomial or to use $C(y)$ as the eventual center. Hence the final decoder uses the original $y_{ij}$, with scalar one.

## 6. Large scales, simultaneous congruences and quantitative bounds

Write $\mu_L$ for the uniform full-ring box at scale $L$. We first record the uniform margin from (U2). By $\log v\le\log 2+R/u$, one has $l_0\ll1+u+R$, $u\log(2m)\ll K$, and
$$
 K(1+l_0)^2\le C E v(1+u)^8(1+R)^3 e^{O(B)} .
$$
The harmless $B$-term in $K$ is absorbed by $e^{O(B)}$. Since $X=nB\ge B$, increasing $C_5$ gives, uniformly under $H\ge\Xi$,
$$
 K(1+l_0)^2e^{CB}\le H e^{-600X}
                                                                    \tag{U18}
$$
for every one of the finitely many fixed $C$'s used in the construction. It also gives $E,\log d,\log(2+H),\log(2+l_0),\log k=O(H e^{-600X})$. For $\log H$ use monotonicity of $\log H/H$ for large $H$. These are convenient slack bounds, not new hypotheses on the discriminant. We may choose $T$ after these data with $q\sigma\ge2W_0+2$ for **every** aperture occurring; the number of apertures is finite at that stage.

### 6.1 Ordinary paths in the full ring

The box expansions use the bounded word of §2, now entirely in $O_F$. For a chain from $L_A$ or a later point to $L_f$, on each step from $L$ to $r_0L$ set
$$
 \sigma_L=e^{-c_2L}+e^{-C_8 B}\sqrt{L/L_f}+\eta,\qquad
 \eta=\begin{cases} e^{-X}&\text{on the skeleton or its reverse},\\
                     0&\text{otherwise}.
       \end{cases}                                               \tag{U19}
$$
The node count is $O_s(\sigma_L^{-2})$; its logarithm is $O(B+\log(2+l_0)+\log(2+H))$ on all paths. Indeed the square-root terms in (U16), (U19) give inverse apertures at most a fixed exponential in $B$ times $\sqrt{O(H)}$; the other apertures were fixed in §§5–6.5. On the skeleton and repairs the lower bound $e^{-X}$ gives $\log(2+M)=O_s(1+X)$. All counts $M$ are smaller than every simulation prime: $e^{-400X}H$ dominates the logarithmic node bounds by (U18). All denominators involving factorials are therefore units at every simulation place. Certificate primes may additionally omit the finitely many primes of $\tau$ and of any determinants.

The house of an elementary shift is $\le\exp(r_0L+O(E))$. The relative displacement at step $w$ under a conjugated offset, and the final matching displacement, have bounds
$$
 O_s\!\left(M e^{-3L/4+O(E)}\right),\qquad O_s(e^{-(r_0-1)L}).
$$
Use the house-ball strip bound of §2, including $d C_F/e^L$, so that the sum of all strip errors along any geometric chain is $\ll e^{-cL_A+O(E+\log d)}$ for a fixed $c>0$. The choice $L_A\ge C_6 K$ makes it smaller than $e^{-(\kappa+6)B}$. The first two aperture terms sum geometrically, bounded by $O_s(e^{-c_2L_A}+e^{-C_8B})$. For paths with $\eta=e^{-X}$ the number of stages is $O_s(X)$, since the ratio of terminal and skeleton scales below is at most $e^{500X}$. Their extra loss is $O_s(Xe^{-X})$. At the same time (U10), using the reciprocal square-root bound and $\log M\ll L$ in the full-ring expansion, gives height $\ll q e^{C_8 B}L_f$ per geometric chain. The constant multiplying this term is independent of $u,B$; this is important for the choice of $k$.

### 6.2 Skeleton and buffer

On the grid from $L_A$, let $L_{\rm sk},L_b,L_{\rm end}$ be the first grid points at least
$$
 e^{-388X}H,\quad e^{-300X}H,\quad 10H/k
$$
respectively. They exceed $L_A$ by (U18), satisfy $L_{\rm sk}\le L_b/2<L_{\rm end}$, and are each at most $r_0$ times the stated bound. The skeleton at the target expands $\mu_{L_{\rm sk}}$ to $\mu_{L_{\rm end}}$, matches to the central translate by $\iota(y_{*j})$, then reverses the expansion with all masks translated. The central translation relative to the width of the step-$s$ entry is at most $\exp(3H/k-sL_{\rm end})$. The full-ring strip estimate makes its mismatch at most $\exp(-cH/k)$ after enlarging constants using (U18). Freeze this entire indexed skeleton for each channel before treating helpers.

Take $\omega$ to be the law of $hg$ with $h\sim\mu_{L_b},g\sim\mu_{L_{\rm sk}}$ independent. Follow the route
$$
 \mu_{L_A}\longrightarrow\mu_{L_b}\longrightarrow\omega
 \longrightarrow\iota(y_{ij})\omega
 \longrightarrow\iota(y_{ij})\mu_{L_b}
 \longrightarrow\iota(y_{ij})\mu_{L_A}.
                                                                    \tag{U20}
$$
The first and last ordinary expansions are common. The two buffer matchings are partial translations with displacement relative to the width $\ll e^{-L_b/2}$ since $L_{\rm sk}\le L_b/2$; using the strip estimate their losses are $\ll d\exp(O(E)-L_b/2)$. The middle target path is the frozen skeleton repeated in every buffer coordinate, with left translation by $h$. Centrality ensures that the translated output has the prescribed law. Fix the two common buffer permutations on underlying indices, suppressing the output central translation. We will change only this middle path at each helper.

### 6.3 Taylor correction of a skeleton block

Let $\ell=\ell_i$. At a helper, replace the starting mask above the diagonal and shift $t_0$ of every skeleton block by representatives modulo $\ell^s O_F$. They have log house $\le s\log\ell+O(E)$. Reverse ordinary blocks are regarded as forward blocks of negative shift based at their output masks. The endpoints of all new blocks agree with the old endpoints modulo $\ell^s O_F$, including their ordinary node offsets. The prescribed end lists are the original input and the actual helper center translate at the output, congruent to their target counterparts by hypothesis.

For the replacement shift $t$, choose integral representatives $c_a$ of $(t_0-t)^a\bmod\ell^{b_s}O_F$ with log house at most $b_s\log\ell+O(E)$ for $0<a<b_s$; take $c_0=1$. Use
$$
 \widetilde R_t=\sum_{0\le a<b_s} c_a[Z^a]R_{t+Z}.              \tag{U21}
$$
This is integral at all simulation primes by the factorial bound, and congruent to $R_{t_0}$ modulo $\ell^{b_s}$, since $t_0-t$ is divisible by $\ell$. In monomial coordinates it is unitriangular: the constant summand is translation, higher Taylor coefficients lower polynomial degree, and $c_0=1$. Hence it is invertible over $F$.

Here is the leakage estimate, retaining the entire matrix. For the row of order $h$ at a node $j$, the coefficient $[Z^a]$ of $R_{t+Z}$ equals $\binom{h+a}{a}$ times the row of order $h+a$ of $R_t$ when $h+a<\nu$. It follows by sampling $[U^hZ^a]f(j+t+U+Z)$. The copies at a node have identical output packets, so the same row identity holds in the discrepancy. All but the last $b_s$ rows per node of the corrected discrepancy lie in the old row span. The additional leakage is at most $C_{\rm dim} b_s/\nu\le e^{-8X}$: $\sigma\ge e^{-X}$, $q\ge T/(2\gamma n)$, and $4C_{\rm dim}\gamma n e^{-9X}\le e^{-8X}$ for the fixed choice of large $u_0$. This argument uses no assumption about the arithmetic relation between different helpers.

The joint row height per corrected layer is at most
$$
 O_s\big((q/\sigma)(1+\log(2+M)+h_\square(t))
                        +E+b_s\log\ell_{\max}\big).
                                                                    \tag{U22}
$$
Indeed the polynomial coefficient bounds from §3 hold before evaluating the shift and Taylor variable. Taking the maximum over the replacement coefficients multiplies the coefficient-sum bound by $\exp(E\,O(1)+b_s\log\ell_{\max})$, once, not once for each derivative. The denominator remains common for the whole layer. Thus no sum of the separately measured heights of the helpers is introduced.

### 6.4 Which permutation edges require repair

Keep the target skeleton's permutations, as matrices on its actual index sets. On an edge whose original target masks agreed, the two replacement masks, call them $a,b$, agree modulo $\ell^s O_F$, because the adjacent blocks and the prescribed endpoints do. On an originally unmatched edge keep the original permutation with its original leakage; no congruence of its masks is required. All unbuffered replacement masks, shifts and intermediate words in the following repairs have log house at most $e^{-370X}H$. Indeed starting and ending scales are $\ll e^{-388X}H$, the helper central shifts have bound (U4), representatives cost $O_s(\log\ell+E)$, node logs are $O_s(X+1)$, and inversion and multiplication in $G$ have bounded degree in the entries. These bounds, and (U18), leave the indicated exponential margin; the very large **target** masks at the internal skeleton nodes have been replaced, not charged to the helper's height.

### 6.5 Repairs in the buffer, including the congruence on unmatched copies

For each originally matched permutation edge work in the buffer $h\sim\mu_{L_b}$. The relative element $a^{-1}b$ has all entries above the diagonal divisible by $\ell^s$. Write an entry of step $w$ as $w-1$ factors $\ell$ and the quotient by $\ell^{w-1}$; all factors are integral and divisible by $\ell$ since $w\le s$. Inserting the entries in decreasing row order and using nested commutators gives a word of bounded length in $s$ of simple-root shifts divisible by $\ell$. It takes the unbuffered mask $a$ to $b$, with the size bound of §6.4.

Use aperture $e^{-X}$ for these shifts and the correction (U21) with $t_0=0$. For a move at intermediate mask $a'$, insert the ordinary node offset $j$ by matching
$$
 h'=h\,a'e_c(j)(a')^{-1}
$$
inside the buffer box, conditioned on the original edge and node. Its translating entries have log house $\ll e^{-370X}H+O_s(X)$, much less than $L_b/2$. The strip estimate bounds the unmatched fraction by $O_s(d\exp(O(E)-L_b/2))$. Complete the partial matching arbitrarily to a permutation $\Pi$; use its **exact inverse** to remove the offset on the entire list, not just on the matched portion. The corrected block is congruent to $I$ modulo $\ell^{b_s}$, so $\Pi^{-1}\widetilde R_t\Pi\equiv I$ on the entire block, including all unmatched indices. Leakage costs twice the mismatch plus (U9) and the $e^{-8X}$ correction. This proves both properties simultaneously.

Execute the original permutation first and the parallel repairs on its matched edges. On its originally unmatched edges use identity repair blocks (retaining their old loss); pad every word to the same fixed length. At the target all repairs are identity blocks on the same auxiliary index factors. Thus in the common coordinates of §3 each repaired permutation layer is congruent to the original target permutation, not just a map between congruent laws. Use the same node counts and multiplicities for all parallel repairs. The factor $M\nu$ for a parallel repair layer is included once in the common refinement. There are $O_s(X)$ skeleton layers; the total added loss is $O_s(X e^{-X})$ plus the negligible strip terms. By (U18) and the exponential $X/B=n$, these terms fit within $e^{-(\kappa+3)B}$.

### 6.6 Height, length and the two rank estimates

Compose $P_0$, the forward common enlargement, (U20) and the reverse enlarged common paths. All matrices are integral at simulation places (including (U11)); on the middle layers the preceding congruences are in the same refined coordinates as the target. Thus multiplication proves part 1 of the lemma. Reverse paths do not divide by a scalar at a simulation prime.

The height of the common paths per channel is bounded by
$q e^{O(B)}(K(1+l_0)^2+L_b)$
by (U17) and §6.1. The target's additional skeleton cost is $\ll q e^{C_8B} H/k$. The helper skeleton, including repairs, has $O_s(X)$ layers. In (U22), $q/\sigma\le qe^X$, the shift and node bound is $\le e^{-370X}H$ up to a fixed factor, and
$b_s\log\ell_{\max}\le Te^{-409X}H$.
Summing over $n$ channels and using $nq\le T/\gamma$ gives an additional helper cost $\ll T X e^{-369X}H$; the extra $n X(E+b_s\log\ell_{\max})$ fits this bound using $n\le e^X$ and (U18). This proves (U5) with a maximum over the helper family **inside** each layer height. The choice $C_3>C_8+1$, further increased if necessary, makes the last target term small compared with $\zeta TH$. The remaining terms are smaller by (U18) and $L_b\ll e^{-300X}H$. Thus the asserted height allowances follow uniformly.

All box cardinalities, node counts, prime labels, word lengths, and the number of stages are finite and fixed before $T$; only the multiplicities $\nu$ are $O(T)$. Padding and the common refinement of §3 apply to the buffered repairs as well, including target identities. For each $T$ the matrix size is at most $C_{{\rm inst},1}(1+T)^{C_{{\rm inst},2}}$ with finite constants independent of $T$; this bound is not asserted uniform in the arithmetic instance. Because $T/\log(2T)$ tends to infinity, choose an allowed sufficiently large multiple of $T_*$ to satisfy all aperture conditions and (U6). Choosing large $T$ does not worsen (U5): its right sides are linear in $T$. The certificate primes are taken to infinity afterward. If the adelic comparison requires a totally imaginary field, extend the already constructed data to $F(i)$ and require the certificate primes to split there. The normalized heights and signed sums of the old data are unchanged, the congruences are preserved, and all old integral matrices remain integral. This does not alter the transport budget chosen over $F$. This proves the required list-size and limit-order assertions.

Write the resulting transport as $R_{ij}=Q_{ij}P_0$ on the fixed refined lists. All common post-$P_0$ paths and their reverse, skeleton and buffered repairs have total leakage $\le e^{-\kappa B}$ by the preceding margins. Formula (U12) gives
$$
 E_{ij}=(Q_{ij}\otimes I_{\mathcal V})\Delta(P_0),\qquad
 E'_{ij}=\Delta(Q_{ij})(P_0\otimes I_{b_{\rm pkt}}).
$$
The first summands have a common kernel containing $\ker\Delta(P_0)$, of codimension at most $e^{-\lambda B}D b_{\rm pkt}$. The second have rank at most $e^{-\kappa B}D b_{\rm pkt}$. Invertible scalar factors from cleared matrices are harmless at certificate primes. This is (U7), completing parts 1–4.

## 7. Decoder and the high-discrepancy stack

The following argument also records the exact interface to the new convexity proof, rather than assuming a uniform application of the fixed-parameter theorem IR53.2.

For $T$ sufficiently large, $C_*T\le10^{-4}nq$. Apply the equivariant polarization of [W] §5 to $G_{\rm cert}$, entrywise. It gives degree at most $sqP$ per channel and preserves its jet identities at the encoded centers, in arbitrary transverse increments as well. In channel $j$ read the central entry of the normal form of $\phi(\delta_j)^{-1}L_j$, where $\delta_j$ is the *formal output symbol* and $L_j$ is the normal-form variable. At the mask $\iota(y_{ij})\phi(\delta_j)$ this reads the original $y_{ij}$ plus the central increment. The final center is unscaled, even though (U11) was used on a common path. Multiplication by a Witt scalar is not needed in this readout.

For each product of monomial tests defining $\pi^{\otimes n}$, pair its product with the polarized matrix in the channel variables with the input vector of $\mathcal V^{\otimes n}$. The Carnot degree per channel is at most $(s^2+sa_0)qP\le L_0qP$, so the pairing is defined. The total increment weight required, with at most $\beta n$ arbitrary factors, is at most $(a_0+\beta L_0)nqP<\rho TP$. The certificate identities give precisely the same decoder for all labels, with the target projection and helper annihilation in Lemma U. This is part 5. All dimensions for a fixed instance grow at most polynomially in the residue prime, as follows from the finite lists of monomials of Carnot degree at most $L_0qP$ and the fixed number of factors.

For the activated error tensor first expand using the **full** $\Delta_{ij}$. Terms with at most $\beta n$ discrepancies are killed at helpers by the decoder; at the target their only surviving term is the one without discrepancies because the two sections split $\pi$ and hence $\pi$ of every block of $\Delta_{ij}$ is zero. Do not assert this for $E_{ij},E'_{ij}$ separately. For the remaining terms, omit the probes, masks and decoder and consider the stack with input dimension $(Db_{\rm pkt})^n$. Expand those discrepancies by (U7). For a pattern with $a$ common and $b$ individual discrepancies, the common quotient bound and the individual rank bound give
$$
 (Db_{\rm pkt})^n e^{-\lambda Ba}\min(1,e^{J_0X-\kappa Bb}).
                                                                    \tag{U23}
$$
Indeed the common factors give one tensor product of small input quotients for the entire stack; within each label the individual factors further reduce its rank, and their ranks can be summed over at most $e^{J_0X}$ labels. As $a+b>\beta n$, either $a\ge\beta n/2$ or $b\ge\beta n/2$. Summing at most $3^n$ patterns gives rank at most $(Db_{\rm pkt})^n e^{-\beta\lambda X/4}$ when $\log4<\beta\lambda B/4$, which holds uniformly by (U1) for the fixed large constants. At ordinate zero in IR77 §5, $M=T_0$; this entire high-discrepancy matrix is between $L,M$. Send the input packet and symbol from $L$ to $A$; the output symbols, probe and decoder are local at $M$. This establishes the rank input of IR77 (Q13) without a vertical rank estimate or a loss from summing over helper tags individually.

## 8. Uniform geometric and probe data (the replacement for IR77 §4)

Here the additional external hypotheses are [V] Proposition B.2 (polynomial witnesses), Lemma 12.2 (energy under substitution), and the section hypotheses and canonical twists used in [IR53 §§1,4–7](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/55-uniform-obstruction.md). These are geometrical inputs for the fixed rational variety over $\mathbf Q$, not the final Diophantine conclusions. They fix $s,l_{\rm geom},\rho,T_*,C_*,\zeta$, the nonzero exclusion polynomials of bounded degree at good certificate primes, and the target witness polynomials with common ambient jets. We use the notation of IR53 §5 for its two very ample projective blocks of sizes $a,b$ and their heights $h_Y,h_Z$; $h=h_Y+h_Z$, $H=B_0h$ with $B_0$ fixed. Suppose the prescribed negative height gap of IR53 holds. This is the contradiction setup, not an assertion that such a point exists.

**Uniform exclusion.** Fix the rational chart and the witness degree before $u,d,F$. Exhaust $\overline{\mathbf Q}$ by finite Galois fields including $i$, choose increasing good rational primes splitting in the successive fields with the required witnesses, and choose compatible places for reduction. The set of algebraic chart points all of whose conjugates eventually lie on the nonzero exclusion polynomials has its degree-$e$ monomial vectors in a proper linear subspace: otherwise finitely many independent such vectors have determinant nonzero at all sufficiently late primes, contradicting the nonzero exclusion polynomial. The span is Galois stable, so its annihilator descends to the ground field. This gives one proper exceptional locus, independent of $u,d,F$ and of the later choice of $T$. Outside it choose a conjugate of the target with infinitely many usable certificate primes. All fixed arithmetic data can be required to reduce well and all desired finite field extensions to split by taking sufficiently late primes. The degree bound on the exclusion polynomial is fixed by the witness theorem; no effective recognition of the exceptional locus is asserted.

**Balanced digit labels.** The covering argument of [IR53 §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/55-uniform-obstruction.md) follows from Minkowski's convex body theorem and the short basis of §2. For a projective vector $x$ with coordinate ideal $\mathfrak a$, scale by a nonzero $g\in\mathfrak a^{-1}$ so that each archimedean maximum of the integral vector $gx$ lies between $e^{h(x)}C_{\rm bal}$ and $3e^{h(x)}C_{\rm bal}$, with $\log C_{\rm bal}=O(E)$. To see this use a nonzero lattice vector in the scaled Minkowski body of ideal volume $N\mathfrak a^{-1}$ and form a short basis by multiplying the short integers of §2; rounding toward $2C_{\rm bal}$ in each scaled coordinate gives the two-sided bound. The normalized excess ideal norm is also $O(E)$. In base $\lceil e^{h/k}\rceil$, successive coset divisions in $O_F$ give exact representations of the two balanced blocks with $l_Y=1+\lfloor kh_Y/h\rfloor,\ l_Z=1+\lfloor kh_Z/h\rfloor$ digits respectively, each of log house $\le h/k+O(E)$. Thus $f=1+a l_Y+b l_Z\le C_4 k$ for a fixed $C_4$, and the sign sums at the target have log house $\le3H/k$ by (U18), including their $\log f$ cost.

Let $g_\kappa(w)$ reconstruct a coordinate from its digits and base; its ordinary degree and coefficient sum are $O(k)$. For each alternative $\alpha$ put $q_\alpha$ equal to the product of these coordinate polynomials with one coordinate from each block omitted. Use IR53's constants $c_Y,c_Z,d_q,M_k$, $J=\rho T,\ j_0=\lfloor J/2\rfloor$ and
$$
 R_\alpha=q_\alpha^{l_{\rm geom}T+J},\qquad
 L_T=\lfloor M_kT\rfloor-(l_{\rm geom}T+J)d_q+J\ge J .
$$
Use the integral probes
$$
 S_{z,\alpha}[(\alpha,I),A]=[U^A]R_\alpha(z+U)(z+U)^I,\quad
 |I|\le L_T,\quad |A|\le J,
$$
with rows supported on the $\alpha$-block. At the target retain only columns $|A|\le j_0$, calling the resulting matrices $S_\alpha$. Their rank is full because multiplication by $R_\alpha(z_*+U)$ is invertible in the truncated Taylor ring over $F$, and the monomial translates span it. The common dimensions satisfy
$$
 r=ab\binom{L_T+f}{f},\quad D_{\rm col}=\binom{j_0+f}{f},\quad
 \log(r/D_{\rm col})\ll k\log(2k)\le n .
$$
For the ratio use $T\ge f$, $L_T\ll kT$, and the product formula for the binomial ratio. Also $\log r=O_{\rm inst}(1+\log(2T))$, as needed for (U6).

For clarity the coefficient estimate after division by the common factor $q_\alpha(z_*)^{l_{\rm geom}T}$ is uniform. Expand $q_\alpha(z+U)=q_\alpha(z)+\Delta q_\alpha(z,U)$. Each term of order $\le J$ uses at most $J$ positive-increment factors. After division the remaining expression is the sum of terms with $q_\alpha(z)^{J-j}\Delta q_\alpha^j$, $0\le j\le J$, times $(z+U)^I$ and binomial coefficients. Its degree in $z$ is $\le Jd_q+L_T$; its coefficient sum is at most $\exp(O(kT))$ by the binomial sums and the $O(k)$ degree and coefficient sum for each reconstructed coordinate. At finite places the divided probe has integral entries. At infinity substitute the target digit bound; the saving error per $T$ is at most
$$
 (2l_{\rm geom}+2\delta_{\rm geom}+\rho)h/k+O(kE+k\log(2k)),
$$
where $\delta_{\rm geom}$ is the fixed witness tolerance, not the root discriminant. This is within the allowed fraction of $h$ by (U1),(U18). The balanced block bounds give the target log houses at most $3TH$. At each place omit a maximal coordinate of each block. The product formula on all nonzero coordinates gives exactly the normalized sum $-h$ of the log omitted-coordinate products $q_{\alpha_w}(z_*)$. Restoring the common factor therefore gives the signed saving $\sum_w n_w\min_\alpha\log\|S_\alpha\|_w\le-\zeta TH$, as in IR53 (5), with no degree multiplier.

**Simulation primes and actual helper points.** The fixed chart parameters and the two scaling coordinates for the balanced graph have total height $O(h+E)$. The sum of logarithms of rational primes of poles, nonzero required-coordinate zeros and bad fixed reduction is $O(d(h+E))$, by the normalized product formula. Thus at most $O(d e^{400X})$ primes in (U3) are discarded. The prime number theorem applied to the two endpoints $\exp(e^{-400X}H),\exp(e^{-399X}H)$ leaves at least $\lceil e^{901X}\rceil$ good primes: the endpoint logs tend to infinity uniformly under (U18), the ratio of endpoints tends to infinity, and the log of the discarded-prime bound is $O(R+X)$, negligible compared with $e^{-399X}H$. The finite number of alternatives then gives at most $e^{999X}$ helper tags for the fixed large constants.

At a chosen prime $\ell$ lift the chart parameters and block scale coordinates modulo $\ell^s O_F$ to integral representatives of log house $O_s(\log\ell+E)$, using §2. The fixed polynomial graph formulas give actual integral points of the open multicone, congruent to the target, with the same house bound (required open equations remain units at all places over $\ell$). Lift the base and positive-index digits in the same manner and determine each zero digit by subtracting its reconstructed tail from the corresponding integral block coordinate. This gives exact helper labels $z_\ell$ on the graph, congruent to $z_*\pmod{\ell^s O_F}$. Their log houses are $O(k(\log\ell+E)+\log(2k))$; hence before sign sums they are $\le e^{-390X}H$, and afterward $\le e^{-389X}H$. All these choices precede $T$.

For every $\alpha\ne1$ define the helper probe by
$$
 D_{\ell,\alpha}=(S_{z_\ell,1}-S_{z_\ell,\alpha})M_\ell,
$$
where the coefficient-translation matrix $M_\ell[A,B]$ is an integral representative of $\binom AB(z_*-z_\ell)^{A-B}\bmod\ell^{b_s}O_F$ when $A\ge B$, zero otherwise ($|A|\le J,\ |B|\le j_0$). Such representatives have log house at most $b_s\log\ell+O(E)$. Omitted Taylor orders $>J$ contribute multiples of $\ell^{s(J+1-j_0)}$, of order greater than $b_s$. Consequently $D_{\ell,\alpha}\equiv S_1-S_\alpha\bmod\ell^{b_s}$. The row polynomials have degrees $O(kT)$ and coefficient sums $\le\exp(O(kT))$, and the sum over translation coefficients costs $O_f(\log(2T))$. Thus the joint helper log house is bounded by
$$
 O(Tk^2(\log\ell+E+\log(2k)))+b_s\log\ell+O(E)+O_f(\log(2T)),
$$
at most $e^{-150X}TH$ for sufficiently large allowed $T$. Together with Lemma U this supplies actual simultaneous approximations of the target differences by the corresponding helper blocks at every place above each simulation prime; their entrywise errors have log norm at most $-e^{-410X}TH/2$ since $b_s\log\ell\ge e^{-410X}TH/2$. A single local map at the helper-tag point selects the required difference. The integrality at the simulation places, including cleared common paths, was proved above.

**Uniform certificate.** At a sufficiently late usable split prime take [V] B.2's witnesses $f_\alpha$ for the target. They agree on the ambient jets at all cone points through weight $JP$ and have common nonzero target value. After substitution of the Witt digit polynomials $g_\kappa$, let $\Phi_\alpha$ be the resulting scalar polynomial. By the witness degree bound and [V] Lemma 12.2 its degree is $\le M_k TP$, its energy is $\le C_0TP$ with fixed $C_0$, and it is divisible by $q_\alpha(U_0^P)^{l_{\rm geom}T+3J}$. Decompose it uniquely into $m_0(U)Q(U_0^P)$ with every base exponent in $m_0$ less than $P$; the nonbase energy bound then gives degree of $m_0$ at most $C_0TP+f(P-1)\le(C_0+1)TP$ since $T\ge f$.

In the product of the Witt jet through weight $JP$ and the ordinary jet through degree $J$, $U_0^P-w=\xi_0^P-v$ at the label, and powers of total ordinary degree greater than $2J$ vanish. Expanding $Q$ about $w$ therefore extracts the factor $R_\alpha(w)$ and leaves a polynomial $\Psi_\alpha(U,w)$ of $w$-degree $\le L_T-J$, Witt degree $\le(C_0+1+2\rho)TP$. Multiply by a polynomial $A_*(U)$ representing the inverse of the common nonzero target jet (degree $\le JP$), and by $(w-\bar z_*)^B$ for $|B|\le j_0$. The coefficient of $w^I$ gives the decoder matrix entries $G_{\rm cert}[B,(\alpha,I)]$. Pairing with $S_{z,\alpha}$ yields
$$
 (G_{\rm cert} S_{z,\alpha})[B,A]\equiv
 [v^A]\,A_*(U)(\bar z+v-\bar z_*)^B\Phi_\alpha(U)
$$
on the prescribed Witt jet at each label. This is independent of $\alpha$; at the target it is the identity on restricted columns, and at helpers the difference followed by $M_\ell$ is zero. The degree is $\le (C_0+1+3\rho)TP\le C_*TP$, **independent of $k$**. Solvability over the algebraic closure descends to the residue field since these identities are a finite affine linear system over $\mathbf F_p$. This is the certificate in Lemma U. The same packet constants work for every $u,d$. All matrices and fields are fixed before the certificate-prime limit, so no uniform approximation rate is required of the later tensor functionals.

This completes the proof of the geometric-data assertion on the stated external hypotheses.

## 9. Use in IR77 and limits

The uniform hypotheses for the matrix comparison in IR77 are now proved at the cost $\Xi$, with the stronger (U8) interpolation bound, explicit common refinement, and the same two independent rank estimates. In particular (U5),(U6) are the old (Q10),(Q11). For the final geometric contradiction use IR77 §5 with (U23) and the **decoded** error tensor. Apply the conditional joint convexity theorem at coincident endpoint positions as there; its validity and the half-sized curvature correction are discussed in [79b](79b-transport-review.md). We do not invoke IR53.2 with variable parameters simply because it holds for fixed ones: the uniform transport, geometric margins and order of limits have been proved separately here.

For $u=\max(u_0,\lfloor\eta(1+\log(2+R))^{1/(2s-2)}\rfloor)$ with sufficiently small fixed $\eta>0$, $\log X=O(1+u^{2s-2})$, $X\ll(1+R)^{1/3}$, and $\log v\le\log2+R/u$. Hence $\Xi$ is bounded by $E\exp(CR/(1+\log(2+R))^{1/(2s-2)})$, with fixed $C$. The auxiliary degree-eight extension of IR48 changes this field cost by a bounded multiplicative factor. The uniform exceptional locus and transfer to the general pair use the fixed hypotheses and geometry of IR48/49. The result remains conditional on all the external comparison, polarization, packet and witness inputs, as well as the inherited logarithmic transfer.

This consolidation does not supply the polylogarithmic field cost, effective exceptional equations, or the sharp discriminant term. Nor does it identify an actual common higher supported arithmetic KS/shtuka comparison. The obstruction to parameter tuning within this sufficient-cost architecture is made precise in R77-C.

## 10. Exact sources and verification

All December source links refer to revision 0a7d702ba75db81ba09de7600adeefcd637588c1; see [CP-IR51](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/checkpoints/CP-IR51-december-audit.md) for hashes and dependencies.

* [W, equivariant polarization and sign matrix](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L1863-L2010); [normal forms and packets](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L2350-L2637); [elementary-line and Hermite lemmas](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L2765-L2940).
* [V, matrix/decoder interface](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L1579-L1749); [Taylor correction, ordinary expansions and repair construction](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L1750-L2278); [geometric witness theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L8418-L8462).
* [IR52](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/54-field-interpolation.md), [IR53](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/55-uniform-obstruction.md), [IR54](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/56-polynomial-masks.md), [IR60](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/62-fourier-towers.md), [IR47](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/49-logarithmic-lines.md), [IR48](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/50-one-coordinate.md), [IR49](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/51-jacobian-minors.md). Their exact roles are identified above; a fixed-generator transport theorem is not used as a substitute for the variable-generator estimates.

Reproducible checks and their limitations are in the [review checkpoint](../../checkpoints/CP-S04-IR77-uniform-transport.md) and [companion review](79b-transport-review.md).

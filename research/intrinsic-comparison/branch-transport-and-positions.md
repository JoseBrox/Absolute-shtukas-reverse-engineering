# The four-site comparison with branch-dependent changes of coordinates

**AP-005.1 · F0.7a / F0.7b.** A partial resolution of the [three-exponential problem in Peano Proofs](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/research/abc-three/followup/README.md). We prove the comparison step over number fields even for linear combinations of changes of coordinates indexed by different parts of the column space. After removing the common multiplicity only **one flattening of the sum** has to have large rank. A separate construction problem for the changes of coordinates remains. This is a paper theorem in ordinary mathematics. It supplies neither a three-exponential bound in PA nor an independent verification of the foundational adelic comparison.

This comparison is by the independent Astra researcher; the [original proof revision](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8dad35be6607d373df702950c635120cad7d9782/research/intrinsic-comparison/branch-transport-and-positions.md) records its provenance.

The sources are Elliot Glazer's *Peano Proofs*, [public-v1.43.0](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/README.md#L5-L9), especially *An explicit abc inequality with $\Sigma_1$ induction* [Sections 6–9](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/abc-isigma1-v1.0.0/abc.tex#L1284-L1312), the [basic](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/research/abc-three/attempt/arrays/checks/partial.tex#L598-L668) and [branch](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/research/abc-three/attempt/arrays/branch/target.tex#L1-L69) research contracts, and [OpenAI's simultaneous adelic comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L187-L238). The issue is posed in [T3H-09–10](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/research/abc-three/followup/TESTS.md). We use the word *price* for the log-valued tensor functionals of those papers. Width is half the perimeter of the convex hull, counting a segment twice. We use natural logs.

## 1. Result and proof idea

In both contracts put $H=H'$, $h=TH$, and retain the other notation of the contract. Use $J=1000$ in the basic case and $J=2000Q$ in the branch case. Fix the given arithmetic data, including the cofinal set of certificate primes. A motion below means a list of matrices in the transport lemma of the [published proof](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/abc-isigma1-v1.0.0/abc.tex#L1622-L1644), with the precise joint conditions given below.

**Theorem.** Neither contract's data can coexist with motions satisfying the rank, height and simulation conditions in Sections 2–3. In particular it would suffice to solve the transport problem **separately for each column block** with common input and output mask maps, a common first discrepancy kernel in each channel, the joint heights, and the prescribed congruences. The motion of a block can depend on the block at the target as well as at every helper. No extra intersite communication of a branch name is required.

The main point is the position of the column index. Before decoding it is already at the site where all matrix coefficients are chosen. After decoding it has become one end of an identity wire. At a collinear placement send that end to the left and read one ordinary rank on the whole operator. At the actual placement, delay attaching any column map until **after** both error ranks are taken. This avoids charging either a sum of the prices of the branches or the rank of the full row wire in the lower bound. We also allow dense changes among a bounded number of blocks and large kernels for individual motions.

## 2. Conditions over the number field

The common numerical assumptions include
$$
\begin{gathered}
 s=2^{4N}\ge256,\quad L_*=2^{s^2},\quad
 R=2^{140}s^{20},\quad B=2^{24} R^6,\quad Q=64s^2,\quad
 n=Q^{60},\quad X=nB,\\
 \rho=\zeta=L_*^{-50},\quad C_*=L_*^{30}+4,\quad
 H>2^{X^2},\quad H\le T\le 2H,\quad
 \log r\le H,\quad \log(r/d)\le\max(n,6QRB).
\end{gathered}
$$
There are $d$ columns and $r$ rows. The target matrices $S_1,S_2$ are integral, full column rank with disjoint row supports, $D_*=S_1-S_2$. With normalized place weights $n_v$ and maximum-entry norms, the contracts give
$$
   \sum_v n_v\min_{a=1,2}\log\|S_a\|_v\le-\zeta h,\qquad
   \|S_1\|_v\le\|S_2\|_v\le e^{3h}\quad(v\mid\infty).
$$
The integral helper matrices $D_\ell$ have log-plus norm at most $e^{-150X}h$ at infinity. Denote the field by $K$. Write $\eta$ for a part of the column partition, using a single part in the basic case. At a sufficiently large certificate prime the labels $z_{i,\eta}$ have the [Witt jet identities](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/research/abc-three/attempt/arrays/branch/target.tex#L49-L69) over the prime field. Here $i=*$ or $i=\ell$. In particular the *same* polynomial matrix is used for all the blocks at the given place.

Choose an address size $D$ with $\log D\le H$ and common equal-fibre maps $m^\pm$ from its letters to two lists of masks of lengths $m_-,m_+$. Use the maps on each coordinate of a word. We require
$$
 \log m_-\le B,\qquad \log m_+\le C_{\rm mask} B ,
$$
where
$$
 \beta=10^{-13}/s^2,\quad W_0=\binom{s+2}3,\quad
 \lambda=(128sW_0)^{-1},\quad
 \kappa=10J/\beta,\quad
 4096Q\le C_{\rm mask}\le 2(\kappa+1)/\lambda .
$$
Use the larger of the source geometric rounding and $4096Q$ as an upper bound. The rank conditions will only use the packet properties in Section 3.

For each $i$ take any finite list of terms $a$ with matrices $R_{iaj}\in K^{D\times D}$, $1\le j\le n$, and $A_{ia}\in K^{d\times d}$. The **image** of $A_{ia}$ is supported in a specified part $\eta(i,a)$. Require at most $\lceil\exp(JX)\rceil$ terms in total. Define
$$
\begin{split}
 W_{ia}(\alpha,x,y,\delta)&=
  {\bf1}_{\alpha=m^-(x)}{\bf1}_{\delta=m^+(y)}
                  \prod_{j=1}^n (R_{iaj})_{y_j,x_j},\\
 Z_i&=\sum_a W_{ia}\otimes A_{ia},\\
 \mathcal L(\mathcal F)&=\sum_v n_v\log^+\max_{Z\in\mathcal F}\|Z\|_v .
\end{split}                                                         \tag{1}
$$
Use the four sites $A,L,M,T_0$ in that order. Keep the matrix column and helper index at $M$ and the matrix row at $T_0$. Multiplication by $D_i$ or $S_a$ always acts on this last row. The total log heights required are
$$
 \mathcal L(\{Z_*\})\le\zeta h/4,\qquad
 \mathcal L(\{Z_\ell:\ell\in I\})\le e^{-200X}h .                    \tag{2}
$$
These are heights **after summation**. With $A_{ia}$ equal to the coordinate projectors onto the parts, one motion per part, the bounds follow from the corresponding sums over $j$ of joint heights of the $R_{iaj}$.

Stack $D_\ell Z_\ell$ at $M$ to form $U$, and append $D_* Z_*$ at a new address there to form $U'$. Use the following simulation condition. At each designated degree-one place over $\ell$, $U'$ is integral and an operation at $M$ on $U$ agrees with $U'$ modulo $\mathfrak l^{b_{\rm sim}}$, where $b_{\rm sim}=\lfloor e^{-10X}T\rfloor$. The operation may depend on the place. Integrality of all motions there and $R_{\ell aj}\equiv R_{*aj}$ to this precision in the projector case suffice. Just copy the corresponding helper block. More generally the hypothesis is on the simulated **output** and allows a change of basis at $M$.

Finally suppose there are a restriction and projection on the input and output of the target column maps over $K$, common to the terms, giving matrices $B_a\otimes I_{b'}$ with $B_a$ square of size $d_0$ and $I_{b'}$ an identity of size $b'$. We require
$$
\begin{gathered}
     d/2\le d_0 b'\le d,\qquad \log d_0\le230 QX,\qquad
     \mathcal R_*=\sum_a\left(\bigotimes_j R_{*aj}\right)\otimes B_a,\\
     \operatorname{rank}\mathcal R_*\ \ge\ D^n d_0\exp[-e X/(4s_A)] .   \tag{3}
\end{gathered}
$$
Here $e,s_A$ are specified in Section 4. In particular $Z_*$ and $U'$ are nonzero, since $D_*$ is injective.

**Why (3) is automatic for invertible motions on parts.** Let $u$ be the number of parts. Divide each part into groups of $b'=\max(1,\lfloor d/(2u)\rfloor)$ columns. Keep the whole groups and drop the final fragments on both sides. At least $d/2$ columns remain and the group count $d_0$ is at most $4u$. Each coordinate projector becomes a projector on the group index times $I_{b'}$. Thus $\mathcal R_*$ is invertible. The term count in that case is at most $(1+\lceil e^{1500QX}\rceil)e^{220QX}<e^{2000QX}$ in the branch case and at most $1+e^{999X}$ in the basic case.

## 3. Conditions in the residue geometry

Use a cofinal set of completely split rational primes $p$, and at least one place above each where **all** the data here work. These are taken after the characteristic-zero arrays have been fixed. All their good reductions can be required by discarding finitely many primes. Put $P=p^{s-1}$. The source packet construction uses
$$
 \gamma=10^{-4}/(4C_*),\quad q=\lfloor T/(\gamma n)\rfloor,\quad
 a_1=\beta\rho\gamma/4,\quad L_0=4s^2,\quad C_{\rm dim}=(2L_0/a_1)^{W_0}.
$$
In each channel there are common input sections and output sections indexed by the labels, all splitting a common projection $\pi:V\to k_p^b$ with $k_p=\mathbb F_p$ and $d_V=\dim V\le C_{\rm dim} b$. Sections can depend on the channel. The output section at a mask for a term $(i,a)$ uses the label $z_{i,\eta(i,a)}$. Write $\mathbf F^-_j,\mathbf F^+_{iaj}$ for the two block diagonals over letters, using the given mask maps.

We need a decoder at the rightmost site for each output mask word. On a pure packet tuple with at most $\beta n$ factors outside the stated output images it must send a row $D_\ell A_{\ell a}v$ to zero in the helper case. In the target case it must send $S_1 A_{*a}v$ to $A_{*a}v$, applying $\pi$ to every packet factor. In both cases the condition is on the whole corresponding span. It is the same decoder for all terms at the given mask.

For the standard masks and packet spaces this is precisely [the construction of the protected test](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/abc-isigma1-v1.0.0/abc.tex#L1284-L1345) and [the section and decoder argument](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/abc-isigma1-v1.0.0/abc.tex#L1506-L1597). The polynomial operation spreading the test is linear, commutes with constants and uses the same sign matrix and output maps irrespective of the label. Apply it to the common polynomial matrix, then multiply by the indicated column maps. At each label only the prescribed column identity is used. Concretely, the decoder substitutes the central coordinate after removing the output mask and pairs against the testing monomials of $\pi^{\otimes n}$. The sum of the capped increment weights is at most $na_1qP+\beta n\lfloor\rho\gamma q\rfloor P\le10^{-12}n\lfloor\rho\gamma q\rfloor P/s^2$. The separate degrees are at most $(s^2+sa_1)qP\le L_0qP$. Here $Q$ is a power of two, $Q^2\mid n$, $f\le Q$, and the largeness bounds on $q$ follow from $H>2^{X^2}$. These are the dimensional uses of the parameters in the spreading step. One may instead supply sections and a decoder satisfying the displayed requirements directly.

The remaining transport requirement is
$$
\begin{split}
 \Delta_{iaj}
 &= (R_{iaj}\otimes I_V)\mathbf F^-_j
       - \mathbf F^+_{iaj}(R_{iaj}\otimes I_b)=E_{iaj}+E'_{iaj},\\
 \operatorname{codim}\bigcap_{i,a}\ker E_{iaj}
 &\le e^{-\lambda B}Db,\qquad
 \operatorname{rank}E'_{iaj}\le e^{-\kappa B}Db .
\end{split}                                                         \tag{4}
$$
The intersection is for each fixed $j$. For example, a common rightmost factor with small discrepancy followed by motions with very small individual discrepancies gives (4) by the product rule. Individual small ranks for $E$ do not by themselves imply the intersection bound. The decoder and (4) use the same sections.

## 4. The adelic argument

Set $\lambda_h=1/100$, $G_0=2C_{\rm mask}$ and
$$
 c_0=\lambda_h\beta\lambda/100,\quad
 t=\frac{c_0}{100(J+C_{\rm mask}+5)},\qquad
 A=(-1,0),\quad L=(0,t),\quad M=(\lambda_h,t),\quad T_0=(\lambda_h+G_0,0).
$$
Write $s_A=|AT_0|$, $w=(|AL|+\lambda_h+|MT_0|+s_A)/2$ and $e=w-s_A$. As in [the detour estimate](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/abc-isigma1-v1.0.0/abc.tex#L2224-L2249), writing $d(v)=\sqrt{v^2+t^2}-v$ gives $t^2/(3v)\le d(v)\le t^2/(2v)$ for $v\ge1$. Thus
$$
 d(1)+C_{\rm mask} d(G_0)\le5e,\quad
 |AL|+|LM|-|AM|\le e/10,\quad
 t^2/6\le e\le t^2/2,\qquad 100e\le c_0 .                              \tag{5}
$$
For the second use $d(1)-d(1+\lambda_h)\le\lambda_h t^2/2$.

Let $\mathcal H$ be the geometric price. We give the needed number-field details of [the adelic estimates](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/abc-isigma1-v1.0.0/abc.tex#L1961-L2190). One may take as input the pointwise comparison of [*The extended Riemann hypothesis and $\Sigma_1$ induction*, Theorem 12.1](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/v1.28.0/erh-isigma1.tex#L8993-L9035) with the tensor laws, or use directly the [OpenAI laws](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L121-L185) and [Theorem 1.3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L215-L239). Namely at charge $\theta>0$ the local prices obey
$$
 P_v(Z)\le\mathcal H(Z)+\theta\log F_v(Z),\qquad
 0\le \theta\sum_{v\mid\infty} n_v\log F_v(Y)
               +\sum_{v\in S}n_v(P_v(Y)-\mathcal H(Y)).              \tag{6}
$$
Here $F_v$ is maximum norm at finite places and Frobenius norm at infinity. $S$ is any finite set of finite places containing the denominators of the one nonzero demand $Y$. With laws use conditional expectations in the second inequality, actual prices in the first. Indeed at a finite place normalize the largest entry to one by a scalar in $K$, and clear other denominators by a scalar unit there using ideal approximation. This proves the first inequality from the integral version. Clear denominators of $Y$ globally, use the product formula and drop nonpositive excesses outside $S$ to get the second. These arguments preserve the quantifier order, so no selection maximizing every tensor at once is needed.

### 4.1. Insertion over the given field

By (1)–(2) and the matrix heights,
$$
  \mathcal L(\{U\})\le2e^{-150X}h,\qquad
  \mathcal L(\{U'\})\le4h,\qquad
  \Lambda:=\sum_v n_v\log^+ F_v(U')\le5h .
$$
The extra factor in an archimedean contraction is at most $d$. For the last estimate the log of the entry count is at most $10XH$, since $J\ll H$, $D,r\le e^H$ and $m_\pm\le D$. In writing the first bound a zero stack has zero log-plus cost.

For $Y=U'$ at each simulation place let $V_v$ be the simulated array. We have $\mathcal H(V_v)\le\mathcal H(U)$ and $\mathcal H(Y-V_v)\le\mathcal H(Y)$, since both operations factor at $M$. The simulated array is integral there. With $a'$ a lower bound for $b_{\rm sim}\log\ell$ and $z=\theta a'/w$ the ordinary sum law applied to (6) gives
$$
 \exp((\mathcal H(U)-\mathcal H(Y))/w)
        \ge e^{-uz}-e^{-z},\qquad
 u=\frac{\Lambda}{a'\sum_{\mathfrak l} n_{\mathfrak l}} .
$$
Use $-\infty$ for a zero price. In the basic case the denominator is at least $\tfrac12 h e^{-410X} e^{900X-X/10}$. In the branch case it is at least $\tfrac12 h e^{-810X} e^{(1500-220)QX}$. Thus $u\le10 e^{-102X}$ in both, $U\ne0$, and taking $z=\log(1/u)/(1-u)$, with the limiting case for $u=0$, gives for $m=\lceil e^{100X}\rceil$
$$
 m(\mathcal H(U')-\mathcal H(U))\le
 mw\,\frac{-u\log u-(1-u)\log(1-u)}{1-u}<1 .
$$

Write $H_0=\mathcal H(U)$, $C=S_1 Z_*$ with a fixed helper address, and $X_l$ for the sum of all length-$l$ words with $C$ in one slot and $U$ elsewhere, retaining the chosen slot at $M$. We claim
$$
 \mathcal H(X_l)\le lH_0+L_c\quad (1\le l\le m),\qquad
 \alpha_0=\frac{\zeta}{2(\zeta+40)},\quad
 L_c=1+w\log\frac{3}{2^{\alpha_0}-1}.                                 \tag{7}
$$
At each place replace $S_1$ by the smaller $S_a$ in maximum norm, preferring $S_1$ on ties. Call the result $E_v$, and let $B_v=X_l-E_v$. At infinity $E_v=X_l$. Each $E_v$ is nonzero by injectivity and the slot tag. A nonzero $B_v$ is obtained from $(U')^{\otimes l}$ by retaining exactly one new address at $M$. Hence $\mathcal H(B_v)\le lH_0+1$. The sum of the log norms $\log F_v(E_v)$ with weights $n_v$ is at most
$$
   2m e^{-150X}h +\zeta h/4-\zeta h
              +\log d+(\log m+10m X H)/2\le -\zeta h/2 .
$$
The two weighted sums of log-plus norms of $E_v$ and $B_v$ are each at most $10h$. These bounds follow also if entries cancel in the column sums.

For completeness apply [the menu argument](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/abc-isigma1-v1.0.0/abc.tex#L2069-L2120) with these weights. Keep the denominator places and the finite places of nonunit norms in the finite list of nonzero alternatives. At each finite place put $a_v=(1-\alpha_0)\log F_v(E_v)+\alpha_0\max(\log F_v(E_v),\log^+F_v(B_v))$. The weighted sum including the unchanged infinite terms is at most $-\zeta h/4$. If (7) fails then $b_0=\exp((\max_v\mathcal H(B_v)-\mathcal H(X_l))/w)$ satisfies $1+3b_0<2^{\alpha_0}$. Split $X_l^{\otimes u'}$ according as at most $\alpha_0 u'$ factors are $B_v$ or more. The first sum has log maximum norm at most $u'a_v$. The second has geometric price at most $u'(\mathcal H(X_l)-\epsilon)$ for some $\epsilon>0$, by the binomial bound $((1+3b_0)/2^{\alpha_0})^{u'}$ after normalization. Indeed the ordinary sum law bounds the normalized contribution of an $E_v$ factor by $1+b_0$. By subtraction the first geometric price is at most $u'\mathcal H(X_l)+w\log 2$, and the second log norm is at most $u'\max(\log F_v(X_l),a_v)$. Choose the same sufficiently small $\theta>0$ for all these places. Apply (6) to $X_l$, bound the local price on its power by folding the two pieces and divide by $u'$. This gives $P_v(X_l)\le\mathcal H(X_l)+\theta a_v+2w\log 2/u'$. Taking $u'$ large contradicts (6).

### 4.2. The controlled collinear calculation

Put
$$
 P_{\rm ref}=|AL|n\log m_-+\lambda_h n\log D
                              +|MT_0|(n\log m_+ +\log d).
$$
Then
$$
 H_0\le P_{\rm ref}+|MT_0|\log(r/d),\qquad
 \mathcal H(Z_*)\ge P_{\rm ref}-12 e X .                             \tag{8}
$$
Indeed send a $D^n$-wire between $L,M$, copy the input mask to $A$, and at $M$ make all choices of helper, term, column, row and output word with their coefficients. Send only the row and output mask to $T_0$. This gives the first assertion. The same construction for $Z_*$ uses a row of size $d$.

For the lower bound apply the two maps from (3) at $M,T_0$, getting an independent $b'$-wire and a controlled array of column size $d_0$. Vary the common ordinate of $L,M$ to $v$ for the controlled array alone. Denote the wire upper bound for this array by $g(v)$, using $d_0$ in place of $d$. Its price $f(v)$ is convex. At zero send the within-fibre indices from $L$ to $A$ and $M$ to $T_0$, and the input column from $M$ to $A$. The costs are
$$
       n\log(D/m_-)+G_0 n\log(D/m_+)+(1+\lambda_h)\log d_0 .
$$
After regrouping, the two outside sites see the matrix $\mathcal R_*$ with rows $(y,\mathrm{output})$ and columns $(x,\mathrm{input})$. Its price is $s_A\log\operatorname{rank}\mathcal R_*$. Subtracting the costs and using (3) gives $f(0)\ge g(0)-eX/4$. From (5),
$$
      0\le g(t)-g(0)\le 5 e X+d(G_0)\log d_0\le5.1 e X
$$
since $d(G_0)\le3e/G_0$ and $G_0\ge8192Q$. Thus $f(t)\ge2f(0)-g(-t)\ge g(t)-10.7 e X$. Restore the $b'$-wire at its true length, losing at most $|MT_0|\log2<eX$ to trimming. This proves (8). Separating the multiplicity before the convexity argument matters. Using $d$ directly would leave an uncontrolled $d(G_0)\log d$.

## 5. Residue comparison and the two ranks

We use limits here to simplify the estimates. All dimensions other than the packet dimensions can be fixed before the prime tends to infinity. Suppose as in the source that $b,d_V\le p^{sW_0}$ for sufficiently large $p$ (any fixed polynomial bounds suffice).

**Finite list at one prime.** On a subsequence one has lift prices $h_p$ on the reduced arrays with errors $o(1)$ as $p$ tends to infinity. We require convergence to $\mathcal H$ on $U,Z_*,X_m,X_{m-1}$, the tensor and integral map rules for fixed composites, and the collapsed rectangle estimates. Here are details giving all of these even for an arbitrary cofinal sequence of split primes. Take a fixed exponent $D'$ large enough to bound by $p^{D'}$ the entry counts used below, and a width bound $W'\ge1$ covering the placements including the two collapsed rectangles. The exponent exists since the packet dimensions are polynomially bounded and the word lengths are fixed. Use (6) at charge $\theta=W'D'+2$ on the product of the four nonzero arrays. At good places they are integral with some unit entry. Individual price deficits are nonnegative and add to the deficit of the product. The sum of the latter over arbitrarily many certificate places with weights $n_v\ge 1/[K:\mathbb Q]$ is bounded by the fixed total log-plus Frobenius and finite height times $\theta$. Thus, passing to a subsequence if necessary, choose prices with all four deficits tending to zero. This uses just finite selections with growing list size.

Take the price of an entrywise integral lift using the representatives $0,\ldots,p-1$. Any two integral lifts of a nonzero reduced array differ in price by $o(1)$ uniformly in these formats. Each has nonnegative price by extracting a unit. The difference has price at most $(-\theta+W'D')\log p$ by its coordinate expansion and the unramified normalization. Fold in both directions. Thus one may lift a whole composite of operations, charging one ambiguity on the output. For a rectangle with side lengths $d_1,d_2$ and left-right and bottom-top ranks $r_h,r_v$, this gives
$$
                 h_p(\mathcal E)\le d_1\log r_h+d_2\log r_v+o(1).
$$
Indeed at the two placements collapsed to a single axis with distances doubled, factor the reduced matrices through rank-sized wires and lift the maps. Use joint convexity on the same integral lift at their midpoint. Zero arrays have price $-\infty$.

**Errors.** Supply a $d_V^n$-wire between $A,T_0$, use the transpose of the input sections at $A$ and the decoder at $T_0$, both controlled by the local mask. Call the operation $\operatorname{Act}$. Its intended value on $U$ is zero and on $C$ it is $C_{\rm id}$, the array $Z_*$ with the fixed address and a $b^n$-wire between $A,T_0$. Put
$$
                 P_{\rm id}=P_{\rm ref}+s_A n\log b.
$$
Both errors have price
$$
                 h_p(\mathrm{error})\le P_{\rm id}-c_0 X+o(1).       \tag{9}
$$

To see this expand the product of transported sections into right-hand sections times the motions, plus discrepancies (4). In terms with at most $\beta n$ discrepancies the decoder gives the desired outputs. At the target $\pi$ kills a discrepancy because the sections split it. In particular with no discrepancies it returns $A_{*a}$, and the sum over $a$ gives the claimed $Z_*$.

Stack the remaining terms, retaining the term names **without their column maps**. The rectangle has $x$ at $(0,t)$, $y$ and the term name at $(\lambda_h,t)$, the input packet at $(0,0)$ and output packet at $(\lambda_h,0)$. The following argument checks [the two-rank estimate](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/abc-isigma1-v1.0.0/abc.tex#L2409-L2473) on this larger stack. On the horizontal cut expand (4). A pattern with $u$ occurrences of $E$ and $v$ of $E'$ has rank at most
$$
 (Db)^n e^{-\lambda Bu}\min(1,\lceil e^{JX}\rceil e^{-\kappa Bv}).
$$
Indeed every first occurrence factors through one common small quotient of the input. For the other bound sum the individual ranks using both savings. Either $u>\beta n/2$ or $v>\beta n/2$, and the second alternative saves at least $4JX-\log2$ in log rank. Summing at most $3^n$ patterns gives $\log r_h\le n\log(Db)-\beta\lambda X/4$. For the vertical cut keep the discrepancies unsplit. For one term, each channel block is a linear combination of at most $m_-+m_+$ fixed sections. Thus
$$
        \log r_v\le (J+C_{\rm mask}+5)X .
$$
No simultaneous rank factorization is assumed. The rectangle bound gives at most $\lambda_h n\log(Db)-20c_0X+o(1)$.

Now make the column choices, attach $D_\ell A_{\ell a}$ or $S_1 A_{*a}$, and erase the term name inside the operation at $M$. The cost of the packet moves, copying masks and sending the row is at most
$$
 n\log b+G_0 n\log d_V+|AL|n\log m_-+|MT_0|(n\log m_++\log r).
$$
With the decoder this proves (9) since $G_0n\log C_{\rm dim}+|MT_0|\log(r/d)<eX$ by the bounds below. In particular one pays for $r$ once, irrespective of how many terms can contribute to one column.

## 6. Recovering the marked position

In $X_m$ test a position $j$ shared between $A,T_0$ by an $m$-wire, keeping the insertion position at $M$. Use the supplied packet wire once in that position. At $T_0$ order the untested rows first and the decoder output last. For the resulting array $Y$ set
$$
              Z=(m-1)H_0+P_{\rm id}+s_A\log m .
$$
Equations (7)–(8) and the wire costs give
$$
 h_p(Y)\le Z+L_c+|MT_0|\log(r/d)+s_A n\log C_{\rm dim}+o(1).          \tag{10}
$$
Replace each tested factor by its intended value. Only a test of the actual insertion survives. In this ideal array $Y_*$ the position is now visible at $A,M,T_0$. Copying it also to $L$ costs at most $(|AL|+|LM|-|AM|)\log m$ by [the copying argument](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/abc-isigma1-v1.0.0/abc.tex#L2192-L2222). That argument is on characteristic-zero lifts using integral maps. It obtains the extra copy by selecting total weight zero for a sum of squares of differences of two addresses. The cost of selecting the weight totals vanishes on taking powers, so the lemma applies without a bound on the format of those powers. Exact copying commutes with the entrywise lift.

We obtain a direct sum of $m$ blocks, each the product of $m-1$ copies of $U$, one $Z_*$ and the packet identity, up to fixed tags and local reordering. Use the direct sum rule on those lifts, (5) and (8) to obtain
$$
 h_p(Y_*)\ge Z-12eX+0.9e\log m-o(1)\ge Z+78eX-o(1).                  \tag{11}
$$
For each $j$ the error separates into $U^{\otimes(m-1)}\otimes(\operatorname{Act}(C)-C_{\rm id})$ and $X_{m-1}\otimes\operatorname{Act}(U)$, with the appropriate tags. In the latter, deleting $j$ merely renumbers the other slots. Apply (7), (9) and the ordinary sum law over $2m$ terms. The price is at most
$$
 Z+L_c-c_0X+e\log m+w\log2+o(1)
 \ \le\ Z+L_c+(w+e)\log2+o(1).
$$
Folding once more to recover $Y_*$ from $Y$ and this error contradicts (10)–(11) for sufficiently large certificate primes.

**Margins.** Here is one check that the larger counts fit simultaneously. Put $R_1=2^{96}s^8$. Direct substitution gives
$$
 \max(J,C_{\rm mask},c_0^{-1},\log C_{\rm dim})\le R_1,\quad
 w,s_A,|MT_0|\le4R_1,\quad
 t^{-1}\le 2^8 R_1^2,\quad e^{-1}\le 2^{19}R_1^4 .
$$
For example $\lambda^{-1}\le128s^4$, $J\le 2^{17}s^2$ and $\log C_{\rm dim}\le110s^5$. Thus $\log4<\beta\lambda B/4$, $L_c\le 10R_1^2$, and the potentially largest ratio cost satisfies
$$
 \frac{|MT_0|\,6QRB}{eX}
       \le 2^{290}s^{-58}\le 2^{-174}.
$$
The remaining terms $L_c+(2w+e)\log2+(s_A+G_0)n\log C_{\rm dim}+|MT_0|(n+1)$ are bounded by $40n R_1^2<eX/2$ using $B=2^{24}R^6$. These estimates prove the asserted margins and complete the proof.

## 7. Exact boundary

The proof removes the need to identify the motion on distinct branches and isolates the scalar motion problem from the price comparison. In the new form the arithmetic simulation is an approximation to an *image* at one site, while the geometric success criterion is a *rank* after compression. Both tests allow cancellation among the summands in (1). The field weights and the single prime supporting all tests remain necessary parts of this argument.

For the rational labels the published [interpolation and repair](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/releases/abc-isigma1-v1.0.0/abc.tex#L1816-L1958) use a common grid of integral offsets. In the algebraic contracts, divisibility at a selected place does not imply membership of normalized offsets in that grid. The [small two-step example](https://github.com/elliotglazer/peano-proofs/blob/e945f985cb5703a533e0c36dc94038e7cdee061b/research/abc-three/followup/TESTS.md#L5-L28) already separates these conditions. The present proof does not supply (4) and the simulation at the required heights for those labels. The conditional three-level implications in *Peano Proofs* therefore remain conditional here. The proof uses the public mathematical statements and selected proof steps, without a new formal derivation in PA, $I\Sigma_1$ or Lean.

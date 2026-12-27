# Ordered cut bounds and a growing prime sum

**F0.7a / F0.7b · AP-007. Proposed by @artuskg (AI-assisted research).** Integrated as a scoped native interval bound and abstract example. Proof base [6ae95adc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/6ae95adc19e0a76d038f3dac640a7ef2c4f09616).

How long a segment of the moving masks must one test to control the total ordinary arithmetic loss? There are two answers.

* **On the original diagram**, at the level of the ordinary groups in [AP28P §§2–3](reverse-signed-passage-on-the-original-zigzag-and-four-strip-deficit.md), the capped length decomposes into nonnegative contributions indexed by intervals. In particular all adjacent two-source defects together give a lower bound. Splitting the list into a bounded number of pieces loses only a bounded arithmetic allowance, uniform in the number of masks and the cap. This yields a test using any fixed positive fraction of the list.
* **For the abstract data specified below**, that scale is sharp. For **any** prescribed nonnegative horizon $w(n)=o(n)$ there is one fixed measured system and a sequence of shrinking displacements with growing grids on which every segment of at most $w(n)$ steps has exact equality of its ordinary source sum and its wide source. Its own four-strip deficit tends uniformly to zero in the all-prime sum. The full prime sum diverges already at depth one. Even the largest single prime contribution, with arbitrary depth, tends to zero. On other grids of this same system the adjacent defects alone give divergence.

The second assertion persists with complementary zero arms, a single integral involution, a primitive return, standard Gaussian ranks in each frame, primitive pair sums, positive separated raw reads and **all** the [AP-006.2 §2](../intrinsic-comparison/geometry-from-prime-power-tests.md) ordered tests on the specified names. In fact we prove the bound without its extra filtered-column entropy term. On the example, solving the flat tests freshly gives exactly the reductions of the ordinary passing group, even for arbitrary sublists. Recovery and the magnitude of the ordinary index are separate questions.

The counterexample concerns an abstract two-frame system. The transition on the physical word, the held score and copy laws, and the full three-row signed output are outside the example. The actual native uniform bound and the unrestricted integral comparison remain open.

## 1. A length indexed by intervals

Let $L_0\subseteq\cdots\subseteq L_{n-1}=D$ and $D=R_0\supseteq\cdots\supseteq R_{n-1}$ be subgroups of an abelian group. Here $L,R$ denote flags, independent of the names of the EX vertices. For $0\le s\le t<n$ put
$$
 K_i=L_i\cap R_i,\quad E_{s,t}=L_t\cap R_s,\quad
 G_{s,t}=E_{s,t}/\sum_{i=s}^t K_i,\qquad G=G_{0,n-1}.
$$
Use ordinary groups throughout. For $q=p^h$ take the subgroup killed by $q$ and write $f(s,t)=\ell_p(G_{s,t}[q])$, with zero for $s\ge t$. Assume finite additive lengths on the bounded subquotients in use. For a unit lattice of rank $N$ in our example the convention is $\log_p|\cdot|/N$, with the same ambient normalization for every subquotient.

For $1\le i<n$ define $A_i=D/(L_{i-1}+R_i)$ and set $B_i=D/(L_i+R_i)$ for $0\le i<n$. There is an exact sequence
$$
 0\longrightarrow G\longrightarrow\bigoplus_{i=1}^{n-1} A_i
 \xrightarrow{\partial}\bigoplus_{i=1}^{n-2} B_i\longrightarrow0 ,
 \qquad (\partial a)_i=a_i-a_{i+1}\pmod{L_i+R_i}.                 \tag{1}
$$
The first map sends a representative to all its classes. Each $K_j$ goes to zero. If all classes of $x$ vanish, start with $x\in L_{n-1}$. At stage $i$ write the residual in $L_i$ as $l+r$ with $l\in L_{i-1}$ and $r\in R_i$. Subtract $r\in K_i$ and continue down to $K_0=L_0$. For a compatible tuple lift its first class. Having lifted through $i$, write the difference of that lift and a representative of the next class as $l+r\in L_i+R_i$. Subtracting $r$ fixes the next class and preserves the preceding ones. Surjectivity of $\partial$ follows successively from $A_{i+1}\twoheadrightarrow B_i$. Empty lists cause no exception, including $n=1$.

Inside the kernel in (1), $G_{s,t}$ identifies exactly with tuples supported in slots $s+1,\ldots,t$. Indeed its elements vanish elsewhere. For the kernel on $E_{s,t}$ the same subtraction works from $t$ to $s+1$, staying inside $R_s$, and ends in $K_s$. Conversely, take a lift of a supported tuple. Remove slots above $t$ by the subtraction just used. Starting with the resulting element of $L_t$, remove slots $1$ through $s$ in increasing order. At step $i$ the residual is in $R_{i-1}$, so its decomposition $l+r\in L_{i-1}+R_i$ allows subtraction of $l\in K_{i-1}$. The result lies in $E_{s,t}$. This proof also gives the support statement after taking $[q]$, by injectivity. At no point is right exactness of $[q]$ needed.

Let $T_{s,t}=G_{s,t}[q]$ in $G[q]$. Intersecting the two shortened supports gives $T_{s+1,t-1}$, so
$$
 \mu_{s,t}=f(s,t)-f(s+1,t)-f(s,t-1)+f(s+1,t-1)
 =\ell_p\big(T_{s,t}/(T_{s+1,t}+T_{s,t-1})\big)\ge0 \quad(s<t).
$$
Single slots of the tuple correspond to $t=s+1$. Summing differences gives
$$
 f(a,b)=\sum_{a\le s<t\le b}\mu_{s,t},\qquad
 \sum_{s<i\le t}\mu_{s,t}
 =\ell_p(\operatorname{im}(G[q]\to A_i[q]))\le\ell_p(A_i[q]).        \tag{2}
$$
For the second identity a tuple zero at $i$ splits at that zero into two compatible tuples, supported on the two remaining sides. This gives the kernel $T_{0,i-1}\oplus T_{i,n-1}$. In particular
$$
                  \sum_{i=1}^{n-1} f(i-1,i)\le f(0,n-1).             \tag{3}
$$
The adjacent groups in (3) are the actual relative quotients $(L_i\cap R_{i-1})/(K_{i-1}+K_i)$, even though neighbors share a source. Formula (2) asserts no interval decomposition into cyclic summands over a prime-power ring.

## 2. A test on the original moving sources

Keep the unstrengthened zigzag of [EX](one-crossed-pair-compresses-the-actual-moving-terminal-family.md) and [AP28P](reverse-signed-passage-on-the-original-zigzag-and-four-strip-deficit.md), including both special leaves, the same held product and full original right observation. Write $A_i^{\rm head}=(a_i,b_i]$ and $T_i=(f_i,e_i]_{\rm term}$, $0\le i\le n$, with the $a_i,b_i$ increasing, $a_n<b_0$, and $T_i$ decreasing. Let $F$ denote earlier-frame reads. In §1 take
$$
 D=K_*=T_0\cap\ker F_{(a_n,b_0]},\quad
 L_i=D\cap\ker F_{(a_{i+1},a_n]},\quad
 R_i=D\cap T_i\cap\ker F_{(b_0,b_i]}\quad(i<n).
$$
Then $E_{s,t}=T_s\cap\ker F_{(a_{t+1},b_s]}$ and $K_i=E_{i,i}$. These follow by adjoining contiguous zeros in the **earlier** frame. The group $G$ is the ordinary $K_*/U$ of AP28P. The argument works in its ordinary exact setting with its held lengths. All the maps above use finite sums, intersections, quotients and kernels. The proof by representatives can equivalently be read as identities of subgroup relations before taking measured lengths.

Each $A_i$ has a uniform bound $C$ on $\sum_p\log p\,\ell_p(A_i[p^h])$. Here is the certificate. Inclusion of $D$ into the original unit embeds $A_i$ into the ambient quotient by
$$
                 L_{i-1}+R_i=E_{0,i-1}+E_{i,n-1}.
$$
Each summand $T\cap\ker F_{(a,b]}$ has one variable $u\in P(e)$ equal to $v\in Q(f)$ and to $z+w$ for $z\in P(a)$, $w\in R(b)$, using the original common upper $P$ and the terminal and earlier tails $Q,R$. Stack the two pairs of equations $u-v,u-z-w$ with the one output $u_1+u_2$. With just those eight elementary inputs the five-row stack $J$ has $\det(I+JJ^t)=253$. Retain the fixed held guards if represented separately, with the same additional equations and elementary columns for each instance. The fixed normalized cost follows from [FN §2](uniform-signed-ordinary-excess-on-the-full-original-ex-comparator.md) and AP-006.2 (5) on this augmented stack. In the eight-input convention one may take $(\log 253+13\log 2)/2$. There is no new charge for the length of either side.

Let $\mathcal D(I)=\sum_p\log p\, f(s,t)$ for $I=[s,t]$, at the chosen cap. For any division of the $n$ masks into $k$ disjoint consecutive nonempty segments $I_j$, equations (2) give
$$
       \sum_j\mathcal D(I_j)\le\mathcal D([0,n-1])
           \le\sum_j\mathcal D(I_j)+(k-1)C.                          \tag{4}
$$
Each omitted interval crosses at least one division. The argument holds first on finite prime sets, hence for the nonnegative sum. For any fixed $0<\eta\le1$ the full uniform bound is therefore equivalent to a uniform bound for segments of at most $\lceil\eta n\rceil$ masks. One may cover by at most $\lceil1/\eta\rceil$ pieces. The necessary adjacent **sum** in (3) can be tested without a large simultaneous image.

By AP28P (4)–(5), under its marked hypotheses this is also the uniform boundedness question for the positive reverse signed ordinary excess, up to its fixed allowances. This use of AP28P preserves the ambient floor, the single index at 3 and the generic-rank subtraction in that article. [AP28J §3](full-carried-quotient-depth-recovery-and-adjacent-source-corrections.md) gives an adjacent correction kernel on the input side. Here (1) uses quotients of the two flags and (2) counts classes by the support they require. The inequalities do not assert that the required native sum is bounded.

## 3. A fixed two-frame construction

We now work **only** with the following abstract data. Units are finite free abelian groups in measurable fibers. In a fiber use its ordinary integral lattices, rational spans, and reductions. Average each normalized rank or length over one probability space. Thus each finite formula gives its literal fiberwise weight. In the construction a finite set of cuts partitions each block type into finitely many cases. Countable mixtures use the corresponding nonnegative integrals. In particular we use no determinant or index of an infinite matrix.

Use affine endpoints for $0\le u\le\omega_*$. For definiteness take
$$
 \omega_*=1/16,\quad a(u)=10+u,\quad b(u)=13+u,\qquad
 f(u)=29+u/16,\quad e(u)=31-u/16 .
$$
Use the common thin terminal band $T=(30-1/512,30+1/512]$. This imports the order and motions of the two pairs of endpoints. The scores are freely assigned. For a grid $u_i=i\omega/n$, $0<\omega\le\omega_*$, evaluate these four functions at $u_i$ for the notation in §2.

**Integral frames.** Use $d$ pairs of basis vectors $x_\alpha,y_\alpha$ and also $16d$ auxiliary pairs. All $x$ have the same negative score within a fiber. All $y$ have positive scores. Write $x(v),y(v)$ for linear combinations and $q(v)=x(v)+y(v)$. The earlier basis uses $x,y$. The terminal one uses $x,q(Ce_\alpha)$ at the same respective scores, with $C$ an upper triangular integral involution in increasing positive-score order. It is the identity on auxiliary pairs, whose positive scores all coincide strictly below those of the $d$ pairs. We require $\|Ce_\alpha\|_2\le4$.

Both bases are unimodular with exactly the same prefix $P(v)$ for every threshold. At score zero the three groups $X=\langle x\rangle$, $Y=\langle y\rangle$, $Q=\langle x+y\rangle$ are pairwise complementary. The map
$$
             S(x(u)+y(v))=x(C(v-u))+y(Cv)                              \tag{5}
$$
squares to the identity and exchanges the earlier and terminal bands while fixing their common prefixes as subgroups. Indeed it sends $y(v)$ to $q(Cv)$ and $q(v)$ to $y(Cv)$. At any positive gap the terminal tail projects injectively and primitively along the earlier tail into the common prefix. Its $X$ coordinate alone is a subset of a unimodular basis.

Name all intervals of either frame, including rays, zero and full. Every pair of these names has primitive sum. An interval containing the negative grade is a common prefix. Otherwise the two intervals are in one basis or are primitive summands of complementary positive arms $Y,Q$. The auxiliary pairs are part of the unit in every test. Section 4 verifies the sharp determinant tests on this language.

**Active block.** Fix $M\ge4$, $m=M-1$, $d=2m+1$, a displacement $\Omega\le\omega_*$ and a uniform phase $0<\alpha<1$. Put
$$
          t_j=\Omega/2+(j+\alpha)\Omega/(2M),\qquad 0\le j\le m.
$$
In the positive register place $m$ receiver coordinates $r_j$ at $a(t_j)$, $1\le j\le m$, and $M$ donor coordinates $z,y_1',\ldots,y_m'$ at $f(t_j)$, $0\le j\le m$. These are labels of the $y$ basis, before applying (5). In receiver and donor order let
$$
 C=\begin{pmatrix}-I&A\\0&I\end{pmatrix},\qquad
 A=[\,e_1\mid D_m\,],\qquad
 D_m=\begin{pmatrix}
 3&-2&&\\ -1&3&-2&\\ &\ddots&\ddots&\ddots\\ &&-1&3
 \end{pmatrix}.                                                     \tag{6}
$$
The actual earlier receiver read of the terminal donors is $A$. Column squared norms of $C$ are at most $15$. Entries, row sums of absolute values and column sums of absolute values are uniformly bounded, hence so are the real operator norms of the two basis changes and their inverses. Auxiliary positive scores can be taken uniform on $(1,2)$ and the common negative score uniform on $(-2,-1)$.

## 4. Why the sharp ordered tests hold

Here is an independent sufficient construction for these tests. It applies to every paired block of §3. Let $N=34d$ be the unit rank. Take scalar integer columns $v_j$ in $b$ rows, each with one interval name $U_j$, in any order, ending at full rank. Write $a_j$ for the normalized rational rank increment of $v_j U_j$. We will prove for every choice $z_j>0$, with $H=\sum_j z_jv_jv_j^t$,
$$
 \sum_p\log p\sum_j \ell_p(P_j/(P_{j-1}+v_jU_j))
      \ \le\ \tfrac12\big(\log\det H-\sum_j a_j\log z_j\big).          \tag{7}
$$
Here $P_j$ is the primitive hull of the first $j$ vector columns of names, $P_0=0$, and lengths have divisor $N$. A full coordinate basis on full names can always be appended. The $P_j$ in this section are unrelated to score prefixes.

Choose a basis of each input as follows. Prefixes and earlier intervals are coordinate. A terminal band containing the auxiliary positive grade and no negative grade uses $q(e_\alpha)$ for an initial set of positive coordinates, since $C$ preserves that initial lattice. Any other nonempty terminal band without the negative grade omits the auxiliary pairs and uses $q(Ce_\alpha)$ in the $d$ original pairs. Call the latter scalar indices $J$. All chosen bases split over the original block and each auxiliary pair.

At each stage keep a maximal set of new independent columns $v_j\otimes u$ from these bases, preserving every prefix rank. Their square determinant in absolute value dominates the product of the successive indices before normalization. Indeed the new selected columns are independent modulo the previous rational span. Adjoining them to the previously selected lattice multiplies its index in the new hull by $[P_j:P_{j-1}+\langle\text{new columns}\rangle]$, at least the index for the full input.

Replace $v_j$ by $b_j=\sqrt{z_j}H^{-1/2}v_j$. Then $\sum_j b_j b_j^t=I$ and $s_j=\|b_j\|^2\le1$. This multiplies the determinant by $(\prod z_j^{Na_j}/(\det H)^N)^{1/2}$. It suffices to bound the resulting determinant by one.

On **one auxiliary pair**, selected columns are supported on $x$, on $y$, or equally on both. Expand by the top $b$ rows. The shared columns are divided between the two determinants in complementary ways. In each half the available scalar indices have no repetitions and all lie outside $J$. Cauchy–Schwarz on the choices, then Cauchy–Binet for each sum of squares, bounds the absolute determinant by
$$
  \det\Big(I-\sum_{j\in J} b_jb_j^t\Big)
       =\det\big(I-(b_i^tb_j)_{i,j\in J}\big)
       \le\prod_{j\in J}(1-s_j).
$$
The final inequality is Hadamard on a positive semidefinite matrix.

On the **original block**, first choose the half for every selected column indexed by $J$. There are $r_j\le d$ such columns at $j$. In its assigned half each has norm at most $4\sqrt{s_j}$. Keep them fixed while expanding the other shared columns. In each half those other available columns, including mandatory coordinate columns, form a subset without repetitions of the tight frame $\{b_j\otimes e_\alpha\}_{j,\alpha}$ on that half. For fixed columns $W$, the sum of squared completed determinants using any subsets of a tight frame is at most $\det(W^tW)$. If $W$ is dependent every term is zero. Otherwise project onto its orthogonal complement and use Cauchy–Binet there. Thus Cauchy–Schwarz bounds the contribution of this assignment by the product of the fixed column norms across both halves. Summing the at most $2^{\sum r_j}$ choices gives $\prod_{j\in J}(8\sqrt{s_j})^{r_j}$.

The whole determinant factors over the blocks since the selection is a basis and each column is supported in one block. The auxiliary contribution is raised to $16d$. For $0\le s\le1$,
$$
          8\sqrt{s}\,(1-s)^{16}\le1
$$
by $(1-s)^{-16}\ge1+16s\ge8\sqrt{s}$ in the interior. Since $r_j\le d$, this proves (7), including zero increments by omitting zero powers.

The simple pair with $C=1$ by itself satisfies (7) by the auxiliary-pair argument with $J$ empty. Integrate (7) for **common** $v_j,z_j$ over the fibers, using finite prime sets first. Taking the infimum afterwards proves the ordered bound $K_V(a)$ with the averaged increments. The AP-006.2 finite-duration inequalities follow by its §5 squeeze, equivalently by successively enlarging the weighted columns to their prefix hulls. The local finite tests hold fiberwise by free modules and primitive names. This verifies the full prescribed ordered tests for intervals as input names. We do not declare every generated subquotient to be a new elementary name.

## 5. The ordinary index and the recovery check

Write $H_0=(a_0,b_n]_{\rm ear}$ and use the flat passing group and common image
$$
 \mathcal Q=\{x\in H_0:F_{A_i^{\rm head}}x\in F_{A_i^{\rm head}}T_i
                              \text{ for all }0\le i\le n\},\qquad
 \mathcal M=F_{H_0}T .
$$
For an ordinary subgroup $B$ in an indicated ambient $Z$ write $\delta_B=\ell_p((Z/B)[p^h])$. On (6) the earlier $H_0$ is all $m$ receiver coordinates, and $\mathcal M=0$.

Let $c_i=\#\{j:t_j\le u_i\}$. Receiver rows and donor columns are numbered $1,\ldots,m$ and $0,\ldots,m$ respectively. Test $i$ keeps rows $j\ge c_i$ and columns $j\ge c_i$. At $c_i=0$ the matrix $A$ is onto over the integers, by $e_1$ and the subdiagonal units. At $c_i=M$ there is no read. At $1\le c_i\le m$ the matrix is $D_{m-c_i+1}$. For every $k\ge1$,
$$
       \operatorname{coker}D_k\simeq\mathbb Z/d_k,\qquad d_k=2^{k+1}-1. \tag{8}
$$
Indeed the first basis vector generates by the subdiagonal. The determinant recurrence $d_k=3d_{k-1}-2d_{k-2}$ starts with $1,3$.

Take distinct nontrivial counts $c_i$ in any sublist. The map from $H_0$ onto the direct sum of their cokernels is surjective. Prescribe target classes at indices $c$ in decreasing order by adjusting receiver coordinate $c$, which generates its own cokernel and leaves the already treated suffixes unchanged. Thus
$$
 H_0/\mathcal Q_{\rm sublist}\simeq
 \bigoplus_{c\ {\rm distinct},\ 1\le c\le m}\mathbb Z/d_{m-c+1}.       \tag{9}
$$
In particular coprimality between different determinants was never assumed. For fresh tests modulo any integer $q>0$, each of those classes must belong to $q$ times its cokernel. By simultaneous surjectivity one can subtract $q$ times **one** integral receiver to kill all classes. Hence the fresh intersection equals the ambient reduction of the ordinary passing group.

There is also exact recovery for the **sum** of the conditional sources $K_i$. Bin $i$ is $(u_i,u_{i+1}]$. When it contains a donor, the read on $T_i$ of the required zero rows $j\ge c_{i+1}$ is onto. For $c_i=0$ use $A$. Otherwise the columns starting at $c_{i+1}-1$ give a triangular unit minor with subdiagonal entries $-1$ of $D_m$, unless the output is empty. Hence every fresh kernel there lifts. An empty bin following a nonempty one, with no intervening change, has its kernel contained in that earlier kernel, also freshly. Empty bins before the first change have kernel $\ker A$, contained in the first active kernel. With no changes all kernels are $\ker A$. Thus the sum and any fixed read of it recover exactly. An individual redundant kernel need not lift. For example after losing $z$ alone an unchanged test can require $D_m y=0$, which has extra solutions modulo a prime dividing $d_m$.

## 6. Which intervals carry the index?

First set $\omega=\Omega$ and $n=2gM$ with $g\ge1$ an integer. Up to a null set of phases, donor $j$ leaves in bin
$$
         h_j=gM+gj+\lfloor g\alpha\rfloor,\qquad 0\le j\le m.
$$
All receivers move during the grid, so $D=K_*$ is the full donor group. In (1), $L_i$ consists of donors whose read is supported on the receivers with $h_j\le i$, and $R_i$ consists of the donor coordinates with $h_j\ge i$. Map by $A$ and delete the free prefix of rows. Since $A$ is onto, for $h_{j-1}<i\le h_j$ we get
$$
                A_i=\operatorname{coker}D_{m-j+1}\qquad(1\le j\le m).
$$
All other $A_i$ vanish. In the strict interior $h_{j-1}<i<h_j$, $B_i$ is the same quotient and both maps to it are identities in these coordinates. At $h_j$, $B_{h_j}=0$ by the unit minor used in §5, including the surjective first read and the empty last one. Thus the tuple in each gap must be constant and distinct gaps are independent. The interval contributions in (2) are exactly
$$
 \mu_{h_{j-1},h_j}=\frac{\min(h,v_p(d_{m-j+1}))}{34(2m+1)},\quad
         1\le j\le m,\qquad \mu_{s,t}=0\ \text{elsewhere}.            \tag{10}
$$
For example, $M=4$, $g=4$, $\alpha=2/5$ gives bins $17,21,25,29$ and the three orders $15,7,3$. The index is $315$, and at depth one the prime $3$ counts twice. Each single pair of consecutive masks has zero relative defect.

A full gap requires $g+1$ masks. At $g=1$ the adjacent sum in (3) is exact. Repeating an intermediate mask changes the required span of a class even though the full quotient need not change.

For clarity the same loss is visible in the **ambient four-strip image** on these grids. Use the ordinary map
$$
 \Phi=(\Pi_\Lambda,F_{J_\partial}),\qquad
 \Lambda=(f_0,f_{n-1}]_{\rm term}\oplus(e_{n-1},e_0]_{\rm term},\qquad
 J_\partial=(a_1,a_n]_{\rm ear}\oplus(b_0,b_{n-1}]_{\rm ear},
$$
from $D$ to the four bands, with $V=\Phi D$ and $W=\Phi\sum K_i$. The earlier read on this block retains every receiver. The terminal read retains every donor except possibly the last. In the latter case the last column of $D_m$ is primitive because it contains $-2,3$. Reading the retained coordinates first shows that $\Phi$ is injective with primitive image. Consequently $\delta_W=f(0,n-1)=\delta_{\mathcal Q}$ by (9)–(10).

For an arbitrary grid on the active block the two one-prime estimates below will also be useful.

1. The full flat deficit is bounded by the sum over all the factors in (8), divided by $N$. So is $f(0,n-1)$. For the latter, retain just one $K_i$ per nonempty bin, using the inclusions in §5. If some bin changes, let $b$ be the last receiver index that moves, or $0$ if only $z$ moves. The wide group maps onto $\mathbb Z^b$ by $A$ with all subsequent rows zero. For the compressed list the first right flag is full there and the last left flag is full. In detail, restrict the flags of §2 to the nonempty bins. At each division the next bin starts at a donor $j\ge1$, with all receiver rows before $j$ already passed. In $A_i$ of (1), project to rows $j,\ldots,b$ and append zeros through $m$. Modulo $D_{m-j+1}$ this is onto by the first coordinate. Its kernel is the preceding left flag plus the next right flag, since an integral solution on the suffix, including the appended zeros, belongs to the wide group and uses only the remaining donors. These $j$ are distinct. Equation (1) gives the bound, also when there is just one bin or no change.
2. The kernel of $\Phi$ is in every $K_i$, so $0\le\delta_W-f(0,n-1)\le\delta_V$ by the ordinary quotient sequence. There is a constant independent of the block for $\sum_p(\log p)\delta_V$. Stack the zero rows beyond $b$ with the earlier and terminal reads. In this basis each column has norm at most $4$, since the two earlier row sets are disjoint and there is at most one terminal entry. The index of the full image in its hull divides any nonzero maximal-rank minor. Intersecting the hull with zero in the constraint rows bounds the desired projected index by that full index, as in AP-006.2 (11). Hadamard gives at most $M\log4/N$ after normalization. With no changes $\Phi=0$ on the block.

## 7. One stock, including the small scales

For each odd prime $p$ let $d$ be the order of $2$ modulo $p$ and $e=v_p(2^d-1)$. The valuation of $2^k-1$ is zero unless $d\mid k$, and then it is $e+v_p(k/d)$. This follows by the binomial formula, first raising $1+p^e u$ with $p\nmid u$ to a power prime to $p$, then observing that each $p$th power raises the valuation by one. Therefore
$$
    (\log p)\sum_{k=2}^{M} v_p(2^k-1)
      \le \frac M d\left(e+\frac1{p-1}\right)\log p\le 2M\log2.       \tag{11}
$$
At $2$ the sum is zero. This bound is simultaneous in the prime and controls every cap.

In the opposite direction, for each prime $r\le M$ choose any prime $p_r\mid 2^r-1$. Its order is $r$, so the $p_r$ are distinct, $p_r\ge r+1$, and it contributes at least $\lfloor M/r\rfloor$ copies at depth one. Hence
$$
 \sum_{p}(\log p)\sum_{k=2}^{M}{\bf1}_{p\mid2^k-1}
   \ \ge\ \frac M2\sum_{r\le M,\ r\ {\rm prime}}\frac{\log r}{r}
   \ \ge\ \frac M2(\log M-C_0).                                      \tag{12}
$$
Indeed $\log(M!)\le M\sum_{r\le M,\ r\ {\rm prime}}\log r/(r-1)$ by counting prime powers, $\log(M!)\ge M\log M-M$, and $\sum_{j\ge2}\log j/(j(j-1))$ converges.

**Fix the system before testing grids.** Given $w(n)=o(n)$ as above, set $\rho_1=1/4$ and recursively choose
$$
 \Omega_s=\rho_s\omega_*,\quad M_s=2^{1/\rho_s^2},\quad
 n_s=2g_s M_s,\qquad \rho_{s+1}=\rho_s/(4n_s).
$$
Choose the positive integer $g_s$ so that $w(n_s)<g_s$, possible since $M_s$ is already fixed. Reciprocals of the $\rho_s$ are integers. Give block $s$ with parameters $\Omega_s,M_s$ and uniform phase mass $\varepsilon\rho_s$, with one small fixed $\varepsilon>0$. The remaining mass is completed below.

On **either** grid $n_s$ or $2M_s$ at $\omega=\Omega_s$, earlier blocks see no change, and every later block makes all its changes inside the first bin. In the former case $G=0$ and the flat group is full. In the latter $K_0$ is the full donor group, $G=0$, and the flat group is again full. The four-strip images there are primitive, respectively zero or the full terminal coordinate read. For every subsegment $G_{a,b}$ injects into $G$. Thus on the first sequence every segment of at most $w(n_s)$ steps ($b-a\le w(n_s)$) has $G_{a,b}=0$. Indeed the only possible nonzero full group is finite on the active fiber and (10) leaves no torsion in those segments. For such a segment its own four-strip map uses indices $a,b$ in place of $0,n-1$, so its source is $E_{a,b}$ and its ordinary image already equals the projected wide image. The same stacked column estimate in §6 applies with the donor columns restricted to $T_a$ and zero rows beyond the last allowed row. In the earlier and later blocks the projected image is primitive since no change or just the complete first-bin change is present. The total weighted deficit of **each** short four-strip image is therefore $O(\varepsilon\rho_s)$ uniformly in the interval. This estimate is per interval. On the second sequence the adjacent sum is exact. On both, after averaging, (12) bounds the full depth-one loss below by
$$
                   \frac{\varepsilon\rho_s}{136}(\log M_s-C_0)
                         \ \longrightarrow\ +\infty .                \tag{13}
$$
The factor $136$ uses $N=34(2M_s-1)\le68M_s$. By (11) and §6 the supremum of the **single** weighted contribution over all $p,h$ tends to zero, even uniformly in $n$ as $\omega\downarrow0$. Indeed only blocks with $\Omega_s/2\le\omega$ can contribute, and their masses sum to $O(\omega)$. Every fixed number of flat tests has total all-prime cost $O(\omega)$ with a constant depending on that number, by (9) and $\log d_m\le M\log2$. Each finite grid has finite all-prime cost by the same estimate, §6 and the bound on the number of divisions.

### Completing the remaining mass

We give details to keep the two other moving bands and separated raw reads live, and to specify precisely the marginal claim.

* At mass $\varepsilon$ add a paired block of the form in §3 with three original pairs. Place one receiver uniformly on $(10,13+\omega_*]$, and two donors independently and uniformly on $(29,31]$ and $T$ respectively. In (6) replace $A$ by $[1\ \ 1]$. Use the same auxiliary and negative score distributions. The second donor stays in $T$ and supplies every full receiver read, so $\mathcal Q=\mathcal M=H_0$ in this block. If the receiver is in $(a_n,b_0]$, $K_0=D$ is the zero-read kernel. If it lies to the right of $b_0$, again $K_0=D$. If it lies to the left of or at $a_n$, $K_0$ contains the difference of the two donors and $K_{n-1}$ contains the second donor. Thus the sum fills $D$, integrally and freshly. The same reasoning applies on every segment. A wide source has the second donor alone or both donors available before imposing its zero read. If a zero is required, its kernel is zero or the difference line. If none is required, a right-side receiver permits the first source, while a left-side one always permits the second donor in the last source, and the difference, when available, in the first. The whole and segment four-strip images are primitive. Use the difference, when available, for the terminal read and the second donor for the receiver read. In the zero-read case only the difference can contribute. For any subintervals $I\subset(10,13+\omega_*]$, $J\subset(29,31]$, the raw read from the terminal $J$ to the earlier $I$ at any first prime layer has rank at least
$$
             \frac{\varepsilon |I|\,|J|}{102(3+\omega_*)\,2}.
$$
This counts the first donor alone. It is an unconditional read estimate, without an overlap zero.
* The score measure of the mass so far is compactly supported with a density bounded by a constant times $\varepsilon$. For the active positive coordinates, each $t_j$ has density $2M_s/\Omega_s$ on one cell, with disjoint interiors within its register. The factor $1/N$ cancels the size $M_s$, and the affine slope contributes at most $16$. The displacement intervals $(\Omega_s/2,\Omega_s]$ are disjoint between blocks and the mass factor is $\varepsilon\rho_s$. All other scores have fixed bounded densities and summable weights. Each fiber puts half its rank on each side of zero. Choose $\varepsilon$ small enough that this density is dominated by the standard Gaussian density on the support and the used mass is less than one.
* Fill the residual with simple pairs $x,y$, $C=1$. Draw their scores from the negative and positive halves of the residual measure, respectively, each renormalized to a probability law. This gives the exact standard Gaussian rank law in both frames. On these pairs the separated earlier read of a positive terminal donor is zero. The flat tests just set the observed earlier coordinates to zero. Their union covers $H_0$ on the full list. The common image is zero, the sum fills the wide source and the terminal coordinate image is primitive. These statements hold at every reduction.

These additions contribute zero to all the deficits in (13). Each of the four bands has nonzero movement for $n\ge2$. In fact the masks are pairwise incomparable in positive weight. For $i<j$ the added three-pair block can have its receiver above $b_i$ and its first donor in $T_i\setminus T_j$, witnessing $K_i\not\subseteq K_j$. A receiver in $(a_{i+1},a_{j+1}]$ lets the second donor witness $K_j\not\subseteq K_i$. Both events have positive probability. It has one fixed involution and one table of named weights for all grids once the horizon is fixed. The construction does not assert a realization by a physical tensor word.

## 8. Scope, prior comparisons and replay

[AP27FS's two-frame example](abstract-two-frame-diagonal-reverse-obstruction.md) already gives growth at depth one under fixed-format bounds, using large independent donor coefficients in the confining comparison. [Shared split prime escape](../intrinsic-comparison/shared-split-prime-escape.md) distinguishes a bounded moving charge from fixed-prime data for a fixed mixed map. The change here is a bounded transition and the sharp ordered tests on **one** system, with an unbounded all-prime loss localized at a controllable interval length. Even a perfect fresh-to-ordinary test on the flat outputs misses this magnitude. Related prime escape examples include [a nested root refinement](../intrinsic-comparison/nested-native-prime-escape.md) and [the fixed group-ring operator](../intrinsic-comparison/group-determinant-prime-escape.md). The construction here also retains the abstract form of the [single return](one-physical-involution-return-for-the-native-successor-strips.md) and the [primitive returned flag](fixed-bulk-certificate-and-thin-boundary-residue.md).

For the original question, (2)–(4) localize what a new joint estimate must control. Bounds on each adjacent comparison in isolation will not sum by themselves. The native interval estimate still needed is a uniform prime-weighted bound on the contributions $\mu_{s,t}$ within segments of one fixed positive fraction of the growing list. Neither the native transition nor the full physical compatibility is reconstructed by the abstract axioms here. No claim on physical unboundedness, the crossed augmentation, degree or manuscript integration is made.

**Replay.** From the repository root run

```sh
python3 -I -B research/foundations-rebuild/check-growing-cut-prime-sum.py
```

The [checker](check-growing-cut-prime-sum.py) uses only the standard library. The run with Python 3.12.16 tested all subsets of the drop counts at $1\le m\le6$ with and without repetitions, including 498 grids with at least one bin. It compared the separate integer witness equations with 160 direct enumerations modulo $2,3,4,7,9$ on the small grids. The matched grids with $2\le m\le7$ and gaps $1,2,4,7$ gave 28,322 subsegments. There were 1,350 additional three-pair segment checks, 1,716 unrelated flag cap checks and 162 rational determinant comparisons. It tested the valuation formula for odd primes through 127 and exponents through 256. The final output was `Exact finite controls passed.` These computations are finite controls. The universal assertions rely on the arguments above. Independent mathematical review, manuscript build and Lean verification have not been performed.

**Pins.** At the proof base above the direct comparison inputs have these Git blob IDs.

| Input | Blob |
| --- | --- |
| AP28P §§2–3 | `5a23da033de7cac4931ddfb7aa85b0c71ffe4df2` |
| EX §§1–2 | `4f78b9b697587add1dd64d147ed4f3983f0226dd` |
| FN §2 | `08246384f4fa8b59fe0f44b4275c31c4d3f87c07` |
| AP-006.2 §§1–2, 5 | `e866031754f1ee54a05b34506185534e38e58f00` |

No pending proposal is used as a lemma.

## Integration note

Contribution by **@artuskg**, with the original AI-assistance disclosure above; [PR #82](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/82), reviewed at `e307f36c6b9c8ee0d0517ff2169211353199368d`. The accompanying finite controls replayed successfully; this is not a Lean verification or an unrestricted comparison theorem.
Write \(M_{s,t}=\sum_p(\log p)\mu_{s,t}\) for the nonnegative interval weights of §1 at a fixed cap. Summing the per-cut mass bound over all \(n-1\) cuts gives \(\sum_{s<t}(t-s)M_{s,t}\le(n-1)C\). Hence intervals spanning at least \(\eta(n-1)\) carry weight at most \(C/\eta\), uniformly in the cap. Any native divergence must accumulate on shorter intervals. This consequence does not transplant the abstract sharpness example to the physical word system.

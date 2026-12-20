# The integral pencil of the 181 readers

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b1ba593e1ffd71fbbaf7e490231d02449f8f8ab8/research/foundations-rebuild/the-integral-pencil-of-the-181-readers.md).*

**AP-007.12b.** There is one integral basis for the old alternating return and its [original four-copy repair](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0f393b98f966e9a48aa042d21852684ad008264/research/intrinsic-comparison/sixteen-letter-max11-k-prime-seven-four-copy-repair.md). After removing their common radical, six coordinates carry the entire change. Their equations give an arithmetic curve. The module on this curve separates one crossing at 7 and keeps the two crossings at 2 intact in the affine chart. Its pairing detects the conductor. The original word coordinates give a real metric for the same family. These assertions precede any choice of price.

This uses the actual old core, mediation and weights from the pinned construction. The repair here has coefficient peak 590. It differs from the later short weights. The basis change below is for simultaneous **evaluation of the two forms**. It need not preserve individual stock labels. We retain the embedding back into the named dual reader lattice for the metric. No assertion of a full marked inverse or a physical symmetry is made.

## 1. One basis for the family

Let $R$ be the head-stable reader lattice in one quarter. Its ordered basis consists of three groups of 25 OR1 readers, six groups of 16 OR3 readers, and five groups of two K readers. Write $A,B$ for the original and repaired alternating matrices on it. Put $C=B-A$ and
$$
                      H(s,t)=sA+tC.
$$
Thus the old map is at $[1:0]$, the repair at $[1:1]$, and the pure correction at $[0:1]$. For $s=1$ the parameter multiplies all eight added direct blocks and their true signed mates by the same scalar. This preserves the homogeneous linear carry and head equations checked on those blocks. The homogeneous pencil itself is a family of forms. Scaling the whole core need not preserve extra normalizations of the source construction.

Put $J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$. By **constant integral unimodular congruence**, the pencil is
$$
 \boxed{\quad 0_{163}\ \oplus\ (sJ)^{\oplus6}\ \oplus\
  \begin{pmatrix}0&M\\-M^t&0\end{pmatrix},\qquad
 M=\begin{pmatrix}
  8t-7s&14(t-s)&0\\
  2(t-s)&4(t-s)&s\\
  14(t-s)&28(t-s)&0
 \end{pmatrix}.\quad}                                                \tag{1}
$$
This remains a congruence over every coefficient ring, including at the bad primes. The Pfaffian on the last 18 coordinates in the displayed order is $28s^7t(t-s)$.

Here are the small integral certificates and the argument producing the congruence. A [replay](check-integral-return-pencil.py) verifies the certificates directly and constructs a change of basis. In $R^\vee$ take the saturation $Y$ of the sum of the two column images. The unsaturated sum has rank 18 and invariant factors $1^{16},2,14$ in $Y$. Put $W=R/\operatorname{Ann}(Y)$, so $W^\vee=Y$. In formulas use $Y$ also for a matrix of basis columns. With
$$
              A=YaY^t,\quad B=YbY^t,\quad c=b-a
$$
the compressed forms are integral because $Y$ is primitive. The common radical is primitive of rank 163. A section of $R\to W$ completes any basis on that radical.

Consider in $W$ the three integral kernels
$$
              K_0=\ker a,\qquad K_1=\ker b,\qquad K_\infty=\ker c .
$$
Each two are orthogonal for the entire pencil. For instance $a$ and $b$ both vanish across $K_0,K_1$ and span the pencil. The replay gives the following restrictions in suitable bases.

| Lattice | Rank | Restricted pencil |
| --- | ---: | --- |
| $K_0$ | 2 | $4tJ$ |
| $K_1$ | 2 | $28(t-s)J$ |
| $K_\infty$ | 14 | $s(J^{\oplus6}\oplus 7J)$ |

The inclusion of their direct sum in $W$ has invariant factors $1^{16},2,14$. The four nonzero ordinary Smith factors of $c$ are all 2.

To see why these tests suffice, take the three kernel lattices as a reference sublattice. The six unimodular planes split off integrally by the form $a$. Denote the bases of the three remaining planes by $(u_i,v_i)$ in order $0,1,\infty$. At 2 the infinity plane splits off too. The 2-primary part of the overlattice modulo the reference lattice is an elementary group of order four. Its projection into the halves of either remaining plane is injective by primitivity of the other kernel. Thus it is the graph of an isomorphism of their halves. Every such isomorphism preserves the determinant modulo 2. At 7 the zero plane splits off by $c$, and the remaining group of order seven has nonzero projections in both other planes, again by primitivity.

We can therefore put the three extra generators in the form
$$
          (u_0+u_1)/2,\qquad (v_0+v_1)/2,\qquad (u_1+u_\infty)/7.
$$
Indeed prescribe the basis at 1 modulo 2 by the graph and its first column modulo 7 by the chosen generator. Prescribe the other projection at infinity. Each nonzero column over the residue field extends to a determinant-one basis. Lift simultaneously by elementary matrices and the Chinese remainder theorem. The indices account for the entire overlattice. In order, take as first three vectors $(u_0+u_1)/2,(u_1+u_\infty)/7,u_1$ and as last three $(v_0+v_1)/2,v_1,v_\infty$. Pairing them gives exactly $M$ in (1). Thus the model is also forced by the indicated kernel and index data for any pencil with these properties.

## 2. A curve, its modification and a perfect pairing

Set $s=1$, $S=\mathbf Z[t]$. The unit in the last column of $M$ splits off one more unit plane over $S$. We are left with the alternating block on
$$
 N=\begin{pmatrix}g&h\\ h&2h\end{pmatrix},\qquad
 g=8t-7,\quad h=14(t-1),\qquad
 f=\det N=28t(t-1).
$$
Indeed eliminate the other two entries of the second row using the last column. A left and a right basis change on $M$ give one congruence on its alternating block.

Let $D=S/(f)$. Define a second ring $D'$ in which just one condition is relaxed. View $D$ as the subring of
$$
 \mathbf Z_0\times\mathbf Z_1\times(\mathbf Z/4)[t]\times\mathbf F_7[t]
$$
of tuples $(z_0,z_1,P_4,P_7)$ with $P_j(i)=z_i\bmod j$ for $j=4,7$ and $i=0,1$. This follows from the sequence for the two ideals $(28)$ and $(t(t-1))$, whose intersection is their product. Retain all the conditions except $P_7(0)=z_0\bmod 7$ to get $D'$. The discrepancy at that point gives $D'/D=\mathbf F_7$ as a module, killed by $(7,t)$. In particular the conductor in $D$ is exactly $(7,t)$.

**Claim.** With the fixed zero block omitted, the cokernel of $H(1,t)$ is $(D')^2$ as an $S$-module. The center of its endomorphism ring is $D'$. Its alternating linking form, after a choice of sign on one factor, is
$$
             ((x,y),(x',y'))\longmapsto
              \frac{g(xy'-yx')}{f}\pmod S .                         \tag{2}
$$
The numerator lies in $gD'=(7,t)D\subset D$. Pick any lift to $S$ before division.

To prove this, put
$$
             \eta=(-2,0,2(t-1),0)\in D'.
$$
The two elements $\eta,1$ generate $D'$ over $S$, since $\eta$ has nonzero discrepancy. Also
$$
         \eta^2=-2\eta,\qquad g\eta=-h,\qquad h\eta=-2h.
$$
Multiplication by $g$ is injective on the product of the four component rings and $gD'=(g,h)D=(7,t)D$, using $2g-h=2t$ and $8t-g=7$. Thus
$$
                   \operatorname{adj}(N)
              =g\begin{pmatrix}\eta^2&\eta\\ \eta&1\end{pmatrix}
                  \quad\text{in }D'.
$$
The kernel of $(u,v)\mapsto u\eta+v$ on $S^2$ is precisely $NS^2$. One direction follows from the displayed relations. In the other direction the adjugate sends $(u,v)$ into $fS^2$, so $N^{-1}(u,v)$ is integral. This proves $\operatorname{coker}N\simeq D'$ and gives (2) by taking the inverse alternating matrix modulo integral entries.

Any $S$-linear endomorphism of $D'$ is multiplication by its value on 1, as is seen by multiplying by the nonzerodivisor $g$ and using $gD'\subset D$. The same argument identifies $\operatorname{Hom}_D(D',D)$ with the conductor. This proves the center assertion and perfectness of (2) with values in $f^{-1}S/S$. The change of curve can therefore be detected from the module itself. At $(7,t)$ one sees the direct sum of the two branches. At the two points $(2,t-i)$ the module is free over the still joined curve, with the full thickness 4 on the vertical part.

## 3. Specialization and finite readings

Over $S$ the Pfaffian ideal of order 16 on the rank-18 support is $(g,h)=(7,t)$ and that of order 14 is the unit ideal. Indeed there are seven unit planes and the remaining alternating block contains the entries of $N$. For every $t_0\in\mathbf Z$ the alternating factors of $H(1,t_0)$ on this support are
$$
     1^7,\qquad d=\gcd(7,t_0),\qquad e=|28t_0(t_0-1)|/d             \tag{3}
$$
including a zero factor at either endpoint. At 2 all variable length is in the last plane. At 7 and $7\mid t_0$ it occupies two planes. Over $\mathbf Z/p^n$ the image has length
$$
          14n+2(n-v_p(d))_++2(n-v_p(e))_+,
$$
where $v_p(0)=+\infty$. More generally for any $S$-algebra $T$ the cokernel on $W$ is $(D'\otimes_S T)^2$, and the kernel there is $\operatorname{Tor}_1^S((D')^2,T)$ by the injective two-term presentation. The fixed radical of (1) contributes separate free kernel and cokernel terms. Plain base change of the generic kernel would miss the jumping directions.

There is also a separate change of solutions on the **raw OR3** side, before restricting the return to stable free readers. Write $L$ for the pinned $113\times64$ system on a single positive receiver, $D_1$ for the 16 stable reader rows, $Z$ for the two tester rows and $P$ for the two observation rows of the [native observation](../intrinsic-comparison/sixteen-letter-max11-k-prime-seven-four-copy-repair.md#hidden-variable-observations-on-a-native-dyadic-receiver). The replay checks
$$
 \begin{gathered}
  \operatorname{Smith}_{\ne0}(L)=(1^{46},2,2),\quad
  \ker_\mathbf Z L=D_1^t\mathbf Z^{16},\\
  2P\subset\operatorname{row}_{\mathbf Z}(L),\qquad
  LZ^t\equiv0\bmod2,\qquad PZ^t=-I_2 .
 \end{gathered}
$$
Here inclusion of a matrix denotes inclusion of all its rows. For **every** commutative ring $T$ this gives
$$
           \ker_T L=D_1^tT^{16}\ \oplus\ Z^t(T[2])^2,\qquad
           T[2]=\{u\in T:2u=0\}.                                   \tag{4}
$$
Indeed Smith reduction identifies the quotient by the first summand with two copies of $T[2]$. In those coordinates $P$ factors through the quotient, and its right inverse given by $-Z^t$ there has coefficients reduced modulo 2. The two constant matrices on the quotient are already inverse over $\mathbf F_2$ and hence on every $T[2]$.

The source replay checks that $Z$ is killed by the original port readings and by the added block readings. Thus these extra variables are invisible to the return throughout the affine family and are read independently by $P$ on each of the six receivers. For $T=\mathbf Z/2^n$ they supply twelve extra bits. They should not be counted in (3).

## 4. The metric from the same words

Apply [AP-007.12a](integral-relations-and-their-determinant-lines.md) to the word presentations. Use the actual 64 word points for each OR block. For the [K presentation](reconstructing-the-k-side-of-the-labelled-repair.md) use the augmentation lattice of the five vertices on each of the 24 frames, in the four differences from the origin. Its Gram matrix on one frame is $I_4+\mathbf 1\mathbf 1^t$. These choices specify the retained points and equality maps. Transporting only the abstract free reader module loses this information.

Write $D_0,D_1,D_2$ for the original reader rows on the three types. The Gram matrix $G$ on $R$ has the following blocks with multiplicities $3,6,5$.
$$
 \begin{array}{c|c|c}
  &\text{block}&\text{determinant}\\ \hline
  \mathrm{OR1}&D_0D_0^t&377487360000\\
  \mathrm{OR3}&D_1D_1^t&136080\\
  K &2I_2&4
 \end{array}
$$
In the last line the readers are the differences at raw 83 and 67 on distinct frames. The quotient $W$ has dual metric on $Y$ given by $Y^tG^{-1}Y$. In particular, writing $\omega=\omega(s,t)$ for the 2-form and $\omega^{[i]}$ for its divided exterior power with Pfaffian coefficients, we obtain
$$
 \|\omega^{[9]}\|^2
  =(28s^7t(t-s))^2
     \frac{4530953128474636923693703898096794471}{1099045937267578125}. \tag{5}
$$
This is the top exterior form on $W$, pulled back to $R$. Formula (5) follows from (1) and the displayed determinant of the dual metric. In particular every prime in that rational coefficient has a finite index interpretation by AP-007.12a.

Both endpoints kill (5). To compare the actual surviving volumes put $p_i=\omega(1,i)^{[8]}$. The squares and inner product are
$$
 \begin{aligned}
 \|p_0\|^2&=22012530966304819016876084858598044/12460838291015625,\\
 \|p_1\|^2&=26373623048262805938817719764871942643467071173/49457067177041015625,\\
 (p_0,p_1)&=104127923320775794471363443048708044/4153612763671875.
 \end{aligned}
$$
Thus the ratio of norms is about $17374.38$. By (3) the corresponding primitive elements are $p_0/7$ and $p_1$, so for the primitive comparison the ratio is seven times as large. The squared cosine is about $6.67\cdot10^{-7}$. In particular the two primitive determinant lines in the same exterior space are very far from coinciding.

Here are two ways to reproduce the calculation. At either endpoint let $X$ be the 16 independent rows of the form chosen by a principal invertible minor with index set $I$, and let $q$ be the Pfaffian on $I$ in the same order. Then $p_i$ is the wedge of those rows divided by $q$. Both lie in the same top exterior line of the row space, and the coefficient on $I$ is $q$ for both. Hence the three pairings are determinants of $X_i G^{-1}X_j^t$ divided by $q_iq_j$.

Alternatively, let $U$ implement the congruence on $W$ in (1). Set $E=YU^{-t}$ and $F=E^tG^{-1}E$. The 16-Pfaffians of the model have the form $s^6 Z(s^2,st,t^2)^t$ for a constant matrix $Z$, since the correction has rank four. They can be interpolated at $s=1,\ t=0,1,-1$. The Gram matrix of the three coefficient forms after removing $s^6$ is
$$
             Z^t\big(\det F_{I,J}\big)_{|I|=|J|=16} Z .
$$
The replay computes this full matrix, checks both endpoints against the direct row calculation, and checks that the coefficient rows generate the lattice with diagonal $7,2,4$. Thus the metric and finite divisibilities use the same presentation. Integral congruence without $E$ would suffice for (1)–(3) but would lose the comparison in this section. Equation (4) itself uses the extra raw equations.

## 5. Reproduction and limits

Use Python with SymPy 1.14 and Node.js. From the repository root, with the original eight files present at the pinned versions, run

```sh
python3 research/foundations-rebuild/check-integral-return-pencil.py research/intrinsic-comparison
```

If a source has since changed, give the checker the directory of the [pinned sources](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/c0f393b98f966e9a48aa042d21852684ad008264/research/intrinsic-comparison) instead. It verifies the native script's blob ID, uses its seven further blob checks and all its assertions, and changes only the final report to export the matrices. The new steps are exact integer and rational operations. No numerical rank threshold is used.

The family distinguishes degeneration of a comparison from enlargement of the allowed readers under base change. The two effects at 2 in (3) and (4) have different sources. The curve calculation by itself does not construct an abstract price or select an equality pairing on an unpresented space. Paper proof with finite replay.

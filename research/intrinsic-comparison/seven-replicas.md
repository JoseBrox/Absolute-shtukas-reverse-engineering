# CP110-R. The seven-cut test on actual independent replicas

Main/D · F0.7a · [CP-110](../../checkpoints/CP-110-planar-and-replication.md) · [Graph obstruction](four-directions.md) · [Arithmetic on the packets](packet-arithmetic.md)

We distinguish three questions. Which incidence matrices give the **raw** harmonic cuts, which types occur on their finite samples, and which configurations persist under replication as **derived** steps? In the last question we allow the operation of keeping only a given cut of a filtration and assigning two scores. This uses just finite sums and intersections on the original rank model. A coarsening before convolution changes the question about unmodified Gaussian scores. We count normalized masses in the inner space, which equal the corresponding dimension masses after tensoring by the outer plane.

## 1. Independent amplitudes can be reorganized

Use the construction of [CP105-R §6](four-letter-filtrations.md) on any finite number of four-letter blocks. At a block take three opposite signed orientations of [CP108-R](independent-blocks.md), with the same positive amplitude in all three columns. The three lines can be permuted independently on each block. Let $\sigma^2=\sum_j a_j^2$.

**Fusion.** The joint limiting rank law of all three summed flags with **any finite lists of cuts on both sides** equals that of one harmonic block of amplitude $\sigma$. Equality holds for every fixed rational row test, over a fixed residue field for the corresponding reductions before saturation, and for fixed normalized length tests using sums, intersections and fixed maps over a finite local quotient. The limiting statements use the same ultrafilter. No identification of unbounded integral indices by this argument is justified.

Here is a quantitative coupling. Put $c_j=a_j^2/\sigma^2$. Sort the union of the sequences $l/c_j$, $1\le l\le n$, padding the shorter single sequence by zero coefficients. Undo the permutations of the triples by tensor products of integral changes and signs. The sorted squared amplitudes divided by $\sigma^2$ are $1/(H_n u_i)$ where $u_i$ is the $i$th ordered number. Counting terms below a level gives $u_i\ge i$. Consequently the squared distance between the unit coefficient vectors is at most twice the new mass beyond $n$ by the argument of CP105-R. The first $n$ include all terms $l\le nc_j$, since their count is at most $n$. Thus the squared distance is at most
$$
          \frac{2}{H_n}\sum_j c_j(H_n-H_{\lfloor nc_j\rfloor})
       \le \frac{2(1+\operatorname{Ent}(c))}{H_n}.                \tag{1}
$$
Indeed the omitted harmonic sum is bounded by the first omitted term plus the logarithm of the ratio of $n$ to that index. Couple the absolute Gaussian samples on matched positions. For each column separately uniform words restore independent normal signs. The average score is independent of the difference by equality of variances. The argument of CP108-R (2) bounds the expected normalized dimension difference by the square root of (1) divided by $\sqrt\pi$, uniformly in the cutoff. The same holds for free coordinate summands in an adapted basis over each finite local quotient. Telescope through the fixed row expression using the dimension or length formula. In particular fusion works even for finitely many packets varying with $n$ when the displayed entropy is $o(H_n)$ and the number of tested summed flags is fixed.

More generally record at each position the tuple of orientations across **all** columns, modulo a simultaneous permutation, and the ray of its nonnegative amplitude vector. Group identical records and apply (1) independently in each group, using its norm. This works for arbitrary amplitude patterns with a fixed finite set of records. Thus two lists with the same total squared amplitude on each record have the same joint limiting tests. Scalar Gaussian centers can be included if coupled with the same joint law independently of the absolute amplitudes. Zero columns are interpreted directly. This proves more invariance than replication by integer counts. It does not implement a general permutation mixing individual letters of a product alphabet. In particular sorting separately for the different columns is invalid.

As a consequence the uniform one-block theory and the harmonic one-block theory cannot be identified simply by matching the Gaussian marginal and then insisting on ordinary products. The unequal two-block powers in CP108-R collapse under (1).

## 2. A Boolean formula with no auxiliary cross-ratio choices

On a sample with $n$ nonzero positive weights $w_i$ and no zero signed sum let
$$
 r(J)=\sum_i w_i-2\sum_{j\in J}w_j,\qquad
 \mathcal H=\{J:r(J)>0\},\qquad h=|\mathcal H|=2^{n-1}.
$$
At the three positive thresholds $t_i>0$ put $\mathcal A_i=\{J:r(J)\ge t_i\}$, and for the upper cut at $-s<0$ put $\mathcal B=\{J:r(J)>s\}$. These are downsets. Let $A_i,B$ be their coordinate spaces in $\mathbb Q^{\mathcal H}$ and $B^c$ the space on the complementary coordinates in this same set. Ignore null threshold ties for continuous samples.

Use two square integral matrices on $\mathcal H$,
$$
 X_{I,J}=1_{J\subseteq I},\qquad Y_{I,J}=1_{I\cap J=\varnothing},\qquad
 Y=X\operatorname{diag}((-1)^{|J|})X^t .
$$
Both are unimodular by inclusion-exclusion and triangularity. The three zero cuts are coordinate axes and a graph. **The four inner spaces in order $(m_2,m_4,m_3,m_1)$ are**
$$
               (A_2,\ B^c,\ X A_3,\ Y X^{-1} A_1).               \tag{2}
$$
These are actual primitive representatives on the original tensor at this stage.

Indeed use words in $e_1,e_2$ with $e_2$ positions $J$ on the first half, and their complements on the second. For the third line use $e_1+e_2$ with complement $e_2$. Expansion of its high words gives the two blocks $\binom{X}{Y}$. Identify the two halves by $K=YX^{-1}$ from the first to the second. The third refinement projects to $Y A_3=X A_3$ by triangularity on a downset. The high and upper refinements give exactly (2). The projection inverse and its transports are integral. The same description therefore holds in every residue characteristic. In particular the second and third lower directions are both in coordinate position relative to the upper direction in their respective integral bases. The ranks of their intersections with $m_4$ are $|\mathcal A_i\setminus\mathcal B|$ for $i=2,3$ with no index cost. For $i=3$ use the triangular invertibility on $\mathcal B$ and on its complementary quotient coordinates, or simply change by $X^{-1}$ which preserves $B^c$. In the limit these normalized inner intersection ranks are
$2(\Pr\{\sigma Z\ge t_i\}-\Pr\{\sigma Z>s\})_+$ for standard normal $Z$. This is an exact expectation since the sets are nested and the random signs restore a normal.

For common thresholds $t_i=s=t$ avoiding ties put $A=A_i=B$, $k=\dim A$. In the splitting $A\oplus B^c$ write
$$
 Z=X_{21}X_{11}^{-1},\qquad P=K_{11},\quad Q=K_{21}.
$$
The last two spaces are the graph of $Z$ and the image of $\binom{P}{Q}$. For a rational $\lambda\ne0,1$ the four-line scalar multiplicity is exactly
$$
 \operatorname{rank}\big(\ker(Q-\lambda ZP)
       \xrightarrow{\ P\ } A \xrightarrow{\ Z\ } B^c
       \longrightarrow \operatorname{coker}(Q-\lambda ZP)\big).       \tag{3}
$$
To check, a forward map from the four-line type has axis vectors $(x,0),(0,Zx)$ with $x=Pz$ and $Qz=\lambda ZPz$. A reverse map is given on the second axis by a covector $v$ and on the first by $vZ$, with $v(Q-\lambda ZP)=0$. Their composition is the scalar $vZPz$. The rank of this pairing counts split copies by splitting off one at a time, as in CP108-D §4. In particular a determinant zero, or even the dimension of its kernel, can give a wrong count. Formula (3) is the simple summand test, not the algebraic multiplicity of a root.

An independent bound follows by counting dimensions. Every such copy uses one dimension inside $A$ and one outside. Its normalized inner mass is at most $2\min(k,h-k)/h$, with the same bound on the total of all regular packets with four complementary directions. In the limit replace $k/h$ by $2\Pr\{\sigma Z\ge t\}$. Indeed conditional word tail probabilities converge in mean square to these Gaussian tails. Two independent sign words on the same samples give a sum of independent centered pairs of covariance proportional to the identity, maximum deterministic weight tending to zero, with Gaussian tails for the summands. The two-dimensional Lindeberg theorem gives independent limiting normal coordinates. Equivalently condition on the relative signs, giving a bivariate normal with correlation of mean zero and variance bounded by the maximal squared normalized weight. This also proves that an **entire** raw equal-threshold law made only of complementary packets would require $t/\sigma=\Phi^{-1}(3/4)$. Formula (3) and (1) reduce the remaining positivity question to a single sequence of matrices. We have no proof of positive limiting mass of a fixed rational root for the unmodified Gaussian scores.

## 3. An actual scalar packet of positive mass

Take three **independent** signed packets of the harmonic system. On each keep the three zero cuts and give their two levels scores $+1,-1$. These are measurable two-step flags on the actual subobject space. Convolve across the three packets with one orientation per packet in each column, using all three orientations. Keep the three middle cuts, the three cuts at $2$, and the first upper cut at $-2$. These seven spaces are finite row expressions in the original elementary cuts. For example the middle space is the sum of the three intersections of two positive halves, and the top is the triple intersection. The upper space is the sum of the three positive halves. This description uses only disjoint packet intersections and sums and commutes with independent replication of the inputs.

Every finite stage of each packet is an integral copy of the standard triple tensored with a free multiplicity space by §2. Hence this **actual derived seven-cut law** is the following calculation with $n=3$ and equal weights, replicated with full multiplicity. For the order $\emptyset,\{1\},\{2\},\{3\}$ let $a$ be the empty word and $b$ the sum of the other three. Formula (2) gives
$$
            \langle a\rangle,\quad B^c,\quad
            \langle a+b\rangle,\quad\langle2a+b\rangle .
$$
Split $B^c$ integrally along the primitive $b$ and two coordinate complements. The inner plane $\langle a,b\rangle$ has ordered directions $0,\infty,1,1/2$. Its dimension mass is **exactly $1/2$**. The two remaining lines carry only the upper direction. The same law occurs at every finite raw stage with $n\ge3$ on positive-probability sets of amplitudes. For example choose the first three weights in $(0.95,1.05)$ and all remaining weights of total less than $0.1$. The cut decisions at $0,\pm2$ ignore the latter. This probability is not asserted uniform in $n$.

On the displayed lattice the only bad primitive pair is $(m_1,m_4)$, of index two per eight-dimensional outer unit. The sum of the six normalized inner pair costs, with normalization by **outer** dimension, is $(\log2)/8$. This is minimal over arbitrary common lattices even mixing the residual lines. Indeed project a lattice in the inner space to the parameter space of the first axis $a$ along the full second axis. The first components of the saturated diagonal and of the $2a+b$ graph live in that same projected lattice. More explicitly write the ambient space as $U\oplus V$ of dimensions $q,3q$, with a fixed rational injection $J:U\to V$. The two graphs are $J$ and $J/2$. Denote projected lattices by $P_0,Q_0$ and graph parameter lattices by $D_0,R_0$ respectively. Then $D_0\subset P_0$, $JR_0\subset 2Q_0$. The projection to $Q_0/2Q_0$ of the diagonal parameters $JD_0$ has rank at most the number of generators of $P_0/R_0$ over $\mathbb Z_2$, since the map kills $D_0\cap R_0$. This count is at most the index length for the pair of the second graph with the second axis. The deficit from $q$ of that rank bounds below the torsion length for the pair of the diagonal with the first axis, by Smith reduction in its rational saturation. Their sum is at least $q$. This argument incorporates the residual part without an error term. It proves sharpness.

**Consequence.** A rule forgetting the ambient lattice and replacing *every* two-direction face by its individually split model is inconsistent on this derived class, even with unlimited amplification. The defect is present on a derived sum inside $C_1$, even though elementary pairs of the original tensor flags can be exact. It is not a counterexample to the released field requirements. They need not make all rationally split derived sums primitive. Retaining the index is a constructive resolution on the packet domain below.

## 4. How broad are the derived examples?

With arbitrary rational row operations every rational graph type of CP109-G occurs on a derived summand. In independent packets the axis pair and diagonal give a rational identification between their two copies of a multiplicity space. This identification is definable by taking $x,y$ in the two axes and imposing $x+y$ in the diagonal. Iterate on disjoint packets to obtain $2^j$ coordinate pieces identified by flips of one bit, choosing the standard unit generators in the integral triple presentations. Restrict to any $n$ of the pieces with $2^j\ge n$, retaining two more binary factors for the inner and outer axes. The graph of any prescribed rational $n$-square matrix on the identified pieces is now a row expression by clearing denominators, introducing witnesses for the identifications and projecting the linear system. Use it as the fourth inner mark. With the full $2^j=n$ there is no restriction of ambient dimension. In particular $n=2$ realizes the sixth-root label of CP109-G3 on the entire object. This last assertion concerns the subobject language. It would be erroneous to infer that a general graph is a threshold of an original profile. The three-packet example of §3 does use genuine thresholds after the single sign coarsening.

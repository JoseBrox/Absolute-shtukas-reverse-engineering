# Two integral bases for the mixed determinant

AP-007.30q · Persistent · Paper proof

The sharp comparison for any number of mixed scores is equivalent to an estimate for just **two unimodular bases**. One basis carries only right cuts. The other carries only left cuts. The change of basis is a shear, and an error of smaller order than $\sqrt{\log d}$ per row in dimension $d$ suffices. In particular a bound with an arbitrary absolute additive constant per row on these two bases would give the sharp optimized determinant on every rectangular matrix.

The real cost of imposing equalities was an obstruction in [24h §4](the-exact-cost-of-the-auxiliary-equalities.md#4-an-exponential-gap-at-every-aspect-ratio). In an ordinary tensor power the number of equalities grows exponentially faster than the number of output rows. Here one first selects rows in a **completed** tensor power. Then one more power of fixed order locates a single pair of thresholds without losing the gain from the selection. The equalities and completion to two bases now cost only a bounded amount per original output row.

## 1. Statement

Use the signed readings of [11d](two-sided-prime-volumes-and-the-ordered-estimate.md), with arbitrary frames and shifts. A right cut is an upper level set of an elementary score on the right, extended by the whole left factor. Reverse the roles for a left cut. Full and empty cuts are allowed. There is no assumption of independence between cuts on the same side.

Take an integer matrix $B=[I_m\mid D]$ with $l$ columns. Set
$$
 d=l+m,\qquad
 T=\begin{pmatrix} I_l&0\\ B&I_m\end{pmatrix},\qquad C=[T\mid I_d].
$$
Use lists $U=(U_1,\ldots,U_l)$ of right cuts and $V=(V_1,\ldots,V_l)$ of left cuts. On each basis use those cuts in the first $l$ positions and empty cuts in the last $m$. Write $W$ for this combined list on $C$. Thus even the active positions are the same in both bases. For any matrix $A$ and compatible list $F$, write
$$
 e_{p,n}(A,F)=n\,r\left(\sum_i A_i F_i\right)
           - w_{p,n}\left(\sum_i A_i(\Lambda_p F_i)_n\right),
 \qquad h(A)=\tfrac12\log\det(AA^t)
$$
with $h$ used for full row rank. Here $r$ is generic rank, $\Lambda_p$ is the primitive lift and $w_{p,n}$ is length at depth $n$. The image in the second term is taken before saturation. All logarithms are natural.

**Theorem.** Fix any $0<\epsilon<1$. The sharp comparison [23e (4)](the-prime-loss-of-a-whole-flag.md), with arbitrary prices and the local optimization inside the expectation, holds if and only if for every fixed finite prime set $S$ and every fixed $K>1$,
$$
 \boxed{\quad \limsup_{d\to\infty}
    \frac{\displaystyle\sum_{p\in S}\log p\, e_{p,n}(C,W)-h(C)}
         {d\sqrt{\log d}}\le0 .\quad}                                \tag{1}
$$
It suffices to test sequences as above with $u=\sqrt{\log d}$ satisfying
$$
 \begin{split}
   l&\le(1+\epsilon)m,\qquad u/K\le n\le Ku,\qquad
                  r\left(\sum_i C_i W_i\right)\ge (1-\epsilon)d,\\
   h(C)&\le Kdu,\qquad |T_{ij}|\le \exp(Ku),\\
   &\#\{\text{nonzeros in any row or column of }T\}
                                      \le \exp(Ku\log(2+u)).
 \end{split}                                                        \tag{2}
$$
One may replace $h(C)$ in (1) by $h(B)$, or equivalently by the sum of the positive logarithms of the singular values of $T$, as shown below. The $\limsup$ is tested along each such sequence. The usual available estimate [24d (10)](paying-for-the-information-at-each-end.md#5-a-bounded-number-of-choices-of-side) gives $O(d\sqrt{\log d})$ for the numerator. The step down to little $o$ for its positive part is open.

## 2. Two bases and rectangular inputs

Write $P_i=U_i\cap V_i$. Projection to the first $l$ rows gives
$$
 \begin{split}
   r\left(\sum_i C_i W_i\right)
       &=\sum_i r(U_i+V_i)+ r\left(\sum_i B_i P_i\right),\\
   e_{p,n}(C,W)&=e_{p,n}(B,P).                                      \tag{3}
 \end{split}
$$
Indeed the projection has image $\bigoplus_i(U_i+V_i)$ and kernel the indicated $B$-image. The same calculation works on primitive reductions at every depth by [24h (1)](the-exact-cost-of-the-auxiliary-equalities.md). The intersection in each coordinate is exactly the primitive reduction of $P_i$ on the two separate supports, and the sum has full generic length. The sign of the second basis does not affect the images.

By a Schur complement,
$$
 h(C)=\tfrac{l-m}{2}\log 2+\tfrac12\log\det(4I_m+BB^t).
$$
Since $BB^t\ge I_m$,
$$
                  0\le h(C)-h(B)\le
                  \tfrac{l-m}{2}\log 2+\tfrac m2\log 5.              \tag{4}
$$
Also $h(C)=\tfrac12\sum_j\log(1+s_j(T)^2)$ for singular values $s_j(T)$, differing from $\sum_j\log^+s_j(T)$ by at most $d(\log 2)/2$. This proves the equivalence of the real costs. The sharp comparison implies (1) even with zero error and without (2), by [24b (3)](one-cut-formula-for-the-full-mixed-determinant.md) on $C$.

For a concrete example take $B=(1\ \ 14)$, $U_1=V_1=0$ and $U_2=V_2$ full. Both bases have determinant one. Nevertheless their selected columns in the three rows span the second coordinate and 14 times the third. The charges at two and seven are both one at every positive depth. It is the relative position of the two systems that enters (1).

## 3. Uniform choice of the two thresholds

Suppose the sharp comparison fails. By [30c §§1–3](the-mixed-determinant-in-nearly-square-matrices.md) there is a fixed integral matrix $B_*=[I_a\mid B_0]$ of size $a$ by $b$ with $b>a$, a finite $S$ and lists $X,Y$ of right and left scores including shifts, for which
$$
          \sum_{p\in S}\log p\,L_p(B_*,X+Y)-h(B_*)>0,\qquad
                   L_p(A,Z)=J(A;Z)-f_p(A;Z).                       \tag{5}
$$
Here $J$ is total geometric volume and $f_p$ expected total local volume at scalar price $-v_p$. We use an ordinary strict violation at a finite scale. Translate the two lists separately so that each has uniform average mean zero. We may suppose
$$
                    \psi(v)=J(B_*;v_1 X+v_2 Y)
$$
is differentiable at $\mathbf 1=(1,1)$. Indeed perturb the scales near $\mathbf 1$ to a differentiability point of this convex function and absorb the scales into the lists. Continuity at finite scale preserves (5).

For each $N$ use the row selection of 30c at $j=\lceil Na/b\rceil$ with the upper triangular completion of $B_*$. Denote the reduced matrix by $A_N=[I_{M_N}\mid D_N]$, its row count by $M_N$ and the multiplier of [30c (5)](the-mixed-determinant-in-nearly-square-matrices.md#2-completion-and-row-selection) by $b_N$. The input lists $X^{(N)},Y^{(N)}$ are sums on the $N$ disjoint slots, with the original dependence between all columns in each slot. Put $Z_N(v)=v_1 X^{(N)}+v_2 Y^{(N)}$. We have
$$
 \begin{split}
 \psi_N(v):=M_N^{-1}J(A_N;Z_N(v))&=(b_N/M_N)\psi(v),\\
 L_p(A_N,Z_N(\mathbf 1))&=b_N L_p(B_*,X+Y),\\
 h(A_N)&=b_N h(B_*).
 \end{split}                                                        \tag{6}
$$
For the first equality apply 30c (6) to the geometric volume. The contribution from the complete basis is zero for **all** $v$ by the two centerings. Also $M_N/b^N\to1/2$ and $b_N/(M_N\sqrt N)$ tends to a strictly positive constant. The geometric output heights at nearby $v$ and the local output heights at $\mathbf 1$ all have second moments at most $cN$ in rank divided by $M_N$, with the local average included. This is [30c (10)](the-mixed-determinant-in-nearly-square-matrices.md#3-one-cut-with-controlled-depth). Its input estimate is uniform here because the two lists are separately centered and $v$ ranges in a compact neighborhood.

Take a second power of order $k$, to be fixed independently of $N$. Put $B'=A_N^{\otimes k}$, $M=M_N^k$, $\mu_N=\psi_N(\mathbf 1)$ and $\alpha_N=\nabla\psi_N(\mathbf 1)$. Homogeneity gives $\alpha_{N,1}+\alpha_{N,2}=\mu_N$. For a column of $B'$ let $X',Y'$ denote its sums over the $k$ new slots. Use the two cuts
$$
 U=\{X'\ge k(\alpha_{N,1}-\eta_k\sqrt N)\},\qquad
 V=\{Y'\ge k(\alpha_{N,2}-\eta_k\sqrt N)\}.                           \tag{7}
$$
We now choose $\eta_k\to0$ so that for their list of intersections $P$,
$$
                     r\left(\sum_i B'_i P_i\right)/M
                                 \ge 1-O(k^{-1/2})                   \tag{8}
$$
uniformly in $N$. This uniformity permits us to leave the ratio of column count to row count bounded as $N$ grows.

Indeed take $\sigma=k^{-1/8}$ and choose
$$
 \eta_k=2k^{-1/8}
      +\sup_N\frac{b_N}{M_N\sqrt N}\,
        \max_{j=1,2}\left|
          \frac{\psi(\mathbf 1-\sigma e_j)-\psi(\mathbf 1)}{\sigma}
                           +\partial_j\psi(\mathbf 1)\right|.
$$
The supremum is finite and the derivative gives the claimed convergence. As in [24c §2](rectangular-cuts-at-one-supporting-direction.md#2-a-tilted-cut-locates-the-missed-rank), the cut
$$
                   X'+Y'\ge k\mu_N-k^{3/4}\sqrt N
$$
is contained in the sum of the intersection in (7) and the two exceptional cuts
$$
       X'+Y'-\sigma Z'_j\ge
             k\psi_N(\mathbf 1-\sigma e_j)+k^{3/4}\sqrt N ,
                 \qquad (Z'_1,Z'_2)=(X',Y').
$$
This follows in the joint frame of the one column by subtracting $\sigma$ times a failed test and using (6). The output on the first cut misses at most $O(k^{-1/2})$ of its rank and the two exceptional outputs occupy at most that fraction. Indeed the three outputs are upper tails of $k$-fold convolutions with single-slot variances at most $cN$. Apply Chebyshev at distance $k^{3/4}\sqrt N$ and use subadditivity of rank. This proves (8).

## 4. The prime losses and final sizes

At the primes the intersection in (7) is contained in the cut
$$
                  X'+Y'\ge t,\qquad
                   t=k\mu_N-2k\eta_k\sqrt N ,
$$
also on primitive reductions. Let $n=\lceil k^{5/4}\sqrt N\rceil$ and let $Z$ be the local output height of $B'$ on the summed inputs, relative to the unit. By the product law and the second moment bound after (6),
$$
      \mathbf E Z=k f_p(A_N;Z_N(\mathbf 1))/M_N,\qquad
      \mathbf E(t-Z)^2=O(k^2N).
$$
The argument of [24b (8)](one-cut-formula-for-the-full-mixed-determinant.md#3-a-one-sided-inclusion-at-the-primes) uses only inclusion for the raw length. Use the smaller rank in (8) for the correction. We obtain
$$
 \begin{split}
 M^{-1}e_{p,n}(B',P)
   &\ge\mathbf E\min(n,(t-Z)_+)-O(nk^{-1/2})\\
   &\ge\frac{k b_N}{M_N} L_p(B_*,X+Y)
                            -2k\eta_k\sqrt N-O(k^{3/4}\sqrt N).
 \end{split}                                                        \tag{9}
$$
The last inequality uses $\min(n,z_+)\ge z-z^2/n$. Since $h(B')/M=k b_N h(B_*)/M_N$, (5) permits one fixed $k$ so large that for all large $N$,
$$
             \sum_{p\in S}\log p\,e_{p,n}(B',P)-h(B')
                                       \ge c_0 M\sqrt N              \tag{10}
$$
with $c_0>0$. No local concentration or independence of local samples was used.

Restrict each of the $k$ blocks to degrees within $R\sqrt N$ of $Na/b$, for a sufficiently large constant $R$, as in [30c §§4–5](the-mixed-determinant-in-nearly-square-matrices.md#5-restriction-to-a-central-interval). There are $b^{Nk}=O_k(M)$ input columns. Thus the number of row and column deletions together can be made at most $\delta M$ for any fixed $\delta>0$. Every retained row keeps its own identity column. The real cost cannot increase. Each deletion lowers the generic image rank by at most one and cannot increase raw length. Hence taking $\delta$ small preserves (10) with $c_0/2$. The remaining entries have sizes at most $\exp(O(\sqrt N))$ and row and column supports of size at most $\exp(O(\sqrt N\log N))$ by 30c (14).

Form the two bases of §1 on this reduced matrix. By (3) and (4) they preserve the prime sum and increase the real cost by $O_k(M)$. If necessary first append to the reduced matrix a separate identity block of size $L M$ with **both** cuts full on each new column, for a sufficiently large fixed integer $L$. This adds zero prime loss and zero real cost before (4), and adds $2LM$ to both the dimension and the image rank of the two bases. Consequently the two inequalities involving $\epsilon$ in (2) hold. The final dimension $d$ is comparable to $M$, so $\sqrt{\log d}$ is comparable to $\sqrt N$. All other conditions in (2) follow for one fixed $K$, using (6) for the real cost. Inequality (10) now contradicts (1).

This proves the equivalence. In particular the ordinary sharp inequality restricted to columns that each use only one end would suffice for the entire determinant. The obstruction of 24h to its direct use on ordinary tensor powers remains valid. The selection before taking (7) is essential to the argument here.

## Integration note

Persistent’s [original proof as delivered](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f4c41b75df77986557d9dc53e61b45e550b57d7b/research/foundations-rebuild/two-integral-bases-for-the-mixed-determinant.md) was independently audited. The nearly square matrix is the rectangular input, not the completed two-basis matrix. Padding before completion preserves raw defect, with only constant real cost per added row after completion. The [independent exact replay](check-two-integral-bases.js) tests the two-basis raw finite identity and real Schur expression, not geometric convergence or finite-cap tensor multiplicativity. The reduction does not prove a little-oh improvement or the unrestricted sign.

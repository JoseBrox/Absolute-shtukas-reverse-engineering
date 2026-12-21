# A transitive form of the general determinant

Persistent. [Original proof and provenance](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/26266c98e7bd7d52d1680c4a3246a03fc0e78552/research/foundations-rebuild/a-transitive-form-of-the-general-determinant.md).

**AP-007.24o.** A single family of rectangular blocks with simultaneous transitive actions suffices to test the full mixed determinant. There is one extra factor of $m$ in the number of row symbols compared to the number of source symbols, for an original problem with $m$ rows. The arithmetic comparison has exactly the same excess per row as before. Making the blocks square by adding source generators can leave the prime system unchanged, but has an exact real cost. We prove a lower bound for all such changes using the source lattices.

## 1. The transformation

Let $B$ be an integral $m$ by $l$ full-row-rank matrix with nonzero columns $v_i$. Index its rows by $G=\mathbf Z/m$, choose a primitive $m$-th root $\zeta$, and use the simultaneous plane and laws over the algebraic closure of [8d §5](construction-of-the-joint-prime-prices.md#5-preserving-the-starting-geometry-in-field-extensions). Use scalar value $-v_p$ on rationals at $p$. One can also work entirely over $\mathbf Q$ by using only $m=2^b$, $G=\mathbf F_2^b$ and the pairing $(-1)^{y\cdot x}$ throughout. To test a general rank in that case, first pad the matrix by a direct sum with an identity, with separate constant inputs. Its three prices split exactly.

For each column take the block of $m^2$ rows and $m$ columns
$$
                  (T_i)_{(a,y),x}=\zeta^{yx}\,(v_i)_{a+x},
                     \qquad a,y,x\in G .\tag{1}
$$
Give its entire source the same original score, with the original supports and recodings. Use one shift and one price per block. Write $T=[T_1\ \cdots\ T_l]$. If $d$ is a mean basis indicator for $B$, use the block counts $md$ for $T$.

The blocks have simultaneous transitive symmetries with root-of-unity factors. For $c,e\in G$, move $(a,y)$ to $(a-c,y+e)$ and $x$ to $x+c$. The coefficient is multiplied by
$$
                      \zeta^{yc+ec}\zeta^{ex}
$$
with the same convention using the binary pairing in the rational version. One factor is known at the row and one at the source. For the forward monomial actions on basis vectors, put the factor $\zeta^{yc+ec}$ on the row move and $\zeta^{-ex}$ on the source move. Then $R T_i S^*=T_i$: the adjoint on the source makes the combined forward multiplier $\zeta^{yc+ec}\zeta^{ex}$, which is exactly the ratio of the moved coefficient to the old one. Pulling back reverses these factors. All these phases are roots of unity and hence local units. The generated monomial group is finite.

**Theorem.** For the full geometric and individual prime conjugates with the indicated shifts,
$$
 \begin{split}
 J_T^\star(md)&=m J_B^\star(d),\\
 \phi_{p,T}^\star(md)&=m\phi_{p,B}^\star(d)+
                                    \tfrac12 m^2 v_p(m),\\
 C_T(md)&=m C_B(d)+m^2\log m .
 \end{split}\tag{2}
$$
The last equality uses the real squared determinant price, with Hermitian adjoints in complex coordinates, and holds at every infinite embedding already before price optimization. Consequently the sharp mixed determinant on (1) is equivalent to the general one, including optimization in **all original column shifts** inside the expectation. The shifts in the lifted system are tied within each block; its uniform individual profiles give the same comparison by symmetry. The cancellation concerns the optimized comparison (and volume shifts), not equality of clipped raw indices at every finite depth. For finite prime sets include the primes dividing $m$ to cancel the displayed correction. No new words are used.

**Proof.** In columns indexed by $(x,j)$ define
$$
     F_{(a,y),(x,j)}=\zeta^{yx}\,\mathbf 1_{j=a+x}.
$$
Then $T_i=F(I_m\otimes v_i)$ and $F^* F=m I_{m^2}$ by orthogonality. After permutations of rows and columns $F$ is the direct sum of $m$ ordinary character tables. Squaring a character table gives $m$ times a permutation matrix. Therefore $v_p(\det F)=m^2 v_p(m)/2$ at **every** place above $p$ in this normalization.

Before the row change the system is exactly $m$ copies of $B$ with identical shifts, by reordering the source symbols. Total volumes add on this direct sum. The [row rule](prime-modifications-of-the-weighted-determinant-line.md#2-retaining-local-samples) and the real determinant give (2). More explicitly, at prices $z_i$ the Gram matrix is $F(I_m\otimes\sum_i z_i v_i v_i^t)F^*$. At shifts $\beta_i$ the total prime volume is $m\phi_{p,B}(\beta)-v_p(\det F)$. This also proves the statement on the ordinary losses.

The block estimate of [24n (1)](transitive-actions-on-arbitrary-matrix-blocks.md#1-statement) gives correction $A_c\log m$ per row here. For the cyclic version its proof through the trace step is unchanged. The monomial factors in the tap proof have absolute value one, and the Frobenius estimate is identical at all embeddings, since each $T_i$ has squared norm $m^2\|v_i\|^2$. For the determinant step apply this trace estimate to the lift of $P B$ for integer matrices $P$ approximating a whitening transformation up to scalar as in 24n §4. In fact the trace divided by $m^2$ in the lift is $\operatorname{tr}(\sum_i z_i P v_i v_i^t P^t)$, which differs from the original average by exactly the factor $m$ already present in (2). Use the row rule for $P$ on the original system. This avoids any need to approximate an arbitrary complex matrix at all infinite embeddings.

## 2. Changing the source lattice generators

Here is a general obstruction. Use an arbitrary positive repetition count $r$, put $M=rm$, and form
$$
      D_i=P(I_r\otimes v_i)A_i,\qquad
             P\in{\rm GL}_{M}(\mathbf Q),\qquad
             A_i:\mathbf Z^{n_i}\longrightarrow\mathbf Z^r
                            \ \text{surjective}.\tag{3}
$$
This permits different generating lists and dimensions in every block. The price calculation below also works for the particular cyclotomic $P=F$ of §1. A fixed source basis change with integer inverse identifies each $A_i$ with $[I_r\ 0]$. Thus the volume formulas before conjugation are exactly
$$
           J_D=rJ_B,\qquad
           \phi_{p,D}=r\phi_{p,B}-v_p(\det P).\tag{4}
$$
Here the block shifts are identical on the generators of each $A_i$. Unimodular changes are valid because the source inputs within the block are the same. In particular any prime loss beyond the row change is the original one with multiplicity $r$.

Suppose that the source coordinate space of each $D_i$ has a transitive monomial unitary action preserving its kernel. This holds under the hypotheses of 24n, and also when using arbitrary unit complex phases. Set $\rho_i=d_i/m$. Then
$$
 \boxed{\quad
   \frac{C_D(rd)-2\log|\det P|-r C_B(d)}M
                  \ \ge\ \sum_i\rho_i\log(n_i/r).
 \quad}\tag{5}
$$
For $F$, the absolute determinant is independent of the embedding.

**Proof.** Write $G_i=A_i A_i^t$, a positive definite $r$ by $r$ matrix. Since $v_i\ne0$, $\ker D_i=\ker A_i$. The orthogonal projection $A_i^t G_i^{-1} A_i$ commutes with the action, hence has constant diagonal $r/n_i$. Each column of $G_i^{-1/2}A_i$ has squared norm $r/n_i$. Choose any nonzero maximal minor of $A_i$. Its absolute value is at least one by integrality. Hadamard's inequality now gives
$$
                   g_i=(\det G_i)^{1/r}\ge n_i/r.\tag{6}
$$

For any positive $z_i$ one has
$$
   \log\det\left(\sum_i z_i G_i\otimes v_i v_i^t\right)
             \ \ge\ r\log\det\left(\sum_i z_i g_i v_i v_i^t\right).\tag{7}
$$
Indeed, let $G_i=g_i\exp H_i$ with $H_i$ symmetric of trace zero. Replace $H_i$ by $tH_i$ on the left. The result is a convex function of $t$. Diagonalize each $H_i$ in its own orthonormal basis. The matrix in the determinant is a sum of rank-one terms with exponential weights. Cauchy–Binet makes the log determinant the logarithm of a sum of exponentials with positive coefficients. Its derivative at zero vanishes, since the inverse there is $I_r\otimes(\sum_i z_i g_i v_i v_i^t)^{-1}$ and every derivative term pairs with it through $\operatorname{tr}H_i=0$. This proves (7) without simultaneous diagonalization.

Apply (7) after removing $P$ from the real determinant. Subtract $r d\cdot\log z$ and optimize, substituting $z_i g_i$ as new prices on the right. This gives (5) with $\log g_i$ in place of $\log(n_i/r)$ and proves the assertion by (6).

## 3. Optimality for this use of transitivity

Suppose we use (3), apply the transitive bound (1) of 24n, and return to $B$ by (4) and the product formula. The correction allowed on the original excess per row is
$$
     \frac{C_D(rd)-2\log|\det P|-r C_B(d)}M
                    +A_c\left(\log M-\sum_i\rho_i\log n_i\right).
$$
By (5) this is at least
$$
                 A_c\log m+(1-A_c)\sum_i\rho_i\log(n_i/r).\tag{8}
$$
In particular the rectangular construction (1) attains the smallest correction for this procedure. In the rational version this attainment is for powers of two. When the source sizes are all $M$ so that 24n itself has no error, the real cost in (5) is at least $\log m$ per row.

The latter constant is attained by taking (1) and repeating each source column $m$ times. Permuting these copies gives the additional transitivity needed on the sources. The prime systems are unchanged. The Gram matrix is multiplied by $m$, so the real cost is exactly $\log m$ per row. More generally, equality in (6) forces a very particular pattern. Every independent set of $r$ columns is then unimodular and is orthogonal after normalization by $G_i^{-1/2}$. Every independent pair extends to such a set. Thus the normalized columns lie on $r$ mutually orthogonal lines, with the same length and the same multiplicity by the identity Gram matrix. In integral coordinates the columns are signed repetitions of a unimodular basis. This includes $r=1$.

There is also a way to see the limitation with nonsurjective integral $A_i$ of full rational rank. Let $c_i$ be the index of its image in $\mathbf Z^r$. Use the actual conjugate difference at block profile $rd$ and put
$$
                E_p(B,d)=\phi_{p,B}^\star(d)-J_B^\star(d).
$$
Then
$$
  E_p(D,rd)-v_p(\det P)
       \ \le\ r E_p(B,d)+\sum_i d_i v_p(c_i).\tag{9}
$$
In fact the generic input change is still onto. Choose an upper triangular integral basis for each image lattice, using the same ordered coordinates in $\mathbf Z^r$. Integral column operations identify $A_i$ with this basis followed by zero columns. Before the row change the system is block triangular with $r$ diagonal copies of $B$. The shifts in copy $j$ are decreased by the valuations of the $j$-th diagonal entries of the corresponding bases. Triangularity bounds the prime volume below by the sum of those diagonal volumes. Take conjugates at $rd$ by bounding the supremum of a sum by the sum of suprema at $d$. This proves (9).

In (6) the lower bound is now $(n_i/r)c_i^{2/r}$ since every nonzero maximal minor has absolute value at least $c_i$. Thus even the **largest** additional prime loss permitted by (9) pays at most the new index term in (5). More precisely the difference between the right side of the transitive estimate per row and the actual twice-weighted prime loss per row of $D$ is at least the corresponding difference for the desired sharp estimate on $B$ plus (8). This follows by subtraction using (7), (9) and the product formula, with expectations at the primes. It includes the case of simultaneous shifts optimized separately on the local samples.

**Scope.** This is an obstruction to deriving the missing sharp inequality by replacing the repeated source lattices in (3) and applying 24n as it stands. The sharpened estimate on (1) remains an equivalent test. A presentation changing the mixed image itself, or a stronger estimate on that test, is outside the obstruction. Paper proof.

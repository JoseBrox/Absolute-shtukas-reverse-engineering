# CP-S17-W. How a change of lattice acts on Witt coefficients

[Original CP-S17 argument by Support](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d03c02269da0e02aa0e4bf7deacd87240fb0415/research/intrinsic-comparison/ulam-witt-smith.md) · [Main/D audit and scope](../../checkpoints/CP-108-support-audit.md) · CC BY 4.0

F0.7a–b, for review. [Chapter 65](../../manuscript/65-witt-frobenius.md) · [CP103-R](residue-reconstruction.md) · [CP106-D](arithmetic-of-one-flag-and-two-subspaces.md) · [CP106-T](replicated-boolean-torsion.md)

[Ulam, *Shtukas over Spec Z*, §10, pp. 26–27 and Proposition 15.4, p. 41](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf) uses truncated digit polynomials in one calculation and explains relative lattice position in another. We compute the effect of lattice position on finite free polynomial labels. We prove sharp bounds and a full finite-depth Smith formula. The unbounded big Witt formula recovers a known result of Evseev. The bounds apply to individual changes between the old and replacement lattices of CP106 whenever there is a rational isomorphism carrying the whole list of marks. Equality of limiting ranks alone does not give such a transport. They concern coefficient maps, with no assertion of Gaussian digit laws, geometric legs or an averaged estimate.

## 1. Two towers and one change of labels

Fix a prime $p$, with $v_p(p)=1$. Let $B:L_{\mathbb Q_p}\to M_{\mathbb Q_p}$ have rank $r>0$ between rationalizations of finite free $\mathbb Z_p$-modules, with **finite** Smith exponents $a_1\le\cdots\le a_r$, possibly negative. Zero rows and columns are omitted from this list. Use the covariant convention of CP103-W. For $b=B_{ji}$, the corresponding output factor in the substitution for $H_i$ is $H_j(t)^b$. Thus on one label, multiplication by $b$ acts on each primitive $P_m$ by $b$. Write $\Gamma_d(B)$ for the pure weight $d>0$ map. Its matrix uses the integral polynomial lattices on both sides.

The second tower $\Gamma^{[n]}$ uses one polynomial ring in $x_0,\ldots,x_{n-1}$ per label, $n\ge1$, with weights $p^j$. A matrix acts linearly on the labels of each ghost $g_j=\sum_{i=0}^j p^i x_i^{p^{j-i}}$. This is precisely the $k=1$ sector $x_j=X_{p^j}$ of CP103-W, closed under the substitution by the triangular ghost formulas. These weights are those of Ulam §10 for $\omega=\mathbf1$ multiplied by $p^{n-1}$. On coordinate rings of points transpose the label map as needed. Dualizing a finite degree piece preserves Smith exponents. Thus the integral lift of the uniform weight cutoff $<N$ is the direct sum of the pieces $0\le d<Np^{n-1}$, with constant piece the identity. Arbitrary mixing of variables with unequal label weights need not preserve the grading.

Both constructions are functorial over $\mathbb Q_p$ by their primitive formulas. Integral matrices act integrally since $\binom{b}{k}\in\mathbb Z_p$ for $b\in\mathbb Z_p$ by continuity from nonnegative integers. For the sector use the integral Euler generators and intersect with the rational polynomial subring on the indicated generators. Thus unimodular changes are invertible integrally. Reduction modulo $p$ of the integral sector gives ordinary Witt addition and scalar action on the digit polynomials. A nonintegral substitution has no such automatic reduction.

## 2. Sharp extremes in each weight

**Theorem.** For either tower, the smallest and largest finite Smith exponents in weight $d$ are
$$
                 E(a_1),\qquad -E(-a_r).
$$
For the big Witt tower use
$$
 E(a)=
 \begin{cases}
 da-v_p(d!) & a<0,\\
 \max(0,a-v_p(d)) & a\ge0.
 \end{cases}
$$
For the depth $n$ sector write $d=\sum_{j=0}^{n-1} c_j p^j$ with $0\le c_j<p$ below the top digit and $c_{n-1}\ge0$ unrestricted. Use
$$
 E(a)=\sum_{j=0}^{n-1} c_j e_j(a),\qquad
 e_j(a)=
 \begin{cases}
 p^j a-(p^j-1)/(p-1)& a<0,\\
 \max(0,a-j)&a\ge0.
 \end{cases}
$$

**Proof.** Reduce to Smith coordinates. Monomials involving a killed label map to zero. The remaining monomials map into the direct summand on the $r$ active labels, giving an invertible rational block. Its inverse uses the reciprocal scalars, so it suffices to find the minimum entry valuation.

For the big tower, if $a_1<0$, a negative scalar exponent $a$ gives $v_p\binom{p^a}{k}=ka-v_p(k!)$, since each numerator factor has valuation $a$. Thus the coefficients of $[t^m]H^{p^a}$ have valuation at least $ma_1-v_p(m!)$, also for integral scalars. Multiplying to total weight $d$ gives the bound by integrality of multinomial coefficients. The $h_1^d$ term in the image of $h_d$ on the first label attains it. If $a_1\ge0$, differentiation shows that $m[t^m]H^{p^a}$ is divisible by $p^a$. Every weight $d$ input monomial has a part $m$ with $v_p(m)\le v_p(d)$. For equality take $k=\min(a_1,v_p(d))$ and the coefficient of $h_{d/p^k}^{p^k}$ in the image of $h_d$ on the first label. This is $\binom{p^{a_1}}{p^k}$ of valuation $a_1-k$, by extracting the first factor and using $v_p(p^{a_1}-i)=v_p(i)$ for $0<i<p^k$.

For the sector put $Y_j=[p^a]^*x_j$ in scalar substitution notation, and take as polynomial valuation the minimum coefficient valuation. We have $Y_0=p^a x_0$ and
$$
 p^jY_j=p^a g_j-\sum_{i<j}p^iY_i^{p^{j-i}}.
$$
This valuation adds under products by reduction of primitive polynomials. If $a<0$, induction gives valuation $i+p^j a-(p^j-p^{j-i})/(p-1)$ for term $i$ in the sum. This decreases strictly up to $j-1$, starting below $a$. Hence $v_p(Y_j)=p\,v_p(Y_{j-1})-1$. For $a\ge0$ and $0<j<a$, the corresponding valuations are $i+p^{j-i}(a-i)>a$, giving $v_p(Y_j)=a-j$. For $j\ge a\ge0$, the Euler factorization of $H(t)^{p^a}$ modulo $p$ gives $Y_j\equiv x_{j-a}^{p^a}$. This proves the formula for $e_j$. Assigning every factor to the first label minimizes its cost. Replacing $p$ factors of weight $p^j$ by one of weight $p^{j+1}$ never raises the cost, since $e_{j+1}\le p e_j$. Carry up to the last available digit. The resulting monomial realizes the minimum. ∎

## 3. Quantitative obstruction on the actual diagrams

Suppose now that $B$ is an isomorphism carrying marked rational subspaces to their counterparts. Write $w=a_r-a_1$. For every corresponding pair $S,S'$ in row powers, put $L(S)=S\cap L^{\oplus m}$ and $M(S')=S'\cap M^{\oplus m}$ for $m$ rows. Then
$$
                 p^{a_r} M(S')\subseteq B L(S)\subseteq p^{a_1} M(S').
$$
Here $B$ acts in every row. Intersect the ambient inclusions with $S'$ to see this. The same holds for external direct sums. For any map between such labels commuting with the transport, **each** ordered finite Smith exponent changes by at most $w$. Indeed in integral bases the new matrix is $B_{\rm out} A B_{\rm in}^{-1}$, with the two factors integral after scaling by $p^{-a_1}$ and $p^{a_r}$ respectively. Integral left or right multiplication preserving rank cannot decrease any ordered exponent. After clearing a common denominator this follows modulo every $p^k$ by counting the minimum number of generators of the image (the number of exponents below $k$), since a submodule or quotient of a finite abelian $p$-group cannot require more generators. Reverse the comparison.

In particular, changing a sum of marked primitive steps to an exact sum in its saturation forces $w$ to be at least the largest old Smith exponent of the addition map. For a fixed $d$ minimize, over $t\in\mathbb Z$, the least $m\ge0$ making **both** $p^m\Gamma_d(p^tB)$ and $p^m\Gamma_d((p^tB)^{-1})$ integral. The answer is zero for $w=0$ and otherwise
$$
              d\lceil w/2\rceil+v_p(d!).
$$
Indeed minimize $\max(-a_1-t,a_r+t)$, then apply §2. For the digit sector replace $v_p(d!)$ by $(d-\sum_j c_j)/(p-1)$. Clearing the matrix in a single weight does not give a new Hopf morphism.

In [CP106-T §§2,4](replicated-boolean-torsion.md) the five-copy example has index two, and the family at $3$ has largest exponent at least $h-1$. In [CP106-D §2](arithmetic-of-one-flag-and-two-subspaces.md) a sum of any three named steps is primitive on each standard summand. Thus transporting these marks forces $w\ge1$ at $2$ in the first case and $w\ge h-1$ at $3$ in the family. The latter precludes a uniform denominator even after optimally rescaling each identification. This conclusion uses the cited finite examples and leaves the expected normalized loss open.

**Checks by hand.** At $p=2$ in digit weight two and depth two, scalar $2$ sends $(x_0^2,x_1)$ to $(4x_0^2,2x_1-x_0^2)$. The Smith exponents are $0,3$. Its inverse has exponents $-3,0$. In weight four the inverse needs six powers of $2$ at depth two and seven at depth three. A centered pair of jumps $1,-1$ in Ulam Proposition 15.4(c) over $\mathbb Z_p$ gives $B=\operatorname{diag}(p^{-1},p)$ from the modified lattice to the reference lattice in their respective bases. The determinant valuation vanishes in every big weight by CP103-M, while the two-way cost is $d+v_p(d!)$.

## 4. The whole spectrum at every finite digit depth

**Theorem.** First take one label and scalar $p^a$, $a\ge0$. Index the finite Smith exponents in weight $d$ by all multiplicities $m_i\ge0$ with $\sum_{i<n}p^i m_i=d$. The exponent attached to this tuple is
$$
 C_{n,a}(m)=
 \sum_{0\le i<\min(a,n)}
 \left((a-i)m_i+\sum_{s=1}^{n-1-i}\left\lfloor\frac{m_i}{p^s}\right\rfloor\right).
$$
For $a<0$ negate the list for $-a$. For arbitrary $B$ take all ordered decompositions of $d$ into $r$ nonnegative weights. Within each decomposition add one exponent from each corresponding scalar list, with all multiplicities. Weight zero has list $(0)$.

**Proof.** Write $T_a$ for scalar substitution, $Y_i=T_a x_i$. For $i<a$, $i+k<n$, put $b=a-i$ and
$$
 D_{i,k}=bp^k+\frac{p^k-1}{p-1},\qquad
 V_{i,k}=p^{D_{i,k}}(T_{-b} x_k)(x_i,\ldots,x_{i+k}).
$$
All indices are nonnegative and $V_{i,k}$ has weight $p^{i+k}$. The parentheses mean that digit zero in the inverse substitution starts at position $i$. By the negative-exponent induction of §2, $V_{i,k}$ is integral and reduces to a unit times $x_i^{p^k}$. Indeed the unique least-valuation term at each induction step is the preceding polynomial raised to the $p$-th power times a scalar.

We claim that $T_a V_{i,k}=p^{D_{i,k}} U_{i,k}$ with $U_{i,k}$ integral and
$$
                   U_{i,k}\equiv x_k^{p^i}\pmod p.
$$
By definition the $U_{i,k}$ are the coordinates of $T_{-b}$ applied to the tail $(Y_i,Y_{i+1},\ldots)$. Their ghosts satisfy
$$
 \sum_{j=0}^k p^j U_{i,j}^{p^{k-j}}
 =p^{i-a}\sum_{j=0}^k p^jY_{i+j}^{p^{k-j}}
 =g_{i+k}(x)-\sum_{l<i} p^{l-a}Y_l^{p^{i+k-l}} .
$$
Each removed term has valuation $(a-l)(p^{i+k-l}-1)\ge k+1$ by §2. Moreover $g_{i+k}(x)$ agrees modulo $p^{k+1}$ with $g_k(x_0^{p^i},\ldots,x_k^{p^i})$. Induct on $k$. The earlier coordinates are congruent modulo $p$, hence their $p^{k-j}$ powers agree modulo $p^{k-j+1}$ by the binomial theorem. Subtract their terms and divide by $p^k$ to obtain integrality and the claimed congruence, including $k=0$.

For each $0\le i<\min(a,n)$ expand $m_i=\sum_{k=0}^{n-1-i} c_{i,k}p^k$ in base $p$, leaving the top coefficient unrestricted. Use the source polynomials
$$
            \prod_{i<a,\ i+k<n} V_{i,k}^{c_{i,k}}
                    \prod_{a\le i<n} x_i^{m_i}.
$$
Their reductions are unit multiples of the original monomials, hence these polynomials form an integral basis in this weight. Divide each image by $p^{\sum D_{i,k}c_{i,k}}$. Its reduction is the product of $x_k^{p^i c_{i,k}}$ and, for $a\le i<n$, $x_{i-a}^{p^a m_i}$. These are again all monomials once. In fact at $x_k$ one reads the digits indexed by $i<\min(a,n-k)$. If $k+a<n$ the remaining quotient is $m_{k+a}$, and otherwise the last digit $c_{n-1-k,k}$ is unrestricted. This is reversible and preserves weight. Thus the divided images also form an integral basis. The exponent is the stated sum since $\sum_k c_{i,k}(p^k-1)/(p-1)=\sum_{s=1}^{n-1-i}\lfloor m_i/p^s\rfloor$. Inversion and tensor products of the independent weight pieces give the general assertion. ∎

At $p=2,n=1,d=2,a=1$ the only exponent is $2$. Retaining the partition $1+1$ but using the full factorial term would give $3$. Finite depth changes the exponent itself.

**Comparison with the literature.** When $p^n>d$, the inner sum becomes $v_p(m_i!)$. The big tower is a tensor product over the prime-to-$p$ indices $k$ of typical towers with weights multiplied by $k$ and the same scalar action, by Chapter 65. Thus in big weight $d$ the scalar list for $a\ge0$ runs over all partitions $\lambda$ of $d$ with exponents
$$
 \sum_{v_p(j)<a}\big((a-v_p(j))m_j(\lambda)+v_p(m_j(\lambda)!)\big),
$$
where $m_j(\lambda)$ now counts parts equal to $j$. This recovers [A. Evseev, *Generalised Cartan invariants of symmetric groups*, (1.2), (3.19)–(3.21), Theorem 3.15 and Remark 3.16](https://arxiv.org/pdf/1210.2679#page=14). Indeed the substitution is diagonal on $P_\lambda$ with entries $p^{a\ell(\lambda)}$ and the integral Schur basis is orthonormal at $q=1$. The independent-label reduction also appears there in Corollary 3.18 for integral square matrices. The proof here uses the actual finite digit cutoff throughout and does not depend on that theorem. No priority claim is intended.

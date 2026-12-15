# CP106-G. The first six-cut obstruction and its arithmetic size

[Checkpoint](../../checkpoints/CP-106-arithmetic-of-noncommuting-flags.md) · [One chain and two subspaces](arithmetic-of-one-flag-and-two-subspaces.md) · [Exceptional finite flag types](exceptional-flags-and-minor-bounds.md)

The result here gives a sharp warning about the quantifiers in the replacement construction. It also supplies a necessary numerical test for any attempt to enlarge the class of arithmetic flags. The six spaces below are three two-step flags. This is the first triple length $(3,3,3)$, outside the uniform finite-type result. We work with ordinary full lattices, preserving the indicated rational diagram exactly.

## 1. A determinant which cannot be removed by changing the lattice

Let $\dim E=3k$ over $\mathbb Q$ and take $L_i\subset H_i\subset E$ with $\dim L_i=k$, $\dim H_i=2k$, $i=1,2,3$. Suppose
$$
          \bigoplus_i L_i\longrightarrow E,\qquad
          E\longrightarrow \bigoplus_i E/H_i
$$
are isomorphisms via sum and simultaneous quotient, and all six off-diagonal maps $f_{ji}:L_i\to E/H_j$, $j\ne i$, are isomorphisms. Denote the composite of the displayed maps by $F$. It has zero diagonal and blocks $f_{ji}$ elsewhere. Let $P$ keep the blocks at $(1,2),(2,3),(3,1)$, and $Q$ the other three. Define
$$
               R=P^{-1}Q,\qquad
               D=\det(1+R)=\frac{\det F}{\det P}.
$$
The ratio is basis independent. The operator cycles the three summands, with invertible transitions. In particular $D=\det(1+R^3|_{L_1})$ by identifying the first two transitions with identities and eliminating the two resulting identity pivots. This is a determinant of the ordinary cycle operator of the subspace diagram.

Choose any full lattice $\Lambda$, using intersections for the $L_i,H_i$ and the induced quotients on the target. Suppose every off-diagonal pair is exact, meaning
$$
       (\Lambda\cap L_i)+(\Lambda\cap H_j)=\Lambda\qquad (i\ne j).
$$
Thus $P,Q$ are integral isomorphisms. Write
$$
 \begin{aligned}
 I_+&=[\Lambda:\textstyle\sum_i(\Lambda\cap L_i)],\\
 I_-&=[\textstyle\bigoplus_i\Lambda/(\Lambda\cap H_i):
                           \operatorname{image}(\Lambda)].
 \end{aligned}
$$
By multiplying the determinants of the two indicated maps we obtain
$$
                 \boxed{ I_+ I_-=|D|. }                            \tag{1}
$$
Prime by prime the sum of the two lengths is exactly $v_p(D)$. Over each local ring the formula is unchanged. For example $R$ and $R^{-1}$ preserve an integral lattice, so their characteristic polynomials must already be integral at the place. This provides a preliminary local obstruction even before (1).

The requirement of exact off-diagonal pairs is stronger than preserving just the six individual ranks. It holds in the proposed arithmetic geometry on every pair of named elementary steps. If both triples are also to be measured with the exact CP106-D prescription, then $I_+=I_-=1$. For the low triple this follows from the coordinate decomposition into complementary lines. For the high triple the three kernels are coordinate hyperplanes with zero common intersection. Thus both prescribed indices are one. In particular $|D|=1$ is necessary for that gluing.

## 2. A numerical requirement even if both triple costs are allowed

Apply the actual successive-column comparison of [M32461, lines 48–56](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M32461.lean#L48-L56). Denote binary entropy with natural logarithms by $H$. There are two tests with entries of absolute value one on their support.

For $I_-$ start with $H_1,H_2,H_3$ on three separate rows and add the column $(1,1,1)^t$ on the full coefficient. The index is exactly $I_-$ and the row residual masses are $1/3$ each. The sole column increment is one. Hence
$$
              \frac{\log I_-}{3k}\le3H(1/3).
$$

For $I_+$ start with $L_1,L_2,L_3$ and add $(1,0,-1)^t$ then $(0,1,-1)^t$. The first stage is saturated: the sum of the first and third rows gives the primitive joint image of $L_1,L_3$, for the following reason. The lattice of $L_3$ maps isomorphically to $E/H_1$ on lattices and $L_1$ is primitive in $H_1$. This proves primitivity of their sum. The second row is independent of this calculation. After both columns, quotient by their span using the sum of the three rows. This gives exactly the index $I_+$. Each column increases rank by one since the three $L_i$ sum directly. Rows one and two send $2/3$ each to their respective nonidentity column, and the last row sends $1/3$ to each. Thus
$$
              \frac{\log I_+}{3k}\le3H(1/3)+\frac23\log2.
$$
Combining these obligatory tests with (1) gives
$$
             \boxed{\quad\frac{\log|D|}{3k}
                      \le6\log3-\frac{10}{3}\log2.\quad}           \tag{2}
$$
This bound uses the **two separate** column tests and exactness of pairs. No assumption of exact triple sums was made. These tests are necessary, with no assertion of sufficiency for other matrices.

## 3. Exact obstruction and an unbounded family

Take $E=X^3$, with $L_i$ the coordinate spaces and the three high spaces the kernels of
$$
              x_2+x_3,\qquad x_1+x_3,\qquad x_1+M x_2 ,
$$
for $M\in\mathrm{GL}(X)$ preserving the standard integral lattice, with $1+M$ invertible over $\mathbb Q$. In the standard lattice all pair conditions hold. Direct elimination gives $|D|=|\det(1+M)|$. If $k=1$ and $M=1$ the product in (1) is two. Thus it is impossible to glue even the two isolated triple prescriptions with exact pairs on this configuration. The underlying rank diagram and its individual integral pairs are entirely legitimate.

For $k=2$ take
$$
              M=\begin{pmatrix}0&-1\\1&N\end{pmatrix},
              \qquad N\in\mathbb Z_{>0}.
$$
The determinant in (1) is $N+2$. Whenever $(N+2)2^{20}>3^{36}$, (2) fails. This excludes **any** full lattice realization of that fixed rational diagram with exact pairs and both column inequalities, even if the two individual triple defects are free to change. Repeating the entire diagram by direct sums does not improve the normalized obstruction, since $D$ is multiplicative. The argument still applies if the replacement lattice mixes the repetitions while preserving the repeated rational diagram exactly.

## 4. A six-cut configuration inside the finite replicated construction

There is a concrete reason to test this obstruction before taking arbitrary direct sums of integral indecomposables. In two copies of the balanced coefficient choose cuts giving the top line and the top three-dimensional space in each orientation. This is possible on an open sample set since the two individual absolute amplitudes are positive. The tensor square decomposes rationally into the three-dimensional symmetric square and the one-dimensional alternating space. In the symmetric **square** use basis
$$
      x=e_1\otimes e_1,\quad
      y=e_1\otimes e_2+e_2\otimes e_1,\quad z=e_2\otimes e_2.
$$
The three low lines are $x,z,x+y+z$. The three high hyperplanes have equations $z^*=0$, $x^*=0$, $x^*-y^*+z^*=0$ in this basis. Evaluating these forms on the low generators gives zero diagonal and all off-diagonal entries one. Thus on this rational summand (1) gives exactly the first example. Every coefficient in these calculations is integral.

But the alternating line is in all three high spaces and none of the low spaces. The direct sum of its primitive lattice with the symmetric primitive lattice has index two inside the full tensor square. In the **full** tensor lattice the three low generators already span the primitive symmetric sublattice and the three quotient forms on the four words have a unit three-by-three minor. The two defects therefore disappear together. The extra integral extension between rational summands matters. It cannot be recovered by assigning separate direct-sum lattices to the two summands.

This example does not prove a failure of the CP105 rank limit. It identifies exactly where a proposed extension by independent integral choices on the summands could fail. Sections 5–7 solve the corresponding extension problem with extra directions in the common kernel and give a test that still sees the total determinant. For general tuples with unequal dimensions or intersecting kernels a determinant on a single summand is not an invariant of the full integral problem.

## 5. Optimal extension by directions in the common kernel

Allow $\dim E=3k+r$, $r\ge0$. Keep $\dim L_i=\operatorname{codim} H_i=k$, the six off-diagonal isomorphisms and invertibility of $F$. Thus the low sum is direct, the simultaneous quotient is onto, and $E$ is the rational direct sum of the low sum and the common high kernel. Let $I_+$ now be the index of the low sum in its saturation, $I_-$ the index of the simultaneous quotient image in the sum of the three quotient lattices. We still require exact off-diagonal pairs.

First fix the integral structures on the three low and three quotient spaces, with off-diagonal maps integral isomorphisms. Denote the corresponding domain and target lattices by $U,V$. Write $s_1\mid\cdots\mid s_{3k}$ for the positive Smith factors of $F:U\to V$. Then
$$
          \boxed{\quad\min_\Lambda I_+ I_-=
                   \prod_{j=1}^{(3k-r)_+}s_j .\quad}                \tag{3}
$$
This minimum is simultaneous prime by prime. The lattices in the minimum are required to induce the prescribed low and quotient lattices.

**Proof.** Write $a:U\to\Lambda$, $b:\Lambda\to V$ for the sum and quotient maps. Let $U'$ be the saturation of $aU$ in $\Lambda$. Then $b$ is injective on $U'$, so $[bU':FU]=I_+$. The group $b\Lambda/bU'$ is generated by at most $r$ elements. The chain $FU\subseteq bU'\subseteq b\Lambda\subseteq V$ gives
$$
               |D|=I_+ I_-\ |b\Lambda/bU'|.
$$
An $r$-generated subquotient of $V/FU$ has order dividing the product of its $r$ largest invariant factors. For each primary component, the numbers of cyclic factors of order at least $p^l$ cannot increase under quotient, by passing to $p^{l-1}G/p^lG$, or under subgroup by finite abelian duality. Bound these numbers also by $r$ and sum over $l$. This proves the lower bound.

To attain it take the ambient lattice $U\oplus\mathbb Z^r$ with $a$ the first inclusion and $b=[F\mid C]$, where the extra columns lift the generators of the largest $r$ cyclic factors in Smith form, padding by zeros. Then $I_+=1$, and $I_-$ is the product in (3). Each individual quotient is onto because of the off-diagonal isomorphisms, and each low space has its prescribed lattice. This is a lattice in the required rational configuration: the sum of the three coordinate spaces is identified by the given low maps, and the common kernel of $[F\mid C]$ maps isomorphically to the original common kernel by any rational isomorphism. These identifications intertwine the simultaneous quotients, since they agree on the low sum and vanish on the kernel. ∎

## 6. Optimization over the six boundary lattices

Set $M=R^3|_{L_1}$ and let $f_1\mid\cdots\mid f_b$ be its nonconstant monic invariant factors over $\mathbb Q[t]$. The following formula needs only the rational maps.

**Theorem.** Exact off-diagonal pairs at all finite places are possible for a global full lattice precisely when $\det(tI-M)\in\mathbb Z[t]$ and $\det M=\pm1$. In that case
$$
               \boxed{\quad
               \min_\Lambda I_+ I_-=
                       \prod_{i=1}^{(b-r)_+}|f_i(-1)|.
                       \quad}                                    \tag{4}
$$
Thus the least number of extra common-kernel directions required to make both triple indices one is the number of $i$ with $|f_i(-1)|>1$. The optimum holds at all primes simultaneously. Here $M$ is an operator from the diagram, independent of coordinates, up to similarity.

**Proof.** Giving compatible lattices on the six nodes is equivalent to giving one full lattice invariant under $M$ and $M^{-1}$. Indeed follow five successive isomorphisms or inverses along the off-diagonal hexagon, transporting the first lattice. Closure is exactly invariance under the cycle. This proves necessity. Conversely the monic $f_i$ are integral by Gauss's lemma and have constant terms $\pm1$ under the stated condition. The direct sum of their integral companion lattices has the required invariance. The integral block elimination of $1+R$ leaves two identity blocks and the map $1+M$. On the companion lattice the cokernel on each block is
$$
            \mathbb Z[t]/(f_i,1+t)=\mathbb Z/(f_i(-1)).
$$
The orders form a divisibility chain. Formula (3) now attains (4).

Here are details showing that a different invariant lattice cannot improve the product. For an invariant lattice $L$ consider any subgroup of $L/(1+M)L$ generated by at most $r$ elements and lift those generators to $L$. Let $W$ be the rational $M$-submodule they generate and $L_W=L\cap W$. The subgroup has order dividing $|\det(1+M|_W)|$, since it is contained in the image of $L_W/(1+M)L_W$. The characteristic polynomial of $M|_W$ divides the product of the $r$ largest invariant factors of $M$, or all of them if $r\ge b$. Indeed on the primary part for an irreducible polynomial $\pi$ the counts of powers through level $l$ for $W$ are at most the ambient counts and at most $r$. For submodules this follows from inclusion of the $\pi$-annihilated subspaces of $\pi^{l-1}W$ in those of $\pi^{l-1}E_{\rm cyc}$, where $E_{\rm cyc}$ denotes the cycle space $L_1$. For the generator bound reduce the $r$ generators modulo $\pi$ on the primary part. Summation over $l$ gives the asserted polynomial divisibility by the elementary divisor theorem. All polynomials are monic integral, so divisibility holds also after evaluation at $-1$. Apply this to a subgroup realizing the largest $r$ ordinary cyclic factors of the cokernel. This proves the lower bound in (4) by (3). The last assertion about the least $r$ follows immediately. ∎

**Coherence on the proper faces.** When both triple indices are one, deleting any one of the six proper steps gives the standard integral decomposition of the $E_6$ prescription in CP106-E. For example delete $L_3$. The first two quotient maps split off $L_2,L_1$ integrally, leaving $K=H_1\cap H_2$ with its primitive lattice. The third quotient maps $K$ onto its entire quotient lattice by simultaneous surjectivity. Split this map integrally. In bases identified by the three maps to the third quotient from $L_1,L_2$ and the new complement in $K$, the third equation is componentwise sum of three coordinates. This is a sum of $k$ standard three-dimensional hyperplane types and $r$ common lines. Deleting a high step follows by duality using primitivity of the low sum. Thus (4) solves the extension question for **local lattice data** on these proper faces in this complementary case. Agreement of a degree on the larger system and the full comparison are additional requirements.

## 7. A single column test sees through all these extensions

Even when the separate indices disappear, the total determinant is still measurable by a single test. Let $d=3k+r$, $\alpha=k/d$, and start on six rows with $L_1,L_2,L_3,H_1,H_2,H_3$. Add the three columns of the matrix
$$
                         \begin{pmatrix} I_3\\ \mathbf1_{3\times3}\end{pmatrix}
$$
where the lower block is all ones. Each new column uses the full coefficient. After quotienting the initial steps the map from the three coefficient spaces has low outputs $x_i\bmod L_i$ and high outputs $\sum_i x_i\bmod H_j$. Pivot the low quotient outputs by integral complements to the low subspaces. The remaining matrix is exactly $F$. Thus the three increments are all one and the final determinant index is $|D|$ for **every** ambient lattice with exact pairs.

The first two columns are primitive jointly. In the corresponding elimination only the first two low inputs remain, and the first two high rows give the off-diagonal unit isomorphisms. The first column by itself is primitive as well. Hence the successive-column sum counts the full index even though intermediate spaces in that test are saturated. More precisely at each prime its only nonzero length is the final $v_p(D)$ before normalizing.

The low rows place $1-\alpha$ each on their own additional column. Each high row has residual mass $\alpha$, with conditional entropy at most $\log3$. Uniform allocation on the high block attains this maximum and has the required column totals. The exact numerical condition for this one comparison is therefore
$$
               \boxed{\qquad \frac{\log|D|}{d}
                      \le6H_{\rm bin}(\alpha)+3\alpha\log3 .
                      \qquad}                                   \tag{5}
$$
For $r=0$ the two separate tests in (2) give a slightly stronger constant. For $r>0$ this test still detects a large cycle even when (4) gives one. In particular the matrix of Section 3 with trace $N$ has one nonconstant invariant factor, so a single extra direction removes both individual defects, but (5) with $d=7$ fails for sufficiently large $N$. Integral compatibility on all one-step deletions is strictly weaker than the requested quantitative comparison.

For a direct sum of configurations of this shape the same determinant calculation is additive, using total low dimension and ambient dimension in the formula. Thus for rational mixtures realized as direct sums the averaged log determinant per coefficient dimension is tested against the entropy of the **averaged** mass. No inference from a single bad constituent to a failure of the average is valid without this check.

## 8. Positive case and further test

If $M=1$ on a $k$-dimensional cycle space and $r\ge k$, there is an explicit realization satisfying the column and degree bounds on the **whole** six-step list, as well as local compatibility on the proper faces. Identify the off-diagonal isomorphisms around the cycle so that all are identities. For each of $k$ copies take a four-dimensional ambient lattice with the first three coordinate lines low, and the kernels of $x_2+x_3,\ x_1+x_3,\ x_1+x_2+x_4$ high. Adjoin any remaining common-kernel lines. Both triple indices are one by unit minors. Each of the three flags has a totally unimodular adapted basis. Keep the low coordinate first, then the remaining coordinates with zero coefficient in the equation, the differences from a single chosen coordinate in its support, and finally that chosen coordinate. Expanding minors on the coordinate columns leaves a matrix of differences with at most one shared row. Apply CP106-E Section 1. This gives a degree on the full list and all the comparisons on its sublists. It does not assert equality with the separately corrected CP106-E degree on every face.

For an additional test **on the actual finite replicated balanced inputs**, see [CP106-B](six-row-boolean-certificate.md). Changing one column entry removes the invertibility condition on the simultaneous unweighted map. This produces a necessary condition even where the low sum or the three quotient maps have unexpected dependencies.

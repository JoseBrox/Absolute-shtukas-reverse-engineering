# Integral jets and the degree of a comparison

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/103247d177be8e1fd612a4ee802d4c45cbb9f165/research/foundations-rebuild/integral-jets-and-the-degree-of-a-comparison.md).*

**AP-007.12e.** An arithmetic contact can be measured by the torsion in two consecutive systems of integral equations. This works even if the test and the comparison have whole components in common. From the first order at which the rational kernel reaches its full size, the difference of the two torsion lengths is constant at every prime. Its value is the order of the residual resultant. One further finite map measures the entire discrepancy at any stable order. All orders use the same discrepancy once the kernel has stabilized.

For the [181-reader pencil](the-integral-pencil-of-the-181-readers.md) the return and the first variation on its kernel have respective Pfaffian factors
$$
                 (7,4),\qquad (1,28),\qquad (4,7)
$$
at zero, one and infinity. The repair removes the factor 7 from the residual return by moving its contribution to the variation on the kernel. These equal products are a case of a general integral formula.

We also construct a degree on the determinant line without choosing a positive form on all the readers. The parameter plane retains its two word coordinates. The degree has an exact formula in terms of these finite contacts and real angles. It agrees with the trace construction of [AP-007.12d](two-orders-and-a-projective-modification.md) in that family. It need not agree with the degree from the larger word presentation.

## 1. Integer equations giving the contact

Write $S_l=\mathbf Z[s,t]_l$ for forms of degree $l$, with $S_{-1}=0$. Let $A$ be a square matrix of size $n$ of homogeneous forms of the same degree $e\ge0$, with nonzero determinant $F$. Let $h$ be any primitive integral form of degree $b>0$. Repetitions in $h$ are allowed. Factor
$$
                           F=F_\parallel F_*,
$$
where $F_\parallel$ is the product, **at full multiplicity in $F$**, of all its primitive irreducible factors dividing $h$ over $\mathbf Q$. Retain the content of $F$ in $F_*$. Put
$$
              q=\deg F_\parallel,\qquad
              R=|\operatorname{Res}(h,F_*)|>0
$$
using the homogeneous resultant. For a constant $a$ the resultant in this order has magnitude $|a|^b$.

For $j\ge1$ form a square integer matrix with output module
$$
 C_j=\operatorname{coker}\left[
     S_{jb-1}^{\,n}\oplus S_{e-1}^{\,n}\longrightarrow S_{jb+e-1}^{\,n},
        \quad(x,y)\longmapsto A x+h^j y\right].
                                                                    \tag{1}
$$
This is a Sylvester matrix with the full comparison left intact. Write $a_{p,j}$ for the length of the $p$-primary torsion of $C_j$. Let $r$ be the first positive $j$ for which $\operatorname{rk} C_j=q$.

**Theorem.** Such $r$ exists and $r\le\max(1,q)$. For every $j\ge r$ and every prime $p$ there is an exact identity
$$
      \boxed{\quad a_{p,j}+c_p=j v_p(R),\qquad
                   a_{p,j+1}-a_{p,j}=v_p(R).\quad}                  \tag{2}
$$
Here $c_p\ge0$ is independent of $j$, with finite support. It is the length of the cokernel of an integral connecting map from a kernel to a free quotient of a cokernel. In particular (1) at two consecutive orders computes $R$ without evaluating the determinant polynomial or factoring it. One may use $j=\max(1,ne)$ if $q$ is unknown.

For an alternating $A$ use $F=\operatorname{Pf}(A)$ in all the definitions instead. Use $\operatorname{rk} C_j=2q$ to define $r$ and take **half** the lengths of both torsion and connecting cokernel. Then (2) holds with these conventions, and $r\le\max(1,q)$. These halves are integers even at 2.

## 2. Local description and stabilization

On $\mathbf P^1_{\mathbf Z}$ let $D_j$ have equation $h^j=0$. Primitivity makes it finite flat of degree $jb$ over $\mathbf Z$. Indeed no fibre is the whole projective line, and locally on the base after a faithfully flat extension one can move a nonzero value of $h$ to infinity and divide by a unit to make the equation monic. Equivalently use properness with finite fibres and the free monic description after such a change. Restrict $A:\mathcal O(-e)^n\to\mathcal O^n$ to $D_j$. After twisting by $jb+e-1$ its cokernel on sections is (1), by the sequence for $h^j$ and $H^1(\mathcal O(l))=0$ for $l\ge-1$.

The connecting map is the boundary from the kernel on $D_j$ to the cokernel twisted by $-jb$ on $D_j$, followed by quotient by integer torsion. It comes from
$$
             0\to\mathcal O_{D_j}(-jb)
              \xrightarrow{h^j}\mathcal O_{D_{2j}}
                    \to\mathcal O_{D_j}\to0
$$
applied to the two terms of the map $A$. Take global sections, exact on these finite schemes. Twisting the two terms together does not affect the local calculations below.

For clarity fix $p$ and pass if needed from $\mathbf Z_{(p)}$ to the discrete valuation ring $\mathbf Z_{(p)}[w]_{(p)}$, with the same uniformizer and infinite residue field. Smith exponents and free ranks do not change. Use a projective coordinate over this ring with $h$ nonvanishing modulo $p$ at infinity. Denote the ring by $O$, its fraction field by $K$, the resulting monic polynomial by $\phi(x)$, and the dehomogenized matrix again by $A$. Every twist in question is trivial on the resulting finite chart. Put
$$
   B_j=O[x]/(\phi^j),\quad A_j:B_j^n\to B_j^n,\quad
   K_j=\ker A_j,\quad Q_j=(\operatorname{coker} A_j)/\mathrm{torsion}.
$$

Over $K[x]$ use Smith factors $d_i$ of $A$. The rational rank of $Q_j$ is
$$
                  \sum_i\deg\gcd(d_i,\phi^j).
$$
It stabilizes at $q$ in the determinant convention. Its first stable positive order is the maximum of 1 and the ceilings of $v_\pi(d_i)/v_\pi(\phi)$ over irreducible $\pi\mid\phi$ and all $i$. This proves the claimed bound. At and after that order,
$$
            K_j=\phi^{j-r}K_r,\qquad Q_j\xrightarrow{\sim}Q_r        \tag{3}
$$
by multiplication and truncation respectively. For the first identity multiplication injects and gives the whole rational kernel by dimension. Divisibility of an integral representative by the monic polynomial $\phi^{j-r}$ over $K$ already gives an integral quotient. For the second, truncation surjects on cokernels and hence on the free quotients of equal rank.

Locally the connecting map is
$$
             \delta_j:K_j\to Q_j,\qquad
             x_0\longmapsto [\,A\widetilde x_0/\phi^j\,]\bmod\phi^j, \tag{4}
$$
where $\widetilde x_0$ is any polynomial lift. Changing it changes the expression by an image. Multiplying a lift at $r$ by $\phi^{j-r}$ shows that (3) identifies this map with $\delta_r$. A unit rescaling in making $h$ monic just rescales the trivialization. This proves local stability even for the invariant factors of the connecting map.

## 3. Count the two terms by one determinant

Compute the determinant of multiplication by $A$ on the free $O[z]$-module
$$
                        \big(O[z,x]/(\phi^j-z)\big)^n
$$
in the fixed polynomial basis. It is the resultant of $\phi^j-z$ with $\det A$. This follows by triangularizing multiplication by $x$ over a splitting field, counting repeated roots with multiplicity. For the determinant convention its first nonzero term has degree $q$ in $z$ and coefficient a unit times $R^j$. Indeed each factor of $F_\parallel$ has unit leading coefficient in the chart, since their primitive underlying factors divide $h$ and its leading coefficient is a unit. At every root of every such factor the first polynomial takes the value $-z$. The remaining resultant at $z=0$ is the $j$th power of the residual resultant up to a unit. Homogeneous changes of coordinates of unit determinant magnitude at $p$ and rescaling $h$ by a unit do not change this valuation. A possible root of $F_*$ at infinity contributes only a unit in the monic chart.

Now compute the same coefficient in Smith bases of the constant matrix $A_j$. At $j\ge r$ there are $q$ zero positions. To obtain degree $q$ one must take the nonzero constant diagonal entries and the determinant of the linear term on the zero block. That block is exactly (4). In fact for a kernel vector the output of the deformed map is the reduction of $z(A\widetilde x_0/\phi^j)$, whose first-order term is given by reducing the quotient modulo $\phi^j$. The zero target coordinates project to the free cokernel. Consequently the order at $p$ of this leading coefficient is
$$
                  a_{p,j}+\ell_O(\operatorname{coker}\delta_j).
$$
In particular $\delta_j$ has full rank. This proves (2) and the finite support assertion. Before $r$ the analogous lowest possible coefficient at the free rank is zero, so that connecting map is singular.

**Alternating case.** The polynomial Smith factors occur in equal pairs, by alternating elimination over the local principal ideal rings at the polynomial primes. Namely split a minimal-valuation nonzero entry with its mate as a plane and clear the cross entries by divisibility. This gives the improved bound on $r$ from the Pfaffian. For the finite matrix over $O$ use the perfect pairing on $B_j$ taking the coefficient of $x^{jb-1}$ in the reduced product. Its matrix in powers of $x$ has ones on the antidiagonal and zeros on the side of smaller total degree. This identifies $A_j$ with an alternating matrix over $O$. In the deformation the same product pairing is constant in $z$. For a product of degree at most $2jb-2$, divide by $\phi^j$ first. The quotient has degree at most $jb-2$ so that adding $z$ times the quotient to the remainder does not affect the top coefficient. Thus the linear variation on the kernel is alternating as well, using the free cokernel as the dual of the kernel. This dual identification follows by restriction to the primitive kernel, with torsion killed. Alternating elimination over $O$ gives even lengths on both terms. Dividing the determinant calculation by two proves the assertion.

The proof of (2) also works over a discrete valuation ring with primitive binary $h$, using the common factors scaled to be primitive there. No division by the residue characteristic is involved in the equations.

## 4. A determinant degree and an exact contact formula

Keep the parameter coordinates and their equality form. For a nonzero complex binary form $G$ of degree $k$ write
$$
          G=c\prod_{i=1}^k(\alpha_i s+\beta_i t),\qquad
          \mathcal H(G)=\log |c|+
              \sum_i\log\sqrt{|\alpha_i|^2+|\beta_i|^2}.
$$
This is independent of the factorization. It is the unique additive value on products of binary forms that gives the logarithm of the word norm on linear forms and the ordinary logarithmic absolute value on scalars. In particular it uses the usual product over all complex factors, including both members of a nonreal conjugate pair. It is a logarithmic quantity on single forms. No triangle inequality in the space of all forms is asserted.

For a generically invertible homogeneous map $U\to V$ take the rational line $\mathcal D=\det V\otimes(\det U)^{-1}$. In the alternating case $V^\vee\to V$ use the Pfaffian line $\mathcal D=\det V$. Write the determinant or Pfaffian polynomial as $\omega F$ in a basis of this line. Put
$$
                   \|\omega\|_X=\exp(-\mathcal H(F)).                \tag{5}
$$
This is a norm on the line because changing $\omega$ to $a\omega$ changes $F$ to $a^{-1}F$. With the integral generator its negative log is the degree. It is additive under direct sums and invariant under constant lattice isomorphisms of the comparison. In the linear alternating case it is determined by the paired sheaf of [AP-007.12c](recovering-integral-relations-on-the-projective-line.md) on the specified parameter line. The existence of this norm on a determinant line does not require an invariant positive form on all global sections.

For two linear factors with coefficient vectors $u,v$ let $[u,v]$ denote $|\det(u,v)|/(\|u\|\|v\|)$, the chordal distance of their projective zeros. Use every pair of factors of $h,F_*$ with multiplicity. For all $j\ge r$,
$$
 \boxed{\quad
   \sum_p(a_{p,j+1}-a_{p,j})\log p
     +\sum_{u\mid h,\ v\mid F_*}\log [u,v]^{-1}
       =b\,\mathcal H(F_*)+(\deg F_*)\,\mathcal H(h).
       \quad}                                                       \tag{6}
$$
Indeed the first sum is $\log R$ by (2). The homogeneous resultant factors over the complex numbers as the product of the pair determinants with the scalar factors raised to the respective opposite degrees. Substitution gives (6). The identity also covers a constant residual form and an empty angle sum. This recovers the degree by a test with no shared factor. With shared factors one must add back $\mathcal H(F_\parallel)$ to the recovered residual value. Taking $h$ equal to each repeated component without removing the whole shared factor would give infinite angle terms.

## 5. Singular sections of the return

Take a primitive pair $u$ and a complementary integral pair $w$ with $\det(u,w)=1$. Set $h(x)=\det(u,x)$ and let $q$ be its multiplicity in the Pfaffian $F$. Suppose $\dim\ker A(u)=2q$, equivalently the stable order is one. Then $R$ is the absolute coefficient of $z^q$ in $F(u+zw)$. In the primitive kernel lattice $K$ take $A'_w$ to be the restriction to $K$ of the first derivative at zero of $A(u+zw)$. Equation (2) reads
$$
      v_p(R)=\tfrac12\ell_p\big((\operatorname{coker} A(u))_{\rm tor}\big)
                  +v_p\!\left(\operatorname{Pf}(A'_w)\right).       \tag{7}
$$
In the first term take the length of the torsion subgroup. The correction is independent of the complementary choice by homogeneity. One can also prove (7) by a basis extending $K$, since the leading term must use every kernel direction and already uses the minimum possible number of first derivatives. This argument alone does not handle higher-order contact.

For the alternating comparison of [two orders](two-orders-and-a-projective-modification.md) with $k$ extra planes the Pfaffian up to sign is
$$
                          d^2m\,s^{k+1}t(t-s).
$$
The three kernels have the expected ranks. Their factors are as follows.

| Point | Half kernel rank | Residual Pfaffian factor | Kernel variation factor |
| --- | ---: | ---: | ---: |
| $[1:0]$ | 1 | $m$ | $d^2$ |
| $[1:1]$ | 1 | $1$ | $d^2m$ |
| $[0:1]$ | $k+1$ | $d^2$ | $m$ |

In fact the residual factors are the products of the nonzero ordinary Smith factors of the three-by-three matrix (2) in that note, with extra unit planes where $s=1$. At zero its rank-two minors have gcd $m$, at one there is a unit rank-two minor, and at infinity the rank-two minors have gcd $d^2$. The leading coefficient has magnitude $d^2m$ in every case, which proves the table. The line degree in (5) is $\log(d^2m)+\tfrac12\log 2$, agreeing with the trace construction there. Thus the table and (6) compute this degree without the choice of a hyperbolic decomposition. At $d=2,m=7,k=6$ these are the factors announced above.

As a check on the stabilization hypothesis take
$$
             A=\begin{pmatrix}p s&t\\p^a t&0\end{pmatrix},
               \qquad h=t,\quad a\ge0
$$
in the determinant convention. Then $r=2$, $a_{p,1}=1$, $a_{p,2}=\min(1,a)$ and $v_p(R)=a$. In the affine chart $s=1$ the first two torsion values follow by reading the constant system and then the two nonzero Smith directions modulo $t^2$. For $a=0$ the torsion actually drops to zero before stabilization. A positive contribution at the first jet would give the wrong degree.

The [integer check](check-integral-jet-contacts.py) computes Smith factors of (1) directly in 51 test families including nonmonic and repeated tests, common components, and a test vanishing on every point of the projective line modulo 2. Run with Python and SymPy 1.14. Paper proof with finite checks.

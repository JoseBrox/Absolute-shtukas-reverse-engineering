# Seven directions distinguish two integral readings

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8f99e1aefbbd7be92e07b0ffccfda83f3c6e2a1f/research/foundations-rebuild/seven-directions-distinguish-two-integral-readings.md).*

**AP-007.11p.** At two the group and the linearized construction differ already on **three bits** when one asks for a common linear identification of the letters. The obstruction is a system of seven linear incidence conditions. The dimensions of its spaces of solutions are six and seven. We also prove that the discrepancy persists in the limiting volume distance, uniformly after adding any number of unused coordinates.

This concerns direct comparisons by an invertible linear change on a letter, repeated on the word. It leaves open equality of the two tables tested separately, a comparison by general transformations of whole words, and comparisons after allowing new shifts of the entire flags. In particular it does not disprove the sharp joint height inequality.

## 1. The two readings

Let $k$ be a field of characteristic two and put
$$
     A=k[e_1,\ldots,e_b]/(e_1^2,\ldots,e_b^2),\qquad G=\mathbf F_2^b .
$$
For $0\ne v\in G$ set
$$
     l_v=\sum_{v_i=1}e_i,\qquad
     d_v=1-\prod_{v_i=1}(1-e_i),\qquad
                       J_v=l_v A,\qquad I_v=d_v A.
$$
The second formula is the group reading, via $1-e_i=[e_i^{\rm std}]$ in $k[G]$. The first is its linearization. Multiplication by either element is square-zero with image equal to kernel of dimension $2^{b-1}$. Indeed change basis linearly for $l_v$ and by a group automorphism for $d_v$.

In the local price of [AP-007.11o](signed-linear-flags-from-a-finite-flat-hopf-algebra.md), use a letter with input $x$ at zero, output at the hub, and one two-dimensional input at positive weight one. Its two maps from the origin to the hub are
$$
                              1,\quad N .                           \tag{1}
$$
Call this label $W(N)$. Here $N$ is multiplication by $l_v$ or $d_v$, respectively, and we may tensor it with the identity on any $k^a$. This adds a plain wire. For the group letter these are precisely the two line inputs $1,1-[v]$ in the product of [AP-007.11n §2](residue-lifts-and-the-binary-exterior-algebra.md#2-two-binary-realizations). For the linearized letter they are the exterior inputs in direction $v$. All other weights are zero and their inputs have been absorbed at the origin.

For the comparison take $k$ inside the residue field and use a sample as in AP-007.11o. The two labels may be placed in the **same** one-row matrix $[1\ 1]$ with zero shifts. Write $\sigma(N,N')$ for this volume after the hub limit and the word limit. More generally (1) is used for any square-zero endomorphism with image equal to kernel on the same space. For its lift take a change of basis from the ordinary one-bit product with a plain wire, using any integral invertible lift of the change and its inverse. Any two such choices agree in the limits by [AP-007.11n §1](residue-lifts-and-the-binary-exterior-algebra.md#1-a-local-estimate-on-arbitrary-words). Every label here has zero individual volume.

For $b\ge3$ let $\mathcal D$ be the seven nonzero directions on the first three bits. Allow any common $U\in\operatorname{GL}(A\otimes k^a)$ on the linearized letters. Write $L_v,D_v$ for multiplication by $l_v,d_v$, respectively, with that padding. Let $\sigma_*$ be the switch between the two separate coordinate directions on two bits, using the same sample and limits. We prove
$$
   \boxed{\quad
     \sum_{v\in\mathcal D}\sigma(D_v,UL_vU^{-1})
                        \ \ge\ \frac{1}{40}\sigma_* .\quad}        \tag{2}
$$
A common change on the hub alone gives the same formula, since the inverse on the input at zero is free.

In the averaged volumes of AP-007.11n the right side is
$\sqrt{\log 2\,/\,\pi}/40$.
Thus **at least one** of the seven comparisons has averaged switch at least $\sqrt{\log 2\,/\,\pi}/280$. Here averaging always means expectation at finite word length before its ultralimit. The assertion holds in particular for any common invertible binary change, with no bound on $a$. We give the details of the averaging in §4.

## 2. A linear test for the incidence defect

For a list $E_v\subset A$ indexed by the nonzero binary vectors define
$$
    K(E)=\{f:G\to A\ \text{$\mathbf F_2$-linear}:
                                      f(v)\in E_v\text{ for all }v\ne0\}.
$$
This is a $k$-vector space. Equivalently its variables are $b$ vectors over $k$ and its conditions use their indicated sums. We have
$$
               \dim_k K(J)=2^b-1,\qquad
               \dim_k K(I)=b+\binom b2 .                           \tag{3}
$$

For $J$, the coordinate conditions write $f(e_i^{\rm std})=e_i h_i$ with $h_i$ independent of $e_i$. For distinct $i,j$, reduce the condition at $e_i^{\rm std}+e_j^{\rm std}$ modulo $e_i+e_j$. It says that $h_i$ and $h_j$ have identical coefficients on every monomial involving neither index. Hence the $h_i$ are the respective restrictions of a common $h\in A$ with its top coefficient arbitrary. This gives $f(v)=l_v h$, which works for every $v$. The common kernel of the multiplications is exactly the top monomial line.

For $I$, view the output in the group basis as a function on $G$. The image of $1-[v]$ consists of functions constant on the pairs $x,x+v$, by inclusion and dimension. Write $f(v)(x)=F(x)(v)$ with $F(x)$ a linear functional on $k^b$. The equations become
$$
                       (F(x)-F(y))(x-y)=0
                                      \qquad (x,y\in G).
$$
Subtract the arbitrary constant $F(0)$. The resulting $F$ satisfies $F(x)(x)=0$ and $F(x)(y)=F(y)(x)$. Taking $y$ successively from the standard basis shows that $F$ extends linearly, and the zero diagonal and symmetry say precisely that the form is alternating. Conversely every such choice works. This proves (3).

Restrict now to $\mathcal D$. The other bits and the padding just give multiplicity $d=2^{b-3}a$ in the three-bit computation. Put $r=4d$ and
$$
       q_v=r-\dim\big((I_v\otimes k^a)
                          \cap U(J_v\otimes k^a)\big).
$$
An invertible common change preserves the dimension of $K$. Inside the solution space for the changed linearized conditions impose also the group conditions. At direction $v$ this costs at most $q_v$ dimensions since the value already belongs to the changed subspace. By (3) the dimension drops from $7d$ to at most $6d$. Thus
$$
                           \sum_{v\in\mathcal D}q_v\ge d.           \tag{4}
$$
This incidence bound is sharp. For the identity change the singleton and two-coordinate directions agree as ideals. In the quotient by $l_{111}$ the group element $d_{111}$ becomes $e_1 e_2$, generating a one-dimensional ideal on the three bits. This gives the entire loss in (4). The [exact finite check](check-signed-linear-flags.py) also verifies both dimensions in (3) by binary elimination for $1\le b\le 7$.

## 3. From an image discrepancy to a volume discrepancy

The following argument applies to two endomorphisms of a common $2r$-dimensional space, with $r$ positive and even, each square-zero of rank $r$. We claim that
$$
          \sigma(N,N')\ge
             \frac{r-\dim(\operatorname{im}N\cap\operatorname{im}N')}
                  {10r}\ \sigma_* .                                \tag{5}
$$
This step is needed because an obstruction on letters need not in general survive an asymptotic normalization.

The switch is nonnegative by projection and is symmetric. It obeys the triangle inequality and is invariant under simultaneous conjugation. For the latter use the common change at the hub and separate inverse changes at zero, then the residue estimate. For the triangle inequality take the switches of $X,Y$ and $Y,Z$ in block sum. Add the rows in the first row and merge the two $Y$ columns into one supported in the second row, by subtracting the identical upper entries. Explicitly one uses the two $Y$ columns with opposite signs in the first row and retains the lower entry. This is an allowed integral column combination. The leading diagonal now gives the switch of $X,Z$ together with the single $Y$, of volume zero. This uses exactly the block and leading rules of [AP-007.11j §2](reversing-coset-flags-by-group-multiplication.md#2-two-estimates-with-no-factor-of-the-alphabet-size), with the cloud-width error vanishing. Equivalently twice the switch is the valuation distance on these normalized labels.

Write the space as $F\oplus E$, with $E=\operatorname{im}N$ and $N$ identifying $F$ with $E$. Use this identification throughout for matrices of size $r$. Put
$$
          \delta(g)=\sigma(N,gNg^{-1}).
$$
It is subadditive on products, unchanged by inversion, and zero on the centralizer of $N$. In particular every lower shear and every $\operatorname{diag}(B,B)$ for invertible $B$ has zero cost. Choose $g$ with $gNg^{-1}=N'$, and put $q=r-\dim(E\cap gE)$. Suppose $q>0$.

By a lower shear on the left of $g$ we may arrange
$$
                 gE=F_0\oplus E_0,\qquad
                   \dim F_0=q,\quad \dim E_0=r-q ,
$$
since the graph part over $F_0$ can be canceled. For $X:E\to F$ let $U_X$ be the upper shear with that block. Whenever $\operatorname{im}X\subset F_0$ and $E_0\subset\ker X$, this shear fixes $gE$ pointwise and acts trivially on the quotient by $gE$. It is therefore conjugate by $g$ to a lower shear. Thus $\delta(U_X)\le2\delta(g)$.

We spell out the uniform number of such operations. Put $s=\max(1,\lfloor q/2\rfloor)$. When $q\ge2$ choose $L\subset F_0$ of dimension $s$. There exists a map onto $L$ killing $E_0+L$, since the quotient has dimension at least $q-s\ge s$. This gives a square-zero $X$ of rank $s$. By diagonal conjugations every square-zero block of that rank has the same upper bound. Every smaller positive rank $j<s$ costs at most $4\delta(g)$. Indeed in the standard square-zero block of rank $s$, replace the identity between its two $s$-spaces by identity plus a nilpotent Jordan block of size $j+1$, extended by zero for the nilpotent part. Subtract the original block and conjugate. Upper shears add their blocks.

When $q=1$ the allowed nonzero rank-one block either has square zero or is a scalar times a rank-one projection. In the latter case rescale the allowed block to the projection. In diagonal coordinates it is $E_{11}$, and $E_{11}+E_{12}$ is conjugate to it. Their difference realizes rank one and square zero. Thus in every case an upper shear with square-zero block of rank at most $s$ costs at most $4\delta(g)$.

Represent the space as two exterior bits with multiplicity $r/2$, so $N$ multiplies by the first bit. Swapping the two bits exchanges the components $10$ and $01$ and fixes $00,11$. The swap is a lower shear, an upper shear and the same lower shear, using the two opposite maps between $10$ and $01$. This is the ordinary swap identity in characteristic two. In the identification $E\simeq F$ the upper block is square-zero of rank $r/2$, from second-bit zero to second-bit one. Split it into $\lceil r/(2s)\rceil$ square-zero blocks of ranks at most $s$. The swap therefore costs at most
$$
              4\lceil r/(2s)\rceil\,\delta(g)
                         \le 10(r/q)\,\delta(g)
$$
since $s\ge q/3$ and $q\le r$. Its cost is exactly $\sigma_*$ by cancellation of the common plain wire. This proves (5). Combining (4) and (5) gives (2).

## 4. Normalization and scope

The coordinate switch uses multiplication by the first and the second exterior variable separately. In the group basis these are the two group products with the other line at zero. Use the integral group tensors as lifts, changing bases at the origin and hub. By [AP-007.11j (1)](reversing-coset-flags-by-group-multiplication.md#1-the-comparison) the switch for weight one agrees in the limit with the ordinary left switch reading the **complementary** coordinate in each column. The heights can be taken to infinity first. By [AP-007.11d §5](two-sided-prime-volumes-and-the-ordered-estimate.md#5-the-two-geometries-on-a-word) the averaged prime switch has exactly the generic value for this pair. It is
$$
               \mathbb E\max(X,Y)=\sqrt{\log 2\,/\,\pi},
                  \qquad X,Y\text{ independent }N(0,\log 2).
$$

For (2) with averaging, one must avoid integrating a word ultralimit. For fixed matrices over a finite residue field, make the preceding finitely many basis choices and elementary operations there first. Lift the matrices over a finite extension and use the same operations on the residue labels at each place. In the binary case all lifts may use integer entries with odd determinants for the invertible matrices. For a larger finite field one may choose the roots representing a fixed residue embedding separately above two, using the finite place partition in a splitting field. The positive precisions of the finitely many comparisons then have a common lower bound. All inequalities of §3 follow as well for the limits of the expected switches by the same block proof and the uniform residue estimates. Equivalently apply those inequalities with their vanishing errors before the expectation and the word limit. The calculation of $\sigma_*$ just given is for precisely that order. This establishes the averaged bound.

The incidence test thus supplies a necessary distinction for a proposed common map, even with arbitrary fixed padding. It concerns a mixture of the two kinds of labels in one ambient space. It does not show that either separate system fails any determinant bound. Paper proof.

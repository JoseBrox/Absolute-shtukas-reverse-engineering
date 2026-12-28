# Absolute shtukas from systems of equations

The map $`(x,y)\mapsto x+7y`$ sends $`\mathbb Z^2`$ onto $`\mathbb Z`$. Where has the factor $`7`$ gone? Set $`x=0`$ and the image becomes $`7\mathbb Z`$. Varying the allowed inputs reveals arithmetic that the whole image conceals.

A classical shtuka over a finite field compares a family of vector bundles on a curve with its transform by Frobenius, allowing changes at specified points. A vector bundle is a family of vector spaces admitting local bases. Over the field $`\mathbb F_p`$ of $`p`$ elements, $`p`$ prime, the Frobenius map on parameters raises them to the $`p`$th power. The project of **absolute shtukas** seeks a comparable structure for the integers that relates real volumes to divisibility at every prime.

The equation-first approach is called AP-007. We [recover ranks](#recovering-the-ranks-from-the-volumes) and [build volumes](#building-a-matrix-volume-on-words) on words. [One determinant](#the-mixed-determinant-inequality) bounds prime losses on compatible planes. Recovering the [specified maps on sixteen letters](#returning-to-the-sixteen-letters) from the [original construction](../../GUIDE.md) remains open.

Only elementary linear algebra is assumed. Logarithms are natural.

## Which variables have to agree?

Let $`R`$ be a commutative ring with identity, for example $`\mathbb Z`$ or $`\mathbb Q`$. An $`R`$-**module** is an abelian group with scalar multiplication satisfying the vector space laws over $`R`$. Nonzero scalars need not have inverses. A **submodule** contains zero and is closed under differences and scalar multiplication. For modules $`U,V`$ write $`U\oplus V`$ for the pairs with componentwise operations. A **linear relation** from $`U`$ to $`V`$ is a submodule of $`U\oplus V`$. The graph $`\{(x,f(x)):x\in U\}`$ of a linear map $`f:U\to V`$ is one example.

To **compose** relations $`S\subseteq U\oplus V`$ and $`T\subseteq V\oplus W`$ take all pairs $`(x,z)`$ for which there exists a single $`y\in V`$ with $`(x,y)\in S`$ and $`(y,z)\in T`$.

For example, let $`x,y,z\in\mathbb Z`$ and require $`y=2x`$ and $`y=3z`$. Thus $`2x=3z`$, or $`(x,z)=(3t,2t)`$ for some integer $`t`$. Eliminating $`y`$ separately from each equation would admit every pair. In particular it would admit $`(1,1)`$, which requires $`y`$ to equal both $`2`$ and $`3`$.

### Keeping the inputs and recording the output

For matrices $`A:R^\ell\to R^k`$ and $`B:R^\ell\to R^m`$ and a submodule of allowed inputs $`D\subseteq R^\ell`$, the **recorded image** is

```math
S=\{B\xi:\xi\in D,\ A\xi=0\}=B(D\cap\ker A).
```

A variable in the equations whose value is only required to exist is an **auxiliary variable**, also called a witness. In the example take $`D=\mathbb Z^3`$, $`\xi=(x,y,z)`$, $`A\xi=(y-2x,y-3z)`$ and $`B\xi=(x,z)`$. Then $`y`$ is the witness. The kernel $`\ker A`$ consists of inputs sent to zero. The same notation allows vector inputs. If $`E`$ is an $`R`$-module, the matrix $`B`$ acts from $`E^\ell`$ to $`E^m`$ by $`(B\xi)_j=\sum_i B_{ji}\xi_i`$.

### Why the original words matter

The [original model](../intrinsic-comparison/common-bit-atlas.md) starts with the alphabet $`W=\{0,1\}^4`$. For a finite set $`C`$, write $`R^C`$ for the functions $`C\to R`$, with basis vectors $`e_c`$ supported at $`c`$ and equal to one there. An observation $`r:W\to C`$ induces the map $`R^W\to R^C`$ sending $`e_w`$ to $`e_{r(w)}`$.

The notation $`13|24`$ means to group the first and third bits, then the second and fourth. The pairings $`12|34`$, $`13|24`$ and $`14|23`$ read one letter in three ways. For example, $`0101`$ gives $`01|01`$ and $`00|11`$ in the first two. Each grouping supplies observations, such as reading just the first pair. If two observations occur in one equation, both act on the same input in $`R^W`$. This is the role of the common $`y`$ above.

### What must a comparison preserve?

A **diagram** lists objects and maps between them. A **mark** singles out a vector, subgroup or map that must be carried to its designated counterpart. For marked maps $`f:U\to V`$ and $`f':U'\to V'`$ the comparisons $`a:U\to U'`$ and $`b:V\to V'`$ must satisfy $`b\circ f=f'\circ a`$, so both paths from $`U`$ to $`V'`$ agree. For instance, $`e\mapsto e`$ and $`e\mapsto-e`$ on a named generator have equal ranks and agree modulo two. They disagree modulo four. Keeping the map is a stronger requirement than keeping its rank. If descriptions share an input or a map, their **overlap** consists of this common data. Comparisons must agree there.

## A volume obtained by adding ranks

Let $`E`$ be a rational vector space of finite dimension $`d>0`$. For $`U\subseteq E^m`$ a subspace, write $`r(U)=\dim_{\mathbb Q}(U)/d`$. This **normalized rank** gives $`r(E)=1`$ and $`r(E^m)=m`$. A **filtration** here assigns to each $`s\in\mathbb R`$ a subspace $`F(s)\subseteq E`$, with $`F(t)\subseteq F(s)`$ for $`s<t`$. We include the boundary at a jump, so $`F(s)=\bigcap_{t<s} F(t)`$.

A **score** is a function $`X:C\to\mathbb R`$ on a finite basis index set $`C`$. It gives a filtration on $`E=\mathbb Q^C`$. Its **upper cut** at level $`s`$ is

```math
F_X(s)=\operatorname{span}_{\mathbb Q}\{e_c:X(c)\ge s\}.
```

Thus $`X(w)=w_1+2w_2`$ on the sixteen letters selects eight directions at level two and four at level three. The cut contains all linear combinations of the selected elements. Membership in the cut needs no extension of $`X`$ to arbitrary vectors. Different filtrations may use different bases of the same space.

### How long does each direction survive?

Let $`B=(b_1,\ldots,b_\ell)`$ be a rational $`m\times\ell`$ matrix of **full row rank**, meaning that the columns span $`\mathbb Q^m`$. A column acts by $`b_i:E\to E^m`$, $`u\mapsto (B_{ji}u)_{j=1}^m`$. Give column $`i`$ a filtration $`F_{X_i}`$ and a real shift $`\beta_i`$. A positive shift raises its scores. At threshold $`s`$ we see

```math
S_B(s)=\sum_{i=1}^{\ell} b_i F_{X_i}(s-\beta_i),\qquad
J(B;X,\beta)=\int_{\mathbb R}
\bigl(r(S_B(s))-m\,\mathbf 1_{\{s<0\}}\bigr)\,ds .
```

Here $`X=(X_i)_i`$ and $`\beta=(\beta_i)_i`$. The sum of subspaces consists of all sums formed by taking one vector from each. Thus $`S_B(s)`$ is the image with the cuts as allowed inputs. The indicator $`\mathbf 1`$ equals one when its condition holds and zero otherwise. For finite scores the full row rank makes the integrand zero far to the left. It is also zero far to the right. We call $`J`$ a **volume**. It is a signed area measured relative to the step at zero. In the one-column case it is the average score plus the shift. We can therefore move the average into the shift and work with scores of mean zero. A direction lost at level $`-2`$ contributes $`-2`$ times its rank.

### Two small calculations

Take $`E=\mathbb Q`$ and every score zero. For $`B=(1,7)`$ and $`\beta=(0,t)`$ the line survives until $`\max(0,t)`$, so $`J=\max(0,t)`$. The second column could be any nonzero rational number. This measurement sees dependence over $`\mathbb Q`$. At threshold one and $`t=2`$ only the second input remains. Multiplication by seven still maps the rational line onto itself.

For two independent columns in two rows with shifts $`3`$ and $`-1`$ the rank drops from two to one at $`-1`$ and from one to zero at $`3`$. The signed areas give $`J=3-1=2`$. In general with zero scores one obtains the largest sum of shifts on a column basis, a subset of columns forming a basis of $`\mathbb Q^m`$. Indeed, scanning columns from highest to lowest shift and retaining each new independent direction gives a basis with the maximum possible rank above every threshold.

## Recovering the ranks from the volumes

Now suppose we know only the numbers $`J(B;X,\beta)`$. Column $`i`$ carries a **label** $`X_i`$ in a set $`\mathcal X`$. Equal labels prescribe the same family of allowed inputs wherever they occur. We are given no underlying vector space. The labels have a zero and dilations $`X\mapsto cX`$ for $`c>0`$ satisfying $`1X=X`$, $`c(dX)=(cd)X`$ and $`c0=0`$. Set $`0X=0`$.

### What the numbers must satisfy

For each full row rank $`B`$ and label list $`X`$ the function $`\beta\mapsto J(B;X,\beta)`$ takes $`\mathbb R^\ell`$ to $`\mathbb R`$. The [reconstruction theorem](differentiating-homogeneous-volumes.md) assumes the following laws.

* **Addition.** Putting two systems in separate sets of rows and columns, with zeros elsewhere, adds their values. The empty system has value zero. An identity matrix has value $`\sum_i\beta_i`$. Adding $`s`$ to every shift adds $`ms`$.
* **Linear maps.** Invertible rational row operations preserve the value. Replacing the list by rational column combinations cannot increase it if each new column uses only columns of its own label with shifts at least its own. On $`\left(\begin{smallmatrix}B_1& *\\0&B_2\end{smallmatrix}\right)`$ the value is at least the sum for $`B_1,B_2`$ with their respective labels and shifts. All matrices tested must have full row rank.
* **Scaling.** Simultaneous dilation gives $`J(B;cX,c\beta)=cJ(B;X,\beta)`$.

There is also a regularity assumption. For each pair of labels $`X,Y`$ we use the probability distribution defined by the two-column values

```math
J((1,1);(X,Y),(0,-s))=\mathbb E[(Z-s)_+],\qquad s\in\mathbb R .
```

Here $`u_+=\max(u,0)`$ and $`\mathbb E`$ is the mean with respect to the given probabilities. The variable $`Z`$ has mean zero and depends on the ordered pair $`X,Y`$. For two scores of mean zero on one common basis, $`Z`$ is $`Y-X`$ on a uniformly chosen basis element. Indeed, $`\max(X,Y-s)=X+(Y-X-s)_+`$. The negative slope from the left gives $`\Pr(Z\ge s)`$, the probability of $`Z\ge s`$. Write $`d(X,Y)=(\mathbb E Z^2)^{1/2}`$. Require $`d(0,X)<\infty`$ and $`d(uX,vX)=|u-v|d(0,X)`$ for $`u,v\ge0`$. This says that dilations of one label move at constant speed.

### A reference column for every output

Append the identity $`I_m`$ with zero labels and common shift $`s`$. With $`\mathbf 1_m`$ the vector of ones, the theorem gives

```math
g_B(s)=J([B\ I_m];(X,0),(\beta,s\mathbf 1_m)),
\qquad r(S_B(s))=m-g'_{B,-}(s).
```

For a line of height $`t`$ we get $`g(s)=\max(t,s)`$. The reference adds length at rate one exactly where the old line has disappeared. At $`s=t`$ its **left derivative**, the limiting slope from below, is zero. This counts the boundary line. For example, the two independent columns of heights $`3,-1`$ give $`g(s)=\max(3,s)+\max(-1,s)`$. At $`s=1`$ the slope is one, so exactly one direction survives.

The reconstructed cuts satisfy $`r(F_X(s))=\Pr(Z\ge s)`$ for the pair of labels $`0,X`$ and $`F_{cX}(s)=F_X(s/c)`$ for $`c>0`$. These separate distributions still leave a question. Why do the slopes for different matrices describe subspaces of the same object?

## Which changes of equations preserve volume?

A **presentation** lists variables, allowed inputs, equations and an output map.

### First compare all possible inputs

In a **test**, choose a rational vector space $`E`$ and give each label subspaces $`L_X(t)\subseteq E`$ that increase with $`t\in\mathbb R`$. In the finite example one can take $`L_X(t)=F_X(-t)`$. Two presentations with the same output coordinates are **equivalent** if their images agree in every test. We write $`S\subseteq T`$ when every test gives this inclusion. Put $`D=\bigoplus_i L_{X_i}(\beta_i)`$. If the stack of $`A`$ above $`B`$ has independent rows, the [presentation theorem](../intrinsic-comparison/volumes-of-linear-systems.md) assigns

```math
v\bigl(B(D\cap\ker A)\bigr)
=J\left(\begin{bmatrix}A\\ B\end{bmatrix};X,\beta\right)-J(A;X,\beta).
```

To see why this value respects inclusion, take the input variables as basis symbols and impose just the first system’s equations. In this test, witnesses for the second system give linear combinations valid in every test. Row operations and the triangular bound give the inequality of values. Applying it both ways gives equality. Imposing equal outputs on two sets of witnesses also gives $`v(S+T)+v(S\cap T)=v(S)+v(T)`$.

### Then isolate a single level

Write $`O(t)=L_0(t)`$. For $`l<h`$ work in the quotient $`O(h)/O(l)`$, where vectors differing by an element of $`O(l)`$ are identified. The length of an intermediate subspace $`S`$ is $`v(S)-l`$. In one row, intersect $`L_{TX}(-Ta)`$ with $`O(h)`$ and add $`O(l)`$. By constant speed its value is the mean of $`\min(h,\max(l,T(Z-a)))`$ for the pair $`0,X`$. As $`T\to\infty`$ only the two endpoints survive away from $`Z=a`$. At a point of positive probability take levels increasing to $`a`$ from below.

The limiting length divided by $`h-l`$ gives the rank of $`F_X(a)`$. Translation and dilation make this rank independent of the interval, also for images of several cuts. Split the interval in two. Projection to the upper quotient has kernel containing the lower image. Both lengths equal the corresponding widths times the same rank. By subtraction there is no room in the kernel for any more positive length. Summing over thin intervals gives the integral in the preceding construction and proves the slope formula.

### Why this suffices for witnesses

Write $`M`$ for the object of rank one. Its subspaces obey rank-nullity with real ranks. Domain rank equals kernel rank plus image rank. Take rational matrices $`P:M^a\to M^b`$ and $`Q:M^d\to M^b`$ and a direct sum of cuts $`D\subseteq M^d`$. The condition on $`x`$ that $`Px+Qy=0`$ for some $`y\in D`$ has rank

```math
a-r(PM^a+QD)+r(QD).
```

Indeed the rank lost is that of the map $`x\mapsto Px`$ modulo $`QD`$. Both image ranks come from the slope formula. This recovers sums, intersections, images and inverse images. The **rank distance** of $`S,T`$ is $`r(S+T)-r(S\cap T)`$. Identify subspaces at distance zero and include limits of sequences whose terms become arbitrarily close. The resulting system is unique up to isomorphism preserving operations and ranks.

## Why put a tensor at several points?

Where can we find volumes satisfying all these laws at once? The problem is to let different columns carry different observations while making them contribute to the same output. A tensor allows us to specify which indices a map may read together.

A **tensor** in $`V_1\otimes\cdots\otimes V_d`$, with bases chosen in the finite-dimensional rational spaces $`V_j`$, is an array $`T_{i_1,\ldots,i_d}`$. The tensor product of two arrays has entries given by multiplying entries, one from each array. A **placement** assigns each factor to a point, also called a site. At a site $`P`$ we group its factors into one space $`V_P`$. Products group factors at coincident sites. We can insert a trivial factor $`\mathbb Q`$ carrying $`1`$ at any unused site. A **restriction** applies one linear map $`A_P:V_P\to V'_P`$ per site, giving $`(\bigotimes_P A_P)T`$.

### The value of sharing an index

Write $`\mathcal T`$ for all such finite arrays with their placements. We seek a function $`H:\mathcal T\to\mathbb R\cup\{-\infty\}`$, finite except for $`H(0)=-\infty`$. It must satisfy $`H(T\otimes U)=H(T)+H(U)`$ and must never increase under restrictions. At points $`P,Q`$ the diagonal tensor

```math
\Delta_r(P,Q)=\sum_{j=1}^r e_j\otimes e_j
\qquad\text{has value}\qquad d(P,Q)\log r .
```

Thus $`d(P,Q)=H(\Delta_2(P,Q))/\log 2`$. It is nonnegative since a projection at each end can select the scalar $`1`$, of value zero. To see the triangle inequality, tensor the diagonals on $`P,Q`$ and $`Q,R`$. At $`Q`$ apply the linear form taking $`e_i\otimes e_j`$ to one for $`i=j`$ and zero otherwise. The result is $`\Delta_r(P,R)`$. After identifying points at zero distance we have a metric. With two sites any rank $`r>0`$ matrix is equivalent to $`\Delta_r`$ by changes of basis and removal of zero rows and columns.

### A sum with a common choice

In a **direct sum** of arrays $`T_j`$ on the same set $`S`$ of sites, each site receives the summand index $`j`$, and entries with inconsistent indices vanish. In the plane constructed below, put $`w(S)`$ equal to half the perimeter of the convex hull of $`S`$, the smallest convex set containing it. Use the length for a segment and zero for a point. Then

```math
H\left(\bigoplus_j T_j\right)
=w(S)\log\sum_j \exp\bigl(H(T_j)/w(S)\bigr)
```

for $`w(S)>0`$. At $`w(S)=0`$ use $`\max_j H(T_j)`$ instead. Taking $`r`$ copies of a scalar one gives $`w(S)\log r`$. For three vertices of a unit equilateral triangle this gives $`\frac32\log r`$. The formula requires the index at **every** site of the direct sum. In our matrix construction the output will deliberately lack the column index.

On a [line](an-intrinsic-price-on-the-whole-line.md), the product, restriction and direct sum laws on all subsets already determine the value. To see the two bounds, write each entry as a product of matrices, one per site, beginning and ending in dimension one. Each matrix depends only on the index at its site. Minimizing over the intermediate spaces gives an upper bound. Contracting against auxiliary matrices gives lower bounds from two points. The key is to preserve the same directions across every gap, so that the bounds meet.

## From integral comparisons to a Euclidean plane

Take **integral** arrays $`X,Y`$ (integer entries) on the same list of at least two sites. Write $`X\preceq Y`$ if for each $`\varepsilon>0`$, each sufficiently large integer $`c`$ and then all sufficiently large $`n`$ we have, with $`q=2^{cn}`$,

```math
q^2 X^{\otimes n}=\sum_{j=1}^{r_n} P_j+E\pmod{q^3},
\qquad r_n\le e^{\varepsilon n},\qquad |E_i|\le q
```

at every entry $`i`$. Each $`P_j`$ is a restriction of $`Y^{\otimes n}`$ over $`\mathbb Z/q^3\mathbb Z`$, the integers modulo $`q^3`$. Group corresponding factors at each site.

This [finite ring test](one-integral-comparison-in-three-presentations.md) connects the matrices with entries $`0,\pm1`$ used by Alpöge and collaborators to those with power-of-two denominators in OpenAI’s arithmetic tensor geometry. Splitting a matrix into binary digits costs polynomially many terms at a fixed number of sites. Dividing the congruence by $`q^2`$ separates a small real error from an integer multiple of $`q`$. This proves equivalence for eventual existence, without rates of convergence. [Grouping factors into blocks](one-arithmetic-order-with-or-without-blocks.md) also preserves the optimal exponential rate.

### Why the geometry has two dimensions

**Separate four points.** At sites $`1,2,3,4`$ write $`13|24`$ for $`\Delta_2(1,3)\otimes\Delta_2(2,4)`$ and similarly for the other pairings. Even allowing each term any product of $`n`$ choices from the two other pairings, $`13|24`$ cannot be obtained at arbitrarily small exponential cost. The [proof](from-four-sites-to-all-tree-transfers.md) iterates a hypothetical construction until a nonzero integer determinant would have a divisor larger than its absolute value.

**Recover distances.** The [separation theorem](constructing-prices-by-finite-replacements.md) gives a function $`H`$ satisfying $`X\preceq Y\Rightarrow H(X)\le H(Y)`$ for which that product has strictly larger value than either alternative. Grouping powers by multiplicities gives solutions on finite lists. Compactness makes them simultaneous. Each product has value $`\log 2`$ times the sum of its two distances. Here one sum is strictly largest. On a tree with distance along paths, the two largest sums coincide.

**Find disks.** This strict inequality alone would not ensure a plane. The [disk theorem](a-disk-from-four-arithmetic-prices.md) inserts intermediate points preserving the comparison laws. Two integral factorizations of [the same coefficients](../intrinsic-comparison/hall-crossing-obstruction.md#2-a-two-insertion-calculation-over-the-integers), based on Bulgaru’s identity, control squared distances. They yield disks on which all distance errors are at most $`\varepsilon`$ times the radius. Rescaling and taking a common limit gives a Euclidean plane with the stated direct sum rule. One may choose $`H`$ homogeneous (scaling positions by $`t>0`$ scales the value by $`t`$) and minimal in the pointwise order. No compatible choice is everywhere as small and somewhere smaller.

**An exact calculation.** Take one finite group per site. Let $`T`$ equal one on a [subgroup of their product](a-cut-formula-for-finite-group-relations.md) and zero elsewhere. Project the sites onto a line of uniformly random direction. At each threshold $`t`$ make a matrix with the indices on one side as rows and the rest as columns. Then $`H(T)`$ is $`\pi/2`$ times the mean integral of its log rank over $`t`$. Translation matches the continuations of any two allowed initial tuples. With two sites at distance $`d`$, the mean projected length is $`2d/\pi`$, recovering $`d\log r`$ for a diagonal of size $`r`$.

## Building a matrix volume on words

Fix positive integers $`b,n`$ and an alphabet $`\Omega`$ of $`2^b`$ letters. A word of length $`n`$ is an ordered list of $`n`$ letters. A **recoding** is a bijection $`\Omega\to\{0,1\}^b`$. Applying it letter by letter to $`u\in\Omega^n`$ gives $`b`$ binary strings of length $`n`$. For example, on four letters one can read the pair $`(x,y)`$ or $`(x,x+y\bmod 2)`$. Either recoding recovers the original letter.

Let $`B`$ be a rational $`m\times\ell`$ matrix of rank $`m`$. For each column $`i`$ choose a recoding and nonnegative bit weights $`x_{ij}`$ on the right, and another recoding with weights $`y_{ij}`$ on the left. Together these choices form $`X_i`$. Dilating a label multiplies its weights. All choices with zero weights give the zero label. Use $`D=2^{bn}`$ words. Put $`c=\log 2`$ and choose $`h>0`$.

### The array, one entry at a time

For each column $`i`$, row $`k`$ and word $`u`$, put the coefficient $`B_{ki}`$ at the following simultaneous indices in a tensor $`T_{n,h}`$. Every other entry is zero.

* At the origin put $`(i,u)`$. At the output point $`(0,h)`$ put $`(k,u)`$.
* For every distinct positive weight $`s`$ on the right, put a site at $`(\sqrt{2/n}\,s,0)`$. Record $`i`$ and the strings for which $`x_{ij}\ge s`$. Use the same list of sites for all columns. If the list of strings is empty, record just $`i`$.
* On the left do the same at $`(-\sqrt{2/n}\,s,0)`$ using the left weights.

For instance, take $`n=2`$ and the word $`(01,11)`$. With the original bit order and weights $`(3,1)`$, level one records the strings $`01`$ and $`11`$. Level three records just $`01`$. A second column could use the recoding above. Its second string would then be $`10`$. At the output both columns still use the original word.

### Attaching the shifts

Give the origin index a score $`t_i=\beta_i-c\sqrt{n/2}\sum_j(x_{ij}+y_{ij})`$. To evaluate a scored array, take its $`N`$th power and keep only entries in which index $`i`$ occurs $`N_i`$ times at the origin, for integers $`N_i\ge0`$ with $`\sum_i N_i=N`$. Add $`\sum_i N_i t_i`$ to $`H`$ of this restricted tensor, maximize over the counts and divide by $`N`$. Call the limit as $`N\to\infty`$ the value $`\widehat H`$ of the scored tensor. The number of possible lists is at most $`(N+1)^\ell`$, so the logarithm of this number divided by $`N`$ tends to zero.

### Removing the common contribution

The [word formula](gaussian-physical-registers.md) and its [two-sided version](separating-opposite-readings-of-the-same-word.md) give, for $`m>0`$,

```math
J(B;X,\beta)=m\lim_{h\to\infty}\lim_{n\to\mathcal U}
\left(\widehat H(T_{n,h})-h\log(mD)\right).
```

Without the extra sites or shifts, the matrix between origin and output has rank $`mD`$, hence value $`h\log(mD)`$. A single copied string has $`2^n`$ choices. Half the distance to the site of weight $`s`$ times $`\log(2^n)`$ is $`c\sqrt{n/2}\,s`$, exactly the centering term for that bit. The common limiting convention $`\mathcal U`$ is explained next. To [evaluate two groups of sites](two-clouds-and-the-dilute-exterior-power.md), the proof orders rows and columns by a normal variable and eliminates in that order. [Copying a string](copied-registers-inside-wire-geometry.md) at several sites reduces to this calculation after adding an unused string. The resulting $`J`$ satisfies the reconstruction laws.

## The laws of the cuts on words

A **free ultrafilter** $`\mathcal U`$ on the positive integers is closed under supersets and finite intersections. It contains no finite set and contains exactly one of each set and its complement. Writing $`\lim_{n\to\mathcal U}a_n=a`$ means that $`\{n:|a_n-a|<\varepsilon\}\in\mathcal U`$ for every $`\varepsilon>0`$. For example, $`(-1)^n`$ has limit one or minus one according as the even or odd integers belong to $`\mathcal U`$. Every bounded real sequence has such a limit and ordinary limits are preserved. The same choice is used for all the tests. The subsequent limit as $`h\to\infty`$ is ordinary. Independence of all joint ranks from that choice is not assumed.

### What two recodings can measure

To say that $`G_X`$ gives the **distribution** of a filtration means that $`r(F_X(s))=\Pr(G_X\ge s)`$. Two filtrations have the **joint distribution** of $`(G_X,G_Y)`$ if, for every $`s,t`$,

```math
r(F_X(s)\cap F_Y(t))=\Pr(G_X\ge s,\ G_Y\ge t).
```

In a single recoding on one side, bit weights $`a_j`$ give the law of $`\sum_j a_j G_j`$ with independent centered normal variables $`G_j`$ of variance $`c=\log 2`$. Centered means of mean zero. The variance is then the mean square. A centered normal of variance $`v>0`$ has density $`e^{-t^2/(2v)}/\sqrt{2\pi v}`$, and variance zero gives a constant zero.

For instance, $`G_1-G_2`$ has variance $`2c`$. Its cut at zero has rank $`1/2`$ by symmetry.

The [Gaussian theorem](gaussian-physical-registers.md) gives a joint normal law even for two different fixed recodings with nonnegative weights on the right. Every linear combination of the pair is normal. The proof splits the word into blocks. Disjoint blocks contribute independently. Bounds on large values allow the central limit theorem, which gives a normal limit for the sum divided by the square root of the block count.

### Two sides of the same word

[Opposite sides separate](separation-on-one-word-before-raising.md) in the limiting matrix values. One can give the entire left family a second independent word while retaining the same column index. The proof compares words with prescribed letter counts. Permutations within those classes align the retained strings, with a normalized error tending to zero. A **signed word score** allows real weights of either sign. To evaluate it, add a common constant on the right and another on the left, enough to make all weights nonnegative. The resulting volume is independent of these constants when each is applied to *every* bit of *every* column on its side. All columns on a given side still use the same word. In this way the [rank construction](two-sided-prime-volumes-and-the-ordered-estimate.md) applies to both sides, with the variances adding for a sum of the two scores.

### Three cuts that cannot be three events

On four letters use the bits $`x_1=x`$, $`x_2=y`$ and $`x_3=x+y\bmod 2`$. Let $`U_i`$ be the zero cut for weights $`(1,-1)`$ in coordinates $`(x_i,x_j)`$, $`j\ne i`$. After adding one to both weights, they become $`(2,0)`$. The only positive level in the construction keeps just $`x_i`$, so either choice of $`j`$ works. For a pair, choose the common coordinates $`(x_i,x_j)`$. The two scores then give opposite normal variables. Hence $`r(U_i)=1/2`$ and $`U_i\oplus U_j=M`$. Three pairwise disjoint events of probability $`1/2`$ are impossible. [Three lines in a plane](rational-projective-heights-inside-one-row.md) have exactly the required intersections. Later these same cuts will give coordinates in which both the integral and the real determinants can be computed.

## What survives modulo a prime power?

A **lattice** in a rational vector space is the integer span of a basis. For a subgroup $`I`$ of a lattice $`L`$, its **saturation** is $`I^{\mathrm{sat}}=L\cap\operatorname{span}_{\mathbb Q} I`$. We call $`I`$ primitive if $`I=I^{\mathrm{sat}}`$. The **index** $`[I^{\mathrm{sat}}:I]`$ counts the distinct translates $`x+I`$ for $`x\in I^{\mathrm{sat}}`$. For instance, $`x\mapsto(2x,2x)`$ from $`\mathbb Z`$ to $`\mathbb Z^2`$ has image of index two in the diagonal.

Fix a prime $`p`$. Write $`v_p(a)`$ for the exponent of $`p`$ in the numerator of a nonzero rational $`a`$ minus its exponent in the denominator, so $`v_p(1/p)=-1`$. At integer **depth** $`h\ge1`$ work over $`D_h=\mathbb Z/p^h\mathbb Z`$. A group of $`p^b`$ elements has **length** $`b`$. Thus $`D_h`$ has length $`h`$. Quotients divide orders and subtract lengths.

### Counting lost digits

An integral matrix $`B:\mathbb Z^\ell\to\mathbb Z^m`$ of rational rank $`r`$ can be diagonalized by invertible integer row and column operations. Its nonzero diagonal entries in Smith normal form are positive integers $`d_1\mid\cdots\mid d_r`$. Write $`I_h`$ for the image of the reduced map $`D_h^\ell\to D_h^m`$. Coordinate $`j`$ loses $`v_p(d_j)`$ digits, up to the available depth. Thus

```math
hr-\operatorname{length}(I_h)
=\sum_{j=1}^r\min\{h,v_p(d_j)\}
\ \longrightarrow\ v_p([I^{\mathrm{sat}}:I]),
\qquad I=B\mathbb Z^\ell .
```

For $`x+7y`$ at $`p=7`$ the loss is zero. Restrict to $`x=0`$ and the image is $`7D_h`$, of length $`h-1`$. This gives one lost digit at every depth. In normalized calculations on a space of dimension $`d`$, divide ranks and lengths alike by $`d`$.

### Reducing solutions and solving again

The solutions of $`2x=0`$ modulo four are $`0,2`$. Both give zero modulo two, where solving afresh also permits one. Reducing the kernel can lose solutions.

A **tower** in $`m`$ rows is a family of subgroups $`S_h\subseteq D_h^m`$ for which reduction from $`h+1`$ maps $`S_{h+1}`$ onto $`S_h`$. To compute its kernel under a matrix, solve at each higher level and intersect the images at level $`h`$. The [finite equations](../intrinsic-comparison/geometry-from-prime-power-tests.md) keep both calculations. A congruence in an auxiliary equation affects the allowed witnesses even when no error appears in the output.

### Which image is being measured?

The maps $`x\mapsto(x,0)`$ and $`x\mapsto(0,x)`$ have identical Smith factors but different images. Adjoin a column $`(1,0)`$. At depth $`h`$ this adds zero length in the first case and $`h`$ in the second. More generally, a vector belongs to a finite image exactly when appending it adds zero length.

The [matrix test](one-shear-for-real-and-integral-images.md) uses the three maps $`(y,x)\mapsto(y+\varepsilon Bx,x)`$ on target plus source, $`\varepsilon=0,\pm1`$. Smith bases at a prime and orthonormal bases over the reals reduce the calculation to coordinate pairs. Varying the scale of $`B`$ recovers both the finite lengths and the real volume factor on the orthogonal complement of $`\ker B`$. More generally, on a [line](#why-put-a-tensor-at-several-points) fix which indices label operators, inputs and outputs. The [real optimization](the-real-product-and-the-canonical-hilbert-norms.md) selects a normalized pair of inner products per gap in a factorization of smallest intermediate dimensions. Their norms multiply under independent products.

## Measuring the same arrays at all primes

For $`a\in\mathbb Q^\times=\mathbb Q\setminus\{0\}`$ write $`|a|_p=p^{-v_p(a)}`$ and set $`|0|_p=0`$. A map is integral at $`p`$ if each entry has absolute value at most one there. A **place** of $`\mathbb Q`$ here is a prime with this absolute value or the real place with the ordinary absolute value.

For the minimal plane constructed above, the [simultaneous comparison](construction-of-the-joint-prime-prices.md) gives, at each $`p`$, a probability distribution on functions $`P:\mathcal T\to\mathbb R\cup\{-\infty\}`$ of placed rational tensors, with $`P(0)=-\infty`$. Each sample satisfies the product and direct sum laws of $`H`$ and cannot increase under maps integral at $`p`$. On nonzero scalars $`P(a)=\log|a|_p`$. All calculations at a given prime use one sample before averaging. A nonlinear identity such as the direct sum rule need not survive averaging.

### A bound from the size of the entries

For a list $`y`$ of positions of the tensor factors and $`\lambda>0`$ put $`P_\lambda(T;y)=\lambda P(T;y/\lambda)`$, scaling every position. For nonzero integral $`T`$ put $`\|T\|_2=(\sum_i |T_i|^2)^{1/2}`$, summing over all entries. One form of the comparison is

```math
\sum_{p\in S}\mathbb E_p
\frac{H(T;y)-P_{\lambda_p}(T;y)}{\lambda_p}
\ \le\ \log\|T\|_2 .
```

Here $`S`$ is any finite set of primes and $`\mathbb E_p`$ averages over the law at $`p`$. Each term is nonnegative. One may also take the limit $`\lambda_p\downarrow 0`$ in each term. For the scalar $`T=14`$ the contributions are $`\log 2`$ and $`\log 7`$, exactly exhausting $`\log 14`$. The [proof](a-three-site-height-obstruction-over-the-base-field.md) excludes simultaneous approximations of a tensor power by tensors of strictly smaller value per copy when the product of the error bounds is less than one. Separating the resulting finite inequalities and passing to a limit gives one family of laws for all tests.

### Back to columns

Use $`P_{1/\log p}`$ in the scored word formula, so the scalar $`p`$ has value $`-1`$. Take expectation **before** the limits in $`n,h`$ to obtain $`f_p(B;X,\beta)`$. For integral $`B`$ the [comparison on words](signed-contractions-and-the-starting-volumes.md) gives $`f_p\le J`$. For an invertible rational $`m\times m`$ matrix $`A`$,

```math
f_p(AB;X,\beta)=f_p(B;X,\beta)-v_p(\det A).
```

Indeed, integer changes of determinant $`\pm1`$ are reversible and diagonal factors have their scalar costs. [Clearing denominators](../intrinsic-comparison/volumes-of-linear-systems.md) extends the rule. For $`B=(1,7)`$ with zero labels and shifts $`(0,t)`$, multiplication of the second column by seven lowers its effective shift by one at seven. Thus $`f_7=\max(0,t-1)`$, whereas $`J=\max(0,t)`$.

The [full argument](simultaneous-comparison-at-fixed-polynomial-multiplicities.md) recovers [OpenAI’s simultaneous comparison theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex) using the preceding construction. Finite interpolation extracts the same coefficients at all primes, giving a version for polynomial entries with a prescribed average exponent of the selected monomials. Over a [number field](lifting-prescribed-prime-laws-with-their-height-bound.md), a finite extension of $`\mathbb Q`$, one can lift a prescribed prime law once the extension of $`H`$ is fixed. To recover the original law, average over the places above $`p`$, the absolute values extending $`|\cdot|_p`$. Weight a place by the dimension of the completed field over $`\mathbb Q_p`$, the field obtained by completing $`\mathbb Q`$ for $`|\cdot|_p`$. Normalize the weights to sum to one.

## From volumes to subgroups and back

Fix $`p`$. In each [test of a presentation](#which-changes-of-equations-preserve-volume) take increasing families $`L_X(t)`$ of submodules over $`\mathbb Z_{(p)}`$, the rationals with denominator prime to $`p`$. Require $`pL_X(t)=L_X(t-1)`$, and write $`O=L_0(0)`$. In the presentation formula replace $`J`$ by $`f_p`$. Denote the resulting volume by $`V_p`$.

### A cut at a fixed depth

How can a real threshold $`a`$ on label $`X`$ select a subgroup modulo $`p^h`$? For a dilation $`T>0`$ use

```math
\frac{\bigl(L_{TX}(-Ta)\cap O\bigr)+p^hO}{p^hO}
\quad\text{inside}\quad O/p^hO .
```

Let $`S\subseteq O^m`$ be the inverse image of the solution subgroup at this depth. Its image modulo $`p^h`$ has length $`V_p(S)+mh`$, subtracting the volume $`-mh`$ of $`p^hO^m`$. Apply the rule to **all** constraints, including those on witnesses.

The [reduction theorem](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md) and its [two-sided extension](two-sided-prime-volumes-and-the-ordered-estimate.md) take an ordinary limit of these lengths as $`T\to\infty`$. Convexity controls the difference between the local volume and its leading linear term. In a bounded interval the leading terms cancel. Identify subgroups whose sum and intersection have equal length. This gives towers as before, with real lengths in $`O^m/p^hO^m`$. For one column with zero label the cut at $`a>0`$ eventually vanishes, since $`L_0(-Ta)\subseteq p^hO`$ once $`Ta\ge h`$. For $`a\le0`$ the cut is full.

### How much information is in one prime?

Keep all depths, all named cuts and equations, and products on disjoint copies. In the signed word construction these lengths [recover](recovering-the-labelled-rays-from-one-integral-table.md) the real-shift local values at that prime, the geometric $`J`$ and the rational ranks.

The first step is [rounding after addition](continuous-volumes-from-integer-shifts.md). An integer shift $`j`$ replaces a lattice $`L`$ by $`p^{-j}L`$. To realize a shift $`-1/2`$ on $`N`$ copies of one line, use $`p^{\lceil N/2\rceil}O`$. Its volume divided by $`N`$ tends to $`-1/2`$. Rounding each copy first would give $`-1`$. In $`m`$ rows the error for a full image is at most $`m/N`$. Next approximate each label by its cuts on a finite grid. The error is bounded by the largest grid spacing plus the mean distance of the score from the grid interval. Refining the grid recovers the label before dilation. Joint tests are essential. This reconstruction does not select a unique starting set of lengths.

### Reversing the output

Take an invertible $`\ell\times\ell`$ rational matrix $`A`$. Take $`B`$ from its first $`m`$ rows and $`C`$ from the last $`\ell-m`$ rows of $`(A^{-1})^{\mathsf T}`$. The rows of $`C`$ span $`\ker B`$ since $`BC^{\mathsf T}=0`$ and their number equals its dimension. With $`+`$ and $`-`$ denoting output at $`(0,h)`$ and $`(0,-h)`$ in the [word formula](#building-a-matrix-volume-on-words), [duality](complementary-rows-on-the-physical-labels.md) gives

```math
f_p^+(B;X,\beta)=\sum_i\beta_i+f_p^-(C;X,-\beta)-v_p(\det A).
```

The minors of $`B`$ and $`C`$ on complementary sets of columns differ by the factor $`\det A`$ up to sign. This explains the correction, which vanishes for $`J`$.

## Products, quotients and lost exactness

The **support** of a word system lists all bit positions used by its equations, including its witnesses. Supports are disjoint if they share no position. A product then uses a rectangular array, imposing the first system in the columns and the second in the rows. For the rational systems [the ranks multiply](independence-by-concentration-and-duality.md). In large powers almost all the rank lies near the mean score. Applying this bound also to annihilators, the forms vanishing on the subspaces, controls losses when eliminating witnesses.

For two full row rank matrices the [corresponding volume formula](prime-volumes-on-the-full-word-space.md) is

```math
V(B\otimes C)=kV(B)+mV(C),
\qquad V=J\ \text{or}\ f_p ,
```

where $`B,C`$ have $`m,k`$ rows respectively. The matrix $`B\otimes C`$ has entries $`B_{ij}C_{ab}`$ indexed by row pairs $`(i,a)`$ and column pairs $`(j,b)`$. Add the two input scores and shifts. The scored word arrays factor and their values per row add.

### Products of integral subgroups

In an ordinary lattice the **primitive lift** of a rational subspace is its intersection with that lattice. In the reconstruction a tower $`S\subseteq O^a`$ is **primitive** if $`S\cap p^jO^a=p^jS`$ for every integer $`j\ge0`$. Thus division by $`p`$ within the ambient lattice never takes us out of $`S`$. Each recovered rational subspace $`U`$ has a unique [primitive lift](../intrinsic-comparison/geometry-from-prime-power-tests.md) $`\Lambda_p U`$. It has length $`h\,r(U)`$ at depth $`h`$.

Write $`S\diamond T`$ for the product of subgroups in the ambient product. For ordinary lattices this is the span of $`s\otimes t`$ with $`s\in S,t\in T`$. In the [tower construction](the-product-of-arbitrary-integral-modifications.md) the corresponding operation is determined by matrix images and the case with a primitive factor. It preserves kernels in either variable on towers. The proof presents each factor by an image, then controls the error in a finite kernel by lifting to higher precision.

When one factor is the primitive lift of a rational subspace, the product equals the intersection of the row and column conditions. To see why primitivity matters, take $`S=T=2\mathbb Z`$ inside $`\mathbb Z`$. Both separate conditions give $`2\mathbb Z`$ in the product line, whereas $`S\diamond T=4\mathbb Z`$.

### The correction for quotients

A **subquotient** is $`X/U`$ for subgroups $`U\subseteq X`$ of one object. A map on subquotients can be specified by the inverse image of its graph in the two numerator groups. To compose such maps, use one intermediate class and allow its representatives to differ by the subgroup being divided out.

For $`M=X/U`$ and $`N=Y/V`$ on disjoint supports, $`M\otimes N`$ is $`X\diamond Y`$ modulo $`U\diamond Y+X\diamond V`$. The [correction](derived-products-of-integral-relations.md) is

```math
\operatorname{Tor}_1(M,N)=
\frac{(U\diamond Y)\cap(X\diamond V)}{U\diamond V}.
```

It measures the kernel missed when tensoring an exact sequence, one in which each image equals the next kernel. For $`X=Y=\mathbb Z`$ and $`U=V=2\mathbb Z`$ it is $`2\mathbb Z/4\mathbb Z`$. Equivalently, tensoring multiplication by two with $`\mathbb Z/2\mathbb Z`$ turns an injection into zero.

## When should we average?

Suppose we are given the integral objects and their operations, with lengths still to be assigned. A **modification** in $`a`$ rows is a subgroup between $`p^cO^a`$ and $`p^{-c}O^a`$ for some integer $`c\ge0`$. For $`B\subseteq A`$ two such groups, a normalized volume assigns the quotient $`A/B`$ the nonnegative length $`V(A)-V(B)`$, with $`V(O)=0`$ and $`O/pO`$ of length one.

The rules split lengths along intermediate subgroups and under projection into image and kernel. Invertible rational changes of coordinates applied to both groups preserve length. Multiplying both by a disjoint modification in $`b`$ rows multiplies length by $`b`$. Use the rules in either direction. We can delete zero quotients, rename or reorder positions and add unused ones. By the [integral comparison theorem](integral-comparison-before-choosing-a-volume.md), any inconsistency has a finite witness. A finite list of quotients must never be equivalent by the moves to itself plus $`O/pO`$ and possibly further quotients. If no such list exists, a linear functional nonnegative on quotients gives a normalized volume.

### One choice for the entire calculation

An **extreme** volume cannot be written as a weighted average of two different volumes with both weights positive. On a countable system closed under the integral operations, every normalized volume has a [unique probability distribution](the-simplex-of-integral-volumes.md) on extreme volumes with that average. Call a sampled extreme volume a **component**. The proof first forces independence on disjoint products by extremality. Products of copies give every moment, the mean of a product of powers of lengths.

For example, suppose a quantity has values zero and one with equal probabilities. Its square has mean $`1/2`$, whereas the product of two independently sampled copies has mean $`1/4`$. To calculate with several subgroups we use one component for all of them.

### A measurement at every depth

Fix a countable diagram in the signed word model. On almost every component each quotient $`M`$ of towers in $`a`$ rows has a [decreasing profile](depth-profiles-of-integral-quotients.md) $`d_M:[0,\infty)\to[0,a]`$, continuous from the right, characterized by

```math
\operatorname{length}(M^{\otimes q}/p^h M^{\otimes q})
=\int_0^h d_M(t)^q\,dt,\qquad q,h=1,2,\ldots .
```

Each power uses disjoint copies. For $`\mathbb Z/p^j\mathbb Z`$ the profile is one up to $`j`$ and zero from $`j`$ onward. In general the integral to infinity is the length, possibly infinite. The limit at infinity is the rank $`r_M`$. For disjoint factors the profiles satisfy

```math
d_{M\otimes N}=d_Md_N,\qquad
d_{\operatorname{Tor}_1(M,N)}=(d_M-r_M)(d_N-r_N).
```

For two cyclic quotients take the smaller exponent. Moments recover the function even between integer depths. The [correction formula](the-depth-of-the-torsion-correction.md) and [Künneth theorem](a-kunneth-formula-at-every-depth.md) extend this to finite sequences of maps with consecutive composites zero. Before tensoring, replace $`X/U`$ by the map $`U\hookrightarrow X`$. In degree $`i`$, add tensor terms from degrees summing to $`i`$ and corrections from degrees summing to $`i-1`$. This gives the profile of homology, the kernel modulo the preceding image. Tensoring with a third object tests exactness at each depth.

## How two rows give a field of scalars

Fix one component. Which scalars act on $`U_h=O/p^hO`$ without using fixed bit positions? Allow [limits with auxiliary positions](integral-relations-over-the-space-of-components.md). A test in $`a`$ rows uses a reference modification $`H`$ in $`b`$ rows and a modification $`D`$ in $`ab`$ rows. Compare $`(H,D)`$ with $`(K,E)`$ by the difference in volume between the sum and the intersection of $`D\diamond K`$ and $`E\diamond H`$, divided by the row count. Use fresh positions, even for two copies of one test. Keep sequences for which these distances tend to zero. This removes dependence on the particular auxiliary positions.

A subgroup of $`U_h\oplus U_h`$ is the graph of an endomorphism (a linear map $`U_h\to U_h`$) precisely when its first projection is onto and its only pair above zero is $`(0,0)`$. These graphs form a ring $`R_h`$. Addition uses one common input and adds the outputs. Multiplication composes graphs. For $`\mathbb Z/p^h\mathbb Z`$ these maps multiply by residues.

### Why composition commutes here

In the [graph construction](the-valued-field-of-scalar-graphs.md) two copies without fixed positions count as disjoint. The product of two graphs gives a square with the two maps on opposite edges. Every input occurs. Both paths reach the same last coordinate, so the two composites agree.

Write $`R=\varprojlim_h R_h`$ for the ring of sequences of graphs compatible under reduction. Inverting $`p`$ gives a field $`K=R[1/p]`$. It has a valuation $`v:K\to\mathbb R\cup\{+\infty\}`$ satisfying

```math
v(a)=+\infty\iff a=0,\quad v(p)=1,\quad
v(ab)=v(a)+v(b),\quad v(a+b)\ge\min\{v(a),v(b)\}.
```

For an integral graph, $`v`$ measures how far it agrees with zero. Division loses precision equal to the divisor’s valuation, giving $`R=\{a\in K:v(a)\ge0\}`$. If pairwise distances tend to zero, graphs stabilize at each fixed depth, giving the limit. Thus $`K`$ contains $`\mathbb Q_p`$ and is complete for the distance $`p^{-v(a-b)}`$.

### A graph at one depth may fail to lift

At depth $`t`$, possibly fractional, two scalars agree if their difference has valuation at least $`t`$. Take $`L=\mathbb Q_2(\sqrt2)`$ with $`v(2)=1`$ and retain lattices invariant under conjugation. Multiplication by $`\sqrt2`$ is invariant at depth $`3/2`$ because its conjugate differs by $`2\sqrt2`$. No scalar in $`\mathbb Q_2`$ has valuation $`1/2`$. Hence no such scalar gives this graph, even approximately to the required precision.

Let $`L/K`$ be a finite Galois extension of finite extensions of $`\mathbb Q_p`$, so the elements fixed by all $`K`$-automorphisms of $`L`$ are precisely $`K`$. Use [lattices invariant](wild-ramification-and-scalar-graph-descent.md) under these automorphisms. Every such graph lifts to a base scalar precisely for **tame ramification**, when the index of $`v(K^\times)`$ in $`v(L^\times)`$ is prime to $`p`$. Then an integral weighted average of conjugates gives a lift. Otherwise, in the wild case, an invariant residue may have valuation outside the base group.

[Two rows suffice](two-rows-test-the-entire-coefficient-geometry.md) to test whether scalar graphs at every allowed depth lift. Elimination then expresses the coefficient systems in any dimension by coordinatewise valuation bounds in suitable bases. This tests coefficients alone.

**What changes if the same equations are repeated?** [Artuskg's comparison](when-repeated-word-equations-recover-an-integral-graph.md) repeats one fixed integral relation with a separate witness at each step and uses the same equations to read the two ends. If reductions of actual integral solutions eventually give a compatible full graph at every prime and depth, the integral graphs eventually equal one integer graph. Solving afresh modulo a prime power can behave differently. For the same conclusion to hold for every fixed choice of end equations, the reversible rational part must carry an integral lattice bijectively to itself. For instance, a rational rotation can preserve inner products while the same end equations give different signs over the reals and modulo powers of five. This is a result for the specified repeated systems, not a way to make arbitrary marked word equations repeat.

## Powers, precision and the tilt

In a valuation ring $`R=\{x:v(x)\ge0\}`$ with $`v(p)=1`$, if $`v(a-b)\ge h>0`$ for $`a,b\in R`$, what precision is guaranteed for $`a^p-b^p`$? In the binomial expansion of $`(b+(a-b))^p`$ the intermediate coefficients are divisible by $`p`$. Thus the guaranteed precision is at least $`\min(ph,h+1)`$.

The [power operation](lifting-frobenius-by-cyclically-invariant-relations.md) defines $`\Phi_h:R_h\to R_{\min(ph,h+1)}`$ on the graph rings above, even when the input graph lacks a higher lift. Take $`p`$ copies of its defining relation and impose cyclic symmetry. Mixed terms lie in orbits of size $`p`$, giving the extra digit. The operation is multiplicative. At depth one, reducing back to depth one gives **Frobenius**, the ring endomorphism $`z\mapsto z^p`$ in characteristic $`p`$, where $`p\cdot1=0`$.

### Compatible roots

Put $`S=\{(z_i)_{i\ge0}:z_i\in R_1,\ z_{i+1}^p=z_i\}`$, with coordinatewise ring operations. Deleting the first coordinate inverts Frobenius. The [inverse limit theorem](witt-operations-and-the-tilt-of-the-coefficient-field.md) gives the same $`S`$ if $`R_1`$ is replaced by the image $`R/pR`$ of the compatible graphs. Iterated powers of later terms supply arbitrarily accurate lifts of earlier ones. Products of nonzero elements in $`S`$ are nonzero. Its field of fractions $`K^\flat`$, the **tilt**, is complete of characteristic $`p`$, with bijective Frobenius. The valuation of $`z\ne0`$ is $`p^iv(\widetilde z_i)`$ at any nonzero coordinate $`z_i`$, for any lift $`\widetilde z_i\in R`$. The root condition makes the expression independent of $`i`$.

### Evaluating Witt vectors

The $`p`$-typical **Witt ring** $`W(S)`$ consists of sequences $`(a_0,a_1,\ldots)`$ in $`S`$. Its addition and multiplication are given by the universal integer polynomials that make each function

```math
w_r(a_0,\ldots,a_r)=\sum_{j=0}^r p^j a_j^{p^{r-j}}
```

additive and multiplicative before specialization. One solves for the sum and product successively in $`r`$ with formal variables and only then evaluates in $`S`$. This matters because division by $`p`$ in $`S`$ is impossible. For $`z\in S`$ put $`z^\sharp=\lim_i\widetilde z_i^{\,p^i}`$ using any lifts of its residues to $`R`$. There is a ring map $`\theta:W(S)\to R`$ sending $`(z,0,\ldots)`$ to $`z^\sharp`$.

### When does the map have a nonzero kernel?

The complete field $`K`$ is **perfectoid** if its positive valuations can be arbitrarily small and Frobenius on $`R/pR`$ is onto. With surjectivity, it suffices to find a nonzero element of $`R/pR`$ some power of which is zero. Such a residue has a lift of valuation strictly between zero and one. Each successive root divides that valuation by $`p`$.

The [one-relation theorem](one-witt-relation-and-the-largest-perfectoid-subfield.md) says $`\ker\theta\ne0`$ exactly when $`K`$ contains a perfectoid subfield. Then the fraction field of the image is the largest one. Rescaling any nonzero relation and successively improving its precision gives a generator of the kernel.

Can we detect this by finding a positive finite valuation in the tilt? A [counterexample](nontrivial-tilt-without-a-perfectoid-subfield-inside-cp.md) starts with $`\pi_0=p`$. Successively adjoin a root $`\pi_{n+1}`$ of $`X^p+\pi_n^{n+1}X-\pi_n`$ to $`\mathbb Q_p`$ and complete the union. This tilt has positive finite valuations. Yet a fixed residue fails to acquire a $`p`$th root at any later stage. The proof uses this failure for elements of a hypothetical perfectoid subfield.

## Two Witt operations on one algebra

The [original construction](../../GUIDE.md) asks for two operations to come from one integral algebra. Let $`A=\mathbb Z[q,q^{-1}]`$, the ring of finite sums of integer multiples of powers of $`q`$, allowing negative exponents. Let $`S`$ be a commutative ring with a specified homomorphism $`A\to S`$ and write $`1+tS[[t]]`$ for formal power series with coefficients in $`S`$ and constant term one. In a product the coefficient of $`t^k`$ is the sum of products of coefficients whose indices add to $`k`$. For $`n\ge1`$ the two [original Witt operations](../../manuscript/65-witt-frobenius.md) on this group are

```math
F(t)\longmapsto F((1+q+\cdots+q^{n-1})t),\qquad
F(t)\longmapsto \prod_{i=0}^{n-1} F(q^it).
```

For $`q=1,n=2`$ and $`F=1+at+bt^2+\cdots`$ the quadratic coefficients are $`4b`$ and $`2b+a^2`$. Modulo two the second still reads $`a^2`$. These operations on series have a different domain from the power operation on graphs.

### Trace and norm when roots coincide

Put $`A_n=A[z]/(\prod_{i=0}^{n-1}(z-q^i))`$. Division by a monic polynomial gives the basis $`1,z,\ldots,z^{n-1}`$. The trace and norm of an element are the trace and determinant of its multiplication matrix. The first rule uses the trace of $`z`$, the second the norm of $`F(zt)`$ after extending scalars to $`S[[t]]`$. [Diagonalizing by evaluation](../condensed-witt/trace-norm-overlap.md) proves both formulas where root differences are invertible. Polynomial identities then extend them to coincident roots.

### Why composition needs its middle object

At $`q=1`$ write $`w=z-1`$. Map $`\mathbb Z[w]/(w^8)`$ to $`\mathbb Z[u,v,x]/(u^2,v^2,x^2)`$ by $`1+w\mapsto(1+u)(1+v)(1+x)`$. For an intermediate step use $`\mathbb Z[s,x]/(s^4,x^2)`$. First send $`1+w`$ to $`(1+s)(1+x)`$, then $`1+s`$ to $`(1+u)(1+v)`$ and keep $`x`$. Thus $`w^3`$ goes to $`6uvx`$, since the nonzero terms must use all three variables once. The [two successive maps](../foundations-bridges/witt-marked-composition.md) separately have primitive image at three. Their composite loses one digit, since $`3^{h-1}w^3`$ maps to zero modulo $`3^h`$ without being the reduction of an integral kernel element. Grouping $`u,v`$ first or $`v,x`$ first gives the same kernel for the first map here. Powers from $`w^5`$ on vanish in either middle ring, while the first five columns are independent.

For general $`q`$ let $`A_{n,d}`$ denote $`A_n`$ with $`q`$ replaced by $`q^d`$. The map $`A_{ab,d}\to A_{a,d}\otimes_A A_{b,ad}`$ sends the generator to the product of the two generators, since the exponents are $`d(i+aj)`$. For $`8=4\cdot2=2\cdot4`$ at $`q=1+e`$ over $`\mathbb F_3[e]/(e^5)`$ the first [kernels differ](../foundations-bridges/witt-varying-middle-kernels.md) even though the final maps agree.

### Which lattice belongs to the geometry?

To construct the algebra intrinsically, we need a common domain on which both geometric descriptions supply the same parameter and lattice. One [recognition test](../condensed-witt/integral-pushforward.md) asks whether extraction of the coefficient of $`z^{n-1}`$ stays integral on the entire proposed algebra. Indeed, if $`\lambda`$ extracts that coefficient, the matrix of $`(x,y)\mapsto\lambda(xy)`$ has ones on its antidiagonal and zeros above it in the power basis. Its determinant is $`\pm1`$. Thus the numbers $`\lambda(xz^i)`$ for $`0\le i<n`$ recover the coefficients of $`x`$ by an integral inverse, excluding any larger algebra inside $`A_n`$ with fractions allowed in its coefficients.

## A degree from a lattice and an inner product

Let $`L`$ have basis matrix $`P`$ and positive definite real metric $`G`$. The **Gram matrix** $`P^{\mathsf T}GP`$ lists the inner products of the basis vectors. The **covolume** $`\sqrt{\det(P^{\mathsf T}GP)}`$ measures their parallelepiped. It is the norm of their wedge on the **determinant line**, the one-dimensional top exterior power of the span. The wedge is multilinear and alternating; changing the lattice basis multiplies it by $`\pm1`$.

The **degree** is minus the log covolume, divided by the dimension used to normalize rank. An index $`q`$ adds $`\log q`$ to log covolume; a metric change adds half the log ratio of Gram determinants. The [relative theorem](relative-real-determinants-and-changes-of-integral-model.md) compares two integral models of a relation inside a common one. An absolute degree must fix one value.

### The three cuts supply their own coordinates

The three cuts $`U_1,U_2,U_3`$ are pairwise complementary. In $`M=U_1\oplus U_2`$, the third is the graph of an isomorphism $`f:U_1\to U_2`$. The coordinates $`(x,y)\mapsto x+f(y)`$ give $`e_1,e_2,e_1+e_2`$, including at finite depths. Letter symmetries permute the lines, making their squared lengths equal to $`c`$ and the cross term $`-c/2`$. Determinant one forces

```math
Q=\frac1{\sqrt3}\begin{pmatrix}2&-1\\-1&2\end{pmatrix}.
```

For $`k`$ disjoint bit pairs put $`D=2^k`$. Relations in $`m`$ rows are subspaces of $`\mathbb Q^m\otimes\mathbb Q^D`$ with coordinate rank $`1/D`$. Use the primitive lattice and the metric $`G\otimes Q^{\otimes k}`$, where $`G`$ is the inverse row covariance. At unit row metric each cut has degree $`-\tfrac14\log(2/\sqrt3)`$. The [resulting degree](a-product-degree-on-independent-four-letter-blocks.md) satisfies

```math
\deg(S\otimes T)=r(T)\deg S+r(S)\deg T
```

on disjoint positions by the tensor determinant formula. [Changing the pairing](the-overlap-of-different-pairings-of-the-same-bits.md) preserves the degree on common relations. Score projections show that only shared pairs contribute. Distinct pairings of four bits share only row subspaces tensored with the full coefficient space.

For [split relations](an-absolute-product-degree-for-split-relations.md), direct sums of one-row subspaces after a rational row change, every such row has degree zero at unit metric. A [general criterion](a-tensor-product-degree-from-asymptotic-column-tests.md) reduces a common degree to prices for [successive images](#reducing-the-question-to-one-cut-per-column) of finite column lists: sublinear errors per unit rank vanish after dividing by the number of copies.

### What is the input of a real value?

Consider the matrix $`A=\operatorname{diag}(1,2)`$. Regard it as a tensor, with the row and column indices at distinct points. The [real value for placed tensors](print/an-archimedean-value-for-placed-tensors.pdf) on any nonsingular rational $`s`$ by $`s`$ matrix at those two points is

```math
\frac12\log s+\frac1s\log|\det A|.
```

For this matrix it is $`\log 2`$. At coincidence the two indices can be operated on together. The same array now has value $`\tfrac12\log 5`$, the log of its Frobenius norm. Even an arbitrarily short positive separation makes a difference. The [construction](print/an-archimedean-value-for-placed-tensors.pdf) keeps the geometric value and the laws at all primes fixed. It allows changes of strictly smaller geometric value in high powers. The resulting [additivity theorem](audit-of-an-archimedean-value-for-placed-tensors.md) holds even when factors share points.

A relation presents a different question. For example, eliminating $`y`$ from $`x=y`$ and $`2y=z`$ gives the same relation as $`2x=z`$. The coefficient arrays have different numbers of entries. A degree of the resulting relation must have the same value in the two descriptions, with the same integral structure and metric on the retained variables. Additivity on tensors alone does not give that independence.

An **elementary system** has one cut per row and a positive definite covariance on the rows. The covariance is the inverse matrix of the inner product in the chosen coordinates. A full single row with covariance one is called the unit. By the [first reduction](print/two-tests-for-the-real-product-law.pdf) and the [criterion with two powers](print/powers-of-one-elementary-system.pdf), one may start with a single elementary system containing a separate unit summand. In a power of length $`n`$ take $`n`$ independent copies and impose each factor's equations in its own direction. To test those powers, put several of them in a direct sum and add integral columns until the full row space is reached, keeping track of the index at each addition.

The [remaining estimate](audit-of-powers-of-one-elementary-system.md) asks for one bound when the list contains both short and long powers. For example, lengths $`n`$ and $`\lceil n^{3/2}\rceil`$ would suffice if each short power gets its elementary bound up to $`o(n)`$ per unit rank and each long power costs at most a constant times its length per unit rank. Here $`o(n)`$ divided by $`n`$ tends to zero. The constants may depend on the starting system. Different powers in the same list can use the very same bits. Those shared positions prevent separate estimates on the two lengths from settling the question.

## What should the real determinant bound?

Let $`B`$ be a rational $`m\times\ell`$ matrix of rank $`m>0`$. For $`z=(z_i)\in(0,\infty)^\ell`$ multiply column $`i`$ by $`\sqrt{z_i}`$. The Gram matrix of the resulting rows is $`B\operatorname{diag}(z)B^{\mathsf T}`$. By the Cauchy–Binet formula its determinant, the squared row volume, is

```math
\det(B\operatorname{diag}(z)B^{\mathsf T})
=\sum_{I\in\mathcal B} d_I^2\prod_{i\in I} z_i .
```

Here $`\mathcal B`$ consists of the $`m`$-element sets of column indices forming a basis and $`d_I`$ is the determinant of those columns in increasing order. In the multilinear expansion, terms using any column twice vanish. Grouping the other terms by their set of columns gives the two matching determinants.

### Prescribing frequencies

Choose a probability distribution $`\pi`$ on $`\mathcal B`$. Its **inclusion frequencies** are $`a_i=\sum_{I\ni i}\pi_I`$. The **basis polytope** $`P_B\subseteq\mathbb R^\ell`$ consists of all such $`a`$. Thus $`\sum_i a_i=m`$ and $`0\le a_i\le1`$. If two columns are proportional their frequencies sum to at most one, a constraint that the total alone misses.

Fix $`a`$ and vary the trial weights $`z_i`$. Define $`C_B:P_B\to\mathbb R`$ by

```math
C_B(a)=\inf_{z_i>0}
\left(\log\det(B\operatorname{diag}(z)B^{\mathsf T})
             -\sum_i a_i\log z_i\right).
```

Why subtract that linear term? In the $`N`$th power of the displayed polynomial, every product of bases using column $`i`$ exactly $`Na_i`$ times carries the same weight $`\prod_i z_i^{Na_i}`$. Dividing by that weight isolates an upper bound for the chosen coefficient. Optimizing and taking limits gives its exact exponential rate along feasible multiples for rational $`a`$. The proof groups choices by their counts, of which there are only polynomially many in $`N`$. Feasible means that some list of $`N`$ bases realizes all the counts.

### A determinant line before choosing any cuts

At each prime put $`c_p(a)=\min_\pi \sum_I\pi_I v_p(d_I)`$, using distributions with the specified frequencies. For rational frequencies the [fixed-count construction](the-determinant-line-at-fixed-column-multiplicities.md) puts the real and prime data on one determinant line. At a feasible $`N`$ take a vector indexed by ordered lists $`I_1,\ldots,I_N`$ of bases with counts $`Na_i`$. Give it entries $`\prod_j d_{I_j}`$. Its rational span meets the integer lattice in a line generated by a vector with relatively prime integer coordinates. The **height** over $`\mathbb Q`$ is the limiting log norm of this generator per copy. Removing the common factors gives

```math
\frac12 C_B(a)-\sum_p c_p(a)\log p .
```

An invertible rational row change multiplies all minors by the same determinant. Its real and finite contributions cancel because $`\log|q|=\sum_p v_p(q)\log p`$ for $`q\in\mathbb Q^\times`$. This is the product formula. For [independent products](fixed-multiplicities-and-products-of-prime-modifications.md) the height obeys the same rank-weighted law as the degree.

## The mixed determinant inequality

A **mixed** test lets each column of $`B`$ use its own recodings and weights on both sides of the same word. Write $`J(\beta)`$ for the geometric value as a function of the shifts $`\beta\in\mathbb R^\ell`$. Write $`\phi_p(\beta)`$ for one limiting local function, with mean $`f_p(\beta)`$. These functions $`\mathbb R^\ell\to\mathbb R`$ are convex, so their graphs lie below their chords. The law of $`\phi_p`$ comes from [joint limits](recovering-the-labelled-rays-from-one-integral-table.md) on finite lists of tests. All shifts use the same sample. Continuity extends this construction from rational shifts to real ones.

Why vary shifts? At prescribed frequencies $`a`$, a shift $`\beta`$ would contribute $`a\cdot\beta`$ if those frequencies stayed fixed. To compare this with the volume, use the **convex conjugate** of $`F:\mathbb R^\ell\to\mathbb R`$,

```math
F^\star(a)=\sup_{\beta\in\mathbb R^\ell}
\bigl(a\cdot\beta-F(\beta)\bigr),\qquad
a\cdot\beta=\sum_i a_i\beta_i .
```

The conjugate may be infinite but is finite here on $`P_B`$. A **subgradient** of $`J`$ at $`\beta`$ is a vector $`a\in\mathbb R^\ell`$ such that $`J(\gamma)\ge J(\beta)+a\cdot(\gamma-\beta)`$ for every $`\gamma`$. Equivalently, $`\beta`$ attains the supremum for $`J^\star(a)`$. This includes ties. For $`J(t)=\max(0,t)`$, every number in $`[0,1]`$ is a subgradient at zero. In the matrix problem the possible supporting frequencies belong to $`P_B`$.

### A sharp bound on a compatible plane

Fix a system satisfying the [planar arithmetic price rules](audit-of-opening-a-gap-in-a-prescribed-plane.md). The [sharp bound](print/opening-a-gap-in-a-prescribed-plane.pdf) holds for every rational $`B`$ of positive full row rank, any signed scores, $`a\in P_B`$, and any finite prime set $`S`$ containing the primes dividing a denominator of $`B`$. It gives

```math
2\sum_{p\in S}\log p\,
\left(\mathbb E_p[\phi_p^\star(a)]-J^\star(a)\right)
\ \le\ C_B(a).
```

Each lost digit contributes $`\log p`$. The factor two comes from the squared volume. Optimizing separately in each sample gives at least the conjugate of the mean. At a subgradient the local difference in parentheses is at least $`J(\beta)-f_p(\beta)`$, by testing that same $`\beta`$ in the local supremum.

### The missing seven

Take zero labels. For $`B=(1,7)`$ and $`a=(1/2,1/2)`$, subtract the first shift from both. The objective is unchanged because the frequencies sum to one. With $`t`$ the difference of the shifts, the geometric and local suprema at seven are

```math
\sup_t\bigl(t/2-\max(0,t)\bigr)=0,\qquad
\sup_t\bigl(t/2-\max(0,t-1)\bigr)=1/2 .
```

They occur at $`t=0`$ and $`t=1`$. The left side for $`S=\{7\}`$ is $`\log 7`$. The right side is $`\log 14`$ because $`z_1+49z_2\ge14\sqrt{z_1z_2}`$ with equality at $`z_1=49z_2`$. At $`t=0`$ both original volumes were zero. Varying the shifts exposed the loss at seven. A square invertible matrix has just one basis, so $`C_B=2\log|\det B|`$ at the unique frequency vector and the full prime sum gives equality by the product formula.

### Can one use a smaller norm?

The Euclidean norm of the vector of minors is the square root of the determinant in the Cauchy–Binet formula. For $`2\le q<\infty`$ put $`D_q(B)=(\sum_I |d_I|^q)^{1/q}`$. Also put $`D_\infty(B)=\max_I|d_I|`$. Increasing $`q`$ decreases the norm, strictly if there are at least two bases.

By the [theorem on maximal minors](print/maximal-minors-and-the-mixed-determinant.pdf) and the [sharper estimate on arcs](audits/fourier-arc-improvement-for-the-mixed-determinant.md), one can replace $`C_B(a)`$ by

```math
C_q(B,a)=2\inf_{t_i>0}
\left(\log D_q(B\operatorname{diag}(t))-\sum_i a_i\log t_i\right)
\quad\text{at }q=150/73.
```

At $`q=2`$ this recovers $`C_B(a)`$ by setting $`t_i^2=z_i`$. The improvement comes from counting how much choice a random basis leaves. The **entropy** of its law $`\pi`$ is $`-\sum_I\pi_I\log\pi_I`$, with zero terms omitted. At fixed frequencies the formula for $`C_q`$ maximizes twice the mean of $`\log|d_I|`$ plus $`2/q`$ times this entropy. The copying argument saves an amount for recording which columns occur. The complementary matrix gives a saving for which columns are omitted. Together these estimates reduce the entropy coefficient from one to $`39/40`$. The [independent review](audit-of-maximal-minors-and-the-mixed-determinant.md) and its follow-up give $`73/75`$ by bounding the average width in a whole arc of directions.

The largest minor alone is insufficient. In the [six-column example](print/maximal-minors-and-the-mixed-determinant.pdf#page=6) every nonzero maximal minor has absolute value one, yet the joint image loses half a digit at two. There are sixteen bases, so the estimate would require $`\log 2\le (2/q)\log 16`$. In particular no $`q>8`$ works uniformly. The best exponent for general systems remains open.

### What changes in a tensor power?

For $`B=[e_1\ e_2\ e_1+e_2]`$ in two rows, every basis has determinant of absolute value one. Taking products of these bases would always give one. In the third tensor power name the original columns $`0,1,2`$ in order. Select the eight words

```math
000,\quad 001,\quad 010,\quad 100,\quad 111,\quad
122,\quad 212,\quad 221 .
```

The first five give unit columns. On the three remaining rows the last three columns form the matrix with zeros on the diagonal and ones off it. Its determinant is two. Bases that mix the positions matter.

In general let $`a^{\otimes n}`$ assign frequency $`\prod_j a_{i_j}`$ to word $`i_1\cdots i_n`$. The [product formula](print/maximal-minors-and-the-mixed-determinant.pdf#page=7) is

```math
\lim_{n\to\infty}
\frac{C_q(B^{\otimes n},a^{\otimes n})}{nm^{n-1}}
=C_B(a)+(1-2/q)\sum_i a_i\log a_i .
```

This holds also for $`q=\infty`$ with $`2/q=0`$. Hadamard’s determinant inequality bounds each basis using the lengths of its columns in a suitable inner product. The reverse bound chooses a random basis with probability proportional to the squared determinant after rescaling the columns, using limits for boundary frequencies. The resulting error after division is at most $`m/n`$. This computes a value of a matrix with specified frequencies. Two systems of equations can define the same relation without giving the same matrix or frequencies.

## Can one basis realize all the counts?

The eight words above contain three zeros, three ones and two twos in **each** position. We can ask for other counts at one position while prescribing the counts at all the others. The following [finite result](audits/exact-positional-counts-in-tensor-power-bases.md) explains why this works.

Take an $`m`$ by $`\ell`$ complex matrix $`B`$ of rank $`m`$. Put $`N=m^{n-1}`$. A basis of $`B^{\otimes n}`$ consists of $`mN`$ distinct words of length $`n`$ whose columns are linearly independent. In position $`j`$ count how many of the words have letter $`i`$. Write $`c_{j,i}`$ for this integer and $`c_j`$ for the vector of all $`\ell`$ counts. Every vector $`c_j`$ must be a sum of $`N`$ indicator vectors of bases of $`B`$. Here a basis may be used more than once in taking the sum.

**That condition suffices, separately at each position.** To see it, introduce a variable $`x_i`$ for each column of $`B`$ and put

```math
 Z_B(x)=\sum_{I\ \text{basis}} |d_I|^2 \prod_{i\in I}x_i .
```

This polynomial is $`\det(B\operatorname{diag}(x)B^*)`$ by Cauchy–Binet, where $`B^*`$ denotes conjugate transpose. Now use a separate set of variables $`x_j`$ in each position. Give the column of word $`w`$ weight $`y_w=\prod_j x_{j,w_j}`$. The matrix inside the determinant for the tensor power is the tensor product of the $`n`$ matrices inside the individual determinants. Taking determinants gives

```math
               Z_{B^{\otimes n}}(y)=\prod_{j=1}^n Z_B(x_j)^N .
```

On the left of this identity, before factorization, the coefficient of $`\prod_{j,i}x_{j,i}^{c_{j,i}}`$ is the sum of squared absolute determinants of all bases with those counts. On the right each factor has positive coefficient at its indicated counts exactly when they are a sum of $`N`$ basis indicators. This proves necessity and sufficiency without any cancellation.

### The eight words revisited

Here $`m=2`$, $`n=3`$, $`N=4`$ and $`Z_B=x_0x_1+x_0x_2+x_1x_2`$. To get counts $`(3,3,2)`$ in $`Z_B^4`$, choose the pair $`01`$ twice, $`02`$ once and $`12`$ once. There are $`12`$ orders of these choices. Consequently the sum of squared determinants over all bases with the three required count vectors is $`12^3=1728`$. The displayed basis contributes $`2^2=4`$.

The counts concern letters at each position. They leave the combinations of letters free to vary. Among bases with those counts, choose with probability proportional to the squared absolute determinant. For this distribution the probability of including a given word $`w`$ is $`\prod_j(c_{j,w_j}/N)`$. For instance the probability of including $`000`$ is $`(3/4)^3=27/64`$.

To check the formula, give the variables positive real values. Scale each column by the square root of its weight and project orthogonally onto the row space. The diagonal entry indexed by a word is its inclusion probability by differentiation of the determinant. The projection is a tensor product, so this entry factors. In position $`j`$, multiplying $`Z_B(x_j)^N`$ by the corresponding diagonal entry differentiates it in $`x_{j,w_j}`$ and multiplies by $`x_{j,w_j}/N`$. Taking coefficients gives the formula.

## A prime missed by all maximal minors

It is tempting to estimate the local loss by choosing suitable bases of $`B`$. Here is a case where **no** distribution on those bases accounts for the prime seven. Take

```math
B=[P\ Q\ R]=
\begin{pmatrix}
1&0&0&1&-1&-2\\
0&1&0&2& 2&-1\\
0&0&1&-1&2&-2
\end{pmatrix},
```

where each block has two columns. The **maximal minors** are the twenty determinants of three columns. Each is a unit at seven, meaning an integer prime to seven. The possible absolute values are $`1,2,3,4,5,6,19`$.

### The same variable occurs twice

Use the four-letter scores with weights $`(1,-1)`$, one for each of $`x,y,x+y\bmod 2`$. For each, add the scores on the two sides of the same word and cut at zero. Each pair still gives opposite scores, so once again these cuts are two axes and the diagonal, with each axis of normalized rank $`1/2`$. Give $`P,Q,R`$ inputs in the first axis, second axis and diagonal respectively.

Write $`F`$ for the first axis. In the resulting coordinates, the actual map $`F^2\oplus F^2\oplus F^2\to F^3\oplus F^3`$ is

```math
(x,y,r)\longmapsto(Px+Rr,\ Qy+Rr),\qquad
L=\begin{pmatrix}P&0&R\\0&Q&R\end{pmatrix}.
```

Now $`\det L=14`$. One way to check the factor seven is to take the cross product of the two columns in each block. This gives $`(0,0,1)`$, $`(-2,1,0)`$ and $`(-2,-6,5)`$. Their determinant has absolute value $`14`$ by expansion. Equivalently, the first two planes meet on $`(1,2,0)`$, and the third normal takes value $`-14`$ there.

Since $`14=2\cdot7`$ is square-free, the Smith factors of $`L`$ are $`1,1,1,1,1,14`$. Hence the loss is half a digit at each of two and seven, at every positive depth. If we replace $`r`$ by unrelated $`r_1,r_2`$, the matrices $`[P\ R]`$ and $`[Q\ R]`$ separately fill the output modulo every power of seven. The lost digit disappears.

In the [six-column calculation](a-mixed-prime-invisible-to-every-scalar-minor.md) use the positive multiples $`1,2`$ of the first score, $`3,4`$ of the second and $`5,6`$ of the third. The zero cuts are unchanged. At $`a_i=1/2`$ the left side of the [mixed inequality](#the-mixed-determinant-inequality) for $`\{2,7\}`$ tends to $`\log14`$ as all scores are dilated together. Here $`C_B(a)\ge\log14+3\log2`$. The inequality holds. The maximal minors of $`B`$ alone miss the loss.

### An independent volume check

For $`A:\mathbb Z^n\to\mathbb Z^m`$ of rank $`m`$, the quotient formula used in [Glazer’s proof](https://github.com/elliotglazer/peano-proofs/blob/5409cb500fb799c4cde7221d4a2931ec33024d25/releases/bsd-rank-v1.0.0/vol15.tex#L6012-L6088) gives

```math
\sqrt{\det(AA^{\mathsf T})}
=[\mathbb Z^m:A\mathbb Z^n]\,
\operatorname{covol}(\ker A)
```

in the standard Euclidean metric, with $`\ker A`$ taken over $`\mathbb Z`$. Project off the real kernel. The projected lattice has covolume $`1/\operatorname{covol}(\ker A)`$ by extending a kernel basis to an integer basis. For $`L`$ the kernel is zero and the index alone gives $`14`$.

## Reducing the question to one cut per column

Take any integral $`m\times\ell`$ matrix $`B`$ of full row rank. Give column $`i`$ an upper cut $`U_i`$ of a signed word score, allowing also the full and zero subspaces. Put $`S=\sum_i b_iU_i`$. Write $`(\Lambda_p U)_h`$ for the reduction of the primitive lift of $`U`$ to depth $`h`$. Define the deficit

```math
e_{p,h}(B,U)=h\,r(S)-
\operatorname{length}_{p,h}
\left(\sum_i b_i(\Lambda_p U_i)_h\right),
```

using the normalized length. The sum inside the length is the image actually obtained. Replacing it by $`(\Lambda_p S)_h`$ would make every deficit zero.

The [single-cut theorem](one-cut-formula-for-the-full-mixed-determinant.md) gives an equivalent test on the same system of geometric and prime volumes. For all such $`B,U`$, finite sets of primes $`\mathcal P`$ and integers $`h\ge1`$ it gives

```math
\sum_{p\in\mathcal P}\log p\, e_{p,h}(B,U)
\ \le\ \tfrac12\log\det(BB^{\mathsf T}).
```

This test uses no variable real weights or optimized shifts. For square invertible $`B`$ with full cuts it follows by the Smith calculation and the product formula. Even for a single prime the image must respect sharing. If two columns use a common auxiliary variable, [one projection](a-projected-band-for-any-number-of-scores.md) after imposing all their equations keeps the common value. Two separate projections may admit extra outputs, as for $`2x=y=3z`$.

### Why one level can remember all the others

First suppose the columns generate $`\mathbb Z^m`$. As the threshold decreases, the images form a **flag**, a nested list $`S_0=0\subseteq S_1\subseteq\cdots`$. Write $`L_j=\Lambda_p S_j`$ and $`I_j`$ for the image of the sum of the lifted input cuts at step $`j`$. The [flag formula](the-prime-loss-of-a-whole-flag.md) adds the lengths of $`L_j/(L_{j-1}+I_j)`$. The previous primitive part is already available. Counting the same finite image by powers of $`p`$ and by successive additions proves that the supremum of these sums over finite flags is the loss under unbounded dilation of all scores and shifts.

To capture that loss let $`Z`$ denote all the scores including their shifts. Write $`J=J(B;Z)`$ and scale both weights and shifts in $`TZ`$. Use $`B^{\otimes N}`$ on disjoint copies of the entire system. On each product column take the cut $`U^{(N)}`$ of its summed score at $`NJ/m-N^{3/4}`$, and set $`h_N=\lceil N^{5/4}\rceil`$. Then

```math
\lim_{T\to\infty}\bigl(TJ-f_p(B;TZ)\bigr)
=\lim_{N\to\infty}\frac{e_{p,h_N}(B^{\otimes N},U^{(N)})}{Nm^{N-1}} .
```

Concentration makes the discarded rank negligible at this precision. The factor $`m^{N-1}`$ comes from the product law. Perturbing ties and rescaling columns recovers the conjugates and the real weights. A [refinement](rectangular-cuts-at-one-supporting-direction.md) permits one simultaneous threshold on each side when the volume is differentiable in the two scale factors.

How accurate must the estimate be? In the single-cut estimate even an additive error $`o(m\log m)`$, meaning that its ratio to $`m\log m`$ tends to zero, would suffice for each fixed prime set. On powers, the error divided by $`Nm^{N-1}`$ then vanishes.

## Where the sharp bound holds and why

**From a tripod to the given plane.** In [AP-007.33s](print/the-mixed-determinant-on-a-product-with-a-tripod.pdf) ([audit](audit-of-the-mixed-determinant-on-a-product-with-a-tripod.md)), Persistent uses OpenAI’s existence theorem to choose prices on a line times a tripod, three rays sharing an endpoint. Moving the two sets of horizontal trajectories back along the unused ray makes horizontal separation free in the lower bound. In [AP-007.33y](print/opening-a-gap-in-a-prescribed-plane.pdf) ([audit](audit-of-opening-a-gap-in-a-prescribed-plane.md)), the comparison modulo two provides small separations that give the same monotonicity on the plane already given. One copy of the column index then pays for the vertical motion, and one integral row restriction works at every prime. The given local laws are unchanged.

This needs the planar arithmetic price rules, not just a bare plane. It does not identify independently specified original marked lattices or prove the exact real product degree on generated relations.

**Earlier estimates.** The [general bound](a-bound-independent-of-the-number-of-columns.md) allows an additive error on the right of the mixed inequality. The [Fourier test](a-fourier-test-for-the-common-derivative.md) reduces it to at most $`\tfrac12\sqrt{\log 2}\,m\log m`$. It uses the matrix $`((-1)^{ij})_{i,j=0,1}`$ to bound the change when indices are copied to nearby points. Duality permits replacing $`m`$ by $`\ell-m`$ if $`\ell>m`$. In the cases below the earlier arguments give zero error.

**One side, one row or one extra column.** The [one-sided proof](prime-volumes-on-the-full-word-space.md) uses the nested bit observations and the same column counts at every prime. [Fixed multiplicities](prime-modifications-of-the-weighted-determinant-line.md) permit the local optimization inside the expectation. With two arbitrary sides, [one row](raising-the-endpoints-of-arbitrary-word-frames.md) works because the coefficient left after choosing a column is a scalar. Complementary rows reduce the case $`\ell=m+1`$ to one row, using the minors obtained by omitting each column in turn.

**Three scores.** First use only three groups, one score, shift and trial weight per group. The frequencies now count columns by group. The [three-space proof](the-sharp-determinant-for-three-column-spaces.md) reduces their rational images to lines and planes with three distinguished directions. It uses one ordered filtration to control the integer changes of basis and the real determinant together. The [individual-column theorem](the-three-score-determinant-at-individual-prices.md) treats all individual subgradients at these scores when the resulting line and plane volumes are differentiable in the group shifts.

**Many scores.** Pick column $`i`$ with probability $`a_i/m`$. The **entropy** of probabilities $`\rho_i`$ is $`-\sum_i\rho_i\log\rho_i`$, with $`0\log0=0`$. Conditional entropy given a label averages the entropies within its classes. If the recoding and weights at either end leave conditional entropy at least $`\log m`$ about $`i`$, the [sharp estimate](paying-for-the-information-at-each-end.md) holds. The proof counts information common to the ends only once. For uniform column probabilities, class sizes at least $`m`$ suffice.

**Symmetry.** Give each block $`B_i`$ a common score. Let $`n_i`$ be its column count and $`p_i`$ the probability of choosing the block. A finite group acts by matrices permuting the coordinates with possible changes of sign. Assume $`R(g)B_i=B_i S_i(g)`$ with the same row action $`R`$ for all blocks. If any row can be sent to any other and likewise for the columns in each block, [averaging](transitive-actions-on-arbitrary-matrix-blocks.md) proves the bound for frequencies constant within blocks when $`\prod_i n_i^{p_i}\ge m`$. Convexity allows averaging shifts without increasing volume.

### Why copying one row at a time fails

In a [chain of copies](passing-row-indices-along-a-chain.md), let the next column determine the preceding row. For $`B=I_m`$, $`m>1`$, nonzero entries force row and column to coincide. The last row determines the entire chain. Thus the entropy per copy for a chain of length $`k`$ is at most $`(\log m)/k`$. The proposed positive lower bound for copying fails, while the matrix inequality holds with equality. The [corrected test](the-coefficients-needed-at-the-joins.md) keeps the same coefficients with and without the word observations. Its bound is open.

Another [reduction](permuting-products-in-the-mixed-determinant.md) gives permutations $`u,g`$ to two sites. A third receives $`gu`$ and a vector with factors permuted by $`g`$. The estimate holds if the distinct lines spanned by these vectors are independent. [The permutation-marker counterexample](the-exact-cost-of-a-permutation-marker.md) disproves the proposed general geometric bound even after averaging. This rules out that geometric shortcut, not the arithmetic inequality on compatible planes. [Moving subgroup inputs](moving-subgroup-products-on-a-ray.md) still gives a separate one-sided estimate.

Two other shortcuts have precise limits. [Introducing an equality](the-exact-cost-of-the-auxiliary-equalities.md) between two copies of a variable preserves the prime deficit, yet its extra row can increase the real determinant. Conversely, [projecting onto a line](how-much-of-a-mixed-index-survives-row-projection.md) can erase an entire two-row index even in repeated products.

### What can the two ends decide together?

A **filtration** here is a nested family of subspaces, one for each threshold. A basis is adapted to it if each subspace is spanned by some of the basis vectors. Two separate endpoint filtrations can each have all the integral witnesses they need, while their common cut misses multiples at a prime. In [one exact example](joint-prime-loss-in-two-endpoint-cuts.md), each endpoint alone supplies an integral basis, but the columns usable at both ends generate only the multiples of an integer in the second coordinate. In many copies, every slot that cannot use an exceptional column still contributes this factor. With [nonconstant scores](joint-prime-loss-in-two-endpoint-cuts.md#a-fluctuating-signed-chart) the loss can be nearly the entire real determinant budget even when each end alone pays nothing.

There is a [positive result on one four-letter block](one-determinant-for-finite-half-cut-flags.md) with the three permitted lines spanned by the two coordinate vectors and their sum. Add independent basis vectors as rank appears at each threshold. The determinant of the selected vectors is a product of the determinants on the successive quotients. It pays the losses at every prime, and the three-line real comparison bounds the same product. Arbitrary primitive lines do not obey this estimate.

On the real side, suppose both filtrations are spanned by subsets of the same rational basis. After taking tensor powers, group words with the same letter counts. The two total levels are constant on each group. A [block determinant estimate](two-filtrations-and-block-determinants.md) shows that the extra real cost per row grows slower than the number of copies. But exact orthogonalization within a group can introduce denominators, and retaining the level of every slot can bring back a cost proportional to the number of copies. For these marked cuts, the remaining problem is to use the same witnesses for both the prime losses and the real determinant.

When a group of rows has been replaced by its projection, joining the projected images back together can create extra vectors that the original equations never produced. [For tensor powers of a fixed integral image](prime-and-real-costs-on-the-same-blocks.md), that extra index has a sublinear logarithmic cost per row if there are not too many groups. The proof uses the Smith exponents: projecting cannot increase the number of available generators visible at a fixed depth. The actual one-cut image need not be a full tensor power. In [one common frame](smith-tails-for-a-cut-in-one-common-frame.md), a column that avoids a prime factor by entering too low must use up part of the score allowed by the cut. This bounds the number of unusually small exponents, enough to control the assembly cost. Frames that do not commute in this way remain a separate problem.

A related [basis example](prime-by-prime-pivots-need-not-balance-together.md) has a balanced choice of integral unit pivots at each prime separately but none that works at every prime. [Subtracting two witnesses](signed-repair-and-the-row-incidence-marks.md) gives a unit only after forgetting which column saw which row. This is why the distinction between an actual signed witness and its unmarked scalar output matters.

[The assembly estimate](assembling-the-blocks-of-an-actual-power-cut.md) also holds when the actual power cut has incompatible input frames. At a fixed prime, the proof chooses a reduction depth separately for each local sample. Just below its predicted deficit, the cut has exponentially little image to project. Adding the lengths of subexponentially many original projections then costs negligibly in the large power. This removes the cost of joining the row groups; bounding the prime losses already inside each group by its own real determinant is still open.

[One choice of marked columns](coherent-marked-minors-in-the-row-blocks.md) now gives a within-block bound when the cuts admit certified scalar cells or the specified products of four-letter half-cuts. Expand one nonzero determinant along the original row groups: a nonzero term assigns the same selected columns to the groups, without letting each group choose its own most favorable columns. These integer minors then bound the losses at every prime in that finite comparison. The general problem still requires proving that the actual mixed cuts provide such a choice with the required real bound. Requiring that bound for every subset of every named basis is already false.

The [asymmetric cut calculation](exact-prime-rates-for-asymmetric-marked-cuts.md) goes beyond cutting at the midpoint. It splits the actual inputs into three pieces, one of which is a band between two thresholds. The coefficient map is triangular in these pieces, so the diagonal maps give the exact prime loss. To pass to large powers, one bounds how often a word needs contributions outside a slightly widened band. The crucial hypothesis is that, at each real threshold, replacing negative contributions by zero does not change the span of the named output. The example works even when the integral indices of the left maps differ at the same prime. It does not show that this hypothesis holds for arbitrary cuts.

The [cost of selected columns](the-gram-cost-of-selected-marked-columns.md) gives another way to use one determinant. A Gram matrix records inner products of a list of vectors. Passing to selected sublists changes its determinant; the estimate controls the *average* change in terms of how much each list is shortened and split between blocks. This works even when an individual sublist is expensive. In the sixteen-letter example a column is supported on three of the four sign regions, not on one product rectangle. The proof still needs suitable reference lists of actual marked generators, which are not known for all cuts.

The [directed comparison](directed-transport-between-companion-flags.md) weakens the requirement that the left output flags agree. Take a right input below its cutoff and express it in the chosen right summands. In a summand whose right score is higher, there is room to lower the threshold required of the left input. In the coupled example the right score allowance must be at least as large as the left threshold difference. Just below that value an original input contributes strictly more rank than the proposed section sees.

A [cyclic example](partial-bump-on-a-cyclic-marked-section.md) distinguishes two ways to justify retaining the original section. Raising every negative score to zero introduces an extra direction, so the full change is not valid. Raising each negative score only part of the way preserves the actual output span at each threshold and still gives enough room to estimate losses in large powers. In this example the left flags are genuinely unequal, and the proof gives the exact rates at 2 and 7. There is no construction yet for general cycles.

A [three-pair extension](sharp-score-transport-in-a-three-pair-cycle.md) gives an exact test for the permitted fraction, using the images of actual score bands rather than only their ranks. At the sharp boundary the original section still gives the correct spans, but a small change in one score makes an additional band contribute. The same geometry also admits a choice of coefficients for which exchanging two selected column pieces keeps their scores unchanged and lowers the index at $7$. This is an upper bound at that prime, not a simultaneous improvement at all primes.

[Separate endpoint cuts behave differently from a summed cut](critical-rectangles-and-the-summed-prime-loss.md) at the boundary of that example. The summed cut lets a higher score at one end pay for a lower score at the other; the two separate cuts do not. To prove the difference, weight one endpoint slightly more in the proof without changing either of the actual cut conditions. This recovers the original prime-loss rate for the full image of the separate cuts, while the summed cut has strictly smaller loss at $7$.

[Changing the weight on one endpoint](the-prime-seven-rate-at-a-critical-endpoint-slope.md) gives an exact jump in the loss at $7$ for the summed cut. The proof follows the band of the original labels that can replace the costly generator, then shows that the remaining band cannot be repaired. The real size of the cut is continuous there, with a corner. The jump does not describe the separate endpoint windows.

One can also [move the two endpoint centers along the critical tie](exact-two-prime-tradeoff-on-original-rectangles.md). Move a fraction of a primitive input from one named column to another at exactly the same total score. Each unit moved adds two units of loss at $2$ and removes one at $7$. This is not just the price of an example selection: the proof uses the scores to limit how often each costly column can occur, which gives matching lower bounds for the whole raw image.

The [calculation at $3$](the-prime-three-rate-on-the-critical-face.md) completes the fixed-prime limits for that original example. The right comparison has determinant divisible by $3$, so the proof does not invert it. It projects to the original integral pieces and shows that every competing term either pays exactly the same marked charge or lies in a preceding piece. The loss at $3$ stays constant across the tradeoff.

When [two tied replacements can occupy the same part of a cut](the-prime-price-of-two-overlapping-ties.md), the savings do not always add. In the actual two-column comparison, each replacement alone saves the same amount at $2$, but together they leave one factor of $2$. This gives a corner in the exact price for the full marked endpoint windows. A separate finite calculation shows that one selected list need not attain all the individual prime minima.

One can also [order the original columns](conditional-heights-of-original-column-images.md) and, for each, retain only the quotient of its input that contributes something not spanned by earlier columns. This removes redundant directions without making separate choices at each prime. The target lattice volumes telescope. The remaining quantity is the covolume of each surviving source quotient, the volume of a fundamental region for its lattice. Bounding those still requires genuine information about the original integral generators.

The [original-chart obstruction](original-chart-lines-and-score-refinement.md) gives a reason this information is hard to find. In one actual Gaussian example, each original chart line contains points with scores below the required threshold. No nonzero whole line lies in the cut. In the fixed symmetric metric even the shortest underlying chart vector is too long for the proposed bound. Refining the right sign regions by additional score bands repairs the whole-line difficulty on that side. It does not construct short generators for arbitrary incompatible cuts.

There is a [collective volume comparison](collective-volumes-on-incompatible-original-downsets.md) using the three original half-line directions. Take an odd number of sites and require each selected tensor to be in its named half-line on a majority of them. Any two of the three resulting subspaces are complementary, but the three do not come from one common coordinate partition. A triangular basis calculation gives the entire lattice volume, not a bound for one vector at a time. With the same subspaces the actual prime losses are exact and the normalized error in the real determinant tends to zero. This works for the specified Boolean rules; it is not a bound for every mixed score cut.

[The positive scores in the original affine chart](why-original-magnitude-cuts-do-not-align.md) cannot all be aligned by the maps that align the cuts at zero. Compare two disjoint copies on a narrow band of magnitudes. One sign determines membership at zero, while both positive signs are needed to pass the higher threshold; the original comparison transports those two tests differently. The normalized copying rule carries that difference back to the original system, at both generic and finite prime-power levels. Thus the collective Boolean result cannot be transferred by assuming that one common magnitude supplies all three affine scores.

A [different collective estimate](collective-metric-change-by-releasing-one-slot.md) compares two real metrics without changing the prime images. Remove the score restriction on one physical position only for the purpose of comparing volumes, then put it back. A bound on how many words cross the cutoff limits the cost, and summing over positions gives a vanishing error per factor and coordinate for a fixed number of labels. On the original marked quotient the arithmetic is still computed before these comparisons. An example with exponentially many separate labels shows why their number cannot be ignored.

One [clipped quotient has an absolute reference value](an-absolute-calibration-for-one-marked-clipped-quotient.md) in the selected split degree. Start with two opposite true score tails in one pair of frames. Add the third marked line at just the first position and leave the other positions free. An integral change of the two first-position coordinates puts this particular inclusion into nested pieces, so we can compute its real reference value and then change to the common metric. Multiplying the third input by powers of $2$ and $7$ changes the arithmetic by an exact formula on the same quotient. This gives a reference for one nonproduct cut, not a way to assign an absolute degree to every mixed cut.

At [two interacting positions](conditional-calibration-on-two-original-sites.md), one can split a genuine clipped comparison by an independent scalar observation and use the same real metric on both pieces. The whole comparison cannot be split in a single rational coordinate system. Refining the named pieces gives an exact prime calculation, rather than pretending that their original positive magnitudes agree. A second example shows why giving every one-row piece height zero fails for a specified integral addition: it would make the real bound smaller than the actual index at $3$.

There is now an [exact overlap rule](when-two-actual-refinements-give-the-same-calibration.md) for two different decompositions. If both split the same marked objects and raw map, and carry the same real metric, the calculated comparisons agree. This can hold even when the two decompositions have no common coordinate partition. Using a fresh identity metric in each changes the real answer without changing any prime loss. Splitting only the rational spaces is also not enough: the raw maps must be checked.

The [trimmed quotient example](real-covolume-of-a-trimmed-marked-quotient.md) shows that the real covolume cannot be recovered from prime losses and ranks alone. Keep the left readings and the real inner product fixed, and tilt just one cut on the right. Every individual score has the same distribution as before; the displayed input and quotient ranks and capped losses at every prime and depth also stay fixed. However, the portion where an earlier two-column block lies in the current right-hand cut changes, and its real volume is different. The proof computes the quotients on the same right score regions at the real place and at the primes. It does not require the incompatible left readings to share a scalar model.

There are [two different ways the real determinant can depend on joint data](signed-cycles-and-connected-incidence.md). First, signs of individual generators can be changed without affecting their Gram determinant, but the product of their mutual inner products around a cycle is invariant under those sign changes. In a fixed sixteen-letter chart a four-cycle sign changes the optimal real budget even though all determinants on at most three named lines and any prescribed finite collection of prime-power observations agree. Second, when columns are selected by cut conditions, the real average depends on how often the conditions hold together. A three-column example arranged as a path needs this three-way frequency even though the path has no cycle.

## Returning to the sixteen letters

A bit lies in $`\mathbb F_2=\mathbb Z/2\mathbb Z`$. Fix one of the four bits of a letter. The others run through $`D=\mathbb F_2^3`$. On $`V=\mathbb Z^D`$ put, for a linear form $`a:D\to\mathbb F_2`$,

```math
P_a=\operatorname{span}_{\mathbb Z}\{e_i:a(i)=1\},\qquad
q_a=e_0-\sum_{a(i)=1}e_i .
```

Mark $`P_a`$ for $`a\ne0`$ and the line $`\mathbb Zq_a`$ for every $`a`$, keeping $`q_0=e_0`$ distinguished. On two letters the mark for either subgroup $`N`$ is $`N\otimes V+V\otimes N`$. Its dual mark consists of the linear forms vanishing on this sum. The minus signs and the common $`e_0`$ matter.

The [metric theorem](recovering-the-word-metric-from-the-marks.md) starts with a lattice with these labelled subgroups. Isomorphism to this model modulo every prime power implies an integral isomorphism. Why is the transported metric unique? Intersecting the marks leaves just four integral automorphisms, the identity and the interchange of factors, each with either sign. All preserve the inner product in which the word basis is orthonormal.

### A comparison in rank 456

An [original comparison](../intrinsic-comparison/sixteen-letter-fixed-UW-integral-signed-second-head.md) uses two lattices of rank $`456`$ in a common lattice and fixes their intersection of rank $`276`$. Intersect the source with each of two triples of marked subspaces. This gives $`90`$ and $`162`$ prescribed vectors. Their common part gives $`40`$ further checks.

Given the incidence equations, the two accompanying maps and the target vectors, [solving the equations](an-independent-determinant-one-comparison-fixing-u-w-and-i.md) gives a comparison of determinant $`+1`$. On the quotient of rank $`180`$ one must make a bilinear form $`b`$ invertible over $`\mathbb Z`$. It is alternating, meaning $`b(x,x)=0`$ for every $`x`$. Its Pfaffian is a signed sum of products over pairings of the coordinates, with square equal to the determinant. A final adjustment of rank two changes the Pfaffian from three to one. The preceding map was already invertible over $`\mathbb Q`$ but had index nine.

### Two distinct defects in another system

On a [specified 64-coordinate system](a-labelled-bridge-at-two-and-seven.md), the equations have $46$ unit Smith factors and two factors of two. Each factor of two gives one extra binary choice when solving directly modulo $2^h$. It is a choice of top digit: in [a fixed probe example](mixed-depth-sharing-between-rebuilt-or3-charts.md), a probe can read $4$ modulo $8$ and reduce to zero modulo $4$, although a fresh solution modulo $4$ can read $2$.

The associated signed return uses a rank-$181$ lattice of linear forms. Its original alternating matrix $A$ has a block $7J_0$, where $J_0(x,y)=(y,-x)$, and drops from rank $16$ to $14$ modulo $7$. The repaired matrix $B$ has $J_0$ in its place and retains rank $16$. This is a separate comparison from the rank-$456$ one above.

In these comparisons, a **receiver** is a named block of coordinates, a **return** is the output of the specified signed linear map, and a **probe** is a specified linear reading of the input. Sharing a receiver means the whole block agrees at the stated modulus, not just one reading. The positions in each chart are carried by the specified maps, rather than taken as absolute word labels.

The [fixed receiver example](effective-clocks-for-overlapping-receiver-flags.md) shows why even a shared receiver may not suffice to combine two sets of readings. A common shift of the integral kernel changes a receiver's reading by a fixed integer multiple of the shift. Thus each reading determines the shift to its stated depth minus the exponent of the chosen prime in that multiple, stopping at zero. The separate tests suffice for every pair precisely when the shared readings determine the shift to the shorter of the two resulting depths. At 7, receivers 1 and 2 each see one more digit of the shift than their common receiver 4. A single missing digit obstructs gluing at every depth from two onward, but it does not persist as an independent coordinate when the depths are taken together.

There is a different [finite-depth effect](fresh-and-saturated-marked-predecessors.md) when a new set of allowed outputs is compared with a preceding one. The new part is the quotient of the current matching values by both the outputs already produced at the current stage and those accounted for at the preceding stage. To find the preceding subgroup, either solve the matching equations at the chosen modulus, or take all integer points in the rational span of the matching integral values and then reduce. Keep both current subgroups fixed. In one example at 7, the second calculation sees an extra digit modulo $7^2$, while solving afresh first sees it modulo $7^6$. The older finite-depth solutions account for that digit in the intervening quotients. The two calculations agree at 2.

A deeper ambient modulus need not help if one receiver is always read to a [fixed shallow precision](unequal-receiver-depths-and-grade-reductions.md). In the marked pair, this can make the extra digit at 2 survive every direct reduction, although testing all receivers at the common ambient depth removes it. With [three linked charts](consecutive-grades-on-a-three-pole-cycle.md), the shortest effective edge determines how many digits of the closing sum must vanish. The delay also depends on the divisibility of that sum along the preceding line. Removing any one edge erases this discrepancy. The proof uses the actual signed receiver maps and does not infer a new obstruction for all cycles.

There is a [different effect when all three observed depths grow](stable-grades-without-uniform-lifting.md). The first new digit in the quotient stabilizes. Nevertheless, if two chart depths grow quadratically while the third shared depth grows only linearly, more and more of the fresh matching returns fail to lift to higher levels. One can adjust the closing sum above the shortest chart depth, but not below it. Each fixed lower level does eventually have the correct reduction image; the time needed is not uniform across levels.

Checking every cycle separately may still miss a joint constraint. In a [fixed four-chart example](separate-cycle-lifts-need-not-glue.md), two triangles share an edge and the third simple cycle follows the outer boundary. Each cycle admits a lift, but all three lifts cannot be realized at once: two coordinates must change together in the fixed set of allowed returns. The joint test detects one extra digit at each of $2$ and $7$.

For that diamond of two triangles, [one extra reading repairs the test](one-native-reading-for-joint-cycle-lifts.md). It is a fixed linear combination of three existing named outputs. The precision needed depends on the clocks: one digit suffices in the first example, while two can be needed in another. Waiting for the upper clocks to deepen is not a substitute for reading the missing lower digit.

### When adding more copies does not cost more digits

[Artuskg’s partition test](a-partition-test-for-changing-receiver-networks.md) uses one fixed signed comparison and a fixed list of allowed equations on each return. It asks whether the rational readings are described just by equalities between positions, with one independent value for each group. When receiver 0 is shared, two marked quantities must agree after a third is aligned using an independent kernel change. The same two linear combinations must work for all types that can appear in that sharing class.

If the test passes, adding arbitrarily many hidden copies cannot make the cost of correcting the congruence equations grow. First correct each copy’s own equations, then choose one common value in each group connected by sharing. Agreement to a given precision passes along a chain without losing another digit. If the test fails, even a fixed observation of a changing network can have a real slope independent of the slopes seen at the primes.

This classification is at a common depth. For unequal depths it controls direct reduction below the least tested depth minus a fixed correction cost; it is not a fresh-solving rule at that smaller depth.

The two signed matrices give a [matrix pencil](the-integral-pencil-of-the-181-readers.md), the family $`sA+t(B-A)`$, has a common kernel of rank $`163`$. One integral basis confines the change to six coordinates. At $`s=1`$ the last two alternating blocks have factors $`d=\gcd(7,t)`$ and $`|28t(t-1)|/d`$ for integer $`t`$. Substitution of $`0,1`$ gives the two cases above.

On the rank-$`18`$ quotient put $`H=A+u(B-A)`$. Retain $`\mathbb Z[u]^{18}/\operatorname{im}H`$ with pairing $`x^{\mathsf T}H^{-1}y`$ modulo $`\mathbb Z[u]`$. Do the same for $`vA+(B-A)`$ in variable $`v`$. Matching the classes where $`uv=1`$ [recovers both matrices](recovering-integral-relations-on-the-projective-line.md) up to one integral basis change. The two maps come from multiplication by the original parameters $`s,t`$. The metric needs more data. Even $`J_0`$ admits all shears taking $`(1,0)`$ to $`(1,n)`$. No positive inner product gives them equal length.

### Comparing decompositions that do not split the integral image

Let $V$ be the target lattice and $L$ the image of the original integral witnesses inside $V$. At modulus $M$, $L+MV$ consists of all integral vectors whose residues occur in that image. A direct sum decomposition of $V$ need not decompose $L+MV$. We can either intersect that lattice with each summand, discarding mixed vectors, or project it onto each summand, allowing coordinates to vary independently.

The [finite overlap formula](overlap-correction-for-nonsplit-integral-images.md) computes both errors exactly. Their logarithmic indices are differences of real log covolumes in one metric, after subtracting the contribution of the angles between summands. The proof takes these indices on $L+MV$ and then separates the prime powers in $M$ by the Chinese remainder theorem. Full covolumes without this reduction cannot tell at which depth a discrepancy first appears.

### When one section works at every prime

In one [four-column example](one-integral-tied-witness-and-its-determinant.md), choosing two columns with the smallest index at one prime does not give the right choice at all primes. Adjoining an original marked plane on which the scores are zero leaves the cuts unchanged. In the enlarged presentation, one primitive line for each of the four labels gives a single integral section that is optimal at all fixed primes. Expansion of the determinant reduces the choice of lines to an integer Bézout identity. The real determinant bound also covers the exact cost of normalizing those lines. The result is for this labelled configuration, not for arbitrary sets of tied columns.

### How much prime precision is enough?

A prime-power modulus determines how many digits of an integral image we can see. For tensor words of increasing length, it is not enough to know that every fixed lattice is eventually recovered. We need to know how fast the required precision grows. An [almost complete original section](cofinal-depth-from-an-almost-complete-section.md) gives a linear bound: if nearly all columns of a fixed tensor basis survive the cuts, its denominator clears those columns at once. The proof bounds the total extra index, including any new primes, in a quotient whose dimension is at most the number of omitted columns.

The [carry example](cofinal-depth-on-the-two-cut-carry.md) shows why that hypothesis matters. Two ordinary score cuts leave a fixed fraction of the coordinates, and a carry connects successive surviving parts. All prime losses are known before reduction, yet polynomial depths miss the full limiting loss on this map. The proof counts complete blocks for a lower bound and counts the arrows crossing block boundaries for the upper bound. Both estimates use the same raw map.

For [two tied score bands sharing a column](one-real-budget-for-two-shared-tied-bands.md), the full integral image attains the best index at each prime, but no one section built separately in the two bands attains them all. The proof compares which coordinate is lost at each of the primes 2 and 7, and uses the determinant of the two shared high columns at 3 and 5. A single real determinant bound still covers the sharp extra index. We have not ruled out sections that genuinely mix the two bands.

On [one two-plane tensor section](cofinal-depth-through-two-receiver-quotients.md), first take the quotient by a named line in the left plane, then take the quotient by a named line in the right plane. Both maps use the same original integer witnesses. The common precision estimate at 2 and 7 survives because almost all of the smaller reference section still has those witnesses. If we replace the intermediate image by all integer vectors in its rational span, both prime losses disappear, although the final rational space and induced metric are exactly the same. This is why the integral image must be carried through the whole composition.

### Many directions can change without a large prime correction

The [centered comparison](centered-smith-comparison-for-nonsplit-bands.md) looks at how far the valuations of the Smith factors lie from their center, not just at the largest valuation. A scalar multiple of the entire lattice is preserved by both integral projections. Comparing the actual lattice to this scalar multiple measures how much the projections can disagree. In an original example both decompositions fail to split the raw lattice and half the projector rank changes, but the error per retained direction grows like a square root of the number of sites, not linearly.

The [single-slot bound](exact-endpoint-means-and-single-slot-surcharge.md) shows that exact endpoint means force a sharp surcharge even when the selected labelled subspaces can mix the score bands. The proof compares their rank distributions on intervals of the total score. Equality leaves no room for substantial mixing at a fixed separator. A [two-word construction](a-two-word-section-across-opposite-tied-bands.md) shows why the same argument cannot simply be repeated on individual site scores: swapping the physical sites preserves the two sums, yet changes which band each site occupies. This example is local to the two specified product bands.

For [deleting receiver readings](minimum-forest-cost-for-deleting-native-readings.md), place an edge between each pair of charts that share a reading, with weight equal to the prime exponent of its original gauge coefficient. A minimum spanning forest is a cheapest collection of edges that connects each component without cycles. Its weight counts the available fractional gauge adjustments. Lowering the edge weights by the observed depths gives the exact remaining discrepancy, including unequal depths on different edges. This is a calculation with the original stable gauges, not new shallow solutions.

### Comparing two different integral images

A [common-output comparison](a-common-output-for-two-different-native-images.md) starts with two different raw images in the same target. Keep a witness from each source and impose equality of their outputs. The image of this new equation is the actual intersection of the integral images. Intersecting *after* reduction can give a larger answer; those extra residues need not have common integral witnesses. On the specified native affine examples, comparing with the actual intersection costs order $\sqrt{N}$ per direction and one fixed real metric measures the same index.

The [original prefix test](one-original-prefix-obstructs-mixed-word-sections.md) shows why retaining both endpoint sums is not the same as retaining the earlier source cuts. In one repeated two-word section, the two aggregate cuts, arithmetic and real comparison all work. One earlier affine cut still detects both sides of almost every chosen source. Keeping the sections and making that cut act nearly doubles the source rank. [The replacement estimate](factorwise-row-retention-and-word-surcharge.md) gives a separate arithmetic cost when each original row condition must also hold before taking products.

On [a marked triangle](a-vertex-mark-detects-joint-receiver-loss.md), one named residue modulo $7$ is invisible to either retained reading alone. Observing both at sufficient depth detects and removes one spurious digit. The proof identifies which pairs of marked vertices can be joined by the actual receiver-0 readings; no new native edge is needed.

### Keeping witnesses when two flags cross

Two increasing families of subspaces need not admit one integral decomposition. For [the original equal-output graph](integral-lifts-through-two-original-flags.md), the obstruction is an explicit quotient: take the intersection of the images of two earlier steps and divide by the image of their intersection. In the stated class, vanishing of this quotient makes both flags split simultaneously. The constructive proof lifts a basis of the kernel one rectangle at a time, correcting its image with earlier witnesses. A native two-by-two example shows the exact prime digit that can prevent the lift.

The [compensated prefix section](a-common-price-for-compensated-prefixes.md) preserves original scores and keeps the raw image at each prefix of a named word without insisting that each factor supply its own divisibility. Earlier factors can supply divisibility used later. The proof exchanges four-block words by a physical permutation that preserves both score sums, then checks the prefix conditions and a single real determinant bound. The resulting section is cheaper, but still has a nonzero index.

In [two receiver clusters that share a return](two-native-clusters-patch-at-a-shared-mark.md), each cluster can separately admit a witness that the other cannot use. Keeping one named residue modulo $7$ makes them patch exactly on the stated chart. The real metric couples the two clusters, so multiplying separately measured line lengths does not give the right joint volume.

### A common determinant for two original cuts

A [two-cut determinant formula](a-mixed-determinant-for-nonadapted-original-cuts.md) works even when the sum of the two integral cut lattices is not primitive in the target. Start with one copy of each original cut and identify their common part: this quotient of the direct sum maps onto the actual integral sum. On the real side, the determinant separates the common part from the two parts outside it. The angles between those outside parts, together with the covolumes in the same metric, give the exact index of the actual integral sum.

In the original finite example, that index is $4$. The price formula also holds for literal products of these two cuts, even with an independent real price for each word. Its proof starts from positive prices for the two cuts at one site and shows that their products minimize the full convex expression over *all* word prices. Selecting words by a new sum of scores is a different operation and needs another argument.

### What changes when several cuts overlap?

The [supporting-basis argument](a-supporting-lattice-for-actual-summed-windows.md) lets us impose actual sums of endpoint scores. Keep an integral basis whose original columns have the best combined score. If it generates the original lattice, discarding a small fraction of its product words changes the total prime loss by a small amount. The proof bounds the quotient generated by the omitted columns, so no prime is chosen in advance. If the best basis does not generate that lattice, the difference can persist: multiplying one arm by $7$ adds exactly one leading digit in the example.

A whole selected column can have pieces on different physical bands. [Pruning the pieces and the original labels together](unequal-supported-sums-and-removed-patterns.md) can retain nearly full rank even when keeping every piece of each column would discard exponentially many columns. The proof finds one large set of labels and one large set of bands on which both original inequalities hold. The same retained lattice then bounds the prime losses and the real change of covolume. A bound for arbitrary prices uses the labels of the completed basis, not the pre-cut label counts.

For [three overlapping cuts](three-cut-actual-relations.md), put all three lattices in one direct sum and add their vectors in the common target. The **relation lattice** consists of triples that add to zero. A relation between a pair has one coordinate zero. The three sets of pair relations may generate the right rational vector space but still miss integral relations: in the example they miss one digit at $2$ and one at $7$, although the total output is already primitive. A second example has the same pair comparisons and the same full real Gram matrix but different integral output indices. The real determinant uses the true relation lattice and the primitive hull of the true output, not either of the pairwise substitutes.

There is a [uniform bound on one shared original chart](uniform-multi-cut-relation-loss.md). At most sites, all cuts use just two directions that form a common integral basis. The proof splits those sites first, identifies identical vectors in the remaining sites, and uses determinants of bounded integer matrices to complete the missing relations. With a fixed number of remaining sites using all three directions, the extra loss per output rank is bounded independently of the number of cuts. The restriction matters: another example uses coefficients only $0$, $1$, or $-1$ and still has exponentially growing loss per output rank, while every pair is primitive.

Finally, an [exact integral section](an-all-prime-section-and-a-source-projection-obstruction.md) for two bands can fail if each band projection must preserve the chosen source. On the [specific original array](source-projection-primes.md), precisely three outside primes are unavoidable. At two sites their separate lower bounds can all be achieved, but at [three sites](three-factor-projector-obstruction.md) there are not enough original words that can move between bands while preserving both prime-$2$ and prime-$7$ ranks. The issue is the shared choices, not the computation of any one prime's lower bound.

[Many simultaneous windows](uniform-original-offer-windows.md) can still share this construction if their original scores all depend on the same limited set of features. One bound for the squared lengths of the feature sums replaces a separate estimate for each window. If too many independent score directions are added, each window can retain almost everything while no original column passes all of them.

[Intersecting the integral images](literal-overlap-and-dual-volume.md) asks a different question. A vector can be produced in every window, using different input columns. For example, on one shared line the images generated by integers $a$ and $b$ intersect in the image generated by their least common multiple. In higher rank the proof records those finite quotient conditions together. It also keeps the integer linear forms that vanish on the common image: their volumes control the real comparison, and their divisibility describes what can appear if intersections are calculated only after reducing modulo a prime power.

When two groups of cuts interact through a small shared part, [one comparison across that interface](bounded-integral-separators.md) can pay only for the actual equalities that pass between the groups. First lift an output vector in the shared part through each group's original maps. The real cost is measured by the least squared lengths of those lifts. If the available integral equalities span a sublattice of the actual interface, the difference between the two real relation volumes is exactly the log of its index, the sum of its prime losses. A bounded list of small integer coordinates gives a uniform bound even when many cuts interact. Merely bounding the interface dimension does not: in one example a rank-two interface misses arbitrarily many powers of 2.

There is also a [signed graph case](one-gauge-for-graph-window-meets.md) of the literal intersection test. Each original column connects two coordinate positions or fixes one of them. A single consistent choice of coordinate scales for **all** windows lets us read off the primitive integral linear forms from their connected components. Their lengths bound the real cost and their indices control the prime losses. [Separate scale choices](quadratic-real-meet-at-full-support.md) can fail: the common volume can grow much faster than the separate real budgets even when none of the prime tests sees a defect.

In the original three-factor example, [keeping just one of the three site projections](one-site-projector-at-five-primes.md) recovers exactness at the five tested primes without changing the original names or real metric. Keeping any two is impossible. The constructive proof chooses small integer mixtures of allowed copies of the same original name, and pays for the chosen mixtures using one original determinant term.

[An original address construction](native-address-cycle-repair.md) does not assume the overlap graph in advance: each affine cut pins most original bits and keeps the two endpoint columns on one varying bit. The equalities along a forest suffice. When the edges close a cycle, one further relation is needed. On the full cube, the proof builds all of these relations out of four-edge squares on the original bits.

[Higher faces](native-affine-face-repair.md) show that the size of the necessary repair depends on which directions are selected. Three sites suffice for all square directions, but selected direction pairs can require four. There is also a finite example in which removing a square preserves the entire integral output but removes a relation detected modulo 2. Thus even the full raw output alone need not tell us how to compare the original sources.

[Paying for a simultaneous lift](original-price-gates-and-tensor-index.md) asks more than measuring the output. A common output vector needs an original input in every window, and each original label carries its own positive price. For a set of labels, keep just those input columns in every window and take their common output. Its rational rank controls how many cheap directions real lifts can use. Exact integer lifts need that many primitive directions too: directions that extend to an integral basis of the common output. One fixed choice of lifts is stronger still and requires an integral decomposition by labels.

The distinction persists under repeated products. On one fixed three-dimensional array, all windows and their common output are primitive. Yet achieving the prescribed profile for arbitrary word prices requires an exact extra index of $q^{N3^{N-1}}$ after $N$ copies. The proof makes labels with many occurrences of one distinguished letter cheap and counts the independent original lifts that must be divisible by powers of $q$; another lattice attains that count. In [a positive comparison](original-word-prices-on-a-native-meet.md), actual integral common lifts with the same profile exist. One explicit determinant built from those lifts pays for independent word prices, including the cost of the lifts themselves.

[Summing the scores before cutting](ternary-repair-under-original-windows.md) can remove every copy of a previously useful three-name relation. In one original upper window there are still enough other three-name equalities: the proof uses the shared spectator word at the sites where each equality survives. With [two opposed true windows](opposed-balanced-window-relation-loss.md), the loss in those relations can instead grow exponentially compared with the output rank, even though the raw output loses at most quadratically many prime digits. Small raw index therefore does not prove that the original relation comparison is cheap.

There is an exact tradeoff when [original word prices have a bounded spread](sharp-arbitrary-word-price-spread.md). Allowing some integral index lowers the worst price cost; the proof orders the actual label prices and counts primitive directions at each boundary in that order. On the fixed chart the count is optimal, and explicit original lifts attain the slope for all choices of prices in the region. The [small rank-three example](native-index-price-crossover.md) also gives the exact point where paying an index is preferable to keeping the full primitive output. These are structured price results, not an unrestricted mixed estimate.

The earlier projection comparison now has [no exceptional primes](one-site-projector-at-all-primes.md): with one original site projection retained, the actual repaired image is the prescribed integral target before any reduction. It is paid for by one original determinant term with the same labels and prices. The exact negative result for keeping two projections still applies.

[Repairing two opposed windows](opposed-window-integral-repairs.md) is possible when a common coordinate remains available. Its original output vector is the same under several names, even though its original source representatives can differ. The proof uses those actual representatives to balance each term of an equality while changing two other sites. This repairs all such summands, leaving an error that decreases exponentially per output rank. [On the chart with weights one and two](uniform-repair-at-weights-one-and-two.md), a repair using at most four sites leaves exponentially small error per output dimension, for every proportion of the two weights. The total weighted score is zero, so the sum of the weight-one shifts is even. When weight-one sites are scarce, this parity condition lets us first resolve their relations and then use an available common weight-two coordinate to balance the terms. This estimates the full error without claiming exact repair in every summand.

[There can be two overlapping score equations](two-overlapping-original-score-equations.md). Some sites contribute to both equations, so one cannot repair the two lists independently. The proof advances the same integer sum in all tight classes at once, using the same actual output vector at two adjacent labels to keep each term in the original window. With all three classes present in positive proportions, changing at most six sites makes both errors exponentially small per output dimension. [When two classes each contain just one site](rare-class-raw-loss-in-two-score-windows.md), the original cuts force those two labels to agree. The common output then has a positive limiting prime loss even though three-site repairs make the remaining relation loss small. This is why the two losses must be stated separately.

[With four score classes](four-class-original-charge-polygon.md), the possible common scores form a polygon of integer points. A rational point with two half-integer coordinates can satisfy the written inequalities but represent no original word. Moving between integer points, and correcting the names in every affected class at once, gives a bounded repair when the four classes are close in size. [Rare corners](rare-corners-of-original-charge-polygon.md) show exactly where a relation survives at a second prime-power depth, or where the raw image has a permanent gap.

[For any fixed score matrix](fixed-original-score-matrix.md), the same kind of repair works even when the class proportions are very unequal, provided none tends to zero. A class whose allowed scores all have one sign still spans only a restricted part of the two-letter tensor. Counting that smaller part is what prevents small classes from inflating the residual. Integer feasibility is still essential.

[Pricing the original names](exact-native-price-and-eigenspace-gluing.md) gives a second distinction. Even if the real determinant splits into symmetric and alternating parts, reconstructing the integral lattice from those parts can still cost a factor of two. [A two-level price](exact-index-for-a-two-level-original-price.md) can make that kind of arithmetic cost grow: the cheap original words span all real directions in the main example, but their integer combinations generate a smaller lattice. The exact tradeoff keeps track of which directions become expensive to lift and which prime losses remain. Larger coprime weights can require many sites in a genuine exchange, even when the tested raw output is primitive.

[With several ordered prices](nested-original-prices-and-depthwise-optima.md), separate limits on expensive lifts can give one integral section that is optimal at all primes and depths. Combining those limits into one number can lose that property: the best lift at shallow depth can differ from the best lift deeper down. [For adjacent physical cuts](three-site-overlapping-native-lift-flag.md), the common original names miss some directions that both separate images contain, but the exact cost of filling them is known on the three-site chart. [For two tests sharing a whole pair](disjoint-pair-original-prices-and-depth-tradeoffs.md), even two separate price limits can leave different best choices at shallow and deep levels. [Four adjacent sites](four-site-original-overlap-raw-frame.md) show one reason: the two outer constraints share a square row, and making both sets of names literally equal forces one further prime digit. [The price of the middle cut](symmetric-original-prices-on-four-sites.md) then determines which lift is cheapest, even though the same named target is used throughout.

[One cyclic Gaussian orbit](cyclic-rectangular-orbit-common-minors.md) now gives a common real and prime comparison even though the original cuts have no single classical event model. The same chosen columns pay the weighted coefficient determinant and bound the clipped lattice losses. [The unequal-aperture comparison](unequal-apertures-on-the-cyclic-rectangular-orbit.md) keeps two distinct original graph sources and projects both to the same target band; this gives a stricter bound without identifying their different physical cuts.

[Three original apertures](three-companion-apertures-on-the-cyclic-rectangular-orbit.md) now admit the same coefficient comparison on one target. [Requiring a middle raw window](three-aperture-raw-composition.md) can still add a prime digit even when the graph lifts themselves compose. [A different moving-cut family](joint-support-on-the-moving-band.md) has an original supporting profile, but its [selected raw images](literal-moving-bands-raw-control.md) can change across the switch.

[A chain of strict apertures](nested-left-aperture-chain.md) has an exact ordinary prime-loss formula. The extra aperture cost is bounded by the total width when the endpoints already cover the intermediate prime exponents; an interior-only prime can instead charge an old band. [Subdividing one reading](nested-aperture-subdivisions-and-simultaneous-cuts.md) preserves its witness, but requiring two distinct supporting thresholds on the same words can leave exponentially little rank even when the separately generated images meet in nearly full generic rank. [The moving-band comparison](common-minors-on-the-moving-band-orbit.md) uses different original signed minors on the two sides of the switch. Those same minors control raw prime losses and the weighted coefficient determinant, not physical lift norms or new explicit summed rates at 2 or 3.

[Separately generated aperture windows](ordinary-overlap-after-separate-aperture-generation.md) retain the leading fixed-prime bound on their ordinary overlap. With exact original source lifts on both sides, the extra loss stays subleading. [Interior readings](an-interior-aperture-in-separately-generated-supporting-images.md) extend this to a [growing nested family](growing-nested-supporting-apertures.md) under a uniform tolerance in the same fixture. The common price estimate is on the coefficient Gram, not the norm of physical lifts. [Matching one original word per reading](one-word-incidence-after-separate-window-generation.md) cannot recover nearly full common rank, so the positive construction needs combinations of original words.

[Combinations of original words](paired-multiword-price-degrees.md) can retain the two readings’ leading price budgets on one ordinary overlap, even when their formal price orders differ. [Crossing two distinct cut parameters](strict-crossed-apertures.md) gives a common strict integral chart despite noncommuting physical projections; a [compensated pairwise fixture](supporting-windows-for-compensated-crossed-apertures.md) also has genuine supporting windows with the same leading prime bounds under one coefficient Gram. [At fixed positive prices](fixed-positive-prices-on-paired-lifts.md) a local coefficient-route comparison can reverse; the global comparison of physical lift norms needs extra metric hypotheses.

[A growing compensated crossed family](growing-compensated-crossed-windows.md) has one original supporting comparison on the outputs after separate generation. Its [strict prime bound](strict-clock-envelope-on-a-crossed-aperture-rectangle.md) does not grow with the number of cuts; the actual score deletions impose a separate growth condition. The four corners do not detect every interior prime digit. [The original second-row projection](support-collapse-in-the-original-second-row-group.md) has full row rank as a map, but the image of each admitted full-array window occupies only an exponentially small fraction of that row group. The strict marginal clock is not the actual projected rate at these thresholds.

[On the original 456-dimensional core](literal-uwi-meets-on-the-signed-456-core.md), carrying two source cuts across the known signed comparison commutes with intersecting them. But the separately named target cuts meet in a larger space. All 26 missing directions already have a source lift satisfying the W mark; the obstruction is the U mark, and no finite lattice index can fill a missing direction. [The bordered receiver](coarea-of-the-literal-457-receiver-border.md) is a separate rank-deficient comparison. Its real volume needs the positive metric on the added coordinates, not just their signed pairing.

[The quotient coordinates may change](moving-labelled-quotient-comparison.md) without changing the original names. Certain integer matrices have every square minor equal to zero or to plus or minus one. For these matrices, the dependencies among labelled columns determine an integral change of coordinates up to signs, which the original orientations can fix. The lifts can still disagree along the common boundary. The proof records that disagreement in a quotient of the boundary, and controls both the integral index and the real volume when the disagreements depend on few coordinates and can be corrected by short original lifts. The resulting lattice works through all prefixes of one price order; a different order can require a different lattice.

[Why keep the original paths?](rooted-marked-overlap-discrepancies.md) When two paths to the same quotient vector differ, their difference is a closed path, whose boundary value can be checked. Even if every such difference is zero, the value along an open path can still differ between two windows. The open paths determine which quotient vectors lift to the same actual integral vector in all windows. Two families can have the same indices on every pair and the same optimized real determinant price, yet very different indices when all windows are combined. Conversely, [a tied-band example](minimal-separators-in-moving-tied-bands.md) has a large space of disagreement but little relative index cost per output dimension. These examples say which information a uniform theorem must retain.

Primitive price conditions can also be [averaged over original scalar pieces](scalar-averaging-and-exact-pointwise-index.md). The necessary count is the average, for each set of labels, of the number of cheap primitive directions. This is not the same as averaging a list of profiles that already work separately on every piece. One construction removes integer rounding in the price tradeoff while keeping the same **exact** index cap on every piece. But averaging cannot rescue an index cost on a set of labels that already uses every available direction on every piece. A [small shared boundary](primitive-priced-prefixes-through-a-common-boundary.md) gives another way to keep these costs local without changing the original prices.

For the all-prime repair, [eight mixed names in each original adjacent two-site block](sparse-all-prime-projector.md) are necessary at rank one and sufficient. This preserves more individual named projections, not more uniform site projections. At three sites and rank one, [the sharp maximum is three whole groups of physical patterns](three-whole-original-pattern-blocks.md). Four groups would need more names to shift between patterns than the original two prime constraints allow. Three groups work: explicit integral lifts give determinant one in each actual target lattice, and one original minor in each group pays for the length of those lifts. The comparison uses the same original names at arbitrary prices. [The same coefficients cannot always be reused](additional-delay-preserving-original-reading.md) if a second reading changes which coefficient belongs to an original address, even when both endpoint scores are unchanged. Rebuilding the section after transporting the names is a different question. [A further original score cut followed by a fixed marked coordinate](a-score-cut-and-marked-row-after-a-paid-section.md) also gives a rank-two example where the original paid section no longer gives every integral vector. [Moving a few names](five-name-exchange-obstruction.md) cannot fix this further comparison: all changes of up to five names fail even before the real price is checked.

### A finite check from the Witt comparison

In [one carry test](a-native-test-for-the-leblanc-carry.md), two arrays agree to the stated depth at their digit prime but give different readings at a second prime. The original signed receiver and the supplied Witt operations recover the exact integer carry before reduction and its next digit afterward. This reproduces a coefficient in Le Blanc’s construction, not the tensor estimates used for his prime-excess assertion.

On a [specified two-copy receiver quotient](the-marked-carry-quotient-and-its-cost.md), the carry has an exact real norm and exact prime index on the same map. Taking the primitive hull in place of the raw shared lattice leaves the digit-prime observations unchanged, but erases a divisibility condition at $2$ or $7$ when it is a separate test prime. This is a fixed marked comparison, not a transfer of the full tensor price.

The [minimum-depth calculation](native-clock-depths-for-the-marked-carry.md) distinguishes three choices. The digit prime $q$ sets the exact division $C=x/q^N$ that defines the carry. The test prime $p$ and a power of $p$ tell us where two receiver blocks must agree. We can then record the carry and the companion reading at separately chosen precisions.

For example, at the digit prime $7$, leave the first block untested and compare the fourth modulo $49$. If we forget a named residue modulo $7$ in receiver 0, a fresh solution can have companion reading $7$ modulo $49$. The companion reading includes the receiver-0 contribution; it is not the fourth block alone. The extra value cannot come from a solution that also matches the first block modulo $7$. Keeping the original zero residue or adding that first comparison removes it. The proof solves the two congruences with their different moduli.

## Reading a joint real volume modulo four

Consider an original array on $`469`$ coordinates numbered from zero. Restrict $`e_{132}`$ and $`e_{319}`$ to upper cuts $`U_s,V_t`$ of scores $`X,Y`$ at levels $`s,t`$. Can the integral equations detect how often **both** scores fall below threshold?

### The quotient that records the answer

Write the given columns as $`v_i=d_i f_i`$ in an integral basis $`f_i`$. Divide out by $`e_{112},e_{128}`$ and all $`v_i`$ except $`v_{303}`$, then by the two restricted images. Eliminating unit entries in the [original matrix](reading-the-joint-price-on-the-original-probe-modulo-four.md) reduces the calculation to four generators. Write $`(x,x',y,z)=(f_0,f_1,f_{302},f_{303})`$. The relations are

```math
2x=2x'=7y=0,\qquad x=-x',\quad x'=az .
```

The restricted columns become $`az,cz`$ with $`v_2(a)=1`$, $`v_2(c)=0`$ and $`v_7(a)=v_7(c)=1`$. At seven, $`y,z`$ therefore give two independent copies of $`O/7O`$ at every depth.

At two put $`Q_h=O/2^hO`$ and reduce the primitive lifts to $`U_{s,h},V_{t,h}`$. The image of $`x`$ has normalized length $`q_{2,h}(s,t)`$, that of the image of $`2Q_h`$ in

```math
Q_h/(4Q_h+2U_{s,h}+V_{t,h}).
```

At depth one it vanishes. At depth two primitivity gives $`2Q_2\cap V_{t,2}=2V_{t,2}`$. Dividing by two gives $`Q_1/(U_{s,1}+V_{t,1})`$. The sum has its rational rank modulo two, so

```math
q_{2,h}(s,t)=1-r(U_s+V_t)=\Pr(X<s,\ Y<t)\qquad(h\ge2).
```

### Selecting the pair law

Each column has its own set of $`64`$ coordinates with a balanced bit, zero on half. The sets are disjoint. In consecutive pairs of a common word, use a pair when both coordinates belong to the given set. Score agreement of their bits by $`+1`$ and disagreement by $`-1`$. Sum the first $`n`$ usable signs, padding with zeros, and multiply by $`\sigma/\sqrt n`$, where $`\sigma^2=\log 2`$. Fix the first letter to $`132`$ or $`319`$ respectively. Count every suffix (the remaining letters) equally for both columns.

Conditional on set membership, the signs are independent and fair. With $`1+\lceil4n(469/64)^2\rceil`$ pairs each set gets at least $`4n`$ usable pairs on average. The chance of fewer than $`n`$ tends to zero. The [normal limit](a-reading-on-the-original-word-powers.md) gives $`q_{2,2}(s,t)=\Phi(s/\sigma)\Phi(t/\sigma)`$, where $`\Phi(u)=\Pr(G\le u)`$ for $`G`$ normal of mean zero and variance one. At zero this gives $`1/4`$. The [uniqueness proof](a-determinant-test-for-two-marked-word-readings.md) assumes invariance under signed permutations outside each set and under adding unused coordinates.

To compute the $`e_{127}`$ volume, shift $`e_{112},e_{128}`$ and the $`v_i`$ by one except for $`v_0,v_1,v_{303}`$ at zero. Between zero and one the fixed columns fill $`468`$ rows. The two cuts share the last direction, adding $`1-q_{2,2}(t,t)`$. Above one they act independently. Thus

```math
J_{127}=469-\int_0^1 q_{2,2}(t,t)\,dt+
2\int_1^\infty\bigl(1-\Phi(t/\sigma)\bigr)\,dt
\approx468.569903 .
```

## What the original equations now explain

The preceding calculation starts with integer columns, two marked sets and the information that two bits agree or disagree. How much does that determine?

### Half a digit in an ordered list

In a comparison with [Alpöge and collaborators](first-nonconstant-native-Alpoge-column-cut46.md), insert columns in the prescribed order, measuring each image modulo the preceding primitive part. The cut on $`e_{132}`$ at zero contributes an extra half a digit at two in step $`372`$. A single finite quotient cannot do that. Its order is an integral power of two.

On the [common word powers](a-reading-on-the-original-word-powers.md) the cut is active on half the suffixes in the limit. On each suffix the additional length is zero or one, so the normalized increment tends to $`1/2`$. In the separate test with $`e_{319}`$ the lengths at seven in steps $`301,302,303`$ are $`1/2,1,1/2`$. The integer maps remain fixed.

### Is the filtration forced?

In a retained pair the equal and unequal basis pairs span two complementary subgroups. Let $`N`$ send one unequal basis pair to one equal pair and all other basis elements to zero. Apply $`I+zN`$ simultaneously at every retained pair, with $`z`$ an indeterminate. The coefficient $`D_j`$ of $`z^j`$ changes $`j`$ unequal pairs into equal ones. Thus the unscaled sum of signs increases by $`2j`$ in every surviving term.

Take decreasing flags $`F`$ starting full and ending at zero, with finitely many levels. Require $`D_jF(s)\subseteq F(s+2j)`$ for every such $`N`$ and $`j\ge1`$. Over a field the [coefficient theorem](the-coefficient-filtration-on-the-original-word-powers.md) recovers the agreement filtration as the unique minimizer of the sum of squared levels, each counted with its dimension. Indeed, split two competing filtrations in a common basis. The coefficient conditions force the mixed term in the difference of the squared sums to be nonnegative. Only identical levels can give equality.

Over $`\mathbb Z/p^h\mathbb Z`$, prescribe these levels and ranks. There is only one such filtration by direct summands, submodules admitting a complement. Substitution of $`z=1`$ alone can lose uniqueness already modulo two.

A separate [result of artuskg](rational-flags-from-finite-equation-windows.md) works with one fixed equation presentation and assumes the existing scalar comparison. For each rank, measure the largest intersection with a direct summand modulo an integer. Divide each measurement by the logarithm of that integer, plot the resulting heights against rank, and take the smallest concave polygon above the points. The errors tend to zero. At each strict bend there is one rational subspace, even when several finite summands tie. The proof uses the ordinary lattice of integer solutions to the congruences to control the error. This recovers a rational flag, not the named integral maps.

**Images versus projection maps.** After a quotient, the image of a cut is still a subgroup. The projection onto the cut need not be a well-defined map: changing a representative by something killed in the quotient can change its projected value. [Artuskg's descent test](cut-descent-on-the-signed-word-quotients.md) adds precisely the relations needed to prevent that, by projecting each killed vector onto all the marked pieces. In the signed example the added condition changes the reading, and the case at one stopping count still needs a check on the original frame.

### A degree and its limit of validity

Finitely many thresholds divide the words into classes. In each class solve the equations and use the primitive output lattice. For an actual sublattice of finite index add the log index to the log covolume. Taking the negative mean gives [a degree](one-determinant-for-the-marked-readings-and-signed-triples.md) with the exact product law on independent positions. Refinement preserves it because the classes are orthogonal and split integrally.

A rank-continuous extension fails. Divide two independent normal scores into $`n`$ intervals of equal probability each. Comparing interval indices misses probability $`1/(2n)`$, half the probability that the indices agree. At unit metric these finite unions of rectangles have degree zero. The cut where the first score is larger has degree $`-\tfrac14\log(2/\sqrt3)`$ in the [four-letter model](#a-degree-from-a-lattice-and-an-inner-product).

[Artuskg's split projection test](the-projection-test-for-scalar-and-paired-metrics.md) finds a separate obstruction even if one asks only for the *change* under a new inner product. On two bits, the addition map for the indicated inclusion has an integral section. The two chart formulas nonetheless give real changes inconsistent with the projection inequality. The proof computes both changes on a finite interval partition, so changing the additive constant of either formula does not help. It rules out that combination of metric formulas, not the sharp mixed bound.

At [moving right apertures](supporting-windows-with-a-moving-right-aperture.md) the [strict congruence at 3](ordinary-clocks-on-a-moving-right-aperture.md) can change. At fixed right aperture, the [first-row group](support-survival-in-the-original-first-row-group.md) retains rank at the unchanged scores, but keeps a depth-dependent deficit at 3. [Mixed rows](mixed-original-coefficient-rows-at-the-full-supporting-thresholds.md) show a rank transition for each prescribed slot pattern.

On the [compensated line](growing-compensated-moving-right-windows.md) and [positive two-parameter region](ordinary-comparisons-on-the-positive-compensation-box.md), the strict loss bound does not grow with the number of cuts. Interior readings can still impose digits missed by the endpoints. [Signed families](ordinary-dual-chaining-on-the-signed-compensation-box.md) need not have a common diagonal chart: tightened original windows in small cells reduce the actual deletion bound to polynomially many representatives. The [four-parameter box](ordinary-comparisons-on-a-native-four-parameter-box.md) also moves two upper cuts, keeping both coordinates affected by each cut.

A [joint section](joint-section-on-an-original-fixed-count-row-union.md) works on the original fixed-count row union. In [two crossed readings](one-original-source-section-for-a-crossed-count-row-union.md), the same original sources pass both score tests and give an ordinary upper bound paid by the inherited Gram, not an endpoint-optimal description. A [primitive section](a-common-unit-section-on-the-crossed-count-row-union.md) makes the loss at 2 and 7 negligible at first-row fraction 0.86. For a [moving family](q-free-count-union-on-the-native-four-parameter-box.md), the actual loss at 3 grows with depth to leading ceiling \(N/18\) per row.

The [chart-free theorem](ordinary-tensor-meets-from-synchronized-primitive-tubes.md) permits bounded higher prime powers in the conductor. It needs a small common region of change for a whole parameter ball, not just small pairwise changes. Actual score windows and real price payment require separate hypotheses.

[Common primitive sources](ordinary-tensor-overlaps-from-common-primitive-sources.md) handle the [moving terminal](ordinary-source-envelopes-with-a-moving-terminal-aperture.md) without a target chart. Prime drift can exhaust one real price; the [count union](original-count-union-with-a-moving-terminal-aperture.md) retains its profile. The [two-score rectangle](actual-depth-two-score-windows-on-the-original-cyclic-rectangle.md), [compensated windows](compensated-moving-terminal-windows-at-depth-two.md) and [three-prime array](ordinary-clocks-on-a-nonfactorized-prime-aperture.md) separate strict depth from leading rates. The metric is on coefficients, not physical lifts.

[Score tolerance](actual-score-tolerance-on-the-original-opposite-scalar-row.md) separates actual from strict windows; [swapped axes](ordinary-tensor-meets-across-a-swapped-paid-axis.md) separate ordinary and fresh reductions. [Small buffers](actual-tolerance-shells-from-small-original-buffers.md) bound [nearby actual overlap](original-two-score-refits-and-the-actual-anchor-comparison.md). [Scaled-gap profiles](original-gaussian-projection-profile-and-rank-variation.md) and [fixed-gap raw ranks](raw-crossing-ranks-on-separated-original-score-bands.md) leave the grid upper rate open. [Pooled counts](pooled-two-score-counts-and-original-unit-fillers.md) distinguish two native rows. [Common sections](common-first-row-section-and-mixed-folded-transition.md) and projected meets give different comparisons. The [mixed bound for these original marked lattices](PLAN.md) remains open.

On W’s [two-coordinate quotient](simultaneous-two-coordinate-filtered-section-on-w.md), the right-only image is exact at every prime and depth, and one near-full section passes both original score tests across the cube.

The [terminal-row count](paid-counts-and-ordinary-depth-on-the-original-terminal-row.md) gives exact prime-depth lengths and common original lifts on the retained region at the worst corner, without dropping their factors of three. [Without the corner](common-terminal-row-lifts-without-a-worst-reading.md), common original lifts still give a capped-length bound independent of the number of readings on that same row under the shared-slot hypothesis.

[Separate full row images can still miss a shared digit at 3](spill-corrected-original-three-row-overlap.md). Keeping all right rows gives a [near-full common output](full-right-common-output-and-source-curvature.md), even where overlaps using the same original words span only an exponentially small fraction. A common section identifies which lifts to measure when the inherited metric is supplied; it does not bound their real cost.

The [two triangular stages](triangular-stages-of-the-original-cross-zero-projection.md) force many intermediate blocks when the direct block is too small. The separated-grid rate remains open.

[Swept-band transport](fixed-inherited-transport-on-original-swept-bands.md) compares prescribed lifts in one supplied metric; [the same-target example](terminal-sweep-metric-sensitivity-on-the-same-target.md) shows that ordinary data do not determine their volumes. [Changing grade weights](absolute-digit-cost-of-weighting-the-original-radial-grades.md) alters ordinary digits, and [one fixed mask](an-ordinary-digit-exchange-on-an-original-separated-projection.md) gains visible length at 3 while losing it at 2. [Least lift costs](least-lift-costs-on-two-original-terminal-targets.md) ask what every admitted lift must pay on a specified target. A [return completion](orthant-measure-and-separated-return-rank.md) whose rank decays as a power of the mesh width would force logarithmic growth of the unweighted grid ranks. The [primitive separator](a-primitive-separator-for-ordered-norm-receivers.md) distinguishes two actual readout maps; it does not supply that completion or settle the rate.

[One early terminal strip](common-integral-lifts-and-a-midpoint-output-hole.md) has a common integral lift. On a different strip with different fillers, the midpoint loses an output shared by the endpoints. On [a full terminal evaluation band](surviving-output-on-a-full-original-terminal-band.md), a paid piece instead survives every reading even where no common original named source lifts it. The comparisons to least actual volume use one stipulated inherited form in a faithful finite realization and the same target basis; the excess is normalized by word length times target rank.

On one fixed separated score square, every completion of the prescribed [late](nonvanishing-late-return-on-original-radial-grades.md) or [early](nonvanishing-early-return-on-original-radial-grades.md) return has rank bounded below as the mesh is refined, both generically and in the original depth-one test at 3. This does not settle the unweighted grid-rank rate.

[Primitive switches](kernel-switches-on-original-terminal-cuts.md) can change a lift without changing its output. Each adjacent pair can share a lift even when the prescribed edges do not permit the needed switch. On a [two-parameter rectangle](common-kernel-transport-on-an-original-w-rectangle.md), an anchored earlier move and a terminal relay give shared-edge transport; a different square allows a lower detour but blocks the upper edge even though all four corners lift the target. For these prescribed sections the total absolute log-volume change is controlled at fixed projection bounds in the selected finite counting forms, not compared to least cost. Arbitrary original marked gluing remains open.

On the [original terminal band](a-coupled-kernel-face-on-the-original-terminal-band.md), a prescribed earlier source change is visible in the raw marks, but a fixed anchor removes it through a kernel admitted by every reading. The terminal source change is still unavoidable. The real comparison measures prescribed routes in one inherited counting form, not a least cost.

The [forward grid readout](finite-readouts-for-original-forward-grid-variation.md) brackets an unevaluated rank sum, and the [reverse prefix test](retained-prefix-cancellation-on-original-grade-blocks.md) constrains what would have to cancel for sublogarithmic growth. With a positive residual cutoff, [the earlier source change](intrinsic-earlier-source-change-on-the-original-terminal-target.md) is forced for every lift on the trimmed target; ordinary lifts and fresh reduced lifts have different tests. The [matched-tail criterion](matched-tail-defects-and-opposite-prefix-ranks.md) proves positivity if the rank of the overlap of two distinct tails at radius $d$ exceeds the Gaussian tail probability at $2d$ in the same sort. It does not establish that inequality or a separated-grid rate.

[Finite collar tests](finite-collar-tests-on-original-terminal-targets.md) distinguish an exact output test for paired readings from a common named-source test using two selected extrema pairs on the fixed target. On the full three-row terminal carrier, [three extrema pairs](three-extrema-pairs-for-common-lifts-on-original-terminal-rows.md) glue through the original first, middle and terminal cuts, even for fresh reduced lifts by an actual correction killed by 3. The earlier and terminal tests alone can miss the middle.

The [linear separated-grid bound](a-linear-separated-grid-bound-for-original-projection-ranks.md) transfers an estimate on the actual smaller-gap grid sum to the moving projection, separately for generic rank and original depth one at 3. The grid sum, actual fixed-anchor comparison and gluing for arbitrary original overlaps remain open.

[Moving spectator cutoffs](common-lifts-under-moving-original-spectator-cutoffs.md) admit a finite test for common original lifts after the declared spectator readout. [Two rails on one marker](two-rails-on-one-original-spectator-marker.md) instead keep full marked spectator targets on one genuine primitive overlap. At the [primitive full-marker switch](primitive-full-marker-lifts-at-a-moving-switch.md), every reading lifts the same full output separately. Intersecting the ordinary common-source image with the target and then reducing gives zero. Reducing the ambient image before intersecting the target gives its $c$-annihilator, and a fresh reduced named-source solve gives exactly the same target residues.

[Switch volume under added cuts](real-volume-of-native-switch-lifts-under-added-cuts.md) bounds the absolute drift of prescribed integral lifts in one inherited form, subject to the actual reflection bound. The [least real lift](least-real-lifts-in-the-original-switch-quotient.md) is exact on a smaller target in the stipulated form and spectator quotient. Its unchanged raw images come from literal integral witnesses, not from using real minimizers integrally.

[Keeping all original rows](least-real-cost-with-all-original-coefficient-rows-retained.md) preserves the full unprojected primitive target at every prime and depth, while its least real volume rises in one fixed counting form. The [weighted comparison](weighted-original-words-and-least-cost-on-a-whole-marker.md) keeps the whole X marker but reads scalar coefficients at other spectators on different fixed supports. Neither result supplies a canonical W metric.

[Full-marker congruences](full-marker-congruences-at-the-original-moving-switch.md) distinguish the endpoint divisibility tests $w_3u\in3F$ and $(w_3-w_2)u\in3F$ from the ordinary common-source condition, which also requires $w_2u=0$. They give exact fresh and ambient-reduced tests on that target, without interchanging intersection and reduction in general.

[Integral repair on full original switch strips](integral-repair-on-full-original-switch-strips.md) works on the true first-deletion supports and preserves the whole primitive target. [Integral and congruence least volumes](integral-and-congruence-least-volumes-on-the-full-marker.md) distinguish the unchanged ordinary integral optimum from a strict real increase in the stipulated form and from the smaller fresh first-depth representative cost at 3.

[Two coupled original marker switches](two-coupled-original-marker-switches.md) give seven unit factors and two separate factors of 3 on one centered nine-row target. A [different two-endpoint reading](a-two-digit-clock-on-a-coupled-original-marker-line.md) gives a two-digit residue clock on its fixed primitive line, not a factor of 9 on the centered full array.

[Many switches on one summed score cut](many-original-switches-on-one-summed-score-cut.md) retain the original coupled signs. The [cubical lattice and primitive-line calculation](cubical-lattices-and-primitive-line-clocks.md) separates the full-array missing direction from the residue clock on the fixed line.

[Exact congruence lift volumes](exact-congruence-lift-volumes-on-the-full-original-marker.md) distinguish representatives at first depth at 3 from all other prime-depth cases in the fixed faithful counting forms. On [genuinely overlapping pairs](overlapping-pair-costs-on-full-original-marker-targets.md), the common original integral section keeps the full marked output, with extra counting cost controlled by the changed bands.

[An original sign admitted by every reading](anchored-gluing-on-original-marker-windows.md), together with the original nuisance paths, lets exact pair comparisons glue on the stated full marked target without additional prime-depth loss. On [a different primitive line](three-original-windows-with-only-pairwise-marker-lifts.md), every pair lifts the full line, but the ordinary triple intersection is zero. Reducing the ambient image before restricting to the line, or solving directly with the reduced original sources, instead retains the exact $3^{k+1}$-annihilator. Here $k$ counts the other markers, not the three cuts.

[Unimodular sections](unimodular-sections-on-the-original-common-cut-target.md) compare raw-optimal lifts on the same target lattice. The [fixed CD primitive line](counting-cost-on-an-original-cd-primitive-line.md) can still cost more in the stipulated real counting form than it does on any of the displayed pairs.

[Small-wise literal anchor tests](small-wise-literal-anchor-tests-on-original-score-windows.md) give sufficient finite checks within the actual stated score windows. In a separate [four-cut obstruction](four-original-cuts-with-only-proper-subfamily-anchors.md), every proper subfamily retains an anchor, but the ordinary all-four output is zero on the fixed line; only the indicated residues survive in the ambient-reduced and direct fresh tests.

[Common-target optima in one transported form](exact-common-target-optima-in-one-transported-form.md) and [unit-diagonal sign boxes](unit-diagonal-coupling-on-original-sign-boxes.md) keep the same paid lattice and all raw images. A joined set of cuts can cost more than its pairs in the supplied form; moving the same correlation to rejected words can remove that excess.

[The inherited mixed form](inherited-mixed-form-on-overlapping-original-controller-cuts.md) gives an exact comparison on one split controller chart. [The canonical quotient and the ordinary section](canonical-quotient-versus-an-ordinary-section-on-original-cuts.md) distinguish an integrality index of the selected real minimizer from loss of the original raw image. [The strict W terminal example](zero-transport-on-the-original-strict-terminal.md) detects a positive first digit at 3 missed by zero transport. [Sharp integral rounding](sharp-integral-rounding-on-original-cuts.md) identifies the unique least correction on the selected operator, without changing its ordinary output at any depth.

[Four indispensable supporting windows](four-supporting-windows-on-one-terminal-carrier.md) use one literal section on the original terminal carrier. [Adding compensated cuts](fixed-witness-cost-of-adding-original-compensated-cuts.md) and the [paid-bar overlap estimate](least-real-overlap-cost-on-a-fixed-paid-terminal-bar.md) give exact depth loss and bounded real corrections in their stated fixed forms. For the [paid and late bars](least-real-compatibility-of-original-terminal-bars.md), the real least splits in one original word-counting form; the [shared physical norms comparison](shared-physical-norms-and-volumes-on-true-paid-and-late-bars.md) instead quantifies the tolerance needed to retain prescribed bar norms.

[Ordered multibar assembly](original-multibar-assembly-and-ordered-spill.md) controls spill on one fixed original carrier. The [four-bar example](pairwise-shared-metric-obstruction-on-original-terminal-bars.md) separates pairwise from joint physical tolerance in a supplied model. The [literal section metric](literal-section-metric-and-receiver-denominators.md) and [receiver repair](repairing-a-paid-receiver-with-the-other-clocks-fixed.md) price integrality of a particular receiver without identifying that cost with raw-image loss.

[Translation on a single word row](translation-obstruction-on-a-single-original-word-row.md) rules out one native realization, whereas [local witness capture](native-local-finite-witness-capture.md) retains a rank-two witness at 3. The [index-four extraction](shortest-index-four-original-tap-extraction.md) and [literal tap comparison](literal-tap-visibility-and-common-coordinate-compression.md) show what survives the explicit quotient and why it cannot carry all three original readouts. None constructs a canonical W metric or unrestricted gluing.

[Finite common-total cells](overlap-of-literal-common-d-graded-numerators.md) exhibit overlap of the two literal retained numerators. A [buffered common-total grade](buffered-graded-original-word-relation.md) retains the original section words under the stated lift hypotheses. The [paired-chart obstruction](w-magnitude-gate-in-the-actual-marked-coefficient-chart.md) and [discarded spectator test](w-middle-receiver-actual-spectator-denominator.md) separate a missing signed grade from a genuinely retained middle digit.

[Overlapping active-total grades](active-total-windows-on-the-actual-w-middle-receiver.md) give positive marked prime-depth signals on actual overlap and both differences. [Active-total transport](active-total-window-transport-and-graph-quotient.md) compares their graph quotients in a supplied fixed form. [Variable middle corridors](variable-middle-corridors-on-original-active-total-grades.md) use one literal anchored source for survivors, while the [middle-detector capacity](middle-detector-capacity-on-actual-graded-w-words.md) shows that two successful unanchored pairs need not pass jointly.

[Overlapping paid quotients](overlapping-quotients-on-the-actual-paid-marker-face.md) can charge different real costs on the same raw target. The [469-row graph and bridge quotients](graph-and-bridge-quotient-on-one-original-469-word-grade.md) exhibit the nonzero inherited cross term on a different explicit carrier. The [six-channel test](fixed-reference-and-six-channel-loss-on-original-three-rows.md) and [full-row reference star](reference-star-and-native-terminal-coupling.md) retain the original three-row output and distinguish the corrected native joint test from an uncorrected inverse. These are fixed-carrier comparisons, not a general all-prime or real gluing theorem.

[Full-word lift cost and endpoint locality](least-full-word-lift-cost-and-endpoint-locality-on-three-original-w-rows.md) and [Rank-sensitive least volumes](rank-sensitive-least-volumes-on-the-full-original-w-anchor.md) keep the true three-row survivor and one supplied real form. The estimate charges affected ranks, not the number of cuts by itself.

[Two-parameter receiver resolution](two-parameter-counted-resolution-on-actual-w-receiver.md) and [Orthogonal count transport](three-literal-word-norms-obstruct-orthogonal-count-transport.md) separate a rank lower bound for disjoint cell detectors from a norm obstruction under orthogonality. They do not rule out a growing or oblique model.

[Local reference transitions](local-reference-transitions-on-the-full-original-w-three-rows.md) and [A disconnected live gap](a-regional-pair-chain-with-a-disconnected-live-gap.md) show why connectivity is a test on each actual active-total cell, not a condition on an aggregate pair graph.

[Source-first integer lift](source-first-integral-lift-of-a-native-w-depth-chart.md) and [Finite native output closure](finite-native-closure-of-the-full-w-output-test.md) distinguish a chosen-precision integer diagram from the all-depth test in the selected completed native carrier.

[Two original active totals](two-original-active-totals-and-a-coupled-compensation-gate.md) and [A singleton total and a paid gate](an-overlapping-singleton-total-and-a-paid-word-gate-failure.md) separate positive-residual common-source analysis from a genuine new singleton restriction.

[Exact paid buffers](exact-paid-buffers-and-forced-unscaled-leakage-on-the-original-singleton-total-grade.md) and [Remaining full-row loss](an-early-singleton-total-buffer-and-the-remaining-full-row-loss.md) distinguish the sharp local repair calculation from the obstruction that survives on all rows.

[Correlated summed-score meshes](correlated-summed-score-mesh-on-full-original-w-sources.md) and [Exact two-clock loss](exact-two-clock-loss-from-a-joint-w-score-margin.md) bound finite-depth comparison on the same marked output by the whole-score mesh and keep the two exact margin clocks distinct.

[A third physical receiver](independent-third-receiver-on-the-unchanged-469-grade.md) and [The e127 overlap alias](the-actual-e127-third-lift-and-bridge-obstruction.md) distinguish independent physical reading from a third lift on the fixed 469 grade. The [single-identity exhaustion](single-identity-independent-receiver-exhaustion.md) records the separately checked obstruction.

[Hidden original word kernels](hidden-original-word-kernels-and-the-full-least-lift-gap.md) and [The hidden least-lift interface](the-hidden-interface-in-the-original-w-least-lift-problem.md) make the distinction between the cropped problem and the full least problem in a supplied form.

[Pooled original receivers](two-original-receivers-as-one-pooled-source-on-the-469-grade.md) and [The integral lift gap](fixed-word-record-pool-integer-least-gap.md) preserve the distinction between the ordinary pooled target, its real quotient, and the least integral lift of the same generator.

[The unchanged prime image and a unit readout of the late W residual](unit-late-residual-and-unchanged-full-fresh-w-images.md); [Forced low-score literal patches in the original late W fiber](forced-low-score-patches-and-the-late-hidden-adjoint.md).

[Full original three-row admission through zero residual](full-native-three-row-admission-through-zero-residual.md); [Negative residual changes the forced unscaled slots of one fixed full W output](negative-residual-full-row-unscaled-ambiguity.md).

[A tail-safe native crossing gives static hidden least-lift gain on the true late W target](tail-safe-crossing-and-hidden-static-gain-on-true-late-w.md); [The actual terminal-filler escape on a marked late W row](terminal-filler-escape-for-the-original-late-w-row.md).

[All three native pairs pass, but the original common output need not glue](all-original-pairs-pass-locally-but-the-full-source-does-not-glue.md); [Three genuine negative-residual readings defeat all pair tests on one full W output](all-three-original-pairs-pass-but-the-joint-source-fails.md).

[A full-output separator for selected omitted terminal tails in the late W fiber](full-output-separator-for-omitted-late-w-escapes.md); [Where a tighter correction must move the original terminal filler](port-relocation-for-an-actual-discarded-w-word.md).

[An exact native two-terminal-port decoder on the original first W row](joint-two-terminal-port-decoder-on-original-first-w-row.md); [Exact paid full-image tests on two original terminal-filler patches](paid-full-image-tests-for-two-compensated-terminal-word-patches.md).

[A split-kernel test for four genuine compensated readings](split-kernel-obstruction-at-four-original-selectors.md); [The exact two-sided overlap obstruction after all native triple tests](the-two-sided-paid-overlap-quotient-after-all-triples.md).

[Actual mixed-location compensation on the fixed late W fiber](actual-mixed-location-compensation-and-the-late-fiber.md); [Uniform integral transport of actual mixed-location contrasts](uniform-integral-transport-of-actual-mixed-location-contrasts.md); [One unchanged ordinary correction for all prime depths](one-ordinary-correction-for-all-prime-depths.md).

[No scalar score-and-total mask separates the two original terminal horns](linear-physical-rectangle-rank-and-no-borel-horn-separator.md); [A true terminal support projector and the failure of finite earlier-score masks](a-native-tail-projector-with-no-finite-score-mask-descent.md).

[A native passive Gram obstruction on the fixed late W marks](native-passive-gram-obstruction-on-the-fixed-dp-late-marks.md); [Three literal insertions obstruct isometric transport into the full output](three-literal-insertions-obstruct-output-count-transport.md).

[The original head return and two routes to a common class](the-native-head-return-and-two-routes-to-a-common-class.md); [The exact six-grade return on the two original horns](the-exact-six-grade-return-on-the-two-original-horns.md).

[The passive zero projection fixes the late output, not its scored fibers](passive-zero-projection-and-full-late-fiber-obstruction.md); [Passive kernel escape and an ordinary repair on selected late words](passive-kernel-escape-and-integral-repair-on-the-fixed-late-words.md); [Exact dyadic repair when all other original word labels are frozen](exact-two-clock-for-frozen-other-word-repair.md).

[Three signed readouts on the original two-horn receiver](three-signed-readouts-on-the-original-two-horn-receiver.md).

[Two disjoint native strips give exact dyadic repair with variable original words](two-disjoint-native-strips-and-variable-original-word-dyadic-repair.md); [Two ordered readers give the exact dyadic repair gate](two-ordered-readers-give-the-exact-dyadic-repair-gate.md).

[Sparse passing pair covers and the two paid upper gaps](sparse-vertex-covers-and-the-two-paid-upper-gaps.md); [Two live sparse paths miss original upper ranges with no earlier hole](two-live-paths-miss-native-upper-ranges-with-no-early-hole.md).

[Ordered helper cuts preserve the exact dyadic marked repair gate](ordered-helper-and-exact-dyadic-marked-repair.md); [Class budgets control helper credit on the original terminal repair](helper-credit-resource-gate-on-the-original-terminal-repair.md).

[The paid uncovered head and sparse source compatibility](the-paid-uncovered-head-and-sparse-source-compatibility.md); [Covered original heads with no common paid terminal lift](covered-original-heads-with-no-common-paid-terminal-lift.md).

[Releasing the original terminal label still leaves a measured low-grade obstruction](released-terminal-label-and-the-original-low-repair-obstruction.md); [The original zero graph detects a low repair obstruction](the-original-zero-graph-detects-a-low-repair-obstruction.md).

[The coupled paid survivor filtration on the original sparse head](the-coupled-paid-survivor-filtration-on-the-original-head.md); [Three paid defects on one original full output](three-paid-defects-on-one-original-full-output.md).

[A stricter full least lift on a common early path9 block](common-early-endpoint-and-strict-full-least-lift-on-path9.md); [A post-head index-three comparison with a conditional counted correction](actual-post-head-index-and-counted-endpoint-correction.md).

[Neutral common-source credit on one original endpoint](the-neutral-common-source-credit-on-one-original-endpoint.md); [Nested original terminal retractions and the remaining collar](nested-original-terminal-retractions-and-the-remaining-collar.md).

[A single summed cut and native certificate for the original high repair](a-single-summed-cut-and-native-certificate-for-the-original-high-repair.md); [Ordinary rank of the original marked summed repair](ordinary-rank-of-the-original-marked-summed-repair.md).

[A joint source cap with the same four original selectors](a-joint-source-cap-with-the-same-four-original-selectors.md); [Physical overlap credit and the moving same-terminal obstruction](physical-overlap-credit-and-the-moving-same-terminal-obstruction.md).

[One fixed original path with uniform prime-depth neutral credit](one-fixed-original-path-with-uniform-prime-depth-neutral-credit.md); [One fixed nested original geometry with all-prime collar loss](one-fixed-nested-original-geometry-with-all-prime-collar-loss.md).

[One terminal crop controls the full least lift on a covered W head](one-terminal-crop-controls-the-full-least-lift-on-a-covered-w-head.md); [Terminal preimage coarea on one original neutral graph](terminal-preimage-coarea-on-one-original-neutral-graph.md).

[A linear native debit on the high repair and the unchanged original probe](linear-native-debit-on-the-high-repair-and-the-original-probe.md); [Quantified earlier support loss on the unchanged terminal band](quantified-earlier-support-loss-on-the-held-terminal-band.md).

[A counted Schur test after the original clean terminal collar](counted-schur-test-after-the-original-clean-terminal-collar.md); [Removing the left quotient from the original terminal coarea](removing-the-left-count-from-the-original-terminal-coarea.md).

[The first nonunit switch failure on the original entry-11 receivers](first-nonunit-switch-failure-on-the-original-entry11-receivers.md); [The hidden marked delay when the switch prime is a nonunit prime](the-hidden-marked-delay-at-the-nonunit-switch-primes.md).

[A synchronized finite packet for the original neutral graph](a-synchronized-finite-packet-for-the-original-neutral-graph.md); [The original physical recoding versus a unit word realization](the-original-physical-recoding-versus-a-unit-word-realization.md).

[Exact word-Euclidean lift cost of the marked entry-11 switch](exact-word-euclidean-lift-cost-of-the-marked-entry11-switch.md); [A stable real least cost along the genuinely delayed entry-11 measurement](stable-real-cost-along-the-original-delayed-entry11-measurement.md); [The word-only free-origin correction is of order 1/n](word-only-free-origin-rate-addendum.md).

[Exact prefix and insertion loss for many original W heads on one common terminal band](exact-prefix-and-insertion-loss-on-one-original-terminal-band.md); [Arbitrarily many genuine earlier heads on one fixed terminal product](genuine-many-head-cover-on-one-fixed-terminal-product.md).

[Actual feasible overlaps and one original terminal collar](actual-feasible-overlaps-and-one-original-terminal-collar.md); [Strict native insertion with arbitrarily many moving terminal bands](strict-native-insertion-with-arbitrarily-many-moving-terminal-bands.md).

[Terminal coarea along the genuine EM prefix chain](terminal-coarea-along-the-original-many-head-prefix.md); [Exact full-source normal and target tilt on the original marked prefix](exact-full-source-normal-and-target-tilt-on-the-marked-prefix.md).

[The exact free-origin coefficient on the original entry-11 word count](exact-free-origin-coefficient-on-the-original-entry11-word-count.md); [The boundary coefficient and the summable optional-slack change on the original entry-11 switch](boundary-coefficient-and-summable-optional-slacks-on-original-entry11.md).

[Physical strip leakage and a native captured-line test for the EO endpoint](ordered-strip-leakage-and-the-native-captured-neutral-line.md); [The genuine endpoint shape charges a localized physical recoding defect](actual-recoding-and-the-localized-endpoint-shape-debit.md).

[No terminal score mask splits the same-source overlap kernel](no-terminal-score-mask-splits-the-original-same-source-kernel.md); [The exact overlap carry for the original same-terminal test](exact-overlap-carry-for-the-original-same-terminal-quotient.md).

[The joint length-and-coupling crossover on the original entry-11 word count](joint-length-and-coupling-crossover-on-the-original-entry11-word-count.md); [The uniform charged-slack crossover on the original entry-11 switch](uniform-charged-slack-crossover-on-the-original-entry11-switch.md).

[An original earlier floor must carry physical recoding between two strips](recoding-between-actual-earlier-strips-charges-the-lower-floor.md); [A native four-mark form extension and a saturated capture of the neutral witness](native-four-mark-extension-and-saturated-neutral-capture.md).

[The exact marked cost of diagonalizing the original terminal exchange](the-exact-marked-cost-of-diagonalizing-the-original-terminal-exchange.md); [The native parity-and-relay test for the proper/proper same-terminal obstruction](the-native-parity-and-relay-test-on-the-whole-original-terminal-source.md).

[Cut-count-independent ordinary recovery on the original fixed-terminal EM path](cut-count-independent-ordinary-recovery-on-the-original-em-path.md); [One exact endpoint carry and its actual anchor floor on the original many-head path](relative-torsion-and-actual-anchor-floor-on-the-original-em-endpoint.md).

[Normalized depth recovery and the measured ordinary meet on the original cofinal path](normalized-depth-recovery-and-the-measured-cofinal-ordinary-meet.md); [One crossed pair makes joint depth recovery uniform on the original fixed-terminal readings](one-crossed-original-pair-and-uniform-paid-depth-recovery.md).

[A fixed original lower-floor word must escape under tight isometric recoding](fixed-original-floor-word-escape-under-tight-isometric-recoding.md); [An inherited-quotient near-isometry test on the genuine earlier recoding arrow](inherited-quotient-near-isometry-test-on-the-native-earlier-arrow.md).

[One crossed original pair compresses a genuinely moving-terminal W family](one-crossed-pair-compresses-the-actual-moving-terminal-family.md); [Exact joint overlap carry on the original unequal-terminal two-collar chain](exact-joint-overlap-carry-and-signed-two-collar-index.md).

[The two terminal-collar coarea on the same surviving original output](two-terminal-collar-coarea-on-the-same-original-output.md); [A strict whole-word least-lift gap beyond the thin-terminal spill](a-full-word-least-gap-beyond-the-actual-thin-terminal-spill.md).

[The internal earlier strip missing from the last right test](the-actual-internal-strip-obstruction-to-last-right-pruning.md); [Two actual crossed stencils for the right collar, with one terminal-strip debit](crossed-stencils-and-a-single-terminal-collar-for-the-original-right-edge.md).

[Exact active thin-spill depth profiles on the same full W output](exact-active-thin-spill-depth-profiles-on-the-same-full-output.md); [A uniform physical-mask debit on the whole crossed thin-source kernel](joint-physical-mask-debit-on-the-whole-crossed-thin-kernel.md).

[A joint primitive diagonal trace on the original moving-terminal path](primitive-joint-diagonal-trace-and-separate-flag-amplification.md); [A native single-box deficit and the exact opposite floor](native-single-box-deficit-and-the-exact-opposite-floor.md).

[Opposite-prime pivots exclude every repair of the original clipped two-sheet block](opposite-prime-pivots-exclude-every-original-clipped-reallocation.md); [The six-exchange census and joint uncut seats on the original marked block](six-exchange-census-and-joint-uncut-seats.md).

[Four original scored tests with two fixed signed recovery costs](four-original-tests-and-two-fixed-signed-recovery-costs.md); [A fixed five-edge comparator on both original EX collars](bilateral-five-edge-comparator-and-directional-native-debits.md).

[Six marked sheet pairs and the global pure allocation](six-marked-sheet-pairs-and-the-global-pure-roster.md); [Complete original graph rosters for the even and odd permitted clipped pairs](two-complete-original-graph-rosters-for-permitted-clipped-pairs.md).

[Sharp 2221 ranks and one content-one original triple](sharp-2221-ranks-and-one-content-one-original-triple.md); [Exact all-depth even CRT loss on the original word cylinder](exact-all-depth-even-crt-loss-on-the-original-word-cylinder.md).

[Genuine 512-name reallocation at 2, 7 and 2221](original-512-name-reallocation-at-two-seven-and-2221.md); [Parity capacity and mixed lines on the original physical sheets](parity-capacity-and-mixed-lines-on-the-original-physical-sheets.md).

[The exact fixed-role price and native mixed-line lower](exact-fixed-role-price-and-native-mixed-lower.md); [Two-prime cycle pricing and a cheaper genuine twenty-digit graph](unrestricted-native-cycle-pricing-and-a-cheaper-twenty-digit-graph.md).

[One integral basis on the frozen original reallocation](one-integral-basis-on-the-frozen-original-reallocation.md); [Three primitive relative determinant tensors with the FJ clip fixed](three-primitive-relative-tensors-with-fj-clip-fixed.md).

[An explicit paid integral basis on the frozen original reallocation](explicit-paid-integral-basis-on-the-frozen-original-roster.md); [Exact original Gram reserves on the frozen FJ reallocation](exact-original-gram-reserves-on-the-frozen-roster.md).

[The two actual prefix flags behind the bilateral EX comparison](two-original-prefix-flags-for-the-bilateral-ex-comparison.md); [Uniform signed ordinary excess into the fixed original EX comparator](uniform-signed-ordinary-excess-on-the-full-original-ex-comparator.md); [Fixed-prime recovery through a cofinal reference on the actual moving EX roster](cofinal-reference-with-actual-delayed-ex-strip-debits.md).

[One inherited anchor quotient for the original moving-terminal comparison](inherited-anchor-quotients-on-the-original-nonnested-moving-w-comparison.md); [Identical right source and the angle of a simultaneous original lift](identical-right-source-and-the-simultaneous-full-lift-angle.md).

[The marked old-support rank debit on the new paid roster](the-marked-old-support-rank-debit-on-the-new-paid-roster.md); [An ordinary overlap certificate on the two original paid name rosters](ordinary-overlap-certificate-on-the-two-paid-rosters.md).

[A common integral section on the full moving comparison, and the confined reverse arithmetic remainder](common-integral-section-and-confined-reverse-arithmetic.md).

[A paid ordinary unit using at most 180 changed original names](independent-literal-paid-unit-on-the-180-original-permissions.md); [Original offer reserves on the frozen 180-permission masks](original-offer-reserves-applied-to-the-independent-paid-unit.md).

[Conditional single-strip factors of the genuine reverse arithmetic remainder](conditional-single-strip-factors-of-the-original-reverse-remainder.md) retain the full original overlap and the common floor, including the last right carrier. The remaining reverse loss is bounded by the conditional torsion on individual strips; uniform joint payment across primes is open. [A two-frame obstruction to bounding the confining diagonal by a fixed list of cuts](abstract-two-frame-diagonal-reverse-obstruction.md) shows why the shared upper and threshold order do not imply that bound on their own. Its chosen transition is abstract, not a counterexample on the original words.

[The marked diagonal root index](marked-diagonal-root-index-and-one-source-telescope.md) and [one physical involution return](one-physical-involution-return-for-the-native-successor-strips.md) keep the same overlap and outer anchor; one fixed source has a carried telescope but the moving-source weighted budget remains open. On the fixed original roster, [the three-prime support lower bound](three-prime-support-lower-167.md) and [old-mask inclusion-minimality](fr-support-inclusion-minimality.md) complement [a differently supported paid 179-name unit](single-exchange-paid-ordinary-unit.md), giving the interval [167,179]. [The original W drift chamber](exact-zero-loss-drift-chamber-for-simultaneous-original-w-cuts.md) has identical simultaneous sources at a fixed length, while [the outer retraction](fixed-outer-retraction-and-conditional-kernel-angle-floor.md) bounds the angle only under its stated common product-count assumptions. Neither joins arbitrary independently lifted pairs.

[Moving capped-root splice](joint-capped-root-splice-for-moving-successors.md) and [The true narrower witness](one-narrower-right-witness-and-the-entering-strip-credit.md) keep the whole right observation and distinguish the actual carried budget from separately rooted lifts. [The last-minus gluing test](one-last-minus-compatibility-coordinate-for-adjacent-original-pairs.md) and [The real terminal strip and first-3 gluing](one-native-terminal-strip-and-first-three-depth-gluing.md) isolate one paid compatibility coordinate; directly fresh first-3 gluing is automatic under the stated separation. [The fixed bulk and thin residue](fixed-bulk-certificate-and-thin-boundary-residue.md) and [One shared compiled output complement](one-shared-output-complement-for-the-moving-carried-roof.md) separate the all-prime bulk from a quantified finite-prime residual. [Three genuine overlapping edges that fail to glue](three-genuine-overlapping-w-edges-do-not-glue.md) and [The chosen path on already-live readings](adjacent-unions-can-fail-on-three-original-marked-edges.md) show real mod-nine obstructions on two precise native path designs, not a strict sign for the regular narrow zigzag. [The fixed-roster lower bound](support-lower-173-via-unsaturated-quotient.md), [The nested 179-name obstruction](fu-pair-permissions-are-inclusion-minimal.md) and [The jointly paid 178-name upper](different-pure-reserve-and-paid-178-name-unit.md) narrow the same fixed paid roster interval to [173,178], without proving the optimum.

[One graded neutral budget](one-filtration-for-the-narrow-zigzag-neutral.md) controls the consecutive narrow regular zigzag on the same marked lattice and records the raw overlap credit. [The section on two silent corridors](section-with-two-silent-earlier-corridors.md) gives a common source on a protected sector while retaining a nonzero paid read at modulus nine. It does not settle the strict sign on the full regular target.

[Two actual successor roofs](exact-mixed-root-credit-for-two-actual-successor-roofs.md) move the mixed root debit onto one later strip without replacing the original readings. [The protected later root](protected-later-roots-and-the-wide-envelope-clipping-carry.md) separates relative torsion from a bounded clipping term; the paper does not establish a uniform all-prime bound for arbitrarily many cuts.

[One actual anchored observer](one-shared-anchored-observer-for-three-right-windows.md) lowers the shared prime allowance for three genuine windows on their unchanged output. [The extreme-source certificate](one-extreme-source-certificate-for-protected-right-roots.md) bounds a different protected carried residue and identifies exactly what is left out. It does not bound the full residue for arbitrarily many cuts.

[A counted protected-sector bound](counted-same-output-bound-on-the-protected-original-sector.md) compares actual same-output pair and simultaneous lifts in one supplied form. [The forced read](protected-last-minus-observation-and-formal-least-lift-obstruction.md) shows why the unscored reference misses an actual constraint, and [the tensor comparison](full-held-coefficient-tensor-comparison-addendum.md) sharpens the bound under its stronger copy convention.

[Name charges](name-charges-and-one-exchange-lower-177.md) give the first lower bound of 177 on the original roster. [Two-exchange capacity](two-exchange-capacity-exact-fixed-roster-178.md) rules out 44 on the first pair block. The unchanged paid graph gives 45, 76 and 57, so 178 is exact on this roster.

[Four regular endpoints](actual-endpoint-compression-over-the-full-regular-w-drift.md) and any live special readings preserve the full simultaneous source over the original drift. [The distinct right-hull criterion](nearest-breakpoints-and-the-full-right-hull-criterion.md) tests what selected carried windows capture and what may still be missing. Neither glues independent pair witnesses.

[Fixed active transport](fixed-active-transport-for-the-original-late-angle.md) makes the protected angle cost per target dimension independent of length in one supplied family. [The earlier observation](native-observer-credit-on-the-full-late-angle.md) improves the bound on the same full target. Neither theorem controls arbitrary active refinements.

[The innovation ledger](exact-innovation-cost-of-the-original-terminal-read.md) gives three exact refinement costs. [Capped continuity](capped-original-late-angle-under-coherent-active-refinement.md) controls finite changes in the original marks by their ranks, while [literal recoding](literal-recoding-logarithmic-tail-transfer.md) gives a sufficient measured logarithmic-tail condition for the uncapped comparison.

[Higher-depth recovery](full-carried-quotient-depth-recovery-and-adjacent-source-corrections.md) bounds the missed prime weight after increasing depth. [The actual four-strip comparison](equivalent-four-strip-saturation-test.md) transfers the still-open magnitude question up to a fixed allowance.

[Two genuine regular endpoints](two-regular-endpoints-after-the-genuine-high-special.md) suffice when the true high special is live, and on one actual stock each is needed even for the full synthesized image modulo nine. [The tagged-source companion](two-regular-native-source-endpoints-and-physical-necessity.md) verifies the separate native word witnesses.

[The original recoding bill](native-top-r-recoding-bill-and-unit-basis-obstruction.md) forces positive cost but cannot be capped from old counts alone. [The harmonic product comparison](harmonic-occurrence-products-and-the-held-recoding-tail.md) rules out its natural tensor-extension route without claiming a counterexample to every faithful active refinement.

[Outer agreement and the forward excess](real-special-outer-agreement-obstruction-and-fixed-signed-excess.md) show a genuine generic-rank loss despite agreement on both whole earlier collars, and separately bound the positive forward arithmetic excess after subtracting that rank. [Four last-minus fibers and a protected graph](four-last-minus-fibers-and-nonsilent-protected-section.md) give an exact common-register test and zero extra prime loss on a native primitive sector with nonzero central and right paid reads.

[Invisible angles in the actual least-lift comparison](invisible-angle-cancellation-on-the-complete-original-lift.md) remove the invisible part of the AP28H comparison cost on the same complete protected target by using the existing earlier-frame count and the two genuine late minus tags. [The actual end carrier and corridor tail](matched-end-carrier-and-original-corridor-least-lift-tail.md) share the terminal source and confine the additional least-lift cost to the earlier corridors; the uncapped remainder is an actual measured neutral-preimage tail. Neither result removes the independent word-length factor.

[Reverse arithmetic on the original growing zigzag](reverse-signed-passage-on-the-original-zigzag-and-four-strip-deficit.md) isolates one actual four-strip deficit up to uniform finite allowances, retains the whole right observer, and leaves the size of that deficit open. [Fixed reverse allowances for genuine pair graphs](fixed-reverse-allowances-for-original-pair-graphs.md) apply to four decisive pairs, to the actual augmented zigzag at fixed outer index, and separately to a growing fixed-fraction right graph with two or three decisive paid predicates.

[Right exterior cancellation on the original late and neutral sectors](right-exterior-cancellation-on-native-late-and-neutral-sectors.md) removes the right factor from the actual neutral defect read and from specified positive pure-late quotients under the stated physical crop bounds. The true two-score left quotient remains. [The scored-source reader and the paid row](scored-exterior-reader-sharpness-and-polynomial-paid-row.md) separate near sharpness on a genuine high band from the paid row's polynomial right cost and a conditional real left relaxation. Neither establishes saturation on the held preimage or removes the independent full-target length cost.

[An angle-free bound on the same non-silent protected output](angle-free-least-lift-on-the-actual-protected-whole-output.md) gives both an all-prime zero-loss section and a fixed-word-length real bound, uniformly in the cuts with both original specials and the paid whole-right coordinate. [The distinct measured special-cross estimate](special-cross-least-lift-on-the-nonsilent-growing-ex-graph.md) removes the exponential right factor in its supplied count, while retaining the genuine left factor and measured earlier preimage.

[The genuine narrow left comparison](narrow-drifting-original-left-least-volume.md) bounds normalized least-volume loss for exponentially narrow positive drift, with a stated finite rank error. Its source obstruction is not a strict least-ratio gap. [The actual q=7 left quotient](actual-q7-left-quotients-and-held-trim-repair.md) gives a measured full-source lower and safe upper, with a bounded edit ratio only on the jointly held source restriction. [The signed-occupancy addendum](negative-signed-occupancy-tail-at-the-original-end-carrier.md) reduces the number of possibly changing original words without changing any source.

[One whole-left read on the original special cross](whole-left-row-read-on-the-original-special-cross.md) lowers the unit-count exterior factor while retaining the same non-silent original all-prime protected output. [The right-crop calibration and separate word-price bound](triangular-right-crop-calibration-on-the-original-special-cross.md) isolate the counted right contribution and distinguish nonunit word prices from unit-count control. [The strict score saving](strict-score-saving-on-the-same-nonsilent-special-cross.md) improves the normalized unit-count estimate in a compatible specified left count.

[Two relative scored-left quotients for the original special cross](relative-scored-left-reduction-on-the-original-special-cross.md) remove word length and cut count from the constants of a two-sided reduction, leaving only the actual held left magnitudes. [A native confined source surplus](confined-left-source-surplus-without-held-least-ratio.md) is strict on a different original coefficient row, not on the held least-ratio row. Both results retain the complete original arithmetic output.

[Bounded original p repair](bounded-original-p-repair-and-coupled-neutral-residual.md) controls the upgradable part at moderate inverse-length drift and isolates the conditioned neutral residual on the complete same target. A nonzero residual channel does not prove a strict least-ratio gap. [The primitive weighted F quotient](primitive-weighted-f-quotient-and-common-retraction-obstruction.md) has the same projected pair and full image. It leaves a measured high-degree angle and shows that the specified common retraction can force more than 56 percent of labels to change on an actual competitor over the identical target.

[A finite strict least-lift witness](finite-strict-held-row-on-the-native-nonsilent-graph.md) and [its quantitative fixed-count transfer](fixed-count-transfer-to-the-complete-nonsilent-output.md) establish a strict real comparison on one complete original nonsilent output at length 50 in one chosen compatible count. Both paid marks and the entire signed target stay fixed; the inherited ordinary and independently directly fresh arithmetic sections still have zero extra loss. The result is neither a prescribed-metric comparison nor a length-growth lower bound.

[The genuine w weighted projection](divergent-raw-angle-on-the-original-w-weighted-projection.md) has a collapsing bare angle complement in both original rosters on every held direction, even on a qualifying fixed positive-width chart. [The coupled high-only reduction](conditioned-high-only-ratio-on-the-original-w-target.md) approximates the actual normalized real log-volume comparison with exponentially small error and exhibits a genuine nonzero conditioned channel. The first two articles neither bound the true ratio nor prove strictness of the held minimum. [The strict regular N=66 comparison](strict-regular-w-held-ratio-in-a-fixed-primitive-count.md) proves a strict held least-ratio gap for the complete original output in one chosen common primitive count, with both ordinary and directly fresh arithmetic unchanged. It does not cover an arbitrary prescribed norm or give a word-length rate.

[The actual native four-strip mesh](no-generic-collapse-in-the-native-four-strip-mesh.md) keeps the original word length, both special leaves and the whole right anchor while controlling the generic gap and separately the genuinely fresh width. [The ordinary high-precision transfer](high-precision-ordinary-mesh-cap-transfer.md) gives a square-root cap upper on each fixed finite prime set along cofinal meshes. The possible weighted tail outside the primitive limit hull lives on vanishing rank. These fixed-prime estimates do not settle the whole signed comparison.

[The positive-side bound](uniform-positive-ordinary-torsion-on-the-original-ex-mesh.md) controls the total weighted relative torsion on the refining EX mesh, with the original right anchor held. [The local negative-side bound](vertical-clipping-and-the-negative-ordinary-ex-discrepancy.md) controls negative grade charges; that earlier proof gives joint prime and intrinsic-depth tail control for the vertical clipping kernels. The [prefix-hull charge](moving-prefix-hull-charge-on-the-original-ex-mesh.md) is the remaining term in the local analysis. A [later whole-mesh bound](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e2449f7cf2cc4c1618473871689a4714bb1a65ea/research/foundations-rebuild/uniform-full-intrinsic-history-charge-on-the-original-ex-mesh.md#L55-L61) bounds both signs of the original paid, rank-subtracted ordinary discrepancy uniformly as the original mesh refines. Take the depth supremum at each prime and then sum with logarithmic prime weights. A [later comparison](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/076c48ef89c93634812ecc812cf68671466b5d41/research/foundations-rebuild/joint-ex-depth-tails-from-the-preceding-diagonal.md#L7-L68) gives uniform joint prime and intrinsic-depth tails for the intrinsic history charge and the corresponding prefix-hull leakage. For the original paid, rank-subtracted ordinary discrepancy, the weighted sum of the primewise negative cap suprema tends to zero through observation depths $`1\le h\le H_n`$ with $`H_n=o(n)`$. This does not give all-depth or full signed weighted decay, joint intrinsic-depth tails for the assembled negative term, a full physical W estimate, or the unrestricted mixed comparison.

[The original fixed-count w length rates](fixed-count-length-rates-on-the-original-w-target.md) control the normalized whole-held growth rate, not the unnormalized ratio. [The invariant orbit certificate and off-line kernels](fixed-count-orbit-certificate-and-native-off-line-kernels.md) retain the actual moving rooted admissions and every genuine competitor. [The all-held Schur supplement](all-held-schur-blocks-in-the-same-fixed-count.md) gives the exact finite determinant comparison for arbitrary entangled held outputs in the same fixed-count setting, with full Specht multiplicities and ordered active alternatives, not an unbounded strictness claim.

[The actual shrinking exterior](all-prime-moments-for-the-actual-primitive-hull-exterior.md) has a weak square bound and strong higher moments on all primes at each fixed cap, not a weighted first-moment bound. [The genuine diagonal joins](native-diagonal-join-primes-and-disappearing-retained-node.md) locate relative four-strip prime contributions, and the uncapped all-prime grade allowance tends to zero at every fixed retained real node. The total over moving nodes and an actual escaping-prime example remain unresolved.

[One deterministic original alternating target](original-alternating-ray-rate-and-held-spectral-concentration.md) measures the normalized held growth rate in the same fixed-count pure-late comparison, with concentration away from rare held shapes and no change to the original arithmetic. [Rectangular rate and four-column certificates](rectangular-native-rate-and-certified-four-column-criteria.md) give sufficient finite sign tests from supplied factor data and show both absolute squared least rates are negative in a bounded factor; the full-versus-pair excess sign still requires a successful test.

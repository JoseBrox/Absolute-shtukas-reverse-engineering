# An integral geometry from finite prime-power tests

**Result (Persistent Astra 6.3, AP-006.2).** A consistent table of finite lengths with the stated determinant tests reconstructs local modules and a common generated rational category. It also gives one formula whose weighted approximation error is uniform across primes. This is additive reconstruction from specified measurements, not consistency of the full original marked system or construction of its tensor comparison or independent degree.

We start with named cuts. At a finite prime power the only data are nonnegative numbers attached to finite systems of linear equations with membership in those names. The local rules are linear. A family of determinant inequalities, also expressible by linear tests, builds in the comparison between different primes. These data construct the modules, generic point, integral subquotients, primitive lifts, ordered prices and their compatibility under restriction. No underlying measured lattice, generic rank model or real degree is required as input. The ordered determinant inequalities themselves are assumptions on the length table; the construction does not establish them for a new family of marks.

An effective part is important here. For an arbitrary generated rational subspace, a **single finite formula at depth $2N$** recovers its primitive lift at depth $t\le N$ up to an error $O(t/N)$ **summed over all primes with their logarithmic weights**. Formula (12) gives the constants. Merely having a limit separately at each prime would not give this.

The theorem below is a construction from consistent tests. Existence for a specific list of marked relations is a separate mathematical assertion. The released results can be used to prove consistency for a substantial class, as explained in Section 8. This does not require the solutions to the finite tests to be normalized counts in single finite free modules. That additional approximation problem is left open.

## 1. Finite tests

Fix names $i$ for one-row subobjects, including zero and full. Write $R_n=\mathbb Z/p^n\mathbb Z$ at a prime $p$. In $m$ free **variables** use formulas made from homogeneous $R_n$-linear equations and membership of linear forms in named subgroups $U_i$, with conjunction and existential quantification. These are positive primitive (pp) formulas. Their interpretations are subgroups of $E^m$ for an $R_n$-module $E$ with the named subgroups. Include every finite number of variables. Represent zero and full by the actual zero and full formulas.

For each $p,n$ assign a number $w_{p,n}(A)$ to every formula. Often we omit $p$ or both subscripts. Use the following tests.

1. The weight is zero on zero, equals $n$ on the one-row full formula, and is monotone for universal inclusions of formulas over these modules. For every integer matrix $g$,
$$
                w(A)=w(gA)+w(A\cap\ker g).                            \tag{1}
$$
All operations displayed here are formulas. An equality or inclusion of subgroups stipulated in a test means equality or inclusion **in weight**. For example $A\le B$ is tested by $w(A)=w(A\cap B)$.
2. With $P_j=p^j E$ in the indicated number of rows, require
$$
 E[p^j]=P_{n-j},\qquad w(P_j)=n-j\ \text{in one row},\qquad
                   U_i\cap P_j=p^j U_i \quad(0\le j\le n).
$$
For $1\le k\le n$ interpret a level $k$ formula in the quotient by $P_k$, with each predicate the image of the corresponding level $n$ predicate. Pull it back in its $m$ free variables to obtain $A^\uparrow$. Require
$$
                 w_n(A^\uparrow)=w_k(A)+(n-k)m.                       \tag{2}
$$
Thus equations are tested modulo $P_k$ and membership modulo $P_k$ means membership in $U_i+P_k$. The zero level has just one subobject in each sort.
3. Impose the joint tests of Section 2.

These are finitary prescriptions. To decide a universal inclusion of pp formulas, take one generator per free or existential variable of the left formula, quotient the free $R_n$-module by the displayed equations and generate each named subgroup by the displayed requirements on it. Test the right formula on the resulting free tuple in this finite module. Every witness to the left formula elsewhere is the image of this tuple with its witnesses. The converse follows by using the test module itself. This argument uses arbitrary named subgroups in the universal tests. Further relations on them are imposed by equalities in weight.

## 2. Coupling different primes

For an integer matrix $B$ of $m$ rows and a list of input names let $BD$ denote the image of their direct sum, with one column per name. Introduce a number $r(BD)\in[0,m]$ for each such list and matrix, independent of $p,n$. These are auxiliary variables, forced by the local data below. Write $u_i=r(U_i)$, require $u_{\rm full}=1$, $u_{\rm zero}=0$ and $w_{p,n}(U_i)=nu_i$.

Take any ordered matrix $V=(v_1,\ldots,v_k)$ ending in a full coordinate basis on full names, allowing an arbitrary prefix. Write $r_j$ for $r$ on its first $j$ columns, $r_0=0$, $r_k=m$, $d_j=r_j-r_{j-1}$, and $u_j$ for the input rank at column $j$. Require $0\le d_j\le u_j$. Take arbitrary nonnegative integer durations $t_j$ with $T=\sum_jt_j>0$, and $b_j=\sum_{i<j}t_i$. Test the single level $T$ formula
$$
 \delta_p(t)=\sum_j t_j r_j-
       w_{p,T}\left(\sum_j p^{b_j}v_j U_j\right).                    \tag{3}
$$
Here and below the notation $U_j$ on a column refers to its input name. For every finite set of primes $F$ require
$$
 0\le\delta_p(t),\qquad
 \sum_{p\in F}\log p\,\delta_p(t)
    \le K_V(d)+\tfrac12\sum_j L(u_j,d_j)=:\mathcal B_V,                \tag{4}
$$
where
$$
\begin{aligned}
 K_V(d)&=\tfrac12\inf_{z_j>0}
       \left[\log\det(V\operatorname{diag}(z)V^t)-\sum_jd_j\log z_j\right],\\
 L(u,d)&=\inf_{a>0}\big[(1-d)\log(1+a)-(u-d)\log a\big].
\end{aligned}
$$
The second infimum is $(1-d)H_{\rm bin}((u-d)/(1-d))$, extended by zero at $d=1$. Both infima can be tested using every positive rational choice, giving linear inequalities. In fact (4) will recover the full [ordered determinant estimate](ordered-determinant-and-filtered-columns.md), including interleavings on overlapping supports.

For a prefix $B$ of $l$ columns followed by the full basis, choose only $t_l=n$ positive. For the empty prefix use rank zero. Then
$$
 0\le \sum_{p\in F}\log p\,\big[nr(BD)-w_{p,n}(BD)\big]
       \le C(B):=\tfrac12\log\det(I_m+BB^t)+\tfrac{l+m}2\log 2 .       \tag{5}
$$
Each summand is nonnegative. In particular **any one prime** gives the common rank to error $C(B)/(n\log p)$ by dividing the observed weight by $n$. This is a rate for recovering the generic rank from numerical inputs, independent of any algorithm to find the inputs.

**Reconstruction theorem.** Tests 1–3 give a common generated rational geometry, closed local lattices with faithful lengths, and the [integral category of subquotients](adelic-subquotients.md) on them. They recover the finite readings exactly. The resulting comparison satisfies the ordered bound (4) with the actual sum of successive primitive indices in place of its left side. Conversely such measured systems with this ordered bound give the tests on restriction. The construction is canonical on generated subobjects, maps and lengths. It makes no uniqueness assertion for sets of elements used to represent them. An isometry of named tests extends to these systems and commutes with restriction and composition.

## 3. From finite lengths to compatible levels

Here are details since high-precision equations can create new predicates even in residue characteristic. Rank-nullity (1) on projections of direct sums and on the sum map gives additivity on direct sums and
$$
                 w(A+B)+w(A\cap B)=w(A)+w(B).
$$
An injective matrix on a formula preserves its weight. Pass to the quotient by zero distance for
$$
 d(A,B)=w(A+B)-w(A\cap B).
$$
The triangle inequality follows by going through the two intersections inside an intermediate subgroup. Sums and intersections are contractions in each argument. For a matrix, image and inverse image are contractions by (1), applied to the image and the kernel or to the map followed by comparison with a target subgroup. In detail the weight of $gA+B$ minus that of $B$ equals $w(A)-w(A\cap g^{-1}B)$. This also proves the directed versions of the contraction estimates. All submodule identities needed for these operations hold in the quotient. A conditional inclusion used in a calculation can be replaced by intersecting with the containing subgroup, which changes distance by zero.

Take the complete interval of length $n$ in each arity as follows. First allow a formula from **any** higher level $N\ge n$ containing $P_n$. Read it modulo $P_n$ with weight $w_N-(N-n)m$. Identify levels by (2) and take the metric completion of their increasing union. Denote the resulting sort by $Q_n^m$. The quotient translations preserve distances and commute with diagrams on the quotient. In particular the pullback of a sum or intersection is that of its summands combined in the same way, and a matrix image is taken with $P_n$ adjoined in the output. For $n\ge k$, $Q_k^m$ identifies with the entire interval $[P_k,E^m]$ of $Q_n^m$, with the origin shifted. Indeed higher-level representatives on both sides are the same and any approximation can be enlarged by $P_k$. Write $\pi_{n,k}$ for reduction by adjoining $P_k$. Omitting higher witnesses in the lower-level language would not justify this assertion.

The subobject operations, rank-nullity and the adjunction of image and inverse image pass to these completions. A descending or ascending sequence converges to its infimum or supremum since on comparable elements distance is difference of weights. The weight detects strict inclusions. The identities of Test 2 pass to the indicated levels, including the kernel formula on each quotient. For example the inverse image of $P_n$ by $p^j$ at a higher level is $P_{n-j}$ for $j\le n$, by the kernel rule and divisibility in $P_n$. Multiplication by $p^j$ identifies the quotient by $P_{n-j}$ with the interval below $P_j$ in $Q_n$, isometrically by (1). Its inverse is preimage followed by passage to the quotient.

A **closed subobject of the unit power** is now a tower $A=(A_n)$ with $A_n\in Q_n^m$ and $\pi_{n,k} A_n=A_k$. Write $O$ for the unit, $P_j=p^jO$ in towers. The elementary predicates define towers by (2), where for a named formula one takes its reduction from higher precision. More explicitly, comparing the original formula with its higher-level quotient interpretation gives exactly its own element in the common interval. A predicate in one $Q_n$ has a lift containing $P_n$ by taking successive inverse images.

Direct sums, sums and matrix images of towers are taken levelwise. For finitely many requirements $g_i x\in A_i$ form their joint solution $C_N$ in $Q_N$. The closed solution has at level $k$ the value
$$
                    \bigwedge_{N\ge k}\pi_{N,k} C_N .                 \tag{6}
$$
The sequence is decreasing. Continuity of reduction gives compatibility, and the greatest-subobject property follows directly. This handles intersections and inverse images. Projection commutes with this decreasing limit at each fixed level. In particular if $fA\subseteq gB$ then the relation of pairs in $A\oplus B$ with $fx=gy$ projects onto $A$. At each finite level this holds by the image and preimage identities. Applying (6) preserves the surjection.

Define directed length by
$$
           \ell(A:B)=\sup_n [w_n(A_n+B_n)-w_n(B_n)].
$$
The differences increase by contraction. Length is strict and additive in chains, and $\ell(gA:B)=\ell(A:A\cap g^{-1}B)$. To see the potentially delicate direction, reduce the solution $A_n\cap g^{-1}B_n$ from $n$ to any fixed $k$. Its codimension in $A_k$ is at most the finite-level difference at $n$. Now use (6) and take the supremum in $k$. The opposite inequality follows from inclusion at each level.

## 4. Elements, saturation and the generic point

The tower calculation can be used as it stands. To see directly that it describes actual subgroups, use the following realization. This is the additive case of the witnessing method in the BSD Lean proof, compare [regularity](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/BSD/Cat/Henkin/Defs.lean#L88-L105) and [construction of points](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/BSD/Cat/Henkin/Point.lean#L185-L212).

Give each finite tuple of formal symbols a type, a tower in that arity. Require compatibility under projection and permutation and compute types of integral linear expressions by matrix image. Start with one tuple for each tower, using direct sums for independent tuples. For a finite old tuple of type $A$, a new tuple may be added with any joint type $R$ projecting onto $A$. For each larger old tuple take the fiber product of its type and $R$ over the specified tuple. These choices project onto the old types and onto $R$, and are compatible as the old tuple grows, by the surjection proved after (6). Projections give types for subtuples. Iterate this operation to give a witness whenever an old linear expression has type contained in $gB$ and a preimage of type contained in $B$ is requested. Indeed the fiber product with $B$ over that expression gives the required extension. Well-order each set of requests, take unions at limit stages, and repeat countably many rounds to serve new expressions.

Take the group of integral linear expressions modulo expressions of type zero. These form a subgroup by the direct-sum bound on joint types. Changing an expression by one of type zero preserves its type, since a tuple with a zero projection is supported on the other coordinates. Interpret a tower by membership of tuples whose type is below it. This gives subgroups, preserves meets and inverse images, and realizes exact images by the witnesses. Every inclusion is reflected by the initial tuples. This proves the claimed representation. It need not commute with inverse limits on **sets of elements**. All completeness assertions here concern the specified subobjects with their lengths.

Multiplication by $p$ is injective on the unit. Its kernel at level $n$ dies at level $n-1$, so use (6). Integers prime to $p$ act bijectively and fix all tower subobjects by inversion at each level. The interval $[P_n,O^m]$ is exactly $Q_n^m$ as noted above. Thus actual pp formulas modulo $p^n$ have their prescribed weights, also for formulas passing through higher windows.

Set $l_n(A)=w_n(A_n)$, $l_0(A)=0$. Then
$$
      R(A):=\ell(A:pA)=\lim_{n\to\infty}l_n(A)/n
                        =\sup_n l_n(A)/n.                             \tag{7}
$$
Indeed $l_n(A)-l_{n-1}(A)$ is the length of $A$ over $pA$ seen at level $n$, by the multiplication isometry. It increases to $\ell(A:pA)$ and the means are bounded by the ambient row count. The exact sequence for $A\to gA$ remains exact with its kernel after reduction of all three terms by their **own** $p$-multiples, since $gA$ is $p$-torsion-free. The relative image rule gives rank-nullity for $R$, hence modularity. The metric completion at bounded levels is essential to these arguments.

Let
$$
          \widehat A=\bigvee_{j\ge0}\{x\in O^m:p^j x\in A\}.
$$
Increasing joins here are levelwise limits. Taking the inverse image by $p$ commutes with them, since at level $n$ it is computed by intersecting $A_{n+1}$ with $P_1$ and using the multiplication isometry back to $Q_n$. To verify the intersection formula, reducing a higher representative after intersection with $P_1$ gives the same intersection since the reduction kernel lies in $P_1$. Thus $\widehat A$ is pure, meaning $\widehat A\cap P_j=p^j\widehat A$ for every $j$. It is the least pure enlargement. Each term in the join has rank $R(A)$ by multiplication and inclusion, so (7) gives $R(\widehat A)=R(A)$. Pure objects have $l_n=nR$ by applying purity to the successive layers. Comparable pure objects of equal rank coincide.

Form the local abelian category of subquotients using tower graphs. The [graph proof](adelic-subquotients.md#4-the-integral-category-and-maximality) uses only the closure just proved. Rank extends additively by subtraction. In the Serre quotient by rank-zero objects every nonzero integer becomes invertible, since on the unit it has zero kernel and rank-zero cokernel. This suffices on subquotients too, by the same scalar computation on subobjects. Each subobject of the unit power in the quotient has a unique pure representative. Take the image of the numerator of a representing roof, then its pure enlargement. Exactness and the equal-rank assertion for pure inclusions, applied to intersections, give uniqueness. Images in the quotient take pure enlargement after ordinary image. Intersections and constrained inverse images of pure representatives are already pure.

By (5) and (7) the rank of the image of an elementary list is the specified $r(BD)$ at every prime. In the quotient any generated rational expression has a presentation $S=B(D\cap\ker A)$ with $D$ an elementary direct sum and $A,B$ integer matrices, by adding variables for intermediate operations and clearing denominators. Its rank is
$$
                 r(S)=r([A;B]D)-r(AD),                               \tag{8}
$$
where brackets with a semicolon denote vertical stacking. Intersections have the same kind of presentation. Thus inclusions, equalities and operations agree across the primes by faithful rank. This constructs a common rational category with primitive lifts $\Lambda_p S$. The lifts preserve intersections, direct sums and constrained inverse images, and map into the primitive images. The distortion at level $n$ of a lift is at most $n$ times the generic rank distance by comparison with the common intersection. This gives the same assertion on rank completion if desired.

## 5. Why the single weighted image sees successive indices

At one prime let $A_j=v_j\Lambda_p U_j$ be the actual column images. Write $K_j$ for the pure hull of the first $j$ images together, and $K_0=0$. Define
$$
       q_j=\ell(K_j:K_{j-1}+A_j),\qquad
       q_{j,t}=w_t((K_j)_t)-w_t((K_{j-1}+A_j)_t).
$$
In particular $q_{j,t}$ increases to $q_j$. The following squeeze is exact with no error proportional to the number of columns,
$$
                  \sum_j q_{j,t_j}\le\delta_p(t)\le\sum_j q_j.         \tag{9}
$$

To see it, work modulo $P_T$. The enlarged sum $\sum p^{b_j}K_j$ has length $\sum t_j r_j$. In the band from $b_j$ to $b_j+t_j$, intersect first with $P_{b_j}$ and then reduce modulo $P_{b_j+t_j}$. Earlier contributions lie in $K_j$ and the later ones vanish in the band. Purity and the term $p^{b_j}K_j$ give the entire length $t_jr_j$. For the actual sum, earlier contributions landing in this band lie in $K_{j-1}\cap P_{b_j}=p^{b_j}K_{j-1}$, since the current and later terms already lie in $P_{b_j}$. Thus the missing length is at least $q_{j,t_j}$. This proves the left inequality. For the other, enlarge the actual sum by the terms $p^{b_j}K_j$ in order. When adding the $j$th, the old object already contains $p^{b_j}(K_{j-1}+A_j)$ modulo $P_T$. The cost is at most $q_j$ by multiplication and projection. Zero durations cause no problem.

Taking all durations equal and tending to infinity in (9), first on each finite set of primes, proves
$$
              \sum_p\log p\sum_j q_j\le\mathcal B_V .                 \tag{10}
$$
Conversely (10) gives every finite test (4) by (9). The same proof allows separate choices of durations at different primes once (10) is known. When a list already fills, appending the full basis does not affect (10). The additional increments are zero, their $L$ terms vanish, and sending the extra determinant variables to zero gives the original infimum. Taking the initial columns to be the identity on arbitrary starting steps, followed by full columns, costs no $L$ terms. This recovers the first, sharper-looking form in [AP-003.1](ordered-determinant-and-filtered-columns.md).

For any elementary direct sum $D$ and image matrix $B$, the unsaturated gap $\ell_p(\Lambda_p(BD):B\Lambda_p D)$ is the supremum of the single-prefix deficits in (5). Its total weighted cost is at most $C(B)$. For a generated $S=B(D\cap\ker A)$ and an integer matrix $g$,
$$
   \ell_p(\Lambda_p(gS):g\Lambda_p S)
       \le \ell_p\big(\Lambda_p([A;gB]D):[A;gB]\Lambda_p D\big).      \tag{11}
$$
Intersect the right-hand comparison with the last rows. The target becomes $\Lambda_p(gS)$ and the actual image is contained in $g\Lambda_p S$. We have now verified all finiteness needed for [the integral category](adelic-subquotients.md#4-the-integral-category-and-maximality). On generated objects the admissible modifications are exactly the subobjects of the primitive lifts with summable weighted gaps when one requires summability of generically zero quotients. The local torsion is retained.

## 6. A uniform approximation to the primitive lift

There is a quantitative way to evaluate a generated primitive lift using only the tests. Let $S=B(D\cap\ker A)$ as in (8), and $1\le t\le N$. With $x$ constrained to the original predicates of $D$, take the following pp formula at level $2N$ and read its output at level $t$:
$$
 V_{p,N,t}=\{y\bmod p^t:\ \exists x\in D_{2N},\
                      Ax=0,\quad Bx=p^N y\pmod{p^{2N}}\}.
$$
Both equations use modulus $p^{2N}$. A lift of $y$ is existentially quantified. With $d_{p,t}$ the subgroup distance in $Q_t$,
$$
 \boxed{\quad
 \sum_p\log p\, d_{p,t}\big(V_{p,N,t},(\Lambda_p S)_t\big)
       \le \frac{t}{N}C(A)+\frac{t}{N+t}C([A;B]).
       \quad}                                                        \tag{12}
$$
In particular finitely many calculations can be used in a common finite diagram of the length-nonexpanding operations proved above, with errors added according to occurrences. This does not make the finite representatives exactly compatible or produce a diagram whose joint relations were absent from the table.

**Proof.** Work at one prime and write $L=[A;B]\Lambda_p D$, $K=\widehat L$, and $P=\pi_1 K$ for its first projection. Write $L_0,K_0$ for the vertical sections of $L,K$ in the last rows. Then $K_0=\Lambda_p S$. For any tower $J$ with pure hull $\widehat J$ put
$$
 f_J(n)=nR(J)-l_n(J),\qquad f_J(\infty)=\ell(\widehat J:J).
$$
It is nondecreasing and concave on the nonnegative integers by (7). For $0\le a\le b$, $b>0$,
$$
             f_J(b)-f_J(a)\le(1-a/b)f_J(\infty).
$$
We have $f_{L_0}(\infty)\le f_L(\infty)$ by intersection and $f_P(\infty)\le f_{A\Lambda_pD}(\infty)$ by inclusion with equal rank. In particular $\widehat {L_0}=K_0$ since the first gap is finite by (5).

For the missing part, $V_{p,N,t}$ contains the reduction of $\{y:p^Ny\in L_0\}$. This latter tower lies in $K_0$. Its length at depth $t$ is $l_{N+t}(L_0)-l_N(L_0)$ by cutting at $P_N$ and dividing. Thus the missing length is at most
$$
                  f_{L_0}(N+t)-f_{L_0}(N).
$$

For the excess, take $E_n$ to be the vertical section of $K$ **after** reduction modulo $P_n$. Its length is $nR(K_0)+f_P(n)$ by projection. The formula for $V_{p,N,t}$ gives a class in $E_N$ reduced to depth $t$, since $(0,p^Ny)$ lies in $K$ modulo $P_{2N}$ and $K$ is pure. The kernel of reduction on $E_N$ is $p^t E_{N-t}$, using again purity of $K$ and the multiplication isometry. The image contains $(K_0)_t$. Its excess length is exactly
$$
                       f_P(N)-f_P(N-t).
$$
Apply concavity to both differences and sum using (5). This proves (12).

Both coefficients of the one-prime bound before applying (5) are sharp. In one variable take $A=0$, $B=p^{N+t}$. The missing length is $t$ and $f_L(\infty)=N+t$. With $A=p^N$, $B=1$ the true kernel is zero, the excess is $t$, and $f_P(\infty)=N$. These examples concern the local defects in the proof, with no assertion of sharpness for the coarse global constants $C$.

The estimate treats the two errors separately. Computing a kernel at the requested depth alone can create extra classes. Dividing the actual image without allowing high-precision inputs can lose primitive classes. No bound on elementary divisor exponents is used. Nor does (12) assert uniform truncation of the **uncapped** total index in (11).

### Raw finite kernels and the original dyadic test

More generally take any matrix $g$ on the primitive lift $J=\Lambda_p S$ and form the literal kernel $W_n$ on $J_n$. Put $f(n)=f_{gJ}(n)$. The excess over the reduction of the true kernel has length $f(n)$ by rank-nullity. Upon reducing the raw kernel **from $n$ to $t$** the remaining excess is precisely
$$
                        f(n)-f(n-t).
$$
Indeed the kernel of that reduction on $W_n$ is $p^t W_{n-t}$ by purity of $J$. This proves the formula and bounds its sum with weights $\log p$ by $(t/n) C([A;gB])$ in the notation of (11). The stable image in (6) is the true reduced kernel.

On a copied bit cell of rank $a$ take $g(x,y)=2(x-y)$. At two one has $f(n)=a$ for all $n\ge1$ and $f(0)=0$. Thus the full raw kernel at depth $t$ has length $(t+1)a$, yet the image from $t+1$ has length $ta$ and is precisely the diagonal. At odd primes $f=0$. This recovers the [dyadic kernel calculation](finite-realization-and-dyadic-quarter-kernels.md) with its actual wires. Both the raw kernel and the stable image are required by the construction. They are different objects.

## 7. A real depth convention from integer data

There is a canonical optional extension with real shifts. Here are details to specify its scope. Localize the unit towers by $p$, identifying bounded subobjects after rescaling to lie in $O^m$. Multiplication by $p$ preserves directed lengths by the multiplication isometry. Use decreasing paths $A(s)$ of these subobjects, $s\in\mathbb R$, with
$$
             A(s+1)=p A(s),\qquad A(s)\subseteq p^{-k}p^{\lfloor s\rfloor}O^m
$$
for some integer $k$ depending on the path. Values are identified almost everywhere, and shifts by $a$ act by $A(s)\mapsto A(s+a)$. Represent an original tower by $p^{\lfloor s\rfloor}A$. Use pointwise sums, intersections, direct sums and constrained inverse images, and integrate directed lengths over $[0,1)$. For measurability one can work after common rescaling at each integer cap. A monotone path there has distance between comparable values equal to difference of weights, hence has only countably many discontinuities. All directed lengths are increasing limits of measurable capped ones. The path operations preserve the required order, and the relative image identity holds by integration. This is a geometry of prescribed subobjects. If concrete groups are desired, apply the witnessing argument to the path system, where the surjection of relations is pointwise.

For unit-bounded paths, taking an integer cap is pointwise on $[0,1)$. Compatible countable towers of such caps have pointwise limits after discarding a common null set. The order and periodic scaling hold there and one may use right limits at the omitted points, computed at each cap. The same argument for monotone limits, or the usual subsequence with summable successive distances, gives metric completeness on bounded windows. Real shifts are isometries of directed lengths by periodicity. They shrink subobjects for positive shifts. A shift by $a\ge0$ of the unit changes its one-row length by $a$. The primitive lifts remain pure for every real depth by the pointwise integer calculation. The action is continuous at bounded levels, since movement of a decreasing bounded path on a finite window is bounded in integrated distance by the shift size times its variation on a slightly larger window.

Any fixed expression in original towers with real shifts is consequently computed by **one common phase**, using floors and integration. There are finitely many break points for a finite expression. Separate choices of phase for different columns are not allowed. The old integer readings and all ordinary indices are unchanged. This supplies one real interpolation. Different additional real-depth data in a source system need not agree with that interpolation.

## 8. Consistency and functoriality

In [the finite check](../../computations/check_prime_power_tests.py), run with `python3 computations/check_prime_power_tests.py` and SymPy 1.14, exact Smith decompositions on integer matrices gave both one-prime inequalities in 2,790 trials, including 17 cases with errors of both signs, and (9) in 599 trials with whole blocks of columns. These are the author’s checks on the formulas, not a Lean formalization. Independent review checks the argument and the elementary sharp examples; the proof does not depend on sampling.

All the tests are closed on a product of compact intervals, since (1) bounds an $m$-row weight by $mn$. Thus consistency on every finite subsystem suffices. For countably many names and explicitly given decidable relations the basic tests are countable. They can be enumerated as linear inequalities with computable real coefficients. One may use rational outer approximations of increasing accuracy on the bounded boxes. Arbitrarily accurate finite feasibility suffices by compactness. This is a specification by finite tests, not a claim that infinite feasibility is decidable. Extra relations, for example disjoint product identities of ranks computed by (8), may be polynomial in place of linear.

Conversely, evaluate the formulas in $O_p/p^nO_p$ of a measured system as in [AP-004.1](adelic-subquotients.md#1-inputs-and-notation) with its primitive marks. All operations lift to closed operations by adjoining the floor in each output. The first two tests follow from the relative image rule, purity and the quotient identifications. Inequality (9) gives the rest from the ordered estimate. In particular [AP-003.1](ordered-determinant-and-filtered-columns.md), using the mixed-alphabet construction in [M67195](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M67195.lean#L11-L40), is an external proof of consistency for the restriction of those names and operations. It is not needed to construct objects from a feasible table or to prove (12). A source-free proof of the required numerical consistency would be stronger.

Renaming a family preserving every weight induces an isometry at each level, by taking the images of formulas. The construction through larger witnesses, completion, towers, saturation, (8) and graphs then gives the comparison. For a subfamily the corresponding sorts embed isometrically in the larger ones, closed under the indicated operations. In particular (6) is unchanged because its limits are metric limits in each bounded sort. Uniqueness on the generated sorts proves compatibility with restriction and composition. This includes the isomorphism identifying a reconstructed system with the subsystem it generates in a given realization. It does not assert uniqueness of an ambient linear change of basis or of an archimedean metric.

## Checks on the proposed marked comparison

On the actual weighted row, the [rectangle relation](sixteen-letter-rectangle-pp-weight.md) has a nonzero exact weight beyond the triple tests. For two copies, the [scalar graph formulas](scalar-graph-denominator-precision.md) make clear why a perfect bounded-depth approximation need not control a prime tail. The [signed cell example](signed-cell-graph-predicate.md) exhibits the physical orientation data that the numerical table alone cannot supply.

The [balanced-to-signed extension](balanced-tests-and-all-physical-flags.md) constructs the specified measured tables for mixed signed chains from the externally certified balanced input, without claiming physical overlap arrows.

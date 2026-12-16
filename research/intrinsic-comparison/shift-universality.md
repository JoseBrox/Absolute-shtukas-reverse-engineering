# CP120-U. Finite primary support, primitive expressions and Frobenius

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-120-all-primes-and-new-flags.md) · [Flags](shift-flags.md) · [Prices](shift-prices.md) · [Products](shift-products.md)

## 1. Universality statement

Suppose a packet has integral flags as in [CP120-V](shift-prices.md) and satisfies [CP120-S (4)](shift-flags.md) on every fixed scalar array over the rationals and all prime fields. For example take the shift construction. Use a fixed finite list of cuts, and form expressions by external sums, sums, intersections, rational scalar images and inverse images. Always use primitive lattices of rational results.

**Theorem.** For every fixed such calculation, ranks and the normalized truncated costs of the maps and successive indices of [CP111-D §1](column-degree.md) have limits determined by the scalar data, the colors and the cut masses alone. The total price is supported on a **finite set of primes** and stops growing after **finite depth**, uniformly in all cut masses for a fixed finite expression and fixed matrices. Equivalently a single fixed modulus realizes the whole limiting price simultaneously on this family. This assertion is about the limit at fixed precision, followed by the supremum. It does not bound the full orders or final elementary divisors at finite stages.

In particular different realizations satisfying the rank hypothesis give isometric identifications of their generated rank classes on the named language, preserving all these arithmetic quantities. For each of these maps the infinite-depth kernel reading therefore equals the rational kernel reading at **every** prime, since the finite excess length divided by depth tends to zero. We prove it directly, then apply it to several operations on the shift matrices.

## 2. A finite bound for presentations

First consider an integer scalar matrix $C$ whose input copies each carry a single named cut, full copies allowed. Write $T_C$ for the torsion of its cokernel on these inputs. Supply full emergency coordinate columns in the output, taking the resulting matrix as $B$ in CP120-V. Give each active input reward $h$ and the remaining inputs and emergency columns reward zero. Then at each prime
$$
      f_{p,h}(u)=\lim b^{-1}\log_p|T_C/p^h T_C|=h R(u)-\Delta_p(z),        \tag{1}
$$
where $u$ is the list of masses and $R$ the normalized rational image rank. Indeed the generated local lattice is the standard target plus $p^{-h}$ times the image, so Smith form proves the equality already at finite stages with the corresponding ranks. The same counts describe the geometric maximum with zero reward for the emergency columns. Formula (1) is continuous in the masses at fixed $h$ by the word rank bound, or by changing a nested input by its dimension difference. It has a limit by CP120-S and CP120-V.

Taking the same greedy path through the high inputs first for every prime and depth, CP120-V (1) gives a constant $C_B<\infty$ independent of $u$ such that
$$
                     \sum_p\log p\ \sup_h f_{p,h}(u)\le C_B.               \tag{2}
$$
One may use the sum over output rows of the log Euclidean norms of the rows of $B$, by dropping the entropy subtraction and dropping the column constraints in $C_2$. In particular the left side needs no summability hypothesis.

**Rational grids.** When all $u$ have common denominator $N$, both $R$ and $\Delta_p$ in (1) belong to $N^{-1}\mathbf Z$, by the subspace formula and [CP120-V (2)](shift-prices.md). The successive increments of $f_{p,h}$ starting at zero are nonnegative and nonincreasing by Smith form. Any positive increment costs at least $1/N$. Hence a contributing prime satisfies $\log p\le NC_B$, and no layer beyond $NC_B/\log p$ contributes at that prime.

**Uniformity for arbitrary real cuts.** Subdivide the mass cube into finitely many closed rational polytopes on which the within-color orders are fixed and $R$ is affine. Indeed the objective for a fixed subspace depends only on finitely many intersection dimensions, and interval lengths are affine on each order region. On such a polytope each $f_{p,h}$ is the supremum over scalar lattices of affine functions
$$
                  hR(u)-H_{p,h}(\Lambda;u) .
$$
Here $H$ is the objective from CP120-V §2. The modules of its atoms are fixed at fixed $p,h$ and only atom lengths vary. The formula first holds on rational points. It holds everywhere as follows. Every displayed affine function is bounded above by $f_{p,h}$ by continuity from rational points. At each vertex its value lies in $N^{-1}\mathbf Z$ for a common vertex denominator $N$.

In fact take **all** $h$ and lattices at once. The tuples of their values on the vertices are bounded above coordinatewise by (2). After subtracting from a common upper bound on the same grid and multiplying by $N$, they belong to $\mathbf N^s$ for $s$ vertices. There are finitely many minimal tuples and every tuple dominates a minimal one. For example every infinite sequence in $\mathbf N$ has a nondecreasing subsequence, by either a repeated value or unboundedness on every tail. Apply this one coordinate at a time to exclude an infinite antichain, and descend by the sum of coordinates. Thus finitely many affine functions dominate the family, in the sense that their pointwise maximum majorizes every member. The same argument for fixed $h$ proves the formula on real masses by continuity. Zero-length atoms on a face cause no difficulty since their coefficient is zero.

The maximum over all $h$ is therefore attained by a bounded list of depths. Monotonicity then gives uniform stabilization. A prime with zero price at all vertices has zero price throughout by the affine upper bounds. The rational-grid result at vertices leaves just finitely many primes. This is a finiteness proof for the common depth, without an explicit general real-grid stopping rule.

## 3. Recovering primitive lattices after arbitrary expressions

Every rational expression has a presentation
$$
                   S=P\ker(A:D\to E^a),                                  \tag{3}
$$
over $\mathbf Q$, where $D$ is a direct sum of elementary cuts and full copies, and $P,A$ are integral scalar arrays. Introduce a variable for each intermediate vector, equate copies when needed, clear denominators in the equations and use an explicit final variable. This includes intersections and pullbacks. The rank is the difference of the ranks for $(A,P)$ stacked and $A$. It is intrinsic by CP120-S. At a finite stage let $L_A$ be the exact integral kernel on the indicated primitive domain, and put $C=(A,P)$ stacked. The defect of $P L_A$ in $\Lambda(S)$ injects into $T_C$ by $x\mapsto(0,x)$. More generally $Q(g,S)$ is a quotient of a subgroup of $T_{(A,gP)}$ by the same argument, since the true source lattice contains $P L_A$. For $Q_v(S)$ adjoin one full variable to (3) and take the output $Px+vy$. The same subquotient assertion follows. The number of cyclic summands of order divisible by $p^l$ cannot increase under subquotients of finite abelian groups. For quotients apply the generator bound to $p^{l-1}$ times the groups, for subgroups use duality. Thus the tail result of §2 applies also to the actual charges.

To prove their **values** are intrinsic requires more. Fix $p,h$ and take $k$ at least the stabilization depths in §2 for $A,C$. For a matrix whose limit is already constant from $k$, the number of nonzero Smith entries of order greater than $k$ is $o(b)$, by the next increment of (1). In the ambient target modulo $p^h$ form the group
$$
  X=\{x\bmod p^h:\ \exists y\in D,\quad Ay=0\bmod p^{2k+h},\quad
                                  Py=p^kx\bmod p^{k+h}\}.                 \tag{4}
$$
We claim its intersection with $\Lambda(S)\bmod p^h$ has codimension in length $o(b)$ on both sides.

First require $Ay=0$ exactly. We then get precisely the reduction of $\{x\in\Lambda(S):p^kx\in P L_A\}$, since $\Lambda(S)$ is primitive. Its missing length costs at most $h$ times the number of orders above $k$ in the defect of $P L_A$, hence $o(b)$ by $C$. Conversely the possible $y$ modulo $p^{k+h}$ in (4), modulo the exact kernel there, form a group with $o(b)$ generators by Smith form for $A$. Each nonzero order at most $k$ forces its coordinate to vanish at that precision. Imposing divisibility of $Py$ by $p^k$ and mapping by $Py/p^k$ modulo $p^h$ adds at most $h$ times that generator count beyond the exact-kernel answer, by the same subquotient property. This proves the claim.

The size of (4), and of any scalar sum of images of such groups modulo $p^h$, is determined in normalized limit by §2. To see it work at one precision $2k+h$, multiplying congruences by the appropriate powers of $p$ to use that precision and allowing representatives of $x$ in full copies. Subtract the log kernel size with the output constrained to zero modulo $p^h$ from the log kernel size without that constraint. Each kernel size is determined by the domain size, rational rank and (1) for the corresponding stacked matrix. The use of $D$ modulo this precision is legitimate because every input lattice is primitive. The $o(b)$ length errors remain negligible under a fixed finite sum of scalar maps. Finally the numerator of each requested quotient is primitive and has known rank. Subtract the computed image length of the denominator. This proves the theorem, including agreement under changes of presentation. It avoids identifying reduction of an intersection with intersection of reductions.

For the bounded descriptions in [CP120-X](shift-products.md), pass to the finitely many line and plane cells in each secondary factor. Each raw matrix there expands into fixed scalar arrays on the distinguished packet, since a nested product staircase in one row uses one adapted secondary basis. The list of possible cell types is finite at a fixed bound on the number of steps. For a fixed prime the approximate integral splitting in CP120-X §2 gives the correct fixed-depth values on the actual labels, and its rational multiplicities are intrinsic. Hence the same conclusion holds on these finite descriptions with uniformly bounded numbers of steps. Passing to arbitrary rank closures preserves the comparison inequalities there, without asserting a uniform finite cutoff over unbounded descriptions.

## 4. A power operation on the actual letters

The construction [CP120-S (1)](shift-flags.md) has a commutative ring realization. With direction set $\mathcal D$ its free lattice is the monomial lattice of
$$
        R=\mathbf Z[t,(X_d)_{d\in\mathcal D}]/(t^m-1,(X_d^L)_{d\in\mathcal D}),
        \qquad U_i=1+\sum_{d\in\mathcal D}X_d t^{d_i}.
$$
The adapted matrix is multiplication by $U_i$. For every positive integer $a$ simultaneous substitution $\psi_a:t\mapsto t^a,\ X_d\mapsto X_d^a$ is an integral endomorphism. These substitutions compose by multiplication of indices and $\psi_p(x)\equiv x^p\bmod p$ for primes $p$. Their normalized actions on the marked data can be tested using the two actual matrices of multiplication by
$$
                           \psi_a(U_i),\qquad (U_i)^a .
$$
Keep the same original monomial inputs and scores. Both matrices are unipotent triangular in total box degree. In the ordering exposing $d$, the unique term of highest $X_d$ degree in either polynomial is $X_d^a t^{a d_i}$ with coefficient one. Thus the proof of CP120-S (2) applies with $a/L$ in place of $1/L$ and shifts $a d_i$ modulo $m$. For **fixed** $a$, these phases have mesh at most $2\pi a/m$, so the polygon proof gives the same scalar rank formula for both systems. This works even for fixed different positive powers on the different colors by choosing the coordinates $d_i$ independently. Regard a color as having a single designated transformation within the comparison. Two versions of that same color used as distinct simultaneous inputs need a separate argument.

By §§1–3 these replacements preserve the entire generated single-packet rank and arithmetic data. They work in the secondary systems of CP120-X as well. This assertion uses multiplication by the displayed **units** on the whole lattice. It does not identify the generally noninvertible map $\psi_a$ on monomials with a change of basis.

There is also a direct congruence comparison. At $a=p$ the two systems have identical matrices modulo $p$. On tensor products, at precision $p^h$, the transition in either direction can lower the score by at most $2\sqrt2(h-1)\max w_l$, since every changed local index costs a factor of $p$. This is [CP119-H §2](primary-phases.md) applied to these particular units. Thus arbitrary cut-column images on these two systems have the same normalized fixed-depth lengths at that prime directly by the Gaussian band bound.

## 5. Relation to the placed and Witt readings

Each finite $R$ above is in particular a free integral label. Multiplication by the units, permutations, tensor products and all the mixed column arrays are integral maps on the indicated labels. Apply [CP108-W (1)–(2)](witt-placed-loss.md) to their curve laws. On the weight-$d$ linear quotient $I/I^2$ the one-input matrices are exactly the stated matrices in the basis $\overline{h_d(x)}$. On separate input quotients divide the $s$-linear coefficient by $d^{s-1}$ **integrally before reduction** to recover the placed array. The normalized external Witt Frobenius changes the weight and acts as the identity on the recovered label. It commutes there with every label endomorphism, in particular $\psi_a$, by functoriality. The prime substitution on $R$ is additional ring structure. It is not being inferred from that identity action.

Consequently the ordered determinant bounds are bounds on the actual recovered two-site tests at every positive Witt weight. The additional ring substitution is compatible with ordinary powers modulo its prime and substituting the units leaves the generated prices unchanged. This provides a concrete common realization on this domain. It does not prove a comparison for the full nonlinear tower, arbitrary alphabet maps, or general many-site networks.

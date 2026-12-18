# A translation axis restores shared Smith optimality over multiquadratic bases

The [pure cyclotomic minimum](quadratic-base-shared-cyclotomic-rows.md) can fail to be shared over a quadratic extension: over \(\mathbf Q(\sqrt{-231})\), degree 29 needs 31 shared rows although each prime alone needs only 30. This note proves a contrasting sharp result when at least one translation axis is present. It allows both cyclotomic base constraints involving 2 and genuine coupling of quadratic translation phases to odd characters.

**Theorem.** Let \(E/\mathbf Q\) be a finite multiquadratic extension. Consider rational-constant Kummer data over \(E\): the augmented generators are positive rational primes and multiplicatively Kummer-primitive nonconstant directions modulo constants, as in the [relative code calculation](glazer-stable-mixed-prime-kummer.md). Take any integral monomial observation and work first in its \(k\) normalized active phase coordinates. If \(k\ge1\), then for every degree \(D\), exactly \(q=\binom{D+k+1}{k+1}\) actual shared profinite Galois elements suffice to generate every separate-prime degree-\(\le D\) evaluation lattice. This is the minimum for the full lattices. The same conclusion holds for the scaled observation, and for signed rational constants by the [cyclotomic shear](rational-geometric-filtered-kummer.md). No separate independence of the cyclotomic/phase choices at different primes is assumed. This theorem does not claim one nested family for all degrees over the multiquadratic base, nor any analytic measurement transfer.

The finite orbit fact used below is precise. The base restrictions on \(\chi\) are finite binary relations among odd Legendre bits and the two bits of \(\chi_2\bmod8\). The only further stable translation restrictions are finite binary equations in the dyadic phase parities and those character bits. At any odd prime the normalized translations are free; the cyclotomic coordinate is either all units, or all units with one fixed Legendre sign for primes in the base constraints. Indeed a pure odd local projection depends only on its one Legendre bit and the all-identity tuple is allowed. Given a complete allowed dyadic tuple and compatible odd signs, the remaining odd digits and normalized translations are arbitrary. These are the proved rational relative Kummer-code facts, including elimination of unobserved coordinates after Smith normalization. This scope excludes arbitrary algebraic constant radicals for which additional, higher-order phase coupling can occur.

## 1. Exact sign capacity of an odd local basis

Suppose \(p\) is odd and both signs occur. Write the \(p\)-ordering of units as \(c_n=r_j+p h\), \(n=(p-1)h+j\), \(0\le j<p-1\), where \(r_0,\ldots,r_{p-2}\) are the distinct nonzero residues. Its Newton column has order \(h+v_p(h!)\). Normalize each column by its minimum \(p\)-power, and likewise the translation Newton columns. Over \(\mathbf F_p\), on a point \((\chi,t)=(r+pz,t)\) at a fixed nonzero residue \(r\), the normalized unit Newton column \(n=(p-1)h+j\) becomes an invertible factor depending only on \(r,h\), times
\[
                   \prod_{i<j}(r-r_i)\binom zh .
\tag{1}
\]
Indeed each complete cycle gives the same product of other-residue factors and contributes one \(p(z-i)\) in the residue \(r\); the partial cycle gives the displayed degree-\(j\) monic polynomial, with zero in residues visited in that partial cycle. The normalized translation factors are nonzero constants times binomials \(\prod_i\binom{t_i}{\beta_i}\). All relevant functions \(\binom zh\prod_i\binom{t_i}{\beta_i}\) are independent when the residue \(r\) is fixed, by triangular evaluation on the matching integral nodes. Therefore the restriction rank to a sign class, which contains \((p-1)/2\) residues, is
\[
 R_p=\sum_{h,\beta}\min\left(\frac{p-1}{2},
             \max(0,\min(p-1,D-(p-1)h-|\beta|+1))\right).
\tag{2}
\]
For each pair \((h,\beta)\) this follows by evaluating the consecutive monic residue polynomials of degrees \(j\) on the available residues. The normalized columns really model reduction modulo \(p\) times the entire evaluation lattice: the product-ordering simplex has unit determinant after column division.

Actual \(q\)-row bases consequently realize exactly the interval of nonsquare counts \([q-R_p,R_p]\cap\mathbf Z\). Maximum and minimum follow by extending a largest independent subset in either sign class; all intermediate counts follow by single-element exchanges between bases. For \(\Delta_p=R_p-q/2\), summing the complete blocks in (2) gives
\[
        2\Delta_p=\sum_{|\beta|\le D}
            \operatorname{dist}(D-|\beta|+1,(p-1)\mathbf Z).
\tag{3}
\]
When \(p>2D+1\), every sign count is allowed: each block has width at most \(D+1\le(p-1)/2\). For \(p=3,\ k\ge1\), (3) implies at least enough slack for both integers nearest \(q/2\). For \(p\ge5,\ k\ge1\), restrict the sum to \(\beta\) supported on one translation axis. For \(w=1,\ldots,D+1\) odd, its distance to the even multiples is at least 1; for even \(w\) not a multiple it is at least 2. With \(m=p-1\ge4\), this gives
\[
    \sum_{w=1}^{D+1}\operatorname{dist}(w,m\mathbf Z)
       \ \ge\ D+1+\lfloor(D+1)/2\rfloor-2\lfloor(D+1)/m\rfloor
       \ \ge\ D+1 .
\tag{4}
\]
Thus every constrained prime other than 3 tolerates discrepancy at least \((D+1)/2\).

## 2. The dyadic basis with compatible labels

Let \(P\) be the active odd primes \(p\le2D+1\). Write \(s=|P|\le D\) (for \(D=0\) there is nothing to balance). Form a finite vector matroid as follows. First take every actual isolated dyadic evaluation row, reduced modulo \(2L_2\), where \(L_2\) is the full dyadic evaluation lattice. Keep distinct finite dyadic observation labels as needed. For each such label, take a parallel copy for every simultaneous bit pattern on \(P\) which can accompany it in a global automorphism. Compatibility is checked by the exact binary code, forgetting the unconstrained odd signs. A basis of this matroid is exactly a dyadic optimal set furnished with compatible odd-bit prescriptions. The finiteness and exact construction are recorded below.

Start with any basis of this matroid. Average its indicator over the finite permutation action induced by actual global left translation, forgetting all measurements except these finite labels. The action really preserves the dyadic linear matroid: the normalized local phase law is
\[
 (\chi,t)\longmapsto(\chi_0\chi,\ t_0+\chi_0 t),
\]
an invertible integral affine change on degree-\(\le D\) polynomials over \(\mathbf Z_2\) carrying the local orbit onto itself. It thus preserves \(L_2\) and mod-\(2L_2\) independence. On each active odd sign left translation adds that sign; since the character is nontrivial, its two values are equally frequent in the finite group. The averaged point \(x_0\) in the base polytope therefore has count \(q/2\) in every active bit.

Intersect the base polytope with the equations “bit-\(p\) total \(=q/2\)” for \(p\ne3\) in \(P\), and, if \(3\in P\), with the integer slab
\[
        \lfloor q/2\rfloor\le \text{bit-3 total}\le\lceil q/2\rceil.
\]
This intersection is nonempty by \(x_0\). Take an extreme point \(x\), and its minimal face \(F\) in the original base polytope. Then \(\dim F\le s\): otherwise a two-sided tangent in the relative interior of the face can preserve all equations and active bounds, contradicting extremality.

Here are the elementary matroid rounding details. Each edge of a vector-matroid base polytope is a single exchange \(e_i-e_j\). In fact two bases differing by at least two elements admit a symmetric exchange producing another midpoint decomposition, so their segment cannot be an edge; the symmetric exchange for vectors follows by expanding a lost vector in the other basis and testing its coefficient against its old coordinate functional. Every fractional coordinate of \(x\) is nonconstant on \(F\) and occurs in an exchange edge of \(F\), since edge directions span its affine direction space. In the graph on coordinates with those exchange edges, each nonisolated component of size \(n\) spans dimension \(n-1\ge n/2\). Thus at most \(2s\) coordinates of \(x\) are fractional.

The slice of \(F\) by the bit-3 slab has integral vertices: the endpoint counts along a single exchange differ by at most one, so cutting by an integer bound never gives a new interior vertex on an edge. This also covers the equality slab when \(q\) is even. Decompose \(x\) into these integral basis vertices, with the slab omitted when \(3\notin P\). The mean \(\ell^1\) distance of a vertex \(v\) from \(x\) is \(2\sum_i x_i(1-x_i)\le s\), so one basis vertex has distance at most \(s\). Both \(v\) and \(x\) have total \(q\); the discrepancy of any sum over a subset of coordinates is at most half this distance. We have obtained a basis with the required bit-3 count and discrepancy at most \(s/2\le D/2\) at the other primes. Equations (3)–(4) show these counts lie in the genuine local intervals.

Now assign an optimal \(q\)-row evaluation basis at each odd prime to these labels with its prescribed signs. At inactive primes use any basis on the allowed residues. At active large primes no sign count is excluded. Choose any compatible extensions of the omitted signs for the label, then assign the remaining local rows accordingly. The finite compatibility code ensures that each row of the complete tuple is an actual shared profinite observation. The dyadic labels still form a basis, and each odd prime obtains a basis. Rational rank is \(q\) because each separate orbit contains a product open residue class; fewer rows cannot generate it.

## 3. Finite computation and an exact coupled example

Let \(e=3D+v_2(D!)\). A local allowed dyadic residue \( \chi\bmod8,\ t\bmod2\) supplies an entire product open box. Its Newton evaluation lattice contains \(2^e\mathbf Z_2^q\), so the full dyadic lattice does too. Coordinate perturbations modulo \(2^{e+1}\) give evaluation row errors in \(2L_2\). Thus it suffices to enumerate residues at \(\nu=\max(3,e+1)\), keep the actual ones, compute \(L_2\) and its mod-\(2L_2\) row vectors by exact modular Smith arithmetic, and duplicate by feasible signs on \(P\). The latter is just binary elimination in the finite compatibility code (the other odd coordinates are eliminated). The ground has at most \(N=2^{\nu(k+1)+s}\) finite labels. An explicit deterministic exhaustive algorithm tests at most \(N^q\) ordered candidates for dyadic basis and the odd sign counts, with rank and arithmetic checks per candidate. This is a generous upper bound, not an NP-hardness or runtime claim about more efficient matroid algorithms. For \(k=0\) the slack argument cannot be used: the [exact pure cyclotomic capacity obstruction](quadratic-base-shared-cyclotomic-rows.md) can hold.

For a small genuinely coupled example take \(E=\mathbf Q(\sqrt6)\) and one translation phase \(b\) from the rational constant \(15\). Put \(X=(\chi-1)/2\) at 2 and \(\xi_1=X\bmod2,\ \xi_2=\binom{X+1}2\bmod2\). The base fixes \(\xi_1+\xi_2+s_3\); the phase relation is \(b=\xi_1+s_3+s_5=\xi_2+s_5\bmod2\). Thus both required odd sign bits are tied to the actual dyadic row. In degree 2 the naive optimal dyadic simplex \(X=i,b=j\), \(i+j\le2\), gives just one nonsquare at 3, which cannot be assigned an odd optimal basis. Replace the \(X\)-ordering by \(0,3,2\) on the same labels. The dyadic determinant order stays 6 and both odd sign populations become 3. Assigning the odd bases now works; the [exact checker](../../computations/check_multiquadratic_translation_rows.py) verifies the six rows, 80 finite localized sign-rank comparisons and 500 half-slack inequalities.

**Limits.** The theorem is about minimum algebraic evaluation lattices for multiquadratic bases and rational-constant translation data. Nonrational constants may bring higher phase characters, and a general higher-order cyclotomic base constrains more than one odd bit per prime. The proof does not claim the same absolute minimum in those settings or compare analytic residue measurements.

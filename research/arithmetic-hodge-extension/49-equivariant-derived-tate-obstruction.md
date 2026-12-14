# AHE66 — Equivariant derived polarization: Tate obstruction and exact prime-block clearing

CP-H16 / H-013 / F0.7b / T-005 interface. Inputs AHE63's full derived tensor and invariant-homotopy-class scalar, CP093-N's separately charged coarse comparison, T05/T25's specialized coherent comparison at its stated scope. Here equivariant means a morphism in the derived category of **graded modules with the actual finite permutation-group action** (equivariant quasi-isomorphisms are inverted). This is stronger than an invariant morphism in the nonequivariant derived category. We prove sharp new equivariant costs on the actual conductor family before specialization, including ramified charts. No general original higher marked realization or target inequality assumed.

## 1. Setup and the equivariant extension obstruction

Let A be the actual bad-place DVR, pi its uniformizer, p its residue characteristic, e=v_pi(p), S=A[T], J=(pi,T). The actual coherent Hodge family is Jw plus Sf using an actual primitive splitting. Keep the integer T-grading and all W,B line factors. For i>=1 write D_i=J^{tensor^L i}, with the genuine Koszul permutation action of G=S_i, and let \(m_i:D_i\to J^i\) be multiplication to the ordinary ideal power with trivial group action. In AHE63 the underlying fiber F_i is a noncanonical direct sum of residue modules \(S/(\pi,T)(l)[q]\) in homological degrees \(0\le q\le i-2\). Its multiplication is split nonequivariantly and pi kills F_i **as a nonequivariant derived morphism**. We do not assume the same annihilation equivariantly.

Define \(c(i)\) as the least local scalar exponent for an equivariant derived map \(J^i\to D_i\) composing with m_i to \(\pi^{c(i)}\mathrm{id}\). Put c(0)=c(1)=0. Composition means equality in the equivariant derived category, not just on generic free images.

The obstruction to an equivariant section is the connecting class
\(\delta_i\in\operatorname{Ext}^1_{S[G],{\rm gr}}(J^i,F_i)\)
of the actual multiplication triangle; a scalar kills delta iff it admits the required lift. Forgetting the group kills delta by AHE63. The group hypercohomology filtration, obtained from a free bar resolution of the finite group applied to the graded derived Hom over S, has
\[
 E_2^{a,b}=H^a(G,H^b\operatorname{RHom}_{S,{\rm gr}}(J^i,F_i))
 \Longrightarrow \operatorname{Ext}^{a+b}_{S[G],{\rm gr}}(J^i,F_i).
\]
For precision, take the totalization using the two-term finite free graded resolution P_i of J^i and a complex for F_i; equivalently resolve the group action by the bar resolution. The forgetful edge in degree one is the restriction to group degree zero. The internal derived Hom has cohomology in degrees \(-(i-2)\le b\le1\), by AHE63 and projective dimension one of J^i. Thus the filtration on degree one is finite, and a class forgotten to zero belongs to its part with a>=1. Every such associated-graded term is killed by pi, since every internal Hom cohomology is killed by pi. The only possible group indices on that part are \(1\le a\le i-1\). It follows that \(\pi^{i-1}\delta_i=0\) in the equivariant Ext group. This argument charges all possible intervening higher group coherences, rather than treating invariant maps as already equivariant.

A second upper bound comes from the actual strict vertex/edge chain section in AHE63.7 on the internal i sites. Its denominator is the lcm of \(\binom il\) and \(\binom il(i-l)\) for l<i, with the final vertex 1. This is \(\operatorname{lcm}(1,\ldots,i)\), by \( \binom il(i-l)=i\binom{i-1}l\) and the binomial row-lcm identity proved in AHE54. Hence
\[
 c(i)\le\min\{i-1,\ e\lfloor\log_p i\rfloor\}\quad(i\ge1).
 \tag{66.1}
\]
For i<p the scalar is a unit. The nonequivariant homotopy-category lower bound from AHE63 gives c(i)>=1 for i>=p.

## 2. Exact Tate obstruction on complete p-cycles

If i is a positive multiple of p, restrict the genuine permutation action to a cyclic group C_p acting by disjoint p-cycles on all i sites. In the actual free tensor resolution P^{tensor i}, recall the x,y generators of grades 0,1 and relation v of grade 1 in homological degree one. Take the integer T-grade \(l=p-1\) component (a complex over A). The word consisting entirely of x, multiplied by T^l, is a trivial A[C_p]-subcomplex in degree zero. Every other generator of this graded component belongs to a free orbit of size p: a word fixed by a nonidentity cycle must be constant on every p-cycle, and any constant non-x cycle has grade at least p. The usual Koszul signs do not change the free permutation module, since the product of signs around an orbit is one. Therefore the quotient by the all-x subcomplex is a bounded complex of finite free A[C_p]-modules.

Use Tate hypercohomology for this cyclic group, with the explicit two-sided periodic complete resolution (alternating g−1 and the norm). A bounded complex of free A[C_p]-modules has zero Tate cohomology, by exactness for each free module and the finite internal filtration. This functor on bounded derived complexes is exact; it can also be constructed directly by the total complex of that complete resolution, with finitely many internal terms in each degree. Thus the Tate cohomology of the actual grade-l source identifies via inclusion with that of the trivial all-x A-line, and in even degrees is A/(p). The grade-l target J^i is the trivial A-line generated by \(\pi^{i-l}T^l\), since l<i. Under m_i the all-x line maps to its multiple pi^l, by actual multiplication. Thus on even Tate cohomology the map is multiplication by pi^l in A/(p).

An equivariant scalar return would induce a right inverse with scalar \(\pi^{c(i)}\) on this Tate map, so that scalar must lie in \((\pi^l,p)\). In particular
\[
 \boxed{p|i\quad\Longrightarrow\quad
            c(i)\ge\min(e,p-1).}                         \tag{66.2}
\]
This is a genuine group-coherence obstruction, not the mod-(pi,T) word-orbit obstruction of AHE63. At i=p, (66.1) and (66.2) agree:
\[
 \boxed{c(p)=\min(e,p-1).}                                \tag{66.3}
\]
The proof works at ramified mixed-characteristic DVRs, not just v_pi(p)=1. It is essential that one take a whole p-cycle on every site and retain the actual degree l<p. We do not assert (66.2) for arbitrary i not divisible by p or infer a p^a-cycle lower by ignoring shorter orbits.

## 3. Prime-block descent and actual exact examples

For arbitrary a,b>=1 there is an ordered derived section of
\(J^a\otimes^L J^b\to J^{a+b}\).
Indeed resolve J^b by the adjacent presentation; tensoring with the torsion-free J^a has injective relation differential by successive coordinates. In the ordinary tensor, generators indexed by (l,m), 0<=l<=a,0<=m<=b, of the same total index differ by elements killed by pi,T, using the adjacent square relations (move one T-index from one factor to the other). A monotone path from (0,0) to (a,b) chooses one representative per total index and gives the adjacent J^{a+b} presentation; the other differences are residue torsion. This proves an actual ordered section. Iterating gives the section for any finite list of block degrees.

Let i be partitioned into positive blocks s_j, and restrict to the Young subgroup product S_{s_j}. First split J^i into the derived tensor of the ideals J^{s_j} by this ordered section (all those ideals carry trivial internal permutation action). Then tensor the actual equivariant internal returns. This gives a subgroup-equivariant return of exponent sum c(s_j). Transfer to S_i by the finite induction/coinduction comparison: summing the conjugates is an actual equivariant derived morphism with composition multiplied by the subgroup index. If the index is a unit, divide by that unit. In particular the base-p expansion \(i=\sum_j a_jp^j\), with blocks p^j repeated a_j times, has index prime to p (Legendre's factorial formula, or no carries). Therefore
\[
 c(i)\le
 \min\left(i-1,\ e\lfloor\log_p i\rfloor,\
       \sum_{j\ge1}a_j\min(p^j-1,ej)\right).
 \tag{66.4}
\]
The prime-block value in this bound is exact by (66.3). The transfer argument uses finite derived induction, not a purported invariant average divided by a nonunit. For example for p=2, i=3 the block (2,1) has index 3, giving c(3)=1 for every e>=1.

For the full k-site coherent Hodge multiplication to ordinary Sym^k, project to the W-subset summands of cardinality i. Its genuine stabilizer is S_i times S_{k-i}; the remaining factors are free quotient lines with trivial internal permutation of their product. Restriction and coinduction give the exact reduction of its equivariant scalar to the internal problem:
\[
 d_{\rm eq}(k)=\max_{0\le i\le k}
                 \{v_\pi\binom ki+c(i)\}.                \tag{66.5}
\]
For necessity, symmetry forces identical composition on all W-subset summands. The composition into J^i is a degree-zero morphism of ordinary modules with group action, so equality of the generic rational scalar already gives equality there; its scalar is alpha/binom(k,i), necessarily integral. Restrict to S_i to apply c(i). For sufficiency take the internal equivariant maps with these scalars and coinduce to the orbit of W-subsets (finite index, no division beyond the already charged binomial). The actual multiplication sums over the orbit. These arguments use actual group-equivariant derived morphisms and include the full source Tor; the symmetric target is ordinary, as in AHE63.

Two genuine distinctions now follow. At p=2, k=3 all binomial factors of row 3 are odd, and (66.3–4) give \(d_{\rm eq}(3)=1\) for every e. The strict chain exponent is e; thus e>1 gives a strict improvement, even with full equivariance. At p>=3, k=p^2−1 all row binomials are p-units (reduce (1+x)^{p^2−1} mod p using (1+x)^{p^2}=1+x^{p^2}). If \(1\le e\le p-1\), (66.1) gives upper e for every i, and (66.3) at i=p gives equality. In particular at p=3,e=2,k=8 the homotopy-category invariant, equivariant-derived and strict-chain exponents are respectively 1,2,2. Thus genuine equivariance costs more than invariant homotopy classes. These ramified charts occur on actual semistable Hodge objects: use the actual CP-H09 rational semistable curve (conductor 53130) over Q(sqrt(2)) at 2 or Q(sqrt(3)) at 3. Semistable base change remains multiplicative there; use its recomputed reduced lattice, and e=2. These are local exact examples, not claims about the minimal total cost at other primes or about an uncharged field extension.

## 4. Global ideal and true metric

For any given k prescribe at the bad places the sufficient exponents obtained by inserting (66.4) in (66.5), and at good places the free binomial exponent. The resulting ideal gives a single global equivariant derived return on the actual split coherent pair, not separate local rational maps. One way to see this is to apply the actual global ordered resolutions of AHE63 to each i-summand; its equivariant multiplication obstruction is a global degree-one equivariant Ext class. Localizing the finite projective Hom complexes and the group bar resolution commutes with the fixed-total-degree groups (bounded internal amplitude and finitely many group indices for a fixed degree). After precomposing with the integral ideal inclusion divided by binom(k,i), the obstruction is zero locally at every prime of O_K by the sufficient exponents, and off the bad support by the free line splitting. Therefore it is zero globally. Take its actual equivariant lift and coinduce along the W-subset orbit. This constructs the map in the equivariant derived category, with the exact ideal inclusion composition; it does not assert strict chain representatives with the same denominator. In the locally exact cases above the corresponding exponents are necessary for any such global return.

The generic map, normalized by the ideal inclusion, is canonical polarization and hence has **exact true Hermitian norm one**. Its finite cost is the normalized log norm of the chosen clearing ideal; any requested principal scalar pays the additional ideal-class overhead. Under derived root specialization the genuine equivariant map and composition remain valid with all Tor. For a return into the tensor of the coarse derived factors, append CP093-N1–2's natural ideal-valued inverse with its own local budget. T25's potentially smaller specialized scalar is not a family lift and is not contradicted by this pre-specialization obstruction. No equivariant group-fixed equivalence at scalar one or generic point-metric substitution is used.

The exact checker verifies cyclic fixed-word grade exclusions in bounded prime blocks, factorial valuation identities and the two differing-cost examples. The group cohomology/Tate arguments above are the proofs, not computations of full group hypercohomology or original syntomic spectra. For i outside the exact domains (66.3) and the stated k-examples, the general lower/upper gap remains; we do not claim a closed formula for c(i). The original higher supported marks, independent real degree and critical size are not implied by these pure coherent family comparisons.

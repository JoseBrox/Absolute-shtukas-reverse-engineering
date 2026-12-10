# CP-070 — Derived contact accounting and the reduced logarithmic cotangent target (FL25)

This note is a supporting interface between MW1–2, FL19/22, the actual CB41 quotient and the shared calibration protocol. It does not assert an arithmetic Milnor–Wood theorem. The elementary determinant calculations strengthen the standing two-level contact diagnostic; the application below uses an actual log cotangent complex, not a freely assigned metric on the original coefficient.

## 1. Audit lemmas for marked lattices

Let R be a DVR, uniformizer pi, and L subset M full lattices. Write Q=M/L, with elementary divisor lengths e_i. Define t_n=length(Q/pi^n Q) and b_n=t_n-t_(n-1). Then t_n=sum_i min(n,e_i), b_n=# {i:e_i>=n}, and length(Q)=sum_n b_n. These identities follow immediately from the cyclic decomposition. Tensoring the original lattice sequence gives
\[
 0\to Q[\pi^n]\to L/\pi^n L\to M/\pi^n M\to Q/\pi^n Q\to0.
\]
Both end terms have length t_n. In particular reduction of the inclusion is generally not an inclusion. Equal layer profiles need not preserve a marked vector: in R^2 the lattices (pi^d R,R) and (R,pi^d R) have the same profile and opposite membership test for the first basis vector. The residue layer b_1 alone is not automatically a conductor or a reduced geometric support.

For L subset M subset N, set A=M/L, B=N/L, C=N/M. At each n the connecting map C[pi^n]->A/pi^n A sends the class of c to pi^n times a lift, modulo pi^n A. Exactness gives
\[
 t_n(B)=t_n(A)+t_n(C)-\operatorname{length}(\operatorname{im}\delta_n).
\]
The correction is at most min(t_n(A),t_n(C)), and the bound can be attained already in rank one with L=pi^(a+b)R,M=pi^b R,N=R. Its value there is min(a,n)+min(b,n)-min(a+b,n). Thus exact finite truncation identities do not compose merely by adding lengths. For derived comparisons one must retain the actual triangle and both connecting maps, not apply this module formula without hypotheses.

A useful refinement covers a marked map into an actual torsion complex. Let E be a free R-module and A:R^m->R^m be a square matrix invertible over the fraction field. For a map f:E[0]->[R^m --A--> R^m] (degrees -1,0) represented by B:E->R^m in degree zero, the cone is [R^m direct sum E --(A,B)--> R^m]. Its degree -1 group projects injectively to E with image ker(E->coker A); its degree zero group is coker(A,B). Consequently the index of the projected free lattice plus the length of the degree-zero torsion is exactly length(coker A). Under the rational identification of H^-1 with E, the determinant exponent of the cone in det(E)^(-1) is minus that same length. This follows either by the exact sequence or the two-term determinant formula. It shows precisely why an apparently primitive free projection can coexist with a nonzero contact charge in its connecting term.

### Exact optimal scalar redistribution

Let S,T be independently metrized rational lattices over Q of equal rank r, with the lattice metrics at finite places and prescribed positive metrics at infinity. Fix a rational isomorphism f. If the signed sum of the local elementary exponents of f at p is a_p, let q_p be its least residue modulo r. Put D=log covol(T)-log covol(S). The product formula gives D=sum_v log||det f||_v. Thus the positive determinant budget always dominates max(0,D), and is subadditive under composition with an identical intermediate metric.

More precisely the infimum of this budget over all scalar rescalings lambda f, lambda in Q^*, is the following **attained minimum**. For P={p:q_p>0},
\[
 \min_{J\subseteq P}\max\left(
    \sum_{p\in J}(r-q_p)\log p,\ 
    D+\sum_{p\in P\setminus J}q_p\log p
 \right).
\]
Indeed the new finite exponents are a'_p=a_p+r v_p(lambda). The real log norm is D+sum a'_p log p. The objective is
\[
 \sum_p(-a'_p)_+\log p+
 \max(0,D+\sum_p a'_p\log p).
\]
Moving any nonnegative a'_p toward zero weakly decreases it; moving any negative a'_p toward zero decreases the first term by at least the possible increase of the second. Hence choose 0 for zero residues, and otherwise only q_p or q_p-r. The displayed expression follows, and any such finite selection is realized by a rational scalar. This generalizes the exact rank-one minimum in FL11 and explains a further congruence cost in higher rank; it concerns a fixed comparison up to scalars, not arbitrary independently chosen rational maps. No scalar redistribution changes the signed deficit.

These are standard consequences of lattice and determinant algebra, not novel foundational theorems. They strengthen the project's practical accounting tests. The full actual marks, maps, cup and extension data remain essential.

## FL25. The actual arithmetic analogue of the reduced logarithmic cotangent determinant

Use a primitive positive triple a+b=c and h=log c. Let X=P^1_Z with the fine saturated divisorial log structure of the three disjoint horizontal sections 0,1,infinity, and x=[a:c]:Spec Z->X. At each p|abc the pullback of a local cusp equation is a unit times p^e, e=v_p(abc). The other two horizontal sections do not meet that prime of the source. Fix a divisor of exponents r_p|e_p, r_p>=1 at those primes (take no log structure at other primes). Let S_r be Spec Z with its log chart at p having one generator sent to p^r_p. This is the stated thickness log chart, not the reduced divisorial structure unless r_p=1. It is defined by gluing the local charts to the trivial generic log structure. The section lifts to a log map S_r->X, by sending the cusp generator to e_p/r_p times the chosen generator with its actual unit multiplier. The choice of local cusp equation changes that unit and not the map of log structures.

Let E=x^*Omega^1_(X/Z)(log{0,1,infinity}), an invertible Z-module. The logarithmic cotangent transitivity triangle over the trivial base Z is
\[
 E[0]\longrightarrow L^{log}_{S_r/Z}
       \longrightarrow L^{log}_{S_r/X}.
\]
On a p-adic chart of contact e and retained thickness r, use the regular relation T-p^r in the free one-generator log-polynomial presentation of S_r. Its log differential is p^r dlog T. Thus the middle term is the two-term complex [Z_p --p^r--> Z_p] in degrees -1,0, as in the one-chart calculation SF7/FL15. The first map in degree zero is multiplication by n=e/r in compatible logarithmic frames (the unit multiplier belongs to the trivial base ring). The cone has presentation
\[
       [\,\mathbf Z_p^2\xrightarrow{(p^r,n)}\mathbf Z_p\,].
\]
Put g=min(r,v_p(n)). Its degree -1 free group has generator ( -n/p^g, p^{r-g} ), and its projection to E has index p^{r-g}. The degree-zero torsion has length g. Their sum is r, in agreement with the general marked map calculation above. In particular for r=1 and p|e the free projection is primitive, but a length-one degree-zero term survives. For the full chart r=e the torsion vanishes and the free projection has length e. Both alternatives retain the source/contact map in the transitivity triangle, rather than replacing it by a scalar radical. Transition from full to reduced changes the determinant by exactly e-1, including wild contacts.

Now give E its independent metric at infinity via the integral isomorphism Omega^1_(X/Z)(log D)=O(1) and the standard Euclidean metric on the tautological dual O(1). For example dx/(x(1-x)) is the section corresponding to the homogeneous denominator coordinate (its simple zero as a log form is at infinity). The primitive generator e_E dual to (a,c) has norm 1/sqrt(a^2+c^2). Let
\[
        \mathcal L_r=(\det L^{log}_{S_r/X})^{-1}.
\]
Rationally this is E, by the transitivity triangle and generic acyclicity of the middle term. At a finite prime its lattice is p^r E_p in this rational identification; at other primes it is E_p. At infinity give it the E metric through the same rational identification. We use the signed logarithmic covolume convention of CB41, i.e. minus arithmetic degree on this determinant dual. Its value is exactly
\[
 \log\operatorname{covol}(\mathcal L_r)
  =\sum_{p\mid abc} r_p\log p-\tfrac12\log(a^2+c^2).
\]
In particular the reduced chart gives log rad(abc)-h+O(1); the full chart gives log(abc)-h+O(1)>=-log(2)/2. This is an actual arithmetic log cotangent model for the scalar analogue of the geometric line Omega^1_B(log S) tensor psi^(-1) in MW1–2 (with the stated determinant dual/sign convention). In the geometric curve situation the relative cotangent determinant is the line of the geometric differential comparison. Here the base relative to Z has torsion rather than an ordinary geometric cotangent bundle. One must not assert geometric Milnor–Wood positivity for this torsion-derived arithmetic base.

At weight four use CB41's actual indexed arithmetic quotient M, with f-coordinate bar z and fixed real quotient metric. Its local exponents differ from the active indicator by errors of total absolute log mass O(log(2+h)), and its norm at bar z is c^(-1) exp(O(log(2+h))). The rational identification bar z->e_E gives the two-sided scalar norm comparison to the reduced target with total cost at most
\[
 \log\big(\operatorname{rad}(abc)/R_*\big)+O(\log(2+h)),
\]
using CB41's actual active radical R_* (all inactive contacts are charged in the displayed difference). This uses the finite exponents and the real norm, not an assignment of target metric equal to the source norm. It is a cheap comparison on the **indexed rational line**, not a comparison of the entire FL19 coupled coefficient. The reduced log-cotangent target has precisely the desired unknown sign. For the full-depth target the independently bounded covolume is genuine, but the signed forward difference is
\[
 \log(abc/R_*)+O(\log(2+h)).
\]
By the product formula this is a necessary positive forward budget whenever it is positive; it grows linearly on the stated deep-contact/balanced families. Changing scalars or using rationally acyclic derived corrections cannot remove it for free (FL11 and the marked cone formula above). The free/torsion decomposition exhibits the exact missing term, rather than interpreting a vanishing projection index as removal of the contact.

**Conclusion.** This derives a literal reduced-support arithmetic cotangent benchmark, with an explicit independent metric and exact map of the indexed rational line. It supplies neither an independent reduced-degree lower bound nor a map retaining the entire FL19 object, its original two cups, primitive residual, pure Frobenius ideal and all kernels. Applying MW1–2's complex geometric theorem to the arithmetic source without constructing the genuinely arithmetic higher comparison would assume the sought inequality. The full-depth target makes the cost explicit. Keep this as a test of a proposed higher realization, not a proof of GP/AP4.

Verification: CP070's exact checks include 2,560 kernel-projection/torsion tests for (p^r,n), 375 truncated rank-one composition tests, and 6,885 signed scalar-budget minimizer tests. These check the algebra above, not the actual FL19 determinant or the original supported prismatic comparison.

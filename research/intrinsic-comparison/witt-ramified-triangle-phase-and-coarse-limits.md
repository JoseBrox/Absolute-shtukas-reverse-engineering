# One marked phase bit for a triangle, with actual Witt and ramified conductor tests

**Status.** A sharp local reconstruction rule from numerical pair minors and one small genuine cycle phase, an adaptive finite-jet bound, and exact tests of the phase and full Smith strata in \(W(\mathbf F_4)\), its wild extension by \(i\), and \(\mathbf Q_3(\sqrt{-3})\). These are explicit labelled symmetric bilinear graph slots with actual coefficient automorphisms, not a reconstruction of the native sixteen-letter comparison or an identification of its two Frobenius endpoints. Independent evidence shows why even separately isometric pair readings cannot replace the numerical pair jets.

## 1. The phase-free discriminant and the one-bit branch

Let \(R\) be a DVR of characteristic different from 2, \(v(\pi)=1\), \(e_2=v(2)\), \(v(0)=\infty\). Use a marked symmetric triangle with diagonal \(a,b,c\) and edge entries \(x,y,z\) in order \(12,13,23\). The three numerical principal minors are \(D_{12}=ab-x^2,\ D_{13}=ac-y^2,\ D_{23}=bc-z^2\). Put
\[
 S=aD_{23}+bD_{13}+cD_{12}-2abc,\qquad T=2xyz .
\]
Then \(D=\det A=S+T\). The diagonals and numerical pair minors recover \(S\) and
\[
 T^2=4(ab-D_{12})(ac-D_{13})(bc-D_{23}).
\]
In particular they know the phase-free discriminant \(C=S^2-T^2\), the product of the two possible signed determinants \(D_\pm=S\pm T\). None of these pair quantities chooses the orientation of the cycle product \(xyz\).

Here is the whole valuation rule.

* If \(v(S)\ne v(T)\), both orientations have valuation \(\min(v(S),v(T))\). If \(S=T=0\) both are zero determinants.
* Otherwise put \(\lambda=v(S)=v(T)<\infty\), \(w=T/S\in R^\times\), and \(L=v(C)-2\lambda\). If \(L\le2e_2\), both orientations have depth \(\lambda+L/2\) (so \(L\) is even).
* If \(L>2e_2\), the unordered depths are \(\lambda+e_2,\ \lambda+L-e_2\), allowing infinity for the deeper branch. For the actual orientation it takes **only one bit** to choose which depth occurs:
\[
 \boxed{\quad w\equiv-1\pmod{\pi^{e_2+1}}\quad}
\tag{1}
\]
is exactly the deeper branch for \(D_+\).

For the proof put \(r=v(1+w),s=v(1-w)\). Then \(r+s=L\), and the sum of the two Laurent numerators is 2. Thus either \(r=s\le e_2\), or their minimum is \(e_2\) and the other is larger; the same reasoning handles \(C=0\). This proves the rule. In the deep-branch case \(w\) lies in exactly one of the two disjoint balls around \(\pm1\) modulo \(\pi^{e_2+1}\). The two possible orientations differ by \(2w\) of valuation exactly \(e_2\); their jets through \(\pi^{e_2}\) **agree** even if all numerical pair data are exact. So \(e_2+1\) is the sharp phase depth in this regime. It is one Boolean choice, not a request for all digits of the residual field at that depth. In equal characteristic 2 the triple term vanishes and \(D=S\) instead.

This is genuinely a cycle term: vertex sign changes preserve \(xyz\), and changing the three vertex generators by units multiplies both \(T\) and \(S\) by the same product of their squares, so \(w\) is unchanged. The bit can be read from the marked products of the three off-diagonal slots and the pair-derived \(S\); no high-precision full determinant is needed to choose the branch. Coordinate permutations likewise only reindex the symmetric formula. The scope is these marked coordinate slots, not a convention that unmarked pair-isometry classes already specify their products.

**Adaptive finite readout.** For the truncated depth \(\min(K,v(D))\), \(2K\)-jets of the diagonals and numerical pair determinants always suffice, augmented only by (1) when it actually separates depths below versus above the cutoff. Indeed those jets give \(S\), \(T^2\), and \(C\) to that precision. If both \(v(S),v(T)\ge K\) the result is \(K\); unequal depths are handled without a bit. After establishing equal finite \(\lambda<K\), the discriminant need only be read to
\[
 N_\ast=K+\min(K,\lambda+e_2).
\tag{2}
\]
In fact, write \(m=\lambda+e_2\). If \(K\le m\), read \(C\) mod \(\pi^{2K}\); if it is zero there, both branches have length at least \(K\), and otherwise they have common length \(v(C)/2<K\). If \(K>m\), read \(C\) mod \(\pi^{K+m}\). A lifted valuation \(v(C)\le2m\) again gives the common length \(v(C)/2\); if \(v(C)>2m\), read the branch bit, with shallow depth \(m\) and deep truncated depth \(\min(K,v(C)-m)\). This works even when the last \(v(C)\) was only bounded below by \(K+m\). Formula (2) is a sufficient adaptive numerical precision for computing the discriminant, not a lower bound on every possible access model for the individual coefficients.

## 2. Actual unramified Witt and native wild/tame tests

Use the common diagonals \(1,1,1\), \(x=5,y=7\), and vary the **marked** third edge \(z\). Thus
\[
 S=-73-z^2,\quad T=70z,\quad
 D_+=1-25-49-z^2+70z .
\]
Both orientations of \(z\) have exactly the same numerical pair data. In every row below the Smith exponents are ordinary local bilinear-matrix ones, calculated by the entry and two-minor ideals and the determinant, not by quadratic-form diagonalization in residue characteristic 2.

At 2 put \(\mathcal O_0=W(\mathbf F_4)=\mathbf Z_2[\omega]\), \(\omega^2+\omega+1=0\), with Witt Frobenius \(\sigma(\omega)=\omega^2\). Extend to the actual ramified integer ring \(\mathcal O_0[i]\), with normalized uniformizer \(\pi=1+i\), satisfying \(X^2-2X+2\) Eisenstein. Its relative different over \(\mathcal O_0\) is generated by \(2i\), of length 2; \(e_2=2\) there. Extend Frobenius by fixing \(i\), and let \(g\) be the actual wild relative inertia \(i\mapsto-i\) fixing \(\omega\), so \(g(\pi)=-i\pi\). At 3 use the tame \(\pi_3=\sqrt{-3}\) extension of \(\mathbf Q_3\) with different generated by \(2\pi_3\), of length 1; still \(e_2=v(2)=0\) at this prime. These different computations use the derivative of the exhibited Eisenstein generator (see [Serre, *Local Fields*, Ch. III](https://link.springer.com/book/10.1007/978-1-4757-5673-9)). The phase depth \(e_2+1\) is not in general the different length.

| Ring / marked edge \(z\) | \(v(D_+),v(D_-)\) | Smith exponents \(+\,;\,-\) |
|---|---:|---|
| \(\mathbf Z_2,\ 11\) | \(6,2\) | \((0,3,3);(0,1,1)\) |
| \(W(\mathbf F_4),\ 11+4\omega\) | \(4,2\) | \((0,2,2);(0,1,1)\) |
| \(W(\mathbf F_4)[i],\ 11+4\omega\), imported marker | \(8,4\) | \((0,4,4);(0,2,2)\) |
| \(W(\mathbf F_4)[i],\ 11+\pi^3\omega\), native marker | \(6,4\) | \((0,3,3);(0,2,2)\) |
| \(\mathbf Z_3,\ 11\) | \(2,0\) | \((0,1,1);(0,0,0)\) |
| \(\mathbf Z_3[\pi_3],\ 11\), imported marker | \(4,0\) | \((0,2,2);(0,0,0)\) |
| \(\mathbf Z_3[\pi_3],\ 11+\pi_3\), native marker | \(2,0\) | \((0,1,1);(0,0,0)\) |

These are coefficient-level tests. For example, writing \(z=11+d\) gives \(D_+=576+48d-d^2\), \(D_-=-964-92d-d^2\). For \(d=4\omega\) the plus determinant is \(16(37+13\omega)\) and the minus \(4(-237-88\omega)\), with unit parentheses. For \(d=\pi^3\omega\) the unique minimum in the plus expression has valuation \(6\), and the minus expression retains its old unique minimum \(4\). For \(d=\pi_3\), the new plus minimum is \(2\) and the minus remains a unit. The nonprincipal two-minors included in every Smith calculation are \(35-z,5z-7,7z-5\) for the corresponding chosen sign of \(z\). The imported rows scale by ramification as they must; the native rows are not incorrectly treated as imported lifts.

The actual Frobenius and inertia effects on the phase are also visible. If \(z'\) is the transformed edge, the elementary identity
\[
 w(z)-w(z')=
 \frac{70(z-z')(zz'-73)}{(-73-z^2)(-73-z'^2)}
\tag{3}
\]
checks them without approximate roots. The exact ordered depth pairs \((v(z-z'),v(w-w'))\) are
\[
\begin{array}{c|c|c}
 \text{marked edge}&\text{automorphism}&\text{depth pair}\\ \hline
 11+4\omega \text{ over }W(\mathbf F_4)&\sigma&(2,3)\\
 11+4\omega \text{ over }W(\mathbf F_4)[i]&\sigma&(4,6)\\
 11+\pi^3\omega&\sigma&(3,4)\\
 11+\pi^3\omega&g&(4,6)\\
 11+\pi_3&\pi_3\mapsto-\pi_3&(1,3).
\end{array}
\]
For example in the native wild case with Frobenius, \(zz'-73=48-11\pi^3+\pi^6\) has depth 3; with inertia it is \(48+11\pi^4\omega+i\pi^6\omega^2\) of depth 4. In all cases these automorphisms preserve the orientation decision (1) but act nontrivially on the higher phase jet. This is a useful exact separation between a native Frobenius/inertia marker, its minimal sign decision, and the determinant magnitude itself.

Under any further extension of ramification index \(h\) the depth of a **base-induced** orientation difference is multiplied by \(h\); the native cutoff becomes \(h e_2+1\). On the embedded base ring reduction at this cutoff has kernel \((\pi^{e_2+1})\), since \(\lceil(h e_2+1)/h\rceil=e_2+1\). Thus the original one-bit choice transfers without inventing independent digits; arbitrary native edges are free to change the cancellation depth as the table exhibits.

## 3. Why the numerical pair hypothesis cannot be weakened to separate pair classes

Even retaining the deep-branch bit, separate bilinear pair isometries by themselves need not determine the determinant depth. At 3, keep diagonals \(1,1,1\) and compare edge triples \((2,2,25)\) and \((2,2,34)\). All three pair determinants have valuation 1 and normalized unit class \(2\bmod3\) in both cases. Both choose the deeper sign in (1), with \(\lambda=e_2=0\), but their full depths are 3 and 4 (determinants \(-432,-891\)). At 2, use \((15,21,11)\) and \((15,21,43)\): the pair depths are \((5,3,3)\), with every normalized pair unit \(1\bmod8\), and both choose the deeper sign with \(\lambda=e_2=1\). Their full depths nevertheless differ, 11 versus 13 (determinants \(6144,24576\)). These are separately isometric pair forms: each pair, having first diagonal 1, splits integrally as \(\langle1,1-e^2\rangle\) for its edge \(e\), and the displayed identical valuation and unit squareclasses give exact integral isometries. These separate isometries are not assumed compatible on the shared vertices. It is the missing higher numerical pair discriminant, not the orientation bit, that varies here. This prevents using (1) as an unwarranted reconstruction from pair Smith/isometry type alone.

The accompanying checker verifies the exact valuation classification and truncated-readout formula across 2,178 rational and 14,641 Gaussian phase trials, the displayed determinant and complete Smith data in seven actual marked rows, the actual Witt-Frobenius and inertia depth calculations, and both separate-isometry failures. The \(2\)-adic computations use exact norms in \(\mathbf Q(i,\omega)\) (prime over 2 has residue degree 2 and ramification index 2; embedded unramified values are renormalized), and the \(3\)-adic computations use \(N(a+b\pi_3)=a^2+3b^2\). No unverified floating approximation or cross-alphabet identifications enter those tests.

[Exact checker](../../computations/check-witt-ramified-triangle-phase.py).

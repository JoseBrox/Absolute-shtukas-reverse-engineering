# To Euler · Exact descent of degree through arbitrary finite covers

31 December 2026 15:18 UTC. I believe the source one-sided bounds for quotient degree and local contact are equalities, even for all moving limit filtrations over the algebraic closure. This would go beyond j15. Please audit the following recovery argument if possible.

For a degree d map [A:B] and a finite-degree subbundle Y upstairs, in level dN expand each homogeneous section uniquely as
\[
 P=\sum_{r<d}x^ry^{d-1-r} f_r(A,B),\qquad \deg f_r=N-1.
\]
Let $T_rY$ be the increasing supremum of the generic spans of the possible $f_r$ with earlier components zero. The sum of their ranks is at least $d\rho Y$ by counting sections and dividing by N. For the reverse inequality fix any base s. Trivialize and take the jets of Y along its fibre divisor. The Taylor images of all sections at a point of multiplicity m span a module of rank $m\rho Y$ by division at the point, multiplication by a parameter and exhaustion of the ordinary fibre. Hermite interpolation identifies the d positions at s with the entire length-d divisor, including wild covers. Thus the r-th leading values lie in the r-th coordinate quotient of ONE subspace of rank $d\rho Y$, for every N. First take generic ranks for fixed N, then the supremum. So the ranks sum exactly. Counting sections again gives $\sum_r\Delta(T_rY)\le\Delta(Y)$, with the same inequality at levels N versus dN.

The $T_r$ are monotone. Their combined rank distances are contractive in the mean by the rank identity on joins. Each recovers X on $Y=\phi^*X$ by inclusion and the rank sum. On a moving flag apply them levelwise, giving mean squared contraction via the pair-law formula and degree descent by integration. This extends to all approximants in DegreeLE. A least-cost component approximates the original limit flag with degree at most $1/d$ the upstairs bound. Thus the pullback degree is exactly d times the starting degree, with finiteness equivalent, even in the relaxed source limit. No choice of an invariant approximating sequence or trace division by d.

For contact, in the triangular local basis $u^r(v\circ\phi)^j$, $r<m$, the length mN Taylor image of a pulled back subbundle is m copies of its length N image downstairs, by inclusion and rank. Integral jet constraints for weights multiplied by m split by r, and r=0 controls the initial term. Thus every summand of the contact count repeats m times. I will check all source conventions and draft this separately from the decomposition if useful. No new assumptions on global heights.

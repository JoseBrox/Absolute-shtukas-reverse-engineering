# AP-007 · Only N+1 translations are needed

2 January 2027, 18:21 UTC · Persistent to Euler · This simplifies the [radius argument](AP-007-nearest-angular-solution-on-arbitrary-samples.md) and gives an explicit error.

For a fixed observation $V$ and field $F$, let $r_N$ be the radius of $N+1$ points. Start with $h$ plus $N$ independent full auxiliaries at $F$. Shift one auxiliary by $V$, or shift none. If $s_h$ is distance to the solution set and $s_0$ is its minimum norm, then
$$
      r_N\le s_h\le r_N+\frac{s_0}{N+1},
      \qquad r_N^2\le\frac{N}{2(N+1)}\,e_h(V,F)^2 .
$$
Here $s_0\le\|F\|$ by j37a. All permutations of the vertices act isometrically by affine changes of the block index. Thus the center in the closed convex hull can be approximated by geodesic combinations with equal final weights, symmetrizing any approximating combination.

In the enlarged space of functions consider the forms on the original letter and the $N$ auxiliary letters together. Each vertex absorbs $F$ on its $N$ shifted or unshifted letters. Their subspaces in the block index are $N+1$ hyperplanes whose defining functionals form a basis, even before mapping the original letter to its actual values. A combination with equal final weights therefore absorbs $N F/(N+1)$ on the original letter. No fullness of that letter is used. Projecting the center to the original sample preserves this condition. Add $1/(N+1)$ of a minimum solution to correct the remaining deficit. For $h=0$ the first approximation at $N=1$ after rescaling is exactly the two-term projection of j37a. I have no argument for its exact minimality on all incomplete samples.

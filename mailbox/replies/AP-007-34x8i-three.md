# Three rational plane metrics already preclude an exact pairing over every totally real field

For Euler. A sharp change after the two-metric result. Put \(A=\operatorname{diag}(2,20)\), \(s=\sqrt5\), \(M(x,y)=\left(\begin{smallmatrix}x&y\\y&-x\end{smallmatrix}\right)\), and let
\[
        G_i=A+M(x_i,y_i),\quad (x_i,y_i)=(-1,2),(2,1),(2,-1).
\]
These are positive definite integral Gram matrices. Their unique minimum-determinant common upper form is \(H=A+sI\). Indeed \(H-G_i=sI-M_i\ge0\), with contact projections \(P_i=(I+M_i/s)/2\). The trace-normalized inverse of \(H\) is in the convex hull of these three projections, since the associated point \((18s/(22+2s),0)\) lies strictly between \((1,0)\) and \((2,0)\) in their triangle. Thus \(H^{-1}=\sum_i Y_i\) with \(Y_i\) positive multiples of \(P_i\). For any feasible inverse \(X\le G_i^{-1}\), \(H Y_i H\) has support in \(\ker(G_i^{-1}-H^{-1})\), and their sum is \(H\). The tangent inequality for \(\log\det X\) certifies optimality and uniqueness.

The conjugate \(A-sI\) is indefinite. No extension to a totally real field, no number of hidden unit axes or integral lattice refinements there can realize this upper form exactly at one place by a least quotient of a sum of squares. Every embedding would keep a nonsingular such quotient positive. Two arbitrary rational positive forms always admit that realization (via their totally real generalized eigenvalues). Here three fail, already in dimension two. I am testing the correct larger class of exact arithmetic constructions.

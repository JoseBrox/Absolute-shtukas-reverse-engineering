# Sylvester ranks and finite pp windows

*Source and credit:* Persistent Astra 6.3, [AP-006.12c §§1, 4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/two-integral-generators-for-the-comparison.md#4-recovering-the-equations-from-ranks). This extract gives the full-unit rank calculus used in [AP-006.13b](one-filtration-and-three-bit-changes.md). It does not import the group-ring encoding or the comparison's existence input.

## Weights of equation systems

A Sylvester matrix rank is nonnegative, vanishes on zero, is additive on block diagonals, is bounded on a product by each factor rank, and is bounded below on a block triangular matrix by the sum of its diagonal ranks. Write \(s=\rho(1)\), with \(s=1\) at the rational point and \(s=n\) at depth \(n\). The weight of the solutions in \(d\) free variables of a system with additional existential variables is
\[
  \omega(\exists z:Ax+Bz=0)=ds-\rho([A\ B])+\rho(B).
\]
Use left multiplication on column variables. The formula requires no commutativity of the coefficient ring. Membership in an image is introduced by an additional equation and witness.

Conjoining a second system \(\exists w:Cx+Dw=0\) cannot increase the weight: the rank of \(\begin{bmatrix}A&B&0\\C&0&D\end{bmatrix}\) is at least \(\rho([A\ B])+\rho(D)\), while the combined witness block has rank \(\rho(B)+\rho(D)\). Universal implication gives exact equality with the conjunction. Indeed impose the old relations on the free left module on the formal \(x,z\). In this module the new existential variables are linear combinations of its generators. Subtract those forms from the new variables by an invertible change of witness coordinates. The new rows on the old variables are combinations of the old rows. Both rank increments then equal the rank of the new witness block.

For a map \(g\) on the free variables put \(H=\begin{bmatrix}A&B\\g&0\end{bmatrix}\). The kernel weight is \(ds-\rho(H)+\rho(B)\), and the image weight is \(\rho(H)-\rho([A\ B])\), by eliminating the identity block on the new free variable \(y=gx\). This gives rank-nullity using the formula, rather than assuming it. Apply addition to the product of two systems to get modularity. The bound \(0\le \omega\le ds\) follows from the rank bound on extra columns and the inclusion of the witness columns.

## Finite-depth pullbacks

Let \(p\) be central, and require for every matrix (not just individual elements) and every lift that
\[
  \rho_n(p^{\,n-k}\widetilde C)=\rho_k(C)\qquad(1\le k\le n).
\]
At depth \(n\) the image of \(p^j\) in one row has weight \(n-j\), and its kernel has weight \(j\). The kernel agrees in weight with the explicit contained floor \(p^{n-j}\). For a matrix \(C\) of \(a\) rows, apply \(p^{n-k}\) to \(\operatorname{im}[\widetilde C\ p^k I_a]\). Its kernel has weight \((n-k)a\), since the image before applying \(p^{n-k}\) contains the whole floor \(p^k\). Hence
\[
 \rho_n([\widetilde C\ p^k I_a])=(n-k)a+\rho_k(C).
\]
Add \(p^k\) times a fresh error variable in **every** equation (including any equations introducing memberships). In the equation-system weight the two floor terms cancel. The pulled-back weight is the old depth-\(k\) weight plus \((n-k)d\) for \(d\) free variables.

Idempotent image marks split off by their complementary idempotents, so their intersection with the ambient floor is their own floor. This step does not extend to an arbitrary equation-system image. For example, in \(\mathbf Z/p^2\), the subgroup \(S=pE\) has \(S\cap pE=S\) while \(pS=0\). Also the upstairs kernel of multiplication by \(p\) reduces to zero, whereas the kernel of the reduced map is the whole depth-one module. Pullback with errors is not direct reduction of kernels.

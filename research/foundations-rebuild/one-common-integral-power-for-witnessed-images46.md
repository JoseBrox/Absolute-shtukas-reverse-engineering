# One common integral power controls a witnessed image

There is a finite rounding rule for witnessed images whose error depends on the number of output rows, not on the number of equations. Round a **single common** powered image, then take its vertical kernel. The equations used in that kernel are all the mixed rows containing an equation row in at least one position. Rounding two separate matrix volumes and subtracting them does not give this bound.

Use the signed completed system of [AP-007.17b](recovering-the-labelled-rays-from-one-integral-table.md), with the integral powering rule [AP-007.17a](continuous-volumes-from-integer-shifts.md). The proofs were checked at [9dbe5cbe6fd703efa98e9d9e05a23f0db823328f](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/9dbe5cbe6fd703efa98e9d9e05a23f0db823328f), blobs `56f54fc3987ced8d0b9ef96483c71290989cf3b0` and `fb50b2e259a6a48497e7e84ce6a4c2e75c3f91eb`. The two additional rules used below are the unconstrained rectangle rule and complementary rows on the signed system, as in [AP-007.5a](complementary-rows-on-the-physical-labels.md#4-duality-on-the-wires) and [AP-007.5b §2](convolution-for-arbitrary-linear-systems.md#2-interchange), blobs `0f74a96b2dc8274c40f121d60d5528e0a8bb9158` and `b8cc81a24b5f3adba85f0d03ae089af454f660d5` at the same pin. No existence of a new integral table, or extra interchange rule for the witnessed image, is assumed.

## 1. The rounded common image

Fix one prime and a signed orientation. Let \(D_i\) be full bounded integral blocks, of arities \(a_i\), and \(t_i\) real shifts. Indices \(i\) are the blocks of the **original common support**. Put
\[
  L=\bigoplus_iD_i[t_i],\qquad S=B(L\cap\ker A),
\]
with \(A\) having \(r\) equation rows and \(B\) having \(b>0\) output rows. Require \(M=\binom AB\) to have independent rows. The order and all entries of \(A,B\) are fixed, including rational coefficients. Row labels in the two parts are denoted \(A_{\rm row},B_{\rm row}\), and \(R=A_{\rm row}\sqcup B_{\rm row}\).

For \(\mathbf i=(i_1,\dots,i_N)\), let \(D_{\mathbf i}\) and \(t_{\mathbf i}\) be the disjoint product and sum of shifts in AP-007.17a. Use a copy of the whole original support at each position. Form just one integral image
\[
 C_N=\sum_{\mathbf i}M_{\mathbf i}D_{\mathbf i}[\lfloor t_{\mathbf i}\rfloor],
 \qquad M_{\mathbf i}=M_{i_1}\otimes\cdots\otimes M_{i_N}.
\]
It is indexed by \(R^N\). Let \(Q_N=R^N\setminus B_{\rm row}^N\), so a row is in \(Q_N\) precisely if it has at least one equation index, not just if all its indices are equation indices. Set
\[
 K_N=\big\{ y_{B_{\rm row}^N}: y\in C_N,\quad y_{Q_N}=0\big\}.       \tag{1}
\]
This is the vertical kernel on the **tower**. It is a full integral modification in the \(b^N\) retained coordinates.

With \(V\) the total volume, set \(a_N=V(K_N)/(N b^{N-1})\) and \(\epsilon_{\mathbf i}=t_{\mathbf i}-\lfloor t_{\mathbf i}\rfloor\). Then
\[
 \boxed{\quad
   \frac bN\min_{\mathbf i}\epsilon_{\mathbf i}
    \ \le\ V(S)-a_N\ \le\
   \frac bN\max_{\mathbf i}\epsilon_{\mathbf i}\ < \frac bN .
 \quad}                                                               \tag{2}
\]
In particular the constraint count \(r\) does not enter the error. It still enters the size \((r+b)^N\) of the common image. The error concerns total volume in the original \(b\) rows.

## 2. Why the unrounded volume has the right normalization

Complete \(M\) to an invertible rational row matrix \(P\), with full row set \(U\supseteq R\). For any row selection \(E\subseteq U^N\), let \(g_N(E)\) be the volume on those rows of \(P^{\otimes N}\) acting on the unrounded product list. The use of \(\diamond\) for the integral input blocks is legitimate: AP-007.17b §3 identifies their disjoint products with the signed products. For these blocks the duality and rectangle rules extend from one-row labels through presentations and completion (AP-007.5a §4, AP-007.5b §2). Equivalently, the argument below needs only the supplied primal and opposite rectangle rules and complementary rows. It does **not** identify the unrounded system (1) with a tensor power of \(S\) as an object.

Here is the block complementary step explicitly. For a presented block \(E=S_0(L_0\cap\ker R_0)\), complete the constraint/output rows \((R_0,S_0)\) by rows \(T_0\). AP-007.5a §4 defines \(E^*\) using \(T_0\) as equations and \(S_0\) as outputs in the inverse-transpose coordinates of the opposite labels, and proves \(V(E^*)=-V(E)\) and \(d_1\) isometry. Its rational relation is \(z^*(z)=y^*(y)\) on \(R_0z=0,y=S_0z\). Therefore the dual of the coordinate projection \(\pi_J P_0E\) is precisely the vertical kernel on its \(J\)-rows in \(P_0^{-t}E^*\), with \(J^c\) set to zero. Projection splitting in the opposite system gives
\[
 V(\pi_J P_0E)=V(P_0E)+V(\pi_{J^c}P_0^{-t}E^*).
\]
Fixed coordinate changes and projections, and the duality itself, extend this formula by metric continuity. For opposite rectangles, AP-007.5b §2 says that coordinate images in factors may be taken on the product, and explicitly commutes its disjoint product with complementary duality. Thus, for the **input blocks only**, the projected opposite rectangle is the disjoint product of its two projected opposite factors, and has the usual volume formula. This uses the already proved presentation rules for the inputs to \(A,B\), not a new identity for \(S\) or any power of its mixed kernel. For scalar physical-label inputs the ordinary matrix rectangle and complementary rules alone give the same steps.

Row volumes are submodular. If \(X,Y\) are two row sets, the gain from adding \(Y\setminus X\) after imposing all equations in \(X\) is at most that after imposing only \(X\cap Y\); this is the vertical projection formula and monotonicity. There is a useful exact deletion observation: if
\[
              \Delta(X,Y)=g(X)+g(Y)-g(X\cap Y)-g(X\cup Y)=0,
\]
one may delete arbitrary coordinates from \(X\setminus Y\) and \(Y\setminus X\) while retaining their entire intersection, and the gap stays zero. In fact for \(X'\subset X\) with \(X'\cap Y=X\cap Y\),
\[
       \Delta(X,Y)-\Delta(X',Y)
            =[g(X)-g(X')]-[g(X\cup Y)-g(X'\cup Y)]\ge0
\]
by submodularity for \(X\) and \(X'\cup Y\). Repeat for the other set and use nonnegativity. The proviso about the intersection cannot be dropped. For example, on the ordinary tower \(x\equiv y\equiv z\bmod p\) in \(O^3\), the sets \(\{x,z\},\{y,z\}\) have gap zero, but deleting \(z\) from both gives gap one.

For the induction at \(N\ge2\) take the explicit common ambient
\[
       U^{N-1}\times U,\qquad
       I=Q_{N-1},\qquad
       X=I\times U,\quad Y=U^{N-1}\times A_{\rm row}.
\]
These two full strips have gap zero. Here is the full calculation. Write \(U'=U^{N-1}\), \(i=|I|\), \(r=|A_{\rm row}|\), and let \(g',g_1\) be the two factor row functions. The complement of \(X\cup Y\) is \(I^c\times A_{\rm row}^c\). Complementary rows in the product and in the two factors, with determinants included in the full row volumes, give
\[
 \begin{split}
 g_N(X\cup Y)
  &=g_N(U'\times U)+\overline g_N(I^c\times A_{\rm row}^c)\\
  &=|U|g'(U')+|U'|g_1(U)\\
  &\quad+(|U|-r)\{g'(I)-g'(U')\}\\
  &\quad+(|U'|-i)\{g_1(A_{\rm row})-g_1(U)\}.
 \end{split}
\]
The bar denotes the opposite volume in the inverse-transpose row coordinates. The rectangle rules in both orientations apply to the two disjoint groups of positions, and \(I\) is simply a rational row selection of the first grouped list. On expanding, the last expression equals the direct rectangle calculation of \(g_N(X)+g_N(Y)-g_N(X\cap Y)\).

Trim \(X,Y\) to \(I\times R,R^{N-1}\times A_{\rm row}\), respectively. The intersection \(I\times A_{\rm row}\) is entirely retained. The union of the trimmed strips is exactly \(Q_N\). Let \(V_N=g_N(R^N)-g_N(Q_N)\), the unrounded vertical volume. Then the exact trimmed equality yields
\[
\begin{split}
 V_N={}&g_N(R^{N-1}\times R)-g_N(I\times R)\\
      &\quad-g_N(R^{N-1}\times A_{\rm row})+g_N(I\times A_{\rm row})\\
     ={}&b\,V_{N-1}+b^{N-1}V_1 ,
\end{split}
\]
using just the primal rectangle rule on the four terms. Here \(V_1=V(S)\) by the original vertical-kernel formula. Induction gives
\[
                         V_N=N b^{N-1}V(S).                           \tag{3}
\]
Thus only a volume identity, not an interchange of real constrained powers, has been proved or used.

## 3. Round before taking the common kernel

Let \(C_N^{\rm real}\) be the same image as \(C_N\), with unrounded shifts. If \(\epsilon_-=\min\epsilon_{\mathbf i}\) and \(\epsilon_+=\max\epsilon_{\mathbf i}\), termwise inclusion gives the actual common order
\[
                   C_N[\epsilon_-]\ \le C_N^{\rm real}
                                             \ \le C_N[\epsilon_+].
\]
The inclusion applies to the whole image on all \(R^N\) rows at once. The fixed-coordinate vertical kernel on \(Q_N\) is monotone and commutes with a common shift. Its total volume increases by \(b^N s\) under a shift \(s\). Applying this to the two inclusions gives \(V(K_N)+b^N\epsilon_-\le V_N\le V(K_N)+b^N\epsilon_+\). Now (3) gives (2).

The \(b/N\) bound is sharp for this uncorrected one-sided approximation. Take all \(t_i=t\). The powered integral and real images are common shifts of the same unshifted image, so \(V(S)-a_N=b\{Nt\}/N\), even with non-coordinate constraints. The fractional part \(\{Nt\}\) may approach one. Of course the refined bound (2) detects the exact common fractional correction in this case.

The zero-constraint case is just AP-007.17a's ordinary power test: \(Q_N\) is empty. With zero outputs the volume is zero and there is no normalization to perform. Redundant rational equation rows can be removed before forming the test, on the exact tower. If \(B\) has dependent outputs modulo the equations, choose explicit independent rational coordinates on its image and use their number for \(b\). There is no full-row volume on an unmodified deficient output space, and one must not casually remove a row of a congruence modulo \(p^n\). Alternatively, an output floor can be installed as a genuine additional input block, with zero equation columns, when it is part of the presentation.

## 4. A single sufficiently deep integral window suffices

After a common integer shift make \(C_N\) integral, with \(p^cO^{R^N}\subseteq C_N\subseteq O^{R^N}\). Such \(c\) exists by full row rank, integral bounds on the input blocks, and clearing a fixed rational right inverse. To read \(K_N\) at depth \(n\ge c\), compute the mixed-coordinate kernel on \(C_N\bmod p^n\). A representative with mixed coordinates in \(p^nO^{Q_N}\) can be corrected to mixed coordinates exactly zero by subtracting that vector supported on the mixed rows, since the entire depth-\(n\) floor is contained in the common image. Thus this computation gives the actual reduction of (1). Its length minus \(nb^N\) gives the volume in the translated coordinates; undo the integer shift at the end. This is a finite calculation using the declared integral table.

The depth requirement is real. For
\[
 P=\begin{pmatrix}2&2\\1&3\end{pmatrix},\qquad A(x,y)=2x+2y,\quad B(x,y)=x+3y ,
\]
over \(\mathbf Z/4\) the one-factor constrained output is \(2R\), where \(R=\mathbf Z/4\), and its raw squared image is zero. But the modular kernel on the three mixed rows \(AA,AB,BA\) of \(P^{\otimes2}\) still gives \(2R\) on the \(BB\) row. Over the tower \(\mathbf Z_2\) the true output of that mixed kernel is \(4\mathbf Z_2\); the depth-four calculation (where the full floor exists) gives \(4(\mathbf Z/16)\), reducing to zero at depth two as required. This control was found independently in the audit. It excludes replacing the common tower calculation by arbitrary same-depth kernel/tensor identities.

## 5. Replay and scope

Run `node common-witness-power-error46.js` ([checker](common-witness-power-error46.js)). It checks exact integer Smith valuations of the common image and all mixed projections, for non-coordinate equations at primes \(2,3,5\), with unequal shifts, nonunit input blocks, and up to \(27\) common rows. Ground truth in these ordinary one-dimensional input examples comes independently from rational shifts over the standard ramified discrete valuation ring and exact row minors. The errors in the first three examples are \(0,3/17,1/3\). A fourth, with two outputs and \(N=3\), has error \(83/125\), approaching the sharp \(2/3\) bound by changing the common shift. The script also checks empty equation/output sets, unsafe deletion of a common strip coordinate, and the raw residue counterexample at both depths.

The theorem applies wherever the indicated signed rectangle and complementary rules hold on the same labelled system. It does not assert such rules for every abstract input of AP-007.17a, a raw residue-level tensor law, a literal construction of the real constrained tensor object, or a computational cost independent of the equation count.

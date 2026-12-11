# AKS38 — Base-linear total-Cartier residue lift and its exact first multiplicative obstruction

CP-081. Use C36/AP181 at 7bc95ca999f672bbb8e0ff3a3605f090d06f234a, C35/AP176–177, E26/RA191–192, A43/A240, and AKS36. This is an ordinary coherent first-residue calculation on the actual total Cartier equation of the ambient blowup, with the original second unit root. It does not construct an integral supported gauge transfer or either missing cup homotopy.

## 1. The base-linear lift exists without the coherent conductor cost

Keep AP181's actual base root atlas B with r^M=p, M=p^n, b=r^v, v=dl>0, and a the original unit. Work with the actual p-completed ambient algebra A near the strict transform, with V and W invertible, W^M=1-bV. Write f=V^M-a. The strict and total residues and exceptional module are

$$
S=A/(f),\qquad T=A/(b^Mf),\qquad E=A/(b^M).
$$

The exact sequence E -> T -> S of AP181 uses multiplication by f for its first map. We use its actual thick exceptional module, not A/(b). The module S is finite free over B of rank M², with basis V^i W^j for 0<=i,j<M. This is the successive monic presentation of the actual row; V is a unit because a is a unit and W because 1-bV is a unit. Sending each basis monomial to the very same polynomial in T gives a specified **B-linear section** s:S->T of the quotient map. It is compatible with base change in B and with tensoring any pulled-back base-module complex in the derived category. In particular this first residue has a normalized base-linear lift, even at p^n precision. No A-linearity is asserted. Indeed the obstruction to an A-linear section is the extension class 1 in Ext^1_A(S,E)=A/(f,b^M), using the free two-term resolution by multiplication by f. It has exact p-power order p^v on the actual monic root atlas (S is faithfully flat over B). This recovers AP181's integral linear restriction test. The two notions of linearity must not be conflated.

For an actual B-linear trace of the strict residue, compose it with T->S to extend the trace to T. This pairing with s agrees exactly with the given strict trace; this is a coherent module statement only, not a transfer theorem on the supported gauge. It suggests that a comparison after ambient pushforward to the base need not give the forbidden A-linear reverse. The actual scalar comparison, source ideal and both Frobenius arrows still need to be identified. We do not introduce a new arbitrary normalization of the original cup.

## 2. Exact multiplication defect and square-zero exceptional class

Use polynomial representatives in the rectangle of exponents just given. For two basis monomials, put m=i+k, epsilon=floor((j+l)/M), q=j+l-epsilon M. In T their multiplication has W-exponent q and first factor V^m(1-bV)^epsilon. Reduction modulo f gives the representative of the product in S; subtracting it gives f times

$$
Q=
\begin{cases}
\mathbf1_{m\ge M} V^{m-M}W^q,&\epsilon=0,\\
(\mathbf1_{m\ge M} V^{m-M}
 -b\mathbf1_{m+1\ge M} V^{m+1-M})W^q,&\epsilon=1 .
\end{cases}
$$

The terms with false indicators are omitted. This is an exact division in A, with at most one V-wrap for each term. Consequently the defect s(x)s(y)-s(xy) lies in the actual thick exceptional module E by its indicated injection, and is the bilinear extension of Q mod b^M. For instance the product V^(M-1) V has defect f, so s is not multiplicative at any positive depth. In the actual square-zero thickening

$$
T^{(1)}=A/(b^M f,f^2),\qquad J=(f)\subset T^{(1)},\qquad J\simeq S/(p^v)
$$

the defect is a Hochschild two-cocycle with coefficients in the actual S-bimodule J, by associativity. The formula includes the cross term from the second-root equation. This is an explicit correction class, rather than a formal assertion of descent of the two branches.

We can compute its exact additive order as a commutative square-zero extension over B. The two monic equations of S/B give the free relation complex with columns (M V^(M-1),0) and (b,M W^(M-1)) in the ordinary dV,dW basis (interchange rows for the transpose convention). The class of this extension is represented by (1,0) in

$$
\operatorname{coker}\left[
J^2\xrightarrow{\left(\begin{smallmatrix}
M V^{M-1}&0\\ b&M W^{M-1}
\end{smallmatrix}\right)}J^2
\right].
$$

One can see the formula directly, without invoking a classification theorem: the chosen lifts of V,W in T^(1) have equation errors (f,0). Changing them by f times (x,y) changes the errors by the indicated Jacobian. The same calculation for a square-zero pushout by a scalar p^j multiplies the error vector by p^j. Thus a normalized algebra splitting of the pushed extension exists exactly when p^j(1,0) lies in that image. This is also the usual cotangent obstruction in Ext^1_S(L_(S/B),J), since the regular-relation complex represents the actual relative cotangent. There is no inverse of M in this calculation.

On the specified root atlas S is free over the root DVR (or over a p-flat finite free extension of it, including the actual finite splitting chart). The r-adic membership of a unit times a scalar is therefore exact. In J work modulo r^(Mv). Write M=p^n=r^(Mn) as a scalar in the root chart. For j<v, the first equation forces j>=n and fixes x to a unit times p^(j-n) modulo p^(v-n). The second equation can be solved iff b x is divisible by p^n in J. Since the correction to x has strictly greater r-order than its specified leading value, this is equivalent to v+M(j-n)>=Mn. If j>=v the target error is zero. Consequently the exact exponent of the class is

$$
\boxed{h_{\rm exc}=\min\{v,\ \max(n,\lceil 2n-v/M\rceil)\}.}
$$

Here exact exponent means least j>=0 annihilating the **square-zero algebra extension class** by pushout, not least multiplier for all supported cochains. Units V,W only change the elementary coordinates. The argument does not assume S is an integral domain. It uses flatness over the root DVR and monicity on the specified charts. This exponent is not AP181's coherent scalar cost v, nor AP176's finite syntomic mixed-cup order.

On the actual p=5 row l=1 the three endpoint v's are (1,5,2). At M=5 the exponents are (1,1,2); at M=25 they are (1,4,2). They are all positive, so even the first square-zero exceptional algebra thickening has no unscaled normalized B-algebra splitting. This supplies a concrete first multiplication correction to the base-linear residue lift. At fixed v and increasing n the formula eventually equals v; this is a contact cost, not an inexpensive uniform comparison across all triples.

## 3. What is required for the actual supported transfer

This calculation distinguishes three different statements: the false A-linear normalized residue inverse, the genuine B-linear residue section, and the false multiplicative section even to first square-zero exceptional order. Thus a base-linear oriented ambient trace, with coefficient products compared by an actual homotopy, is a more plausible target than another direct ring inverse. To use it in the true supported FW–Nygaard complex one must identify the actual base-linear mapping spectra, construct the correction of the displayed product defect (and of AP176's mixed syntomic Bockstein), and preserve both native endpoint arrows and both marked nullhomotopies on the full total logification. This cannot be inferred merely from the coherent section. Neither an unscaled monoidal lift nor a multiplicative nullhomotopy in the actual supported coefficient is claimed here. RA192's entire saturated row mixing and integral five-adic lisse reference are already available; do not redo them. The original higher supported comparison, independent degree and positive norm costs remain open.

Verification: CP081/check_cartier_correction.js tests the DVR exponent formula on synthetic exact valuation models and the square-zero Hochschild identity on finite monomial tables. These are algebra checks of the explicit proofs, not computations of prismatic stacks or proof of affordable carrying.

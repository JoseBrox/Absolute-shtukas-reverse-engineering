# AHE29 — Exact derivative of the base-linear residue split on the total Cartier chart

CP-H05; H-004, C-039/E-037/D-004. Main CP-082 at a8adec04d058dcc97df31891845b288eeced5bef, AKS28/31/33/36–40; H AHE16–17/23/28. This is a new **ordinary coherent relative derivative** correction on AKS38's actual total Cartier algebra, not an identification of the original higher supported syntomic/FW–Nygaard mapping spectra. All endpoint and exceptional factors below are kept. No higher supported cup homotopy is asserted.

## 1. Actual compatible scaled derivation

At an odd coefficient prime p let M=p^n, r^M=p, b=r^v, v>0 the actual first-root contact (row index included). Use AKS38's ambient p-complete ring A with V,W invertible and W^M=1-bV; f=V^M-a for the actual unit a. Write
\[
 S=A/(f),\quad T=A/(b^M f),\quad E=A/(b^M),\quad
 0\longrightarrow E\xrightarrow{\,f\,}T\longrightarrow S\longrightarrow0 .
\]
The strict S is free over the root-base B with basis V^i W^j, 0<=i,j<M. Denote by sigma:S->T the actual B-linear monomial section of AKS38, and retain its product defect in E. No A-linearity or algebra-section property is claimed.

Vary the actual half-nome at either unmodified endpoint by its actual unit-relative deformation z, as in AKS28/33; keep the base root r and contact b fixed. Thus a(z)=a(0) U_i(z)^ell with actual ratio U_i and row index ell. Let c=(partial_z a)/a at z=0 (or work on the relative disk wherever the same divisibility holds), g=v_p(c) for nonzero c. Work first with the actual evaluated first-order derivation, or equivalently the maps to dual numbers on the corresponding deformed charts. Scale the base variation by p^h and set
\[
 \lambda=p^h c/M,\qquad \nu=b p^h c/M^2 .
\]
There are compatible derivations on the ambient and both residue algebras with
\[
 \partial(a)=p^h c a,\quad \partial b=0,\quad
 \partial V=\lambda V,\quad \partial W=-\nu V W^{1-M}.
\]
Indeed the derivative of W^M=1-bV is respected exactly, and
\[
 \partial f=p^h c f,\qquad \partial(b^M f)=p^h c b^M f .
\]
The second equation retains the full total Cartier multiplicity. Therefore these derivations are defined integrally precisely for the stated fixed-frame lift when lambda and nu are integral. The strict equations force these two root derivatives over the characteristic-zero fraction ring, so the exact minimum integral scaling exponent on S is
\[
 h_{\rm tan}=\max\{0,n-g,\lceil 2n-g-v/M\rceil\}.
\]
This recovers the actual two-root tangent obstruction of AKS31, now on the literal total Cartier chart as well. If c=0 the zero relative lift is available; we only use nonzero c for the table below.

## 2. Exact commutator with AKS38's base-linear section

The monomial lift sigma is B-linear but generally not horizontal. Put
\[
 C=\partial_T\sigma-\sigma\partial_S .
\]
The derivations agree on the base, so C is a B-linear map into ker(T->S)=fE at the evaluated point. For every basis monomial the first-root derivative i lambda V^iW^j contributes no defect. The second-root derivative in T is -j nu V^(i+1) W^j/(1-bV). Use the exact finite geometric identity in T and S,
\[
 (1-bV)^{-1}=\frac{\sum_{k=0}^{M-1}b^kV^k}{1-b^M a},
\]
because b^M(V^M-a)=0 in T, and 1-b^M a is a unit. Reducing the numerator in S by V^M=a and lifting its basis representative introduces exactly one V-wrap for i+1+k>=M. Subtracting gives the actual formula
\[
 \boxed{
 C(V^iW^j)=
 -\frac{j\nu\, f W^j}{1-b^M a}
 \sum_{k=M-i-1}^{M-1} b^k V^{i+1+k-M}.
 }
\tag{29.1}
\]
Here i,j run over the actual basis; the defect vanishes for j=0 and the second-root contribution is essential. Formula (29.1) is exact in T, not just after taking reduced exceptional branches. The associated E-coordinate is the displayed coefficient after removing f and reducing modulo b^M. Its derivative in E has the extra weight p^h c since partial(f q)=f(partial_E q+p^h c q); this must be retained for differentiating exceptional terms.

In particular for i=M-1,j=1 the sum is congruent to 1 mod b, hence is a unit on E; W and the denominator are units too. The coefficient module E has exact scalar length b^M=p^v on the actual root DVR (its reduction is a monic second-root algebra with V invertible and b nilpotent). Thus the monomial section is horizontal for this prescribed derivative exactly when nu is zero in E, i.e. v_p(nu)>=v. The least clearing exponent for this **specific** section and derivative is
\[
 \boxed{h_{\rm hor}=\max\{0,n-g,\lceil 2n-g+v-v/M\rceil\}.}
\tag{29.2}
\]
This is not AKS38's h_exc=min(v,max(n,ceil(2n-v/M))) for the square-zero *algebra extension* class. Nor is it an exponent for all possible homotopy-corrected sections or the higher supported transfer. It is an actual new coherent differential cost of the available monomial section.

At p=5 row ell=1 the three actual half-nome contacts of AKS28 are v=(1,5,2), and their unit-relative derivatives have g=(0,1,0), for root and the two original Frobenius endpoints in that order. The exact table follows:
- M=5: h_tan=(2,0,2), h_exc=(1,1,2), h_hor=(3,5,4).
- M=25: h_tan=(4,3,4), h_exc=(1,4,2), h_hor=(5,8,6).

The zero tangent cost for the first endpoint at M=5 does not eliminate the order-five horizontal cost. Converting to the *unscaled ordinary* reduced cusp displacement of AHE23 divides the actual unit-relative derivative by the reduced coordinate, of p-valuation one, so g decreases by one. The h_tan and h_hor entries in this table then increase by one; h_exc is unchanged. This first-order conversion is separate from the order-five polynomial map costs of AHE23. No identification of unequal-depth endpoints is used.

## 3. Differentiated product and the independent residue direction

Let Delta(x,y)=sigma(x)sigma(y)-sigma(xy), the actual product defect of AKS38. For the actual derivations and any x,y in S, the exact identity in T is
\[
 \partial_T\Delta(x,y)-\Delta(\partial_S x,y)-\Delta(x,\partial_S y)
 =C(x)\sigma(y)+\sigma(x)C(y)-C(xy).
\tag{29.3}
\]
This follows by the Leibniz rule and the definition of C. When reduced to the square-zero exceptional module of AKS38 it is the explicit Hochschild coboundary of the derivative correction. It keeps both the actual product defect and the actual derivative of the exceptional factor. It applies to each of the two product inputs separately on the same full algebra; it is **not** a construction of their given higher syntomic cup nullhomotopies. In particular it cannot replace the simultaneous marked fiber of AKS36 or the actual AP176 mixed Bockstein.

At p>=5 the enhanced cusp has independent coordinates D=c4³-c6² and Z=c6-T c4 (AHE8). Here T in this sentence is the splitting coefficient 12m-b2, not the total residue ring. In the actual reduced splitting chart Z=p Z', holding moduli fixed and varying Z' gives d m=-p dZ'/(12c4), since c4 is a unit. In the actual pure lattice (p w,beta) of AHE17/AKS37 this changes the chosen primitive complement by the integral unit shear -dZ'/(12c4) times p w, preserving the pure cup. The geometric smoothing/log direction acts through the actual a_i(z) and the formulas above. The splitting-torsor direction does not change a_i or the two root equations when the base moduli are fixed. These are independent relative operations; one cannot identify them after the reduced pointed FW map has lost a direction (AHE16). No actual endpoint map on Z' compatible with the original higher coefficients has yet been constructed by this calculation.

**Exact remaining comparison:** use (29.1–3) with AKS38's full product class, AKS39's ordinary finite-flat excision in its stated scope and AKS40's genuine full-order unsplit exceptional Kummer restriction *before* adjoining W. On the split algebra used here W trivializes that particular Kummer torsor, so the correction and descent data must still be carried; no contradiction to AKS40 or assertion of a higher nonzero cup follows. Preserve A240's full thick odd-Tor unit, AP176's separate mixed syntomic cup, AP177/AP181's actual total Cartier support and RA191/192's full derived overlap and saturated row mixing. To finish C-039/E-037 requires identification of actual base-linear supported mapping spectra, two genuine endpoint and source-ideal maps, and simultaneous correction homotopies on both marked cup targets. The ordinary coherent formulas do not supply those homotopies or an independent real norm for the full marked D² cup. AHE23's pure real-line estimate remains only at its actual scope.

Exact checks: the checker in CP-H05 verifies the geometric-series subtraction identity for all i at M=5,25 (30 symbolic identities), and computes the displayed valuation table from AKS28's pinned v,g. Formula (29.3) is proved algebraically above. No new computation of actual prismatic mapping complexes, local Artin digits or higher supported cups is claimed. No gate passed.

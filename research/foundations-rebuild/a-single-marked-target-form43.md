# A single marked target form for retuned OR3 repairs

This is a fixed-carrier comparison, not a reconstruction of other correction families. It keeps the old 85-reader boundary, the six target catalogue rows, the four physical poles, the actual short \(A\) vector \(U=(172,-97,214,295)\), and the actual \(A,B\) shapes. The sources are [ROBUST42](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/cb3b96a96afe5b4df8c4ca742f634a250582418c/research/foundations-rebuild/retuning-the-two-or3-landings42.md) (proof blob 648c0c5574beb4baa2afe196d692b06f1ae8b405, replay 0dd8ba279b30ea019bf526e14f6d821315482851), its sibling [OBSERVABILITY42](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/cb3b96a96afe5b4df8c4ca742f634a250582418c/research/foundations-rebuild/what-the-pre-routing-equations-read-at-depth-two42.md) (blob 9676acda1b17d95bbce35684a0f3e719f68ad826), and [ASSIGN41](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2fae15bda7ad034de20615177d78acddf4351019/research/foundations-rebuild/rebuild-or3-routing41.js) (replay blob 4005dc3175af88dd566d20477c1164f832d1f42c). We use the previous blind old stock and response, not the held-out routing file, three passive readings, or a new \(A\) vector or K shape.

## 1. Physical roles and target form

Keep old stable readers \(0,\ldots,74,171,\ldots,180\) in order, renumbered \(0,\ldots,84\) inside the target form. Append six marks \(\Gamma_t\) named by their old destinations \(t=(4,5,6,7,10,11)\), then \(a,b\). The old Gram is the restriction to those 85 rows and the six individual target preimages, the old QH rows and \(e_{99+t'}\) in the native raw GG respectively (\(t'\) is a zero-based catalogue index). The old rows do not involve those catalogue axes. No passive receiver is assigned to a target by forming this Gram.

The two added marks \(a=A_{83}/2,\ b=A_{91}/2\) remain the literal integral stable half-ports **of receiver 0**, even when its old destination changes. At each rebuilt pole \((f_3,a,b):D\to\mathbf Z^3\) is split surjective on the stable raw domain. Division by two occurs there before reduction. In each corrected copy let \(A_i,B_i\) be its two old K reader axes, at old positions \(77+2i,78+2i\), \(i=0,\ldots,3\). Direct evaluation on the independently rebuilt K reader rows gives \(A=(2a,0)\), \(B=(0,2f_3)\). In particular \(A\) has neither a \(\Gamma\)-component nor a \(b\)-component. It contributes \(2U_i a\) in the old \(A_i\) row for every active destination, and both shapes annihilate the same literal raw dyadic testers. The fixed raw \(\phi\) arrows remain in the physical system even though \(\phi\) vanishes on the stable rows.

Write \(C(W)\) for the resulting 93-reader target form with \(2\sum_t W_{it}\Gamma_t\) in the old \(B_i\) row and the true negative transpose opposite. An actual ROBUST42 parameter choice \(r,\beta,\gamma\) uses \(W_{i,r(0)}=\beta_i,\ W_{i,r(4)}=\gamma_i\), all other entries zero. The larger six-column parameter array is a calculation on the target form, not a new claim about permissible raw arrows. The actual signed 181-reader form factors exactly as
\[
H_r=M_r C(W)M_r^{t}.
\]
Here \(M_r\) is the identity on the 85 old marks, sends \(f_j\) to \(\Gamma_{r(j)}\), and keeps \(a,b\) on receiver 0. Its integral split follows from the primitive local mark map and old identity. The expression follows by evaluating each old catalogue arrow and actual \(A,B\) corrections. It retains the true marked outputs and all their reductions, not only ranks.

## 2. Exact old radical and integral lifts

Let \(L\) be the old 85-by-85 form and \(N\) the old coordinates except the four \(B_i\). Both \(L\) and its principal restriction to \(N\) have rational rank four (the restriction has Smith \(1,1,7,7\)). If a row supported on \(N\) annihilates that restriction over \(\mathbf Z\), it annihilates all of \(L\): the columns indexed by \(N\), restricted to these rows, span the rational column space, so vanishing on them forces vanishing on every old column. This is a rational rank argument for the **integral** radical, not a claim that its reduction equals the entire kernel of \(L\) at 7.

For the integral old radical supported on \(N\), its exact image in the right marks \((v,a,b)\) is
\[
 \big\{(v,2Y\cdot v,0):\ v_4\equiv v_5\equiv v_7\pmod2\big\},
 \qquad Y=(-2,-9,37,-17,7,-83).
\]
Here the subscripts on \(v\) are the old target names. All 77 generators of the integral radical give the displayed relations. Conversely the following six rows in \(v\), with \((a,b)=(2Y\cdot v,0)\), each come from it by exact integral coordinate solving:
\[
 (1,1,0,1,0,0),\ (0,2,0,0,0,0),\ e_2,\ (0,0,0,2,0,0),\ e_4,\ e_5
\]
where the subscripts on \(e_j\) in this display are zero-based coordinate positions. These generate all the stated parity rows and have index four in the saturation. This is a sharp description **of old, \(N\)-supported shears**, not of every isometry. The factor 2 in the actual \(B\) shape is meaningful: for example \((9,-2,0,0,0,0)\) by itself violates that parity condition.

Here is also a direct integer certificate for the lifts needed below. Set \(u=(4,-1,0,0,0,0)\), so \(Y\cdot u=1\). Take the five basis rows \(k_0=(9,-2,0,0,0,0)\) and \(k_{t-1}=e_t-Y_tu\), \(t=2,\ldots,5\) in zero-based positions. In common support order \((81,60,8,53,76,58,28,77,83,79,61,59,75,36,34)\) on the old readers, the following are five lifts \(\ell_q\):

```
678 6085 -166 4201 -1615 1884 -144 -694 -29 177 -2100 2100 110 72 -72
-539 -4012 2790 -3327 1233 -684 25 283 129 -295 1663 -1663 -200 -13 13
-193 -2151 -1133 -1239 490 -912 81 328 -44 22 619 -619 22 -40 40
291 2926 -3308 2745 -809 180 49 -257 -7 165 -1373 1373 96 -25 25
92 -1178 -4455 95 -50 -1274 129 489 -244 328 -48 48 244 -64 64
```

Direct multiplication against all 93 columns gives \(\ell_q C(W)=(0_{85},2k_q,0,0)\): it suffices to check at a reference \(W^0\) because the lifts use no \(B_i\) rows. Even though some lifts use A axes, they do not pair with the additional \(a\) column.

## 3. Universal polynomial normal form

Use the nominal short rectified \(W^0\) at target slots 4 and 10; put \(C_0=C(W^0)\) and \(T=(-16,10,-13,28)\). For arbitrary \(W\) in a commutative ring \(R\), put
\[
 \eta_i=Y\cdot W_i-T_i,\qquad
 \delta_i=W_i-W_i^0-\eta_i u .
\]
Then \(\delta_i\in\ker_R Y\). Its coordinates in the five displayed basis rows are \((\delta_0+4\delta_1,\delta_2,\ldots,\delta_5)\), where the subscripts here are local coordinates in a single row. Indeed after subtracting the last four contributions the remaining \((x,y)\) satisfies \(2x+9y=0\), hence \((x,y)=(9,-2)(x+4y)\) in any ring.

Let \(E\) be zero except in the four \(B_i\) rows, filled there by those five coefficients times the five old lifts. Its columns are old non-B, so \(E^2=0\). Put \(u_\Gamma=u\) on the six right axes, zero elsewhere. With \(\wedge\) in the oriented row–column order there is a literal identity
\[
 C(W)=(I+E)\left(C_0+2\sum_i\eta_i e_{B_i}\wedge u_\Gamma\right)(I+E)^t .
\]
Indeed \(EC_0\) is supported on \(B_i\) by \(\Gamma\) and contributes \(2\delta_i\), \(C_0E^t\) is its negative transpose, \(EC_0E^t=0\), and \(E\) annihilates the defect block. The inverse coordinate shear is \(I-E\). It fixes all right marks and preserves the 85-by-85 old skew matrix, although it need not fix individual old B output coordinates. At a fixed routing it can be extended to shear only the old coordinates of the actual stable reader, leaving the literal raw OR3 receiver variables and testers unchanged; when comparing nonzero outputs the corresponding old output change must also be made.

This is polynomial over \(\mathbf Z[W_{it}]\) and works over all base rings, including nilpotents. The universal response-zero coefficient ring is a polynomial ring over \(\mathbf Z\) in twenty variables. For a fixed actual ordered active pair, substitute support at those two slots; the response-zero coefficient ring is \(\mathbf Z[\beta_i,\gamma_i]_{i=0}^3/(Y_{r(0)}\beta_i+Y_{r(4)}\gamma_i-T_i)\), polynomial in four variables over \(\mathbf Z\) by coprimality. On each, every response-zero choice has the same constant marked target form. There is deliberately **no arbitrary-ring converse** to the integral response iff: changing just the first target-5 weight by one makes an odd nonzero change of response, while the actual form is unchanged modulo 2. Off locus retain the displayed defects rather than declaring the kernel constant.

The reference \(C_0\) has 16 unit nonzero factors, so its kernel is split and commutes with every base change. Its projection to \((\Gamma,a,b)\) is generated by \(e_b\) and \(7(-2Y,1,0)\), computed by tracking the actual integer kernel. The mark-preserving shear gives the same projection everywhere on the response-zero locus, including each prime and depth, with the factor 7 reduced rather than divided out. The physical receiver read remains \(\Gamma_{r(j)}=f_j\). Hence the slope \(f_0=-2Y_{r(0)}a\) can change even though the target form and the physical half-port \(a\) are constant. The same marked target form does not identify different active assignments with the receiver names held fixed.

## 4. Hostile raw unequal clocks

Take the actual nominal and seven-locked retuned choices on the independently reconstructed pole-8 and pole-1 charts. Their route lists are \((4,5,6,7,10,11)\), \((5,4,6,7,10,11)\); AB is the literal word arrow with axis images \((8,4,2,1)\). The gauge increments of \(a\) are \(7t_A,7t_B\); those for receivers 0 and 1 are \((28,126)t_A\) and \((126,28)t_B\). Use \(d=-e_{40}+e_{42}+e_{43}+e_{44}+e_{45}\) in chart A, receiver 0, with actual \((f_3,a,b)=(1,0,0)\) and zero probes, and zero reference elsewhere. Desired returns are the signed images of these references, with a stated scaling of \(d\).

At 7, local depths \((4,3)\), scale 49, share receiver 0 at clock 3 and receiver 1 at clock 2. Equality of \(a\) gives \(t_A=t_B\bmod49\); receiver 0 then asks \(49-98t_B=0\bmod343\), so \(t_B=4\bmod7\). The other edge holds at clock 2. Raising receiver 1 only to 3 asks \(98t_B=0\bmod343\), incompatible. Both isolated edge tests are feasible in the mixed routing; if both sides kept the same original route, receiver 0 alone would already fail at clock 3. At 2, local depths \((3,2)\), scale 2, clocks \((2,1)\) work with an odd shared gauge; raising the second to 2 forces even parity, again while both marginal tests pass. The 2-adic problem specifies zero probes, so its stable domain is exactly the zero-probe part of the actual raw kernel.

The checker imposes all 64 literal physical coordinate equations per shared receiver at the actual lesser clock and both full signed output conditions at their respective higher clocks. It does not impose the scalar marked criterion as its raw membership test. The scope is these old readers, physical charts and fixed shape family, not the ambient stock or changes of \(A\)/K shapes.

## Replay

Run the standalone checker as


```
node check-or3-universal-repair-target43.js rebuild-or3-repair-robustness42.js rebuild-or3-routing41.js ../intrinsic-comparison
```


It pins the ROBUST42 replay (SHA-256 7151c72dc69bcd5285f93a6a778127ef4875258d59717cb2e3b4292d1a33e0a0), which pins ASSIGN41 and its native source inputs. No hold-out routing file can be read. The exact proof is the polynomial identities and integral certificate; the finite raw tests stress the distinction between target and physical marks.

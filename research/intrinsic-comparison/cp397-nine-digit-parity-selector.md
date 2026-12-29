# CP397: exact finite cross repair with nine dyadic selector bits

**G2740.** The exact finite repair of [G2720](cp397-finite-cross-recompletion.md) can be chosen so that the inactive output parity pair depends only on the active \(\kappa_A\bmod512\), together with the original labels \(\lambda,\ell\). This beats an unrestricted residue-fibre choice for the parity selector. The orientation assignment is still allowed to read finer data. [G2730](cp397-three-digit-selector-obstruction.md) rules out three old joint dyadic digits even when orientation is free; the minimum for selectors allowed to read both old records is open. Nine digits are sharp if the only numerical input is the active \(\kappa_A\), with the original labels also given.

As in G2720, \(A\) is unchanged, and the repaired \(B^*\) is a permutation of the literal inactive records in each fixed phase \((\lambda,\ell)\), preserving the full old *signed* odd tuples pointwise through the tested depths. It commutes with the actual sign action, returns the same phase, and has zero in all four entries of the centered finite cross matrix. It need not preserve the old orientation on each point. We claim a nine-digit bound for the **two output parity choices only**, not that the whole output or its orientation factors through that cap, and not a same-depth map.

## 1. The bit rule and zero \(\kappa\) cross

Use the notation of G2720, with \(Q=7^4 11^4 19^4 23^4\), \(l=k\oplus\ell\), and \(\sigma\) the odd block swap. The old inactive \(\kappa\)-offset is \(2l+(h\oplus\ell)\). Put \(k_*=1\oplus\lambda\oplus\ell\). In the affected cells \(k=k_*\), the old inactive unsigned \(c\)-offset is \(2h+1\). Elsewhere it is even. When writing \((H,K)\) for the new bit pair, define the output phase by \(L=K\oplus\ell\) and reconstruct the two signed integers from the chosen offset \(o=2H+K\), the old signed odd pair \((a,b)=B\bmod Q\), and the chosen inactive orientation. For every choice of offset and orientation this reconstruction is unique.

Start with baseline offset arrays, indexed by \(2h+k\):
\[
 F_0=(2,0,1,3),\qquad F_1=(0,2,3,1),
\]
using \(F_{k_*}\). At a fixed signed odd fibre \((a,b)\), assign the eight baseline outputs with their old inactive orientations. This is a permutation of the eight target representatives. On the affected cells only, permute the two *complete* baseline representatives associated to \((h,r)=(0,r)\) and \((1,-r)\), where \(r\) is the old inactive orientation, when the first row's \(u\bmod128\) belongs to
\[
 S=\{0,49,64,112\}.
\]
Inside this fibre the two paired \(u\)'s are complementary \(u, Q-1-u\): the defining arguments of \(\sigma\) are \((rb-1)/4\) and \((-rb-3)/4\), whose sum is \(-1\), and \(\sigma\) commutes with complement. Thus the bit decision on the second row is read from \(u\bmod128\in (64-S)\bmod128\), since \(Q\equiv65\bmod128\). Both decisions use only \(\kappa_A\bmod512\) and the given labels. Under simultaneous sign change, \(b,r\) both change sign, so these paired swaps commute with the actual sign. Swapping complete outputs, not just offsets, preserves the whole signed inactive pair law in each fibre.

Write \(Q=128N+65\). The selected \(u\)'s have number \(m=4N+3\), and sum \(256N^2+353N+113\). Consequently
\[
 W=\sum_{u\bmod128\in S}(8u-4Q+2)=2Q .
\]
Each baseline \(\kappa\) covariance is \(1/2\): within each old cell the two cores have independent uniform values, and the four offset dot products give \(\bigl(\sum_{j=0}^3 j F_{k_*}(j)-9\bigr)/4=1/2\). The two affected target offsets have difference \(F_{k_*}(k_*+2)-F_{k_*}(k_*)=-1\). The paired switch changes the covariance by \(-W/(4Q)=-1/2\): before averaging, the difference of the two active \(\kappa\)'s at complementary cores is \(8u-4Q+2\). The output \(\kappa\) is now fixed for the rest of the proof and its cross is zero.

In the unaffected bit cells the output \(H=h\). In affected cells the output is \(H=1-h\) before the switch and \(H=h\) for the switched points. Thus the number of odd \(c_A c^*\) products over the sign quotient in the phase is \(Q^2+mQ\): the old odd \(h=1\oplus\lambda\) contributes \(Q^2\) unaffected points and \(mQ\) switched ones. It is even. Subsequent orientation swaps do not change this parity.

## 2. Arithmetic of orientation reassignment

Use \(1\le b\le (Q-1)/2\) as the nonself sign-quotient representatives of the inactive signed odd \(c\) residue, with all eight associated points for each \(a\); at \(b=0\) choose one point per actual sign orbit. The total is \(4Q^2\) orbits. For each nonself \((a,b)\) and target offset there are precisely two assigned inputs. Reassigning the two orientations exchanges their two actual \(c\) outputs \(c_+>0>c_-\), keeping all other output data including their signed value modulo \(Q\). Individual orientation may change, but for each swap perform the opposite-sign conjugate swap at \(-b\). At \(b=0\) one may freely orient the target pair on each sign orbit. These operations remain literal permutations.

The normalized numerator
\[
 Z=\frac1Q\sum_{\text{sign quotient}} c_Ac^*
\]
is integral. Indeed the old (unchanged) \(B\) has numerator \(\pm5Q^2\) before division by \(Q\) by G2700, and the signed odd cap is unchanged pointwise for all assignments. Also \(Z\) is even by the preceding count and \(Q\) is odd. With two active signed values \(X,Y\) and target outputs \(c_+,c_-\) in a nonself pair, its two choices have midpoint \((X+Y)(c_++c_-)/(2Q)\) and opposite deviations of magnitude \(\lvert(X-Y)(c_+-c_-)\rvert/(2Q)\le32Q\).

We first choose a deterministic bounded-residual orientation assignment. Reserve the unaffected old odd cell \(h=1\oplus\lambda,\ k=1-k_*\). Its matching output is odd, and for fixed \(a\) it has input signed values \(\pm C_w\), \(C_w=4w+e_A\), where \(w\) is fixed by \(a\) and \(e_A=2\lambda+1\). Its target positive magnitude offset \(e\) is \(1\) or \(3\). Use only those nonself \(b\)'s for which the target gap is \(2Q\). To count these, let \(v=(b-e)/4\bmod Q\); the negative orientation magnitude has core \(((Q-e)/2-v)\bmod Q\). The gap is \(2Q\) precisely if \(v\le (Q-e)/2\). This property is invariant under \(b\mapsto Q-b\), and gives at least \((Q-3)/4\) nonself sign-conjugate pairs. Choose alternating orientations in increasing \(b\) for this reserved group at each \(a\). Each contribution to \(Z\) is then \(+2C_w\) or \(-2C_w\), and the residual in that bucket has magnitude at most \(2 C_w\); the sum of these bounds is at most \(8Q^2\). Both signs of later correction remain available at least \(\lfloor(Q-3)/8\rfloor\) times at each \(w\).

For every other pair choose one of the opposite deviations greedily to keep their running sum in \([-32Q,32Q]\). At \(b=0\) treat the two choices as opposite deviations from zero, at most \(16Q\); they are included in this bound. Unaffected pairs have midpoint zero. At an affected target offset and fixed nonself \(b\), the two input signs are opposite: pairing the two rows in the bit switch preserves the active sign \(s=r(-1)^{h+k}\), so each original output bucket retains its two opposite input signs. These choices of rows depend on \(b\), not on \(a\). Summing \(X+Y\) over all \(a\) gives \(0\) or \(\pm Q\), since in each input row \(w\) is uniform and the two possible \(e_A\)'s differ by one. The target signed midpoint \((c_++c_-)/2\) is independent of \(a\) and has magnitude at most \(4Q\). There are at most two such target offsets per sign-quotient \(b\). Summing the resulting bounds gives total midpoint magnitude at most \(4Q^2\) after division by \(Q\). Therefore the chosen orientation assignment has \(\lvert Z\rvert\le12Q^2+32Q\).

## 3. Exact residual correction without changing the bit rule

If \(Z\equiv2\bmod4\), use one orientation swap in the affected odd target at \(a=0,b=1\). In the \(h=0\) affected row the two old orientation choices have \(u\bmod128=0,96\): their cores are respectively \(0,(Q-1)/2\), fixed by \(\sigma\). Exactly one belongs to \(S\). Thus at the affected odd target the two input \(h\)'s differ, so \(X-Y\) is odd, while the target odd orientation gap is \(2Q\) or \(6Q\). This changes \(Z\) by \(2\bmod4\), with magnitude at most \(48Q\), without touching the reserved unaffected group. The resulting integer \(Z/4\) has absolute value \(<5Q^2\) on this actual \(Q\).

In the reserved unaffected group, an orientation flip changes \(Z/4\) by \(+C_w\) or \(-C_w\). For each \(w\), there are more than \(Q/10+100\) copies of either sign (from the exact count above). Use no more than \(\lfloor Q/10\rfloor\) flips of the required sign at each of the 20 largest \(w\)'s, stopping once the absolute residual is below \(4Q\). Each such \(C_w\) exceeds \(3Q\), every \(C_w<4Q\), and these slots have total capacity exceeding \(5Q^2\). So while the residual is at least \(4Q\) a step cannot overshoot. Each bucket keeps more than 100 fresh copies of each sign. One further progression value \(C_w\) not exceeding the residual makes the error at most \(3\) (omit if the residual is below the first value). For \(e_A=1\), \(C_0=1\) gives unit corrections. For \(e_A=3\), \(C_0=3,C_1=7\) give \(1=7-3-3\) and its negative; at most nine swaps finish. All swaps may be chosen in a fixed order among fresh unused sign pairs. This defines a deterministic finite repair without sampling or additional records.

The signed cross is now exactly zero. Sign equivariance makes both mixed entries zero and keeps both signed means zero. The [exact certificate](../../computations/support/cp397-nine-digit-parity-selector.js) checks the selected residue sums, phase-specific bit map and covariance, the reserved counts and gaps, and the odd-target modulo-four escape. The orientation scan and correction are proved by the explicit bounds above, not claimed to have been run over the full packet.

This bounds the information needed for the parity selector in a finite native example. It does not bound the information needed for the orientation, show a same-depth lift, repair higher-view Grams, or transfer source arguments from a finite uniformity check.


## 4. Sharpness when the only numerical input is active \(\kappa\)

For active-only depth \(t\), with \(3\le t\le8\), set \(T=2^{t-2}\), so the input consists of \(h,k,u\bmod T\), and \(Q=TN+1\) (use a new \(N\) in this section). For one target offset write its indicator on the \(4T\) columns indexed by the old inactive magnitude offset \(e_B=1,2,3,4\) and \(x=u\bmod T\). At each signed inactive odd \(b\), the eight preimages use
\[
 u=\sigma((rb-e_B)/4),\qquad r=\pm1 ,
\]
and their indicator count is two, independent of \(a\). Over the 458 actual \(b=0,\ldots,457\), the modular ranks of the integer row-count matrices at \(1009\) are \(4,9,19,39,79,159\) in increasing \(t\). This is a rational lower rank certificate. The following full-fibre affine family has exactly \(2+T+(T-2)/2\) independent rational parameters:
\[
 X_1(x)=f(x),\qquad X_3(x)=1-c_2-c_4-f(-x),\qquad
 X_2(x)=c_2+A(x),\qquad X_4(x)=c_4,\quad A(-x)=-A(x).
\]
Indeed, pairing \(e_B=1,3\) across opposite orientations, or pairing the two orientations for \(e_B=2\), gives complementary \(u\)'s; since \(Q-1\) is a multiple of \(T\), their \(x\)'s are negatives. For \(e_B=4\) the constant solves the two occurrences immediately. The dimension equals \(4T\) minus the certified rank, so this family is exhaustive. For binary indicators, \(c_2=X_2(0)\) is binary and the two binary values on \(x,-x\) sum to \(2 c_2\), forcing \(A=0\). Also \(c_4\) is binary. As in G2730 the two even-\(e_B\) cells have distinct fixed targets, and only the two odd-\(e_B\) rows can switch their remaining two targets, using a subset \(E\) of residues and its reflected subset.

For \(\epsilon=\mathbf1_{0\in E}\), the switch moment \(W_E=\sum_{u\bmod T\in E}(8u-4Q+2)\) has exact form \(NC-2\epsilon\), where \(C\) is the sum of the coefficients \(-2\) at \(0\) and \(8x-4T-2\) at \(x>0\) over \(E\). This is the arithmetic progression calculation of §1 with \(Q=TN+1\). Zero \(\kappa\) cross requires \(Q\mid W_E\), since the two output offsets differ by at most 3. Multiplying by \(T\) gives \(C+2\epsilon T\equiv0\bmod Q\). The absolute bound \(4T^2+4T<Q\) forces equality to zero. Hence \(W_E=-2\epsilon Q\), exactly the effect on \(\kappa\) of never switching or always switching: for a full switch \(\sum_{u=0}^{Q-1}(8u-4Q+2)=-2Q\).

In either case the equivalent constant permutation has zero \(\kappa\) cross, hence is a signed exchange of the two bit characters as in G2730. Its output high bit depends on \(k\) only. Both targets of the possible switch have the same \(k\)-row in the source, so have the same output \(H\); partial switching cannot change this parity. The signed \(c\) numerator then still has exactly \(Q^2\) odd contributions on the sign quotient and is not zero. The smaller depths are ruled out by projecting to depth three. This sharpness does not rule out a shallower selector reading both old records, or one allowed additional numerical information.

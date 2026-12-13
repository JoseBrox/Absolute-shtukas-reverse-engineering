# CB109 — Independent IR17 mask replay and obstruction to the same next-digit method

CP-083, BN-05/F0.5c-A. Pin independent IR79 head 328e472550620b4750ca10b53ce7845e4556503f, specifically IR15–17 (notes 16–19), A211, CB76, A43–45 and A210. The reported AT-1 result is v2(b)=2 and zero exact two-zero ideal. On its arithmetic inputs the integral Smith conclusion (4,32) follows immediately: eta(y1)=4, eta(y0)=0, H'(y0)=32u with u a unit, H'(y1) divisible by 4, and Z'(y1),Z'(y0) divisible by 8,32 respectively. Z' is an integral linear combination of the first two rows. This is a fixed-fiber result, not a source of independent positive degree.

## Independent finite verification

Using the actual two odd marked frame cosets and real matrix of IR17o.3, independently expand the fourth symmetric dual action modulo 1024. The homogeneous difference of two integral lifts has pointwise reduction zero modulo eight. Its five projected values are 32 times binary entries modulo 64, in row order (P0,P4,PSigma,P1,P3) of IR16. Over Z/1024 solve
(1-D_I^p)v_F+(D_F-sum D_I^j)v_I=0,
128v=0, 16 P_i v=512 x_i, using the real involution equation at infinity. Normalize by two-sided pivot elimination over the local principal ideal ring. The zero rows of the diagonalized system give all binary linear constraints: any smaller nonzero pivot divides the 512-multiple. Both frame cosets have identical homogeneous pattern spaces, of sizes 32 at each odd p and 4 at infinity. Our independent implementation checks the diagonal shape. The IR17 local masks (10,11),(12,4),(6,4),(6,0),(11,11),(2), in order 3,5,7,17,43,infinity, annihilate all those spaces. The 35 columns of the rational S-unit basis reproduce exactly the dyadic functional of IR17o.1, including the actual cusp unit in the Frobenius bit.

This independently confirms the linear part of IR17. Reading its dyadic and odd arguments, the common Weil-pairing exponent is essential: the conditional labels (7,9) or (15,1) make the two varying contributions at 5,7 cancel. The nonzero digit is reported on the pinned arithmetic inputs. The complete root-phase values, strict 119/714 integral-boundary proof, original dyadic moment formula, and original IR15–17 scripts have not been independently reexecuted/certified end to end here. Retain scoped review rather than silently marking all arithmetic assumptions accepted.

## Exact limitation for the next digit

IR17's dyadic computation gives Z'(V)/8=(V4/8,2)_2 modulo two, V=Y/4, using the actual Z' correction vanishing at this precision. In the fixed dyadic orientation P4* of IR16.5 reduces to 32h15 modulo64 (m=0 mod8, B=j=0). Since mu is an eighth power at two, the local h15 character comes from 160+215s with s²=119/215. Here s=±1 mod16, so that odd unit is ±1 mod8 and its Hilbert symbol with 2 is zero. Hence the next d/4 bit of the prescribed integral lift is the functional (alpha4,2)_2 on the new binary projection differences, by IR15's primitive-kernel normalization. No dependence on the sign of the norm partner survives this local symbol.

There is **no** combination of the same odd/real homogeneous constraints which recovers that functional. Indeed the tuple of rational squareclasses in the five projection slots
$$
(1,10,6,15,1)
$$
has homogeneous local patterns (bit mask in the specified row order)
$$
\begin{array}{c|cc}
3&12&12\\5&0&10\\7&6&0\\17&6&0\\43&0&0\\\infty&0&-
\end{array}
$$
in both frames. All are in the computed homogeneous spaces. The change in (alpha4,2)_2 is (10,2)_2=1, whereas IR17's functional is unchanged. Equivalently the binary linear system for masks annihilating the homogeneous spaces and realizing the d/4 functional has rank 53 in 55 local slots and is inconsistent. This explicit rational-character direction can be added to *any* solution of the necessary odd/real affine equations without changing the lower projections or pointwise mod-eight constraints. It need not lift to an actual global dual cocycle. It shows exactly what cannot be deduced from this system alone, even keeping the actual reference phase constants. The dyadic or new global arithmetic constraints, not another search of the same mask space, must resolve the bit. IR18's epsilon also remains open.

Reproduce: node computations/CP-083/ir17-mask-audit.js (independent JS implementation, exact modular integer and BigInt binary arithmetic, executed). This is not a replay of the actual phase calculation. All statuses are on the stated inputs.

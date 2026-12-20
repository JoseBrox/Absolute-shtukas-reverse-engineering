# The weight lattice for repairing one marked K–OR3 return

**Euler's team. Outstanding scoped arithmetic classification, independently replayed.**

This is a numerical classification after the labelled K-side construction, on the same entry-11 old comparison and the same 181-reader domain. The five seeded mediation data, the existing old arrows, the structural released fourth heads, and the actual labelled A/B repair shapes are fixed. The native packed numerical repair weights are **not** read by the construction. The old stable form is pinned at commit `c0f393b98f966e9a48aa042d21852684ad008264`, checker blob `984bad3db25c0fa9158bcd861f72a9f73ff74a09`; the labelled construction supplies A and B. All new blocks use their true signed mates. Their strict-head and mark-carry equations are linear in the block entries, so arbitrary integral weight choices preserve these equations. No statement below optimizes across other raw block shapes or changes of carrier.

## 1. Complete weight criterion

Let four last K copies have a common single receiver for their A blocks, at any one of the six actual OR3 receivers. Write their A weights as an integer vector a. For each of these four copies, let b_i be its row of six independent integer B weights. A blocks affect the named e83 reader; B blocks affect the named e67 reader. For a nonzero, rational rank 16 is equivalent to the following conditions.

$$
\begin{gathered}
 a=mU+4dW,\qquad
 U=(172,-97,214,295),\quad W=(-122,329,-159,1522),\\
 Y=mY_0+dY_1,\qquad T=mT_0+dT_1,\qquad
 Y\cdot b_i=T_i \quad (1\le i\le4),\\
 Y_0=(-2,-9,37,-17,7,-83),\quad Y_1=(-1862,660,920,-282,676,-2520),\\
 T_0=(-16,10,-13,28),\quad T_1=(267,372,521,370).
\end{gathered}
$$

Absent these conditions the rank is 18. Given m,d not both zero, integer B rows exist exactly when m/gcd(m,d) is odd. For every solution of the four equations its full alternating Smith type is
$$
 \begin{cases}
  J^8\oplus0_{165}, &m-4d\ne0\pmod7,\\
  J^7\oplus7J\oplus0_{165}, &m-4d=0\pmod7.
 \end{cases}
$$
This characterizes the all-prime, all-depth unit repair in the declared family. A=0 cannot repair prime 7, with or without B weights in this family.

## 2. Derivation from the frozen old form

Use L for the old alternating form on the 85 readers left after suppressing the six OR3 packets and C for its cross to the six primitive old OR3 reads f3. The OR3–OR3 block is zero. Reading the physical A shape against the sixteen actual stable OR3 readers, its old-read pivot at index 4 is zero and its independent part is twice a primitive covector with value -2 at index 6. The B reading is exactly 2 f3. Both actual dyadic test rows are killed by both shapes. The same integral row operation in a receiver subtracts its index-4 row scaled by f3 from every other row, then uses index 6 to clear the A read. Thus the 181 matrix is a 92 matrix plus 89 zero directions, by integral equivalence. There are 85 left readers and seven right reads, the first six old and one extra; the right-right form is zero before clearing L. The compressed extra cross column is -2a on the four e83 rows and zero elsewhere. The B cross adds 2 b_ij on the e67 rows against the six old reads. The dyadic pp equations are the original ones.

The old rational L rank is 4; select its columns [8,28,34,59] in the compressed left numbering. On the first 77 uncorrected left rows, these columns and the six C columns have rank 8 and a two-dimensional kernel. The residual on the last eight rows (paired e83,e67) projects isomorphically to the two-plane spanned by U,W on the e83 rows. Its integral lattice is exactly ZU+ZW: the gcd of their six two-by-two minors is one. The replay derives U by shortest-vector enumeration on the last two e83 coordinates, at sufficient aperture to certify the unique oriented minimizer with peak 295. It derives W by primitive saturation against U, not from repair coefficients. Solving for the unique old response with e83 residual a=mU+nW, write y(a) for its six old right coordinates and r(a) for its four e67 residuals. The replay gives
$$
 \begin{split}
 y(U)&=Y_0,\qquad r(U)=-2T_0,\\
 2y(W)&=Y_1/2,\qquad 2r(W)=-T_1.
 \end{split}
$$

For a nonzero the old frozen kernel and the extra right column give a three-dimensional space of candidate relations before testing the eight remaining rows. The four e83 equations reduce it to dimension one when a is in the residual plane, or to zero otherwise. In the first case the relation is a multiple of the old response just computed plus one-half of the extra right column. It survives the e67 equations exactly when r_i(a)+2 y(a)·b_i=0 for all i. The odd first coordinate of 2r(W) first forces n even (otherwise there is a half-integer in r while 2y is integral), and then n divisible by 4 (otherwise that coordinate of r is odd while 2y is even). Writing n=4d gives precisely Y·b_i=T_i.

To translate column ranks into alternating rank, split off the nonsingular part of L over the field and quotient the cross by its image. If the remaining rectangular cross has rank q, it contributes 2q to the alternating rank, plus the rank of the alternating Schur form on the kernel of that cross. For rank-q rectangular cross this follows by pairing its nonzero pivot rows with q right pivots, then restricting the remaining right-right block to the right kernel. Over Q the kernel here has dimension at most one, so the Schur term is zero. This proves ranks 16 and 18, respectively.

For the integer solvability condition, divide m,d by their common gcd. The gcd of the two-row minors of (Y_0,Y_1) is 2. Hence for a primitive coefficient pair only gcd(Y)=1 or 2 is possible. If m is odd then gcd(Y)=1. If m is even, d is odd, all Y entries are even and at least one entry of T is odd. This proves the claimed integer criterion, including the case m=0.

## 3. Prime-seven test and every other prime

Over F_7, L has rank two with columns [8,34]. On the first 77 rows these and C give rank seven with kernel
$$
 (0,0;\,5,2,1,0,1,1).
$$
Its eight residual values are (1,0,1,4,6,0,4,4). The e83 part is U+W modulo 7. After adding the extra right read, rank 16 is equivalent to rank seven of the cross modulo L: when that rank is six or less, the right kernel has at least one coordinate and its alternating Schur term cannot make the full rank 16. The exact test on the last eight rows is therefore independence of the modular residual and the extra column. If m-4d is nonzero modulo 7, the two e83 directions already prove independence because U,W are independent modulo 7.

If m=4d modulo 7 and a is nonzero there, the e83 residuals are proportional. Moreover y(U)+y(W) modulo 7 is (5,2,1,0,1,1), and r(U)+r(W) is (0,4,0,4), the old e67 modular residual. Thus the **rational weight equations, reduced at 7**, force that e67 modular residual to vanish after correction. The two columns remain dependent. If a is zero modulo 7, the extra column is zero, so it fails too. These arguments use 7-integral y and r; they do not reduce the four old L-column multipliers, whose denominators can contain 7.

For the exact Smith valuation, delete the four e67 axes and the extra right row. This is a fixed principal restriction, independent of all weights, with eight alternating factors $(1,1,1,1,1,1,2,14)$. Thus no prime other than 2 or 7 can divide the product of the eight alternating factors of a rank-16 repair, and the exponent at 7 is at most one. At 2 all new stable entries are even and the old rank is 16. The two listed Smith types follow. If a=0, only six cross reads are present and L has rank two at 7, so the rank is at most 14 there.

## 4. Fewer crossings, with an explicit peak trade-off

Choose only receiver 3 (zero-based), with m=-83,d=5. Then Y_3=1 and m-4d=-103 is nonzero at 7. On the four last K copies use
$$
 a=(-16716,14631,-20942,5955),\qquad
 b=(2663,1030,3684,-474)
$$
to that one receiver, and include each true negative transpose. This replaces eight paired correction blocks by four. It retains all 181 readers, the primitive J^8 return, and the previous dyadic observations. Its correction peak in original raw coordinates is 41,884, not 590.

That higher peak is sharp **when only one receiver is corrected** in this A/B family. The two-row minors of (T_0,T_1) have gcd one, so a primitive coefficient pair can only use a receiver with Y_j=±1. Up to changing the sign of a it suffices to take +1. The first two receiver coefficients have respective gcds 2 and 3. For receivers 2,3,4,5 the corresponding starting pairs (m,d) from Euclid are (373,-15),(-83,5),(-193,2),(1093,-36), with exact optimal peaks 178,724; 41,884; 89,518; 513,596. In each progression, an A coordinate attaining the stated peak moves by greater than twice its absolute value per integer step, proving that no nonzero progression shift can improve it. Those starting pairs all pass the mod-7 test. Scaling the coefficient pair can only increase the A peak. The A/B shapes have disjoint raw rows, so B cannot cancel this lower bound, and the displayed B coefficients lie below it.

At the previous total peak 590 one can instead keep the shortest A direction and use two receivers. The B columns at receivers 0 and 4 can be (1,2,3,0) and (-2,2,-1,4); their B-only coefficient peak is 4 rather than 84. On this shortest direction the optimum B-only peak **with at most two B receivers** is 4, by enumerating every receiver pair with coefficients in [-3,3] in the four scalar equations. The total peak is still 590 because of A. The one-receiver and the smaller B-weight alternatives are two trade-offs from the same classification, not separately counted results.

## Reproduction and scope

The [standalone Node checker](rebuild-k-coprime-repair32.js) validates the same eight Git source identities as the labelled bridge. It executes the native reconstruction only through the old stable form, skips the entire native weighted-repair block, and resumes only the unchanged dyadic pp check. It replays the weight criterion against frozen rational and modular matrices and verifies actual forward and reverse raw carries for the new single-receiver and lower-B-weight constructions. Its hostile tests include wrong rational weights (rank 18), an integral gcd obstruction at 2, and a valid rational repair in the bad congruence class which retains factor 7. The full replay passed 49,152 actual paired carry tests for the one-receiver construction and 98,304 for the two-receiver construction, with the same 165 zero directions and eight unit alternating factors in each. The unchanged dyadic pp replay passed seven depths and all 21 strict depth pairs. Among the 528 nonzero pairs in [-11,11]^2 it found 306 units, 52 persistent seven factors, and 170 instances with no integer weights. These are controls, not a substitute for the proof above.

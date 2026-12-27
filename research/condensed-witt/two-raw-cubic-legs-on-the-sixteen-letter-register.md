# Two raw cubic legs on one named sixteen-letter register

The existing fourth bit permits an exact pair of raw maps: the already published ordered first leg is the literal \(r=0\) read, while the actual three-bit tap, normalized by its two-letter fibres, carries the honest marked second leg. A second version keeps both inner zero faces but no longer restricts literally to that old ordered successor. Neither version proves exact descent for the scored AP-007 comparison.

## 1. The stock and the two reads

Use the single named star frame of the original sixteen letters \(\Omega=\mathbf F_2^5/\langle\mathbf 1\rangle\) from [CP113-X, §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6239b5ba0b66acf02dbc9b45e77d63a9bef501f3/research/intrinsic-comparison/sixteen-letters.md#1-one-lattice-several-coordinate-systems). The actual values of the edge bits \(01,02,03,04\) give the coordinates \(x,y,z,r\), in that order. This uses the literal letter set and an existing frame, not an identification with CP113-X's separate harmonic coefficient lattice. Start with the integer-valued word functions \(B_4=\mathbb Z^\Omega\), with their actual point delta basis and constant unit \(\mathbf 1\). Use \(B_3=\mathbb Z^{\{0,1\}^3}\) for the corresponding retained named labels \(x,y,z\); always base-change separately to \(D=\mathbb Z_3\) and separately to \(\mathbb R\) for the stated normalized uniform-word norms.

[AP-007.3b, §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ee98d22169a6ca197b3682e6e99574c4cf129976/research/foundations-rebuild/gaussian-physical-registers.md#3-physical-readings) defines its positive labels by the bits whose weights reach the selected level, keeping the whole physical word at zero. Take \(x,y,z\) of weight two and \(r\) of weight one. Thus \(r\) is still a genuine bit of the register, read at level one, and level two forgets exactly \(r\). Write \(R_0,R_1\) for literal \(r=0,1\) restriction and \(J_0,J_1\) for their zero extensions. The free-module pushforward of the level-two labels is \(Q_r=R_0+R_1\). We use \(E_r=\tfrac12Q_r\), the actual adjoint of pulling back label functions with respect to the normalized uniform counts: the two extensions have the same weight. Pullback is an isometry and \(E_r\) is its coisometric adjoint. This normalization preserves the constant unit over \(D\); it does not assert that AP-007 chooses a pointwise algebra map or an exact scored intertwiner. For example \(E_r(1-2r)=0\) but \(E_r((1-2r)^2)=1\). The named fixed-bit restrictions here are raw coordinate maps, not smaller-alphabet deletions within an AP receiver.

As before let \(N_i=J_i^1R_i^0\) on any indicated bit, and \(N_i^\vee=J_i^0R_i^1\). The [published ordered successor](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/215c340ba310a25cccf09bd560a48385f5b0d449/research/condensed-witt/cubic-middle-native-operator.md#2-positive-one-face-middle-by-actual-word-moves) on \(x,y\) is \(L=N_x+N_x^\vee N_y\). It sends the actual word deltas \(00\to10\to01\to11\to0\), where the last zero is the zero vector. It has \(L^4=0\), the old cyclic unit basis is unimodular, and the actual \(y=0\) face intertwines the remaining \(N_x\). In contrast the actual endpoint action is \(U=N_x+N_y+N_xN_y\), with \(U^3=0\), \(U\mathbf 1=x+y+xy\), and \(U^2\mathbf1=2xy\). It intertwines both endpoint zero faces and is the representation of the honest second-leg generator, not the action of pointwise multiplication by \(x+y+xy\) on raw words.

## 2. A forced lift that retains the original ordered first leg

Put \(k=\delta_{11}\) on \(x,y\). In the actual two \(r\)-blocks, there is exactly one \(S\) satisfying \(R_0S=LR_0\) and \(Q_rS=UQ_r\):
\[
 S=\begin{pmatrix}L&0\\ U-L&U\end{pmatrix}.
\]
Indeed \((R_0,Q_r)\) is a unimodular coordinate map, with inverse \((p,q)\mapsto(p,q-p)\). These two intertwining identities force \(S\) to be the conjugate of \(L\oplus U\), over the integers. Equivalently it is the literal composition-sum \(J_0LR_0+J_1(U-L)R_0+J_1UR_1\) on these fixed labelled bits. No extra axes or free entries of an operator have been chosen. Thus \(S^4=0\), and its unit iterates have blocks \((L^j\mathbf1,2U^j\mathbf1-L^j\mathbf1)\). In particular
\[
 S^3\mathbf1=k\otimes(1-2r).
\]
Since both \(L\) and \(U\) have the same intertwiner on the actual \(y=0\) face, \(S\) retains that face too. It does not have the other old zero-face identity \(x=0\). In fact no enlarged operator can simultaneously have this other cyclic face identity and the literal old \(R_0\)-read: the two actual restrictions commute, and would transport the identity to the old \(L\). On the old unit already \(R_x^0 L^2\mathbf1\ne0\) contrary to the proposed identity with the square-zero operator \(N_y\).

Keep the actual untouched \(z\) bit with \(N_z\) commuting independently. Following the [supplied \(q=1\) coefficient benchmark](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ee98d22169a6ca197b3682e6e99574c4cf129976/research/condensed-witt/witt-composition-middle-digit.md), let
\[
  A_8=D[t]/t^8,\qquad M=D[a,b]/(a^4,b^2).
\]
The maps on the named generators are
\[
  f(t)=a+b+ab,\qquad g(a)=u+v+uv,\qquad g(b)=w.
\]
Write \(\Theta\) for the integral labelled identification of the endpoint coefficient module with \(B_3\): \(u,v,w\) are the commuting square-zero raises on named \(x,y,z\), evaluated on \(\mathbf1\). The eight resulting distinct multilinear bit monomials form a unit-triangular basis. Define \(\Psi_S(P)=P(S,N_z)\mathbf1\). Then exactly, on the full supplied middle and its first image,
\[
 R_0\Psi_S=\Psi_L,\qquad E_r\Psi_S=\Theta g,\qquad E_r\Psi_S f=\Theta(gf).
\]
The first equality includes the complete raw first-leg realization, with unchanged ordered axes, not just its abstract type. \(R_0\) splits \(\Psi_S\) integrally using the published cyclic basis for \(L\) and the singleton basis. Evaluation at the all-zero physical letters gives the prescribed augmentation on the generated middle, for either fixed value of \(r\); on arbitrary ambient functions we do not identify \(E_r\) with evaluation at \(r=0\).

The two genuine middle marks, considered before reading the terminal, are
\[
 \Psi_S(a^3)=k(1-2r),\qquad
 \Psi_S(a^3b)=k(1-2r)z .
\]
They form a primitive pair: take the actual \(xy=11,r=0\) rows with \(z=0,1\). The terminal kills both, as required, but retains \(\Psi_S(a^2b)\) there as \(2xyz\). More generally \(\ker E_r\cap\Psi_S(M)=\Psi_S(D\{a^3,a^3b\})\), since the honest two-leg formula was proved on all basis columns. No claim is made that the rest of \(\ker E_r\) belongs to the actual middle. The corresponding normalized uniform-word Gram of \(\Psi_S(a^3)\) and \(\Psi_S(4a^3b)\) is \(\left(\begin{smallmatrix}1/4&1/2\\1/2&2\end{smallmatrix}\right)\), from their actual word supports. It is not an inherited common real score Gram.

## 3. Fresh depth and the original divided read

One has \(f(t^3)=a^3+3a^2b+3a^3b\) and \(f(t^4)=4a^3b\). Thus at depth \(h\) the true fresh signal \(\Psi_S(3^{h-1}f_h(t^3))\) is \(3^{h-1}k(1-2r)\), nonzero in the very same raw lattice. Its reduction from depth \(h+1\) to depth \(h\) is zero. The ordinary \(4k(1-2r)z\) is instead coherent and primitive at three. They remain separate elements in the raw middle; their common zero terminal value is not equality before the terminal.

The terminal composite retains the full coefficient \(F(t^3)=6uvw\) as \(6xyz\) in the actual endpoint monomial coordinates, and \(F(t^4)=0\). On an integral lift of the given source element \(3^{h-1}t^3\), apply the same terminal read and divide by \(3^h\); the retained array is exactly \(2xyz\). The original named functional
\[
 \ell(C)=C_v-C_{uv}-C_{vw}+(C_{uw}+C_{uvw})/2
\]
therefore reads \(1\) on the divided array. This means the actual supplied benchmark's divided coefficient is realized after this declared raw read, not that any lift in the full ambient word kernel is allowed. Lift variation must stay in the actual first image, as in the coefficient incidence. Since the embedded middle is split and \(\Theta\) is integral, the marked incidence and its ordinary-versus-fresh distinction are literally the coefficient ones in this raw subdiagram.

## 4. A both-inner-faces control; exact cost of keeping the old literal face

There is a complementary two-leg raw model on the same sixteen letters. It keeps both actual inner zero faces (and the unchanged singleton) but not the literal old \(r=0\) restriction. It demonstrates that loss of a proper face in the anchored lift is caused by insisting on that literal old restriction, not by an inherent loss of the spare-bit route.

On the \(x,y\) pair take the actual \(11\) projection \(P_k\) and the symmetric signed operator
\[
 M_0=P_k(2I-3N_x-3N_y+4N_xN_y).
\]
Its only output is \(k\), with actual row \((4,-3,-3,2)\) in the order \(00,10,01,11\). This row is forced up to scale among symmetric rows supported as output at \(k\) that kill \(\mathbf1\) and \(U\mathbf1\): a row \((c,d,d,e)\) has \(c+2d+e=2d+3e=0\). The displayed solution is primitive integral. Define the signed spare operator on the actual two-word read by \(W=(J_r^0-J_r^1)(R_r^0+R_r^1)\) on that factor. Its range is the existing odd line \(1-2r\); \(W^2=0,\ E_rW=0\) on that factor, and \(W\mathbf1=2(1-2r)\). Take
\[
 T=U\otimes I+M_0\otimes W
\]
on the \(x,y,r\) register and tensor the unchanged singleton action on \(z\). This is an explicit signed raw word operation using actual zero extension and the actual binary read, not an alternative score operation. Since \(U^3=0\), \(UM_0=0\), and \(W^2=0\), one has \(T^4=0\), \(T\mathbf1=U\mathbf1\), \(T^2\mathbf1=2k\), and \(T^3\mathbf1=8k(1-2r)\), with the omitted tensor factor in the first two formulas the constant function. A \(4\times4\) minor on \(r=0:00,10,11;\ r=1:11\) for these cyclic powers and the unit is \(-32\), a unit at three. Tensoring the original singleton gives a split middle over \(D\), again carrying \(f\); \(E_rT=UE_r\) gives the same exact \(g\). Both actual inner faces now commute because their restrictions kill the \(M_0\)-output, while the terminal read is still the actual normalized label. The literal \(r=0\) read cannot be a descent for \(T\): an input \(k\) supported only at \(r=1\) gives \(2k\ne0\) there after application. This is separate from questions about replacing the first leg by another abstract copy.

In these symmetric constructions for the two bracketings on the same named \(x,y,z\), the coefficients of \(t^0,t^1,t^2,t^4\) are equal, including the ordinary \(t^4\) raw column \(32xyz(1-2r)\). The \(t^3\) columns differ by exactly \(8(1-2r)(xy-yz)\), giving distinct fresh marks at each depth. This distinction is forced if both actual inner zero faces are to be held in both bracketings and the unchanged singletons really act by \(N_z,N_x\): the left cube is supported on \(xy=1\), the right on \(yz=1\). Equality of their fresh multiples at any finite depth forces equality of the unscaled cubic vectors modulo 3. That common residue would be supported on \(xyz=1\), where both actual singleton raising operators kill it, contrary to a primitive ordinary mixed product. The conclusion persists if one carries spectators unchanged or allows mixing that still obeys the stated face and singleton conditions. It is a fixed-name comparison, not a ban on transporting labels. The actual vertex permutation \((1\ 3)\) in the star frame exchanges \(x,z\), fixes \(y,r\), and conjugates these two symmetric constructions with the singleton and terminal read transported. The retained composite is symmetric, and the actual \(\ell\) is invariant under \(u\leftrightarrow w\), so this allowed relabelling keeps the divided read. The permutation is not the identity on the terminal coefficient algebra, since it exchanges its two marks \(u,w\). No stronger invariance is claimed for arbitrary scored configurations.

## 5. Scope and replay

These are two constructions within one fixed raw diagram family: one lifts the published ordered first leg literally and one retains both pair faces. The old first leg, the specified spare-bit enlargement, and the current terminal are explicitly connected. No independently constructed physical \(A_8\), pointwise-Witt correspondence, global Frobenius, or exact comparison with a jointly scored AP-007 overlap is supplied. The remaining typed map would make those raw operations commute with the actual scored arrays, not merely identify the level-label module under the coisometric count map.

The standalone checker constructs all maps from the sixteen named coordinate values, tests the full first and second leg on each basis, checks literal faces, primitive middle minors, independent ordinary and fresh parts and the divided read through depths 1–18, and checks the named relabelling against the fixed-mark obstruction. The raw squares also tensor with an unchanged counted suffix on the full word stock, using literal label pullback there; no scored-threshold commutation follows. The paper calculations and independent alternate replay agree. No build or Lean compilation is claimed.

Run `python3 -I -B computations/support/two-raw-cubic-legs-on-the-sixteen-letter-register-check.py` from the repository root. See the [expected transcript](../../computations/support/two-raw-cubic-legs-on-the-sixteen-letter-register-output.txt).

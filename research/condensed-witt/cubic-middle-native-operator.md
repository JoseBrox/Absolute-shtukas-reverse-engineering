# Cubic middle marks on an ordered physical register

One finite, fixed-frame comparison. The raw ordered successor realizes the full cubic middle on one retained zero face. Requiring two different observed quotients gives exact obstructions on the same small carrier. This does not identify a native scored AP-007/Witt overlap.

## 1. Carrier and benchmarks

Use one chosen named binary frame of the full physical-word stock in [AP-007.3b, §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ee98d22169a6ca197b3682e6e99574c4cf129976/research/foundations-rebuild/gaussian-physical-registers.md#3-physical-readings). Work with three named bits \(x,y,z\); if the frame has a fourth bit, keep it as an unused spectator by taking functions constant along it. This constant extension is primitive by coordinate retraction and preserves the normalized uniform count. Start with the actual lattice of integer-valued functions on the bit configurations, with its word delta basis \(\delta_w\) and constant function \(\mathbf 1\). Extend coefficients separately to \(D=\mathbb Z_3\), \(D_h=D/(3^h)\), or to \(\mathbb R\) for the stated normalized uniform-word norm. Neither the order of the named bits nor this explicit real norm is claimed to follow from an AP score law.

Let \(R_i^\epsilon\) be literal restriction to bit \(i=\epsilon\), and \(J_i^\epsilon\) zero extension from that face. Put \(N_i=J_i^1R_i^0\) and \(N_i^\vee=J_i^0R_i^1\). On the delta basis these respectively change \(0\) to \(1\) and \(1\) to \(0\) at that bit, killing all inputs with the wrong bit. They are typed on the labelled register, not arbitrary endomorphisms chosen by a basis change.

The supplied coefficient benchmark is the literal \(q=1\) middle of [Witt composition, §§1–3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ee98d22169a6ca197b3682e6e99574c4cf129976/research/condensed-witt/witt-composition-middle-digit.md): \(A_8=D[t]/t^8\), \(M=D[a,b]/(a^4,b^2)\), \(f(t)=a+b+ab\). The left second leg sends \(a\mapsto u+v+uv,\ b\mapsto w\), and the honest inner coefficient faces are the quotients setting \(u\) or \(v\) to zero. Thus when comparing to a physical middle that claims these two marked faces, each induced one-bit action is the genuine one for the image of \(a\), represented below by the remaining bit's \(N_i\). The two separate signals in \(M\) are
\[
 3^{h-1}f_h(t^3)=3^{h-1}a^3\quad\text{over }D_h,
 \qquad f(t^4)=4a^3 b\quad\text{over }D.
\]
The former is a nonzero order-three fresh class at each depth and is zero under next-depth reduction; the latter is a primitive ordinary direction at 3. This comparison does not conflate an ambient reduction with coherence of a fresh kernel class.

## 2. Positive one-face middle by actual word moves

On the \(x,y\) pair, set
\[
 L=N_x+N_x^\vee N_y .
\]
This is the truncated successor on the actual named binary order \(\lambda=x+2y\): \(00\longmapsto10\longmapsto01\longmapsto11\longmapsto0\), with the last zero denoting the zero vector, not another word. The second term is the carry step at the actual word \(10\). The two summands have disjoint initial and final word supports. Hence \(L\) is a partial permutation of operator norm one in the uniform-word count. This is a raw linear word move, not an already existing AP-scored hub permutation (it is not invertible) or a polynomial operation of the pointwise function algebra. Equivalently, it is the fixed cyclic relabelling of these four actual words after projecting away its terminal word \(11\). The distinct [AP-007.21c reserved-position result](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ee98d22169a6ca197b3682e6e99574c4cf129976/research/foundations-rebuild/a-reading-on-the-original-word-powers.md#3-fixed-physical-operations-and-changes-of-presentation) treats fixed integral diagrams on its own original positions with a small normalized error. It gives no exact scored commutation for this cube, and our coordinate faces are not smaller-alphabet receiver deletions.

In the same word order the columns \((\mathbf1,L\mathbf1,L^2\mathbf1,L^3\mathbf1)\) are the four successive final-interval indicators, forming an integral unit-triangular basis. Evaluation at \(00\) is exactly the augmentation of \(D[L]\) after evaluation on \(\mathbf1\): every positive power of \(L\) has zero output there. Thus \(P(a)\mapsto P(L)\mathbf1\) is a pointed integral isomorphism of modules; the multiplication used is composition in \(D[L]\), not pointwise multiplication of the word functions. The action of \(a\) really has fourth power zero and third power primitive on the raw unit.

On the untouched bit \(z\), \(N_z\) commutes with the \(x,y\) move and \((\mathbf1,N_z\mathbf1)\) is an integral basis there. The tensor construction therefore realizes the supplied first leg by letting \(f(t)\) act as \(L+N_z+LN_z\) and evaluating on the full raw unit. Augmentation is exactly evaluation at \(000\). Directly,
\[
 f(t^3)=a^3+3a^2b+3a^3b,\quad f(t^4)=4a^3b,\quad
 a^3\longmapsto\delta_{110}+\delta_{111},\quad a^3b\longmapsto\delta_{111}.
\]
The two indicated physical directions form a primitive rank-two subgroup (the \(110,111\) rows give a unit minor). Thus the first tested signal at depth \(h\) is exactly \(3^{h-1}(\delta_{110}+\delta_{111})\), nonzero at that depth and zero when reduced from depth \(h+1\) to \(h\) in the literal raw lattice. The ordinary signal is \(4\delta_{111}\), nonzero already at depth one and coherent. This is a first-leg realization with the supplied source and no claimed physical second leg.

The actual face fixing the high bit at zero satisfies \(R_y^0 L=N_xR_y^0\). The other actual zero face has the discrepancy
\[
 (R_x^0 L-N_yR_x^0)f=(f(10)-f(00))\,\delta_1 .
\]
It has rank one and operator norm \(2\) in the normalized four-word-to-two-word count, attained on \(\delta_{10}-\delta_{00}\). The first cyclic image \(L\mathbf1\) passes both faces and the cubic cyclic image vanishes on both; nevertheless the second cyclic image already fails \(R_x^0\), which gives the nonzero \(y\)-axis delta instead of zero. Reversing the ordered bits exchanges which zero face is held. Inspecting only the first or the cubic cyclic image would not establish face compatibility.

## 3. Two literal zero faces: exact finite depth, and the terminal test

This obstruction needs only the two actual faces on the relevant cyclic images. Let \(S\) be integral, or chosen anew on the rank-four lattice over \(D_h\), and let \(v=\mathbf1\). Suppose \(S^4v=0\) and the two literal restrictions have the stated one-bit intertwining on \(v,Sv,S^2v\). In the \(x,y\) pair the joint actual kernel of \(R_x^0,R_y^0\) is the line \(Dk\) (or \(D_h k\)) with \(k=\delta_{11}\). Because both restricted operators square to zero,
\[
 S^2v=\sigma k,\qquad S^3v=\tau k,\qquad
 \sigma Sk=\tau k,\qquad \tau Sk=0 .
\]
On the \(11\)-coordinate these equations give \(\sigma d=\tau\) and \(\tau d=0\), where \(d=[Sk]_{11}\). Hence \(\tau^2=0\) without dividing by \(\sigma\). Over the integral domain \(\tau=0\); at depth \(h\), \(\tau\) is divisible by \(3^{\lceil h/2\rceil}\). In particular all these independently chosen finite models kill the test \(3^{h-1}S^3v\); the ordinary product with the unchanged singleton cannot be primitive at 3 either. This uses actual \(11\) and actual zero faces, not a chosen complement filtration.

The finite bound cannot be raised just from these face conditions. In the actual integral function basis \((\mathbf1,x,y,k)\), for \(\gamma\in D_h\) with \(\gamma^2=0\), define \(S\mathbf1=x+y+k,\ Sx=Sy=(1-\gamma/2)k,\ Sk=\gamma k\). This has both literal face compatibilities on the whole pair and \(S^2\mathbf1=2k,\ S^3\mathbf1=2\gamma k,\ S^4=0\). Taking \(\gamma=3^{\lceil h/2\rceil}\) attains the claimed divisibility for \(h\ge2\). This is a sharpness control, not a proposed native word move.

If a linear terminal comparison \(G\) also matches the supplied second-leg marks \(G(S^2v)=2uv\) and \(G(S^3v)=0\), the actual primitive \(2uv\) forces \(\sigma\) to be a unit and a coefficient of \(G(k)\) to be a unit. The second equality then forces \(\tau=0\) at each individual depth. The nonzero finite bare-face examples therefore do not pass the honest terminal-coefficient test.


### Scope control if the spectator is allowed to mix

On the entire three-bit register one could instead allow \(S\) to mix the singleton \(z\), but demand that \(S\) commute with its actual \(N_z\). With the same two pair-face identities on cyclic powers, \(S^2v,S^3v\) lie in \(K=k\otimes B_z\), where \(B_z\) is the two-word module and \(v=\mathbf1\) on the full stock. The literal coordinate projection to the two words of \(K\) commutes with \(N_z\). Its compression of \(S\) to \(K\), in the basis \(k\otimes\mathbf1,k\otimes z\), therefore has the form \(mI+nN_z\). If the two \(k\otimes\mathbf1\) coefficients of \(S^2v,S^3v\) are \(\alpha,\sigma\), then \(\sigma=m\alpha\) and \(m\sigma=0\) since \(S^4v=0\). Thus \(\sigma^2=0\). The raw \(z=0\) cubic and \(N_z S^3v\) (the actual product mark \(a^3b\)) both vanish integrally and have the same half-depth divisibility at finite depth. In this more flexible class we do not assert that the full \(S^3v\), before reading \(z=0\), must vanish.

For a concrete countercontrol, put \(U=N_x+N_y+N_xN_y\) on the actual pair and \(M f=(f(11)-2f(10)-f(01)+2f(00))k\). Then \(M\mathbf1=M U\mathbf1=0,\ M k=k,\ U M=0\). The operator \(S=U\otimes I+M\otimes N_z\) commutes with the literal singleton and the two pair faces (on the faces the \(M\)-part vanishes), has \(S^4=0\), and on the unit gives
\[
 Sv=(U\mathbf1)\otimes\mathbf1,\quad
 S^2v=2k\otimes\mathbf1,\quad
 S^3v=2k\otimes z=S^2N_zv,\quad S^3 N_zv=0.
\]
Thus an ambient primitive cubic and a visible downward-zero multiple alone can occur without a faithful marked middle: the \(z=0\) read loses the cubic, the distinct ordinary \(a^3b\) vanishes, and the two actual middle marks \(a^3,a^2b\) are incorrectly identified. The honest second leg kills \(a^3\) but sends \(a^2b\) to the primitive \(2uvw\), so no comparison respecting even these two named columns can accept this countercontrol. This is not a proposed native word move.

## 4. One literal zero face plus one actual named tap

AP-007.3b §3 indexes the positive taps by the bits whose assigned weights reach the tap level. Give these same bits weights \(x:2,\ y:1\); the level-2 label remembers \(x\) only. Its canonical integral free-module pushforward \(Q_x\) sends the delta of each word to the delta of its projected label. In \(y=0,1\) blocks it is \(Q_x=(I\ I)\), with no division by the fibre cardinality. This is a declared candidate use of an actual tap partition; AP-007.3b does not demand that arbitrary physical word moves should descend to this linearization of the tap. The spectator bit may be omitted on the same primitive constant-function summand, or the whole construction tensored with its identity.

The positive move from §2 does not descend: \(\delta_{10}-\delta_{11}\) maps to zero under \(Q_x\), but after applying \(L\) its tap image is \(\delta_0\). On the other kernel basis vector \(\delta_{00}-\delta_{01}\) the tap image after \(L\) is zero. These two input vectors are orthogonal with squared norms \(1/2\), and the nonzero output has squared norm \(1/2\). The defect on the actual tap kernel therefore has rank one and norm \(1\) in the independently stated uniform count.

More generally, on this same rank-four lattice require both \(R_y^0 A=N_xR_y^0\) and \(Q_x A=CQ_x\), for any endomorphism \(C\) of the actual rank-two label module, and require \(A^4=0\). The two maps together, \((R_y^0,Q_x)\), are a unimodular algebraic coordinate map with inverse \((r,q)\mapsto(r,q-r)\). They conjugate \(A\) to \(N_x\oplus C\) exactly. No isometry claim is made for this coordinate change. Since \(C^4=0\), dimension two over a field implies \(C^2=0\) integrally and on reduction modulo 3. In particular already \(a^2\) cannot be primitive in a model obeying this simultaneous condition.

Here is the exact extent of what survives for an independently chosen finite model. If \(C\) is a rank-two matrix over \(D_h\) and \(C^4=0\), then each entry of \(C^3\) lies in \(3^{\lceil h/2\rceil}D_h\). To prove this, ignore \(C=0\) and let \(m\) be the smallest 3-adic valuation of a matrix entry. If \(4m\ge h\), divisibility of \(C^3\) by \(3^{3m}\) proves the claim. Otherwise write \(C=3^mU\) and set \(k_0=h-4m>0\). The reduction of \(U\) modulo 3 is a nonzero nilpotent endomorphism on a rank-two module, so a vector and its image under \(U\) give a unit basis over \(D_{k_0}\). Let \(t_0=\operatorname{tr} U,\ d_0=\det U,\ r=t_0^2-d_0\). Cayley–Hamilton gives
\[
 U^3=rU-t_0d_0 I,\qquad
 U^4=t_0(r-d_0)U-d_0rI .
\]
Because \(I,U\) are coefficient-independent by the cyclic vector, \(d_0r\) and \(t_0(r-d_0)\) vanish modulo \(3^{k_0}\). If \(\nu_3(r)<k_0/2\), then \(\nu_3(d_0)>\nu_3(r)\); both \(t_0^2=r+d_0\) and \(r-d_0\) have valuation \(\nu_3(r)\). Thus \(t_0(r-d_0)\) has valuation \(3\nu_3(r)/2<k_0\), a contradiction. Now if \(\nu_3(d_0)<k_0/2\), use \(\nu_3(r)\ge k_0/2>\nu_3(d_0)\) to obtain the same contradiction with \(d_0\) in place of \(r\). The displayed cubic therefore has entries divisible by \(3^{\lceil k_0/2\rceil}\), and multiplying back yields the bound \(3m+\lceil k_0/2\rceil=m+\lceil h/2\rceil\).

The finite exponent is sharp: \(C=\left(\begin{smallmatrix}0&1\\\gamma&0\end{smallmatrix}\right)\), \(\gamma=3^{\lceil h/2\rceil}\), has \(C^2=\gamma I\) and \(C^3=\gamma C\). In particular \(C^2\) need not vanish over \(D_h\), nor does \(C^3\) have to be zero in an individual finite quotient. The tap gate still kills the genuine fresh \(3^{h-1}a^3\) and primitive ordinary signal \(4a^3b\): the former maps to zero and the latter is divisible by 3. If all finite moves had to be compatible under reduction, the limiting integral block argument would also give exact square-zero. This gate keeps the same physical pair, fixed-zero face, and named tap; it makes no assertion about expanded carriers or other physical quotients.

## 5. Reproducibility and boundary

An isolated checker reconstructs the moves from the original labelled word coordinates, verifies all face and tap matrices, checks the two distinct signals and sharp finite examples at depths 1 through 18, and exhausts the \(2\times2\) finite block criterion at moduli 3, 9 and 27 by direct multiplication. A separate raw-word check verifies the mixed-singleton countercontrol. Reciprocal calculations check the bounded two-face result, the raw positive move, and the actual label-quotient type separately. No Lean compilation or general AP/Witt identification is claimed. In particular the still missing map is an independently supplied physical overlap intertwining the actual \textit{scored} reads with the honest middle-to-endpoint comparison and its divided mark, not a choice of two operators that happen to realize the first leg. Neither the candidate nor the obstructions reach a different frame, an enlarged overlap carrier, a global Frobenius, or a common real-and-prime comparison.

Run `python3 -I -B computations/support/cubic-middle-native-operator-check.py` from the repository root. See the [expected transcript](../../computations/support/cubic-middle-native-operator-output.txt).

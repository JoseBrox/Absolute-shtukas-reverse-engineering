# Fixed-operator fibre actions on the named cubic star

**Absolute Shtukas · Original sixteen-letter raw diagram.** Proof by the Astra 6.2 Ultra native-bridge worker, checked independently on the literal delta register. This concerns physical permutations of the fixed raw operators, not arbitrary linear intertwiners or scored comparisons.

On the [anchored cubic lift][raw], no nonidentity physical permutation can preserve both literal reads and both actual middle operators, even if the maps on the lower labels are allowed to move them. Without the named singleton operator, the only nonidentity option is swapping two full spectator paths. In particular there is no nontrivial extra fibre action over any fixed terminal relabelling.

## The actual read squares

Use the original named star \(x,y,z,r\) and its sixteen deltas. Keep the literal \(r=0\) read \(R_0\) and the literal three-bit pushforward \(Q_r=R_0+R_1\) (or its existing normalization \(E_r=\tfrac12Q_r\) at three). Write \(P\) for a permutation of the physical deltas. Require named maps \(\bar P_0,\bar P_Q\) with
\[
 R_0P=\bar P_0 R_0,\qquad Q_rP=\bar P_Q Q_r .
\]
They are not required to be the identity. The \(R_0\)-square sends every delta on the \(r=1\) block to zero, so \(P\) preserves the two \(r\)-blocks, by finiteness. On each block \(Q_r\) sends the delta of a name \((x,y,z)\) to the same named delta. Hence the \(Q_r\)-square forces the two induced permutations to be equal, say \(P_0\). In fact \(\bar P_0=\bar P_Q=P_0\). Thus \(P=\operatorname{diag}(P_0,P_0)\), and a given terminal label permutation has at most one physical lift satisfying both literal squares.

## Fixed operators remove even the spectator move

In the actual anchored lift, the prescribed raw operator is
\[
 S=\begin{pmatrix}L&0\\ U-L&U\end{pmatrix},
\]
where \(L\) is the original ordered successor on \(x,y\), and \(U\) is the symmetric endpoint operator on those same named bits. The top block of \(PS=SP\) forces \(P_0L=LP_0\). On the delta labels \(L\) is two directed nilpotent paths \(00\to10\to01\to11\to0\), one for each \(z\); the last arrow ends in the zero vector, not another letter. A commuting permutation must permute the two paths and preserve each position along a path. Thus \(P_0\) is either the identity or the full \(z\)-swap. Both commute with \(U\), which does not act on \(z\), so both do lift when only \(S\) is held fixed.

The literal singleton \(N_z\) takes the \(z=0\) delta to the corresponding \(z=1\) delta and kills the latter. The \(z\)-swap does not commute with this arrow. With the actual singleton held, therefore, \(P\) is the identity. The same proof works in each literal reduction modulo \(3^h\): deltas of different names and the zero vector remain distinct, and the argument uses only the actual unit arrows, not division by a parameter or an identification of a smaller alphabet. It also works in integral coefficient coordinates. A full permutation action preserving the two reads and both fixed operators consequently has no nontrivial orbit in this raw diagram.

This strengthens the fixed-row restriction on this **particular** anchored lift. It does not impose that operators must stay fixed when the geometry legitimately transports names. In the [same source][raw], the physical vertex permutation exchanging \(x,z\) transports bracketings of the separate symmetric \(T\) construction and its singleton and terminal read; that is a different comparison, not a symmetry of fixed anchored \(S\). Nor does this argument control signed linear maps, nonpermutation partial operations, or a score-preserving lift between the raw diagram and a formal two-level word tensor.

## Exact controls and factorwise words

An exhaustive check of the \(8!\) candidate \(P_0\)'s, over the integers and separately modulo 3, 9 and 27, gives two commuting with \(L,U\) and one commuting also with \(N_z\). The directed-support proof above handles every larger cap. The [published controlled transport][transport], in the actual \((1,2,3,4)=(x,y,z,r)\) convention, is a useful near miss. It descends through the two reads. But on \(\delta_{010}\) at \(r=0\), applying \(L\) then the controlled transport gives \(\delta_{101}\), whereas applying them in reverse order gives \(\delta_{110}\). The two are distinct modulo every \(3^h\). The endpoint \(U\) comparison on \(\delta_{000}\) already has difference \(\delta_{101}-\delta_{110}\). Thus the earlier controlled flag transport is real, but does not commute with these unchanged anchored operators.

The same rigidity holds on the full physical word stock of \(n\) letters if **each** factorwise literal \(r_j=0\) read and the total terminal pushforward are preserved, and all the individual \(S_j,N_{z,j}\) are held fixed. The factorwise reads force preservation of the actual entire \(r\)-pattern, and the total terminal then forces one common descended permutation of the \(x,y,z\) word on every such pattern. On the all-zero \(r\)-pattern the descended permutation commutes with every \(L_j,N_{z,j}\). The nilpotency length of \(L_j\) on a delta is \(4-x_j-2y_j\), which identifies both named bits. Whether \(N_{z,j}\) kills that delta identifies \(z_j\). Hence every physical word is fixed. Merely keeping one global all-zero-\(r\) face is not the stated factorwise hypothesis.

## The symmetric lift also has no fine kernel

The separate symmetric lift in [§4 of the source][raw] is \(T=U\otimes I+M_0\otimes W\). Do **not** impose \(R_0\) on this lift. A physical permutation over the identity of \(Q_r\) may initially exchange the two \(r\)-deltas separately over every fixed \(x,y,z\). At the input \(11,z,r\), the actual output of \(T\) is \(2(\delta_{11,z,0}-\delta_{11,z,1})\), independent of input \(r\). An output flip would reverse its sign. Since \(4\) is a unit at \(3\), commutation forces no flip over \(11,z\). On each other input in a fixed \(z\)-block, the \(U\)-coefficient at output \(11\) is one. The signed \(M_0 W\)-part there still does not depend on the input \(r\). Since the output pair at \(11,z\) no longer flips, commutation now forces the input pair not to flip either. Thus the fine kernel is trivial at every \(3^h\), even without \(R_0\) on the symmetric lift.

More generally if a coarse permutation is allowed, the square with \(Q_r\) and commutation with \(T,N_z\) make it commute with \(U,N_z\). On the named deltas \(U\) has one directed diamond per \(z\), with its source and sink fixed within the diamond and its two middle vertices exchangeable. The \(N_z\) arrows fix the orientation of the spectator and force the exchanges to agree. The two coarse possibilities are identity and the simultaneous physical \(x,y\) swap, and both lift without flipping \(r\), because \(M_0\) is symmetric. The trivial fine kernel makes those lifts unique. Holding both inner faces individually by name excludes the swap; transporting them allows it. The unit argument in this paragraph is for the original \(3\)-adic diagram, not for reduction modulo \(2\).

## Linear maps: a signed shear exists, but an isometry does not

The preceding classification is for physical permutations. On the *anchored* \(S\) diagram, there is a nonidentity integral linear self-map preserving both reads up to allowed descended maps, both fixed operators, the constant unit and its generated middle. It is not a real isometry for the literal normalized uniform-word norm.

Indeed, in the two read coordinates \((u,u+v)\) every linear map descending through both reads is block diagonal, say \((A,D)\). In physical coordinates it is
\[
 P=\begin{pmatrix}A&0\\D-A&D\end{pmatrix}.
\]
Commutation with the fixed \(S,N_z\) becomes commutation of \(A\) with \(L,N_z\) and of \(D\) with \(U,N_z\). Over the reals or over the original \(3\)-adic ring and its caps, fixing the physical constant unit forces \(A\mathbf1=D\mathbf1=\mathbf1\): the \(Q_r\)-read of the unit is \(2\mathbf1\), and \(2\) is invertible. The \(L,N_z\) orbit of the unit spans its original cyclic basis, so \(A=I\).

On the actual \(x,y\) deltas put \(E=\delta_{11}(\delta_{10}^*-\delta_{01}^*)\), tensored with identity on \(z\). The source endpoint \(U\) satisfies \(UE=EU=0\), \(E^2=0\), and \(E\mathbf1=0\). Thus \(D=I+E\) gives the invertible integral shear
\[
 P=\begin{pmatrix}I&0\\E&I+E\end{pmatrix},
\]
with inverse using \(-E\). It fixes all generated middle marks because it fixes the unit and commutes with the two operators. On either fixed \(z\), the actual delta at \(xy=10,r=0\) acquires an extra unit at \(xy=11,r=1\); its squared normalized uniform-word norm goes from \(1/16\) to \(2/16\). The map does change the terminal descended read map \(D\).

In fact all the unit-preserving invertible linear maps in this diagram over the original \(3\)-adic ring or a \(3^h\)-cap have a simple description. Put \(B=R[s]/s^2\) for the action of \(s=N_z\) on the cyclic \(z\)-unit. In the actual \(x,y\) coordinates let \(w=\mathbf1\), \(d=\delta_{10}-\delta_{01}\). The four columns \(w,Uw,U^2w,d\) have determinant of absolute value \(4\) over the integers and so form a basis over \(B\). They give one length-three \(U\)-chain and one singleton. The map \(D\) fixes the three chain columns and acts on the last by
\[
 d\longmapsto \alpha U^2w+\beta d,\qquad \alpha\in B,\quad\beta\in B^\times .
\]
This follows from \(Ud=0\) and the displayed basis description of \(\ker U\); conversely every such choice commutes and is invertible. The same description holds over the reals. If the two descended maps must *agree* rather than vary independently, \(A=I\) already forces \(D=I\). If the real map is an isometry, then \(P(u,0)=(u,(D-I)u)\) and orthogonality of the two literal \(r\)-blocks similarly forces \(D=I\). This last argument uses the physical word norm, not an assumption that the read coordinates are orthogonal.

Thus there is linear flexibility on the fixed raw diagram, but it does not supply a nontrivial unit-preserving isometry there. This is a companion to the physical-permutation test, not a result about an inherited score norm, the distinct symmetric lift, or maps that transport rather than fix the operators.

[transport]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6771729eff66d8003436f17075d17a35168b3757/research/intrinsic-comparison/sixteen-letter-controlled-transport.md

[raw]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6771729eff66d8003436f17075d17a35168b3757/research/condensed-witt/two-raw-cubic-legs-on-the-sixteen-letter-register.md

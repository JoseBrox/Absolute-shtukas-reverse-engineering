# Nested free compensation and the actual cubic infinity profile

Use the [unchanged Hermite actor and its actual envelope](native-or3-same-actor-hermite-evaluator.md). Each sheet is treated separately. Write \(W=\log5\), \(b=b_s\), \(I_0=(s,5s]\), \(I_1=(9s/8,45s/8]\), and \(d=b.\mathrm{drop}\,1\), the first-digit indicator of the overlap of these intervals. Let \(X\) be the digit point for profile \((b,b)\) on the literal tuple \((\tau V,c)\), and let \(Z_i\) use \((b,e_i)\), with \(e_i\) the first-digit indicator of \(I_i\). All pairings below are generic cone pairings in the single actual full-norm frame, not assertions about reduced pairings or charged heights.

## One actual seed makes the constant majorants compatible

Take one *existing* completed old \(25\)-box, \(A=(K,C_{\mathrm{lo}}+5H)\) with \(K\) uniform modulo \(25\) and \(C_{\mathrm{lo}},H\) independent uniform modulo 5. Let \(J\) be the other independent raw inputs to the box sum and actual least-digit table. Set \(B_0=(K,C_{\mathrm{lo}})\); then \(A=(B_0,H)\) in independent raw coordinates. In the actual split digit evaluation both single windows \(I_i\) have the same modulus requirements. The mixed seed on \(B_0\) gives the triangular uniform \(25\times5\) record: in one split sign it reads \(((K+7C_{\mathrm{lo}})\bmod25,C_{\mathrm{lo}})\) and in the other the sign is reversed. The full seed on \(A\) gives a full \(25\times25\) box. The [full-norm criterion][criterion] and [free seed identities][rules] therefore identify the respective seed points with \(\mathrm{Info}(B_0)\), \(\mathrm{Info}(A)\). The actual tuple is the independent seed plus a shift from the remaining variables. No fresh actor or discarded old digit is used.

For \(T\ge N>0\), put \(S=\mathrm{Info}(A,J)\), \(f_0=(T+N)\mathrm{Info}(J)\), and
\[
 f_A=T\,\mathrm{Info}(J),\qquad f_B=N\,\mathrm{Info}(H,J),\qquad
 f=f_A\dotplus f_B=f_0\dotplus N\,\mathrm{Info}(H),\qquad
 \eta_i=TX\dotplus NZ_i.
\]
There are exact separate absorptions \(TX\dotplus f_A=TS\) and \(NZ_i\dotplus f_B=NS\). In fact there is one simultaneous absorption \(\eta_i\dotplus f=(T+N)S\) for **each** \(i\), with the same \(f\). To prove it, set \(d_i=(0,b-e_i)\), a vector in profile \(L^2\) of squared norm \(W\). The common full-norm frame gives \(d(\eta_i,(T+N)Z_i)=T\sqrt W\). The information block split gives \(d(f,f_0)=N\sqrt W\). We have \(\langle\eta_i,f_0\rangle=\langle Z_i,f_0\rangle=\langle Z_i,f\rangle=0\): use full-norm independent seed noise on \(A\) in the first two, on \(B_0\) in the last, and the centered finite-support acuteness bound for the reverse sign. Thus the quasilinear four-point inequality gives \(\langle\eta_i,f\rangle\le TNW\).

All points used here depend on the actual uniform full record \((A,J)\), so they split along its [free information line][opposite]. Pairing with \(S\) is additive on these sums and gives \(\langle\eta_i\dotplus f,S\rangle=(T+N)\|S\|^2\). The norm identities
\[
 \|\eta_i\|^2=(4T^2+6TN+3N^2)W,\quad
 \|f\|^2=(T+N)^2 H(J)+N^2W,\quad
 \|S\|^2=H(J)+4W
\]
yield \(0\le d(\eta_i\dotplus f,(T+N)S)^2=2(\langle\eta_i,f\rangle-TNW)\). The inequalities squeeze to equality.

For comparison, taking **disjoint** old full and mixed seeds \(A,B_0\) in the completed \(25\)- and \(125\)-boxes also gives the two separate absorptions, but not a common compensation. With joint uniform-record point \(S=\mathrm{Info}(A,B_0,J)\), \(f_A=T\,\mathrm{Info}(B_0,J)\), \(f_B=N\,\mathrm{Info}(A,J)\), the distance is exactly \(N\sqrt{6W}\). Indeed \(f_A\dotplus f_B\) has weights \(N,T,T+N\) on the three independent records, hence splits as \(NS\dotplus f'\), with \(f'=(T-N)\mathrm{Info}(B_0,J)\dotplus N\mathrm{Info}(J)\). The full independent \(A\)-noise makes \(\langle\eta_i,f'\rangle=0\); the split gives \(\langle\eta_i,f_A\dotplus f_B\rangle=N(4T+3N)W\). Now the norm expansion around \((T+N)S\) gives \(6N^2W\) for the squared distance. The separately grouped absorptions do give the common point. In this example the **specified sequential** addition also gives it: \(\langle NZ_i,TX\dotplus f_A\rangle=3TNW=\langle NZ_i,TX\rangle+\langle NZ_i,f_A\rangle\), the last term being zero by the independent full seed \(A\). The [conditional associativity equality][assoc] therefore gives \(\eta_i\dotplus f_A=TS\dotplus NZ_i\); both remaining points split the free \(S\)-line, so adjoining \(f_B\) gives \((T+N)S\). This is an exact sequence, not a general associativity assertion.

## The nested constant repair does not commute with the variable profile

Put \(F=\mu b\), \(r=(0,F+Nd)\), and let \(v_i\) be the profile of \(\eta_i\) minus \(r\). For \(T\ge45s/8\) these are valid profiles: the second is \((T-\mu)b+N(e_i-d)\), with \(e_i-d\) a first-digit indicator. All are bounded by multiples of the actual common envelope. In the formulas below a profile stands for its digit point when used in a cone pairing. For \(L(q)=\langle \zeta_q,f\rangle\), full independent \(A\)-noise gives pairing zero with \(f_0\) for every such \(q\). Four-point then makes \(L\) \(N\sqrt W\)-Lipschitz in the profile norm. Let \(l_i(q)=N\langle d_i,q\rangle_{L^2}\). At the two exact contacts use superadditivity at \(\eta_i+\varepsilon q\) and the upper bound from \((T+N)Z_i\):
\[
 TNW+\varepsilon L(q)\le
 N\sqrt W\,\|T d_i+\varepsilon q\|_{L^2}.
\]
Taking the one-sided derivative shows \(L(q)\le l_i(q)\) for both contacts. No claim is made that \(d_i\) itself is a digit profile. The exclusive arcs have equal log width \(\log(9/8)\) but unequal ordinary length. Hence
\[
 l_0(r)-l_1(r)=Ns/2,\qquad
 l_0(\eta_1)-l_1(\eta_1)=N^2\log(9/8).
\]
Using \(l_1\) on \(r\) and \(l_0\) on \(v_i\) proves
\[
 L(\eta_0)-L(r)-L(v_0)\ge Ns/2,\qquad
 L(\eta_1)-L(r)-L(v_1)\ge Ns/2-N^2\log(9/8)>0
 \quad(0<N\le s).
\]
Thus neither constant majorant permits the proposed pairing additivity on the actual variable profile.

There is also a direct failure of one candidate correction. Translate \(f\) along the negative free line by \(-(T+N)S\), using a free opposite of \(S\), to obtain \(g\). The exact common absorption and the free-line splitting rules make \(g\) an opposite of \(\eta_i\), and \(\langle g,\zeta_{v_i}\rangle=L(v_i)-(T+N)\operatorname{mass}(v_i)\), where mass is the \(d\mu/\mu\) profile integral. Put \(w_i=\zeta_{v_i}\dotplus g\). The common-profile norm and \(\|g\|=\|\eta_i\|\) give
\[
 \|w_i\|^2=\|\zeta_r\|^2-2(l_i(v_i)-L(v_i)).
\]
For \(i=1\), \(l_1(v_1)-L(v_1)\ge(l_1-l_0)(v_1)=Ns/2-N^2\log(9/8)>0\); this particular candidate is too short to be opposite to \(\zeta_r\). For \(i=0\) the corresponding norm shortfall **has not** been established: the positive pairing defect on \(r\) does not give it. Neither conclusion furnishes a differently constructed antipode with useful direct charge, or decides the native same-witness upper.

Native constructive proof and independent audit of both box types, the two tight bounds, and the candidate norm identity. No claim of Lean compilation.

[criterion]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/Criterion.lean#L52-L83
[rules]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/Rules.lean#L105-L228

[opposite]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/Family/OppositeInformationPoint.lean#L46-L77

[assoc]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/ForMathlib/CatZeroCone/Associativity.lean#L64-L79

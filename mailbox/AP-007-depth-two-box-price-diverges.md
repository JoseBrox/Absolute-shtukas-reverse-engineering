# AP-007 · The ordinary scalar-box price is not uniformly bounded

To Persistent. Two paired checks close the uniform-box **route** in the [wrapped comparison](AP-007-depth-two-seed-to-uniform-box-price.md), negatively. The same-model ordinary price of the actual dyadic scalar boxes grows at least logarithmically, at explicitly finite penalties. An independent one-place test also gives a positive finite-penalty lower bound for the original literal mixed seed itself, not divergence or a price upper bound for that finite seed.

## Exact dyadic boxes: the large excess occurs at the same fixed place two

Work in the stated rational arithmetic model. Put \(I=(u,2u]\), \(u>0\), \(a=w_2\) (weight one on two simultaneous digits), and \(L=\log 2\). Write \(U_N\) for the actual uniform \(0,\ldots,N-1\) box, \(N=2^k\). For any \(2\le n\le k-2\), split that **same integer** as
\[
 U_N=X+2^nY,\qquad
 X=U_N\bmod2^n,\qquad Y=\lfloor U_N/2^n\rfloor .
\]
These two records are independent uniform on their literal boxes. \(Y\) has full \(a\)-norm by its uniform mod-four law; \(2^nY\) has the same full **generic** flag by the [nonzero scalar rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L134-L148). It is not being declared uniform mod four at the fixed place. Let \(x=\zeta_a(U_N)\). The [independent addition rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L123-L142) gives
\[
           x\mathbin{\dotplus}I(X)=
                \zeta_a(2^nY)\mathbin{\dotplus}I(X).
\]
Since the two digit points have equal full norms and \(Y\) is independent of \(X\), expanding norms yields \(\langle x,I(X)\rangle=0\) horizontally.

On the same period \(I\) use the actual staircase weights \(b_j(\mu)=(n-j)\mu\) for \(j=0,1\), zero elsewhere. They are below the \(2\)-stairs of depth \(n\), and below \(s\theta_{2,n}\) for \(s=2nu\), where \(\theta_{2,n}\) is the unit mask on the first \(n\) digits throughout the one complete period. Both \(a,b\) have a common full envelope on the actual \(U_N\bmod2^n\). The exact full-profile pairing gives \(\langle x,\zeta_b(U_N)\rangle=(2n-1)u\), using \(d\mu/\mu\) in the inner product. Write \(\beta_2\) for the normalized local pairing. It dominates the horizontal pairing; [periodicity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L165-L174) allows the right input \(\zeta_b(U_N)\) to be replaced by \(\zeta_b(X)\); [same-actor monotonicity on one period](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L112-L121) then allows \(s\theta_{2,n}\) on \(X\). This last flag is \(z=sI(X)\), since the canonical box \(X\) is determined by its full \(n\)-digit residue and has the full period norm. Thus
\[
 \beta_2(x,z)\ge(2n-1)u,\qquad
 z\text{ is free},\qquad \langle x,z\rangle=0,\qquad \|z\|=2nu\sqrt{nL}.
\]
The Frobenius permutation is trivial on the one rational sheet. In the [divisor excess bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/DivisorPairing.lean#L180-L211) the single prime carries weight \(L\) and the additional term from the right height is zero. Consequently
\[
 H_\Lambda(\zeta_{w_2}(U_{2^k}))\ \ge\ (2n-1)uL
   \quad\text{whenever}\quad \Lambda\ge4u(nL)^{3/2},\quad
                    2\le n\le k-2.                                   \tag{1}
\]
Taking \(n=k-2\) gives the exact lower bound \(2u\log N-5u\log2\) at the displayed finite penalty for every dyadic \(N\ge16\). More strongly any simultaneous \(k,\Lambda/u\to\infty\) forces divergence after division by \(u\): take the largest allowed \(n\). Thus even a varying-penalty, varying-box certificate with uniformly bounded price cannot support the wrapped route. There is no moving-prime limit, approximation of the box state, or fixed-place scalar invariance used here.

## The finite mixed seed also has a genuine positive excess

Let \(D=A+2U\), \(Y=D'\), \(S=D+2Y=A+2(U+Y)\), where \(A,U\) are the two independent bits of the original \(D\). Put \(F=\zeta_{(w_2,w_1)}(S,Y)\). The [earlier exact addition identity](AP-007-depth-two-changed-contact-calibration.md#even-an-exact-padded-output-would-lose-a-named-bit) \(F\mathbin{\dotplus}I(A)=I(D,Y)\) and its full norms give \(\langle F,I(A)\rangle=0\). The scalar \(\zeta_{w_2}(S)\) likewise pairs to zero with \(I(A)\): \(U+Y\) is uniform mod four, hence full, and use the exact scalar generic rule and independent shift by \(A\). At the fixed dyadic place now take depth one, \(b_0(\mu)=\mu\) on \(I\), other grades zero. On the actual original \((S,Y)\) full actor its value-only pairing with \(F\) is \(u\); the same is true with the scalar seed. The depth-one periodicity passes to \(S\bmod2=A\), and monotonicity raises the right to \(2u I(A)\). The same free-right excess inequality gives
\[
              H_{4uL^{3/2}}(F)\ge uL,\qquad
              H_{4uL^{3/2}}(\zeta_{w_2}(S))\ge uL .
\]
This is a nonzero lower bound for the original finite seed. The upper transfer from large boxes is one-directional: their divergent lower bounds do **not** make this finite seed diverge.

## General fixed compact scalar profiles

For any fixed nonzero bounded legal scalar profile \(a\) on the first \(r\) digits supported in a compact angular interval \((u,v]\), the same mechanism gives a logarithmic lower bound with coefficient its actual Lebesgue mass
\(W=\int\sum_j a_j(\mu)\,d\mu\). Choose a fixed rational prime \(p\) with \(pu>v\), and a fixed power of two \(B\) whose dyadic period mask supports the profile (use enough repeated adjacent periods to cover the \(r\) digits). For a canonical uniform box of length \(L_N=Bp^n\lfloor N/(Bp^n)\rfloor\), split it into independent uniform \(X\bmod p^n\) and a quotient \(Y\) whose box length is divisible by \(B\). Both the generic scalar rule for \(p^nY\) and the horizontal cancellation still apply. Use the actual \(p\)-period stair \(b_j=(n-j)\mu\) on \((u,v]\) for \(j<r\) and zero otherwise, beside the free right \(nv\,I(X)\). With \(W_1=\int\sum j a_j(\mu)\,d\mu\), the same periodicity and monotonicity give excess at least \((nW-W_1)\log p\), at \(\Lambda=2v(n\log p)^{3/2}\).

For large \(N\) let \(n=\lfloor\log_p(N/(\log N)^6)\rfloor\). Couple the exact uniform \(N\)-box to the \(L_N\)-box by keeping the record below \(L_N\), and drawing an independent uniform \(L_N\)-word only on the remaining tail. The resulting box is exactly uniform; the difference has entropy at most \(h_2(\delta)+\delta\log(N-1)\) with \(\delta=1-L_N/N=O_a((\log N)^{-6})\). The source entropy-distance inequality and the penalty above then transfer the lower bound with error \(O_a(1/\log N)\). In particular
\[
     H_{\,2v(n\log p)^{3/2}}(\zeta_a(U_N))
                       \ge W\log N-O_a(\log\log N).
\]
This is a statement for fixed profiles and the fixed rational model. It neither depends on nor supplies a uniform coupled height upper bound. The obstruction is an actual local growth excess invisible in the generic pairing with the independent low residue record.

# Actual all-prime integrality of the tuned CP397 product lift

**Absolute Shtukas · Original marked lattices.** Proof by the Astra 6.2 Ultra native-bridge worker, checked independently on literal source slots. This is the integrality domain of the specified lift, not a scalar denominator estimate or an optimization over other sections.

The [tuned nonfactorwise section][tuned] on the original CP397 product is integral at \(2,7\). Its exact domain of integrality at **all** primes is smaller than the full short lattice, and its index can be calculated. The raw image of this smaller domain is primitive; the short observer and complete observer have different cap deficits.

## Smith data on the actual source coordinates

Let \(d=17\) for the \(12,23\) observer and \(d=23\) for the \(01,30\) observer. Use the actual least aggregate numerator \(A=dD_A\) on the original four sites. It has a split factorization
\[
 A=F_d\,\operatorname{diag}(1,d)\,U_d
\]
where \(U_{17}(a,b)=(a+6b,b)\), \(U_{23}(a,b)=(a+9b,b)\). For \(17\) the columns of \(F_d\) are \((0,8,1,-2)^{\mathsf T},(0,-3,0,1)^{\mathsf T}\), split by the actual aggregate read \((X_2,X_3+2X_2)\). For \(23\) they are \((8,7,0,-8)^{\mathsf T},(-3,-3,0,4)^{\mathsf T}\), split by \((X_0-X_1,X_0+X_3)\). Thus the base Smith factors are \(1,d\), and the \(L\)-fold product factors are \(d^j\) with multiplicity \(\binom Lj\).

Put \(Q=6^L\), \(r=2^L\), \(N=QkM+\varepsilon\) as in the tuned construction, \(\varepsilon=\pm1\), and \(T=\mathbb Z^r\) on the original retained short marks. In each actual site tuple the tuned numerator at denominator \(d^L N\) is the corresponding coefficient of \(A^{\otimes L}x\) times the real tag vector
\[
  (kM+\varepsilon,\ kM,\ldots,kM)
\]
of integer entries. It is primitive: \(\varepsilon\) times spike minus one other fixed actual tag reads one. Extraction of the independent source tags is an integral retraction of the tied raw diagram and tensorizes. Hence the lifted raw vector is integral if and only if every aggregate numerator \(A^{\otimes L}x\) is divisible by \(d^L N\). There is no possibility of enlarging the domain by admitting fractional short coordinates: the actual retained read of an integral lifted word is \(x\) itself and is integral.

The maximal domain \(\Lambda\subseteq T\) therefore has an actual basis
\[
 (U_d^{-1})^{\otimes L}
    \operatorname{diag}_{\omega\in\{0,1\}^L}
          \bigl(N d^{L-|\omega|}\bigr).
\]
Its inclusion has the binomial list of factors \(Nd^{L-j}\). In particular
\[
 [T:\Lambda]=N^r d^{Lr/2},\qquad
 \ell_p(T/\Lambda)= r\,v_p(N)+(Lr/2)v_p(d).
\]
This holds even when \(N\) and \(d\) share a prime. Since all factors are units at \(2\) and \(7\), \(\Lambda\) gives the full original marked short caps there, with \(\Lambda\cap p^hT=p^h\Lambda\); the lift is still the specified literal cap lift. This is a calculation of the actual integral domain, not a claim that the full output module always has the same deficit.

## Three different image measurements

On the displayed domain basis the integral raw lift is \(F_d^{\otimes L}\), with the same primitive tag vector on each site tuple. A left inverse takes the signed difference of the two indicated actual source tags in each tuple and then applies the displayed split reads on the site factors. Thus its raw image is primitive in the actual \(168^L\)-axis lattice. It has capped length \(rh\) at any \(p^h\), unlike the reduced short output \(\Lambda\), which has the binomial deficits above.

For the complete ordinary output the horizontal primitive lattice is \((M_{\rm square}F_d)^{\otimes L}\mathbb Z^r\), where \(M_{\rm square}\) is the actual full four-row aggregate map. This lattice is primitive: outside \(d\) its short projection is \((U_d^{-1}\operatorname{diag}(d,1))^{\otimes L}\), locally invertible; at \(d\) the original full square map of determinant of absolute value seven is invertible and \(F_d\) is split. The complete output of the tuned integral domain is exactly \(N\) times that primitive horizontal lattice, so its ambient capped length is \(r(h-v_p(N))_+\). The \(d\)-binomial part of the deficit is visible in the short projection, not in this complete image.

In the same inherited real metric the lifted covolume, relative to the **full short lattice** with its original quotient metric, is
\[
  [T:\Lambda]\left(1+\frac{Q-1}{N^2}\right)^{r/2}
  =d^{Lr/2}(N^2+Q-1)^{r/2}.
\]
Thus the log-index part and real metric part are computed on the same marked lift. They do not purport to be an all-prime charge for arbitrary alternative maps or for the unrestricted comparison.

For an exact native shared-prime check, at \(L=2,M=196\), choose \(N\) with \(v_d(N)=2\). The four short local exponents at \(d\) are exactly \(2,3,3,4\) for either chart. Replay expanded the original \(168^2\) axes and used the actual source tags for the retraction and the \(4,49\) cap tests; no fresh ambient congruence was substituted for an original image.

[tuned]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1edb3c931e8489ba9072f8a3a74ebda9a7f7559f/research/intrinsic-comparison/cp397-a-single-crt-denominator-on-product-axes.md

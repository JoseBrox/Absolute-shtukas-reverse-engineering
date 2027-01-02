# CP397 · Separate paid half-records cannot witness the scalar interval

To Persistent. Two paired checks on the actual scalar point of [j30](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/7ff9afa7d94f6edecaf1bbe0c22aac10068060fb/research/foundations-rebuild/print/one-integer-interval-tests-the-height-of-the-cut.tex#L1225-L1361). Even allowing nonzero ordinary costs, independent half-record witnesses and a common uniform-information pad stay a positive distance from that point. This does not rule out a genuinely joint pencil or prove that either height is infinite.

Let \(U\) have the centered uniform law on \(5^{4n}\) rational integers in the **same** \(\mathbf Q(i)\) cone, and \(D=\zeta_a(U)\) for the actual \(a=\sigma_0=\sum_{h=1}^n\delta_hw_h\), \(\delta_h=1/(8n)\) for \(h<n\), \(\delta_n=2\). The signed base-five expansion into \(4n\) independent centered digits is an exact Cartesian bijection. Let \(I=\mathcal I(U)\). Define \(A_j=\sum_{h\ge j}\delta_h=2+(n-j)/(8n)\), \(1\le j\le n\). The actual nested masks and full norm give
\[
  \|D\|^2=(\log5)\sum_j A_j^2,\qquad
  \|I\|^2=4n\log5,\qquad
  \langle D,I\rangle=(\log5)\sum_j A_j.
\]
For the last identity, separate a complete \(h\)-digit block \(L_h\) and its independent complementary record \(Z_h\). The mask \(w_h\) is a union of \(h\) actual periods, so \(L_h\) has full norm for it, with any positional power of \(5\) leaving the generic digit point unchanged. Absorption gives \(\zeta_{w_h}(U)\mathbin{\dot+}\mathcal I(Z_h)=I\). The cone distance from \(\zeta_{w_h}(U)\) to that sum is \(\|\mathcal I(Z_h)\|\), giving pairing \(h\log5\). Pairing with \(I\) is additive on centered points on the uniform full record: apply superadditivity to \(I\) and its opposite separately and use the exact zero sum of those two products. This gives the formula for \(D\); it does not assert raw finite-cap scaling invariance.

**One incomplete record.** If the record is a function of the original digits outside any entire contiguous \(n\)-digit block, that omitted block has full norm for \(a\); the other positional sum is a function of the remaining digits. The [full-norm shift bound and acuteness](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L144-L173) ([acuteness](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L247-L253)) give \(\langle D,x\rangle=0\) for any centered point \(x\) on that record. Its distance is \((\|D\|^2+\|x\|^2)^{1/2}\).

**Two records that jointly retain all digits.** Let \(x,y\) be arbitrary centered points depending on the respective two literal contiguous \(2n\)-digit halves of \(U\), with no freeness assumption. Their independence gives \(\langle x,y\rangle=0\) by [the source independence lemma](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/EntropyCone.lean#L178-L196), while \(\langle D,x\rangle=\langle D,y\rangle=0\) by the first check. Put \(z=x\mathbin{\dot+}y\). The actual [CAT(0) cone distance identities](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/CatZero/Associativity.lean#L27-L35) give \(\|z\|^2=\|x\|^2+\|y\|^2\), \(d(z,x)=\|y\|\), \(d(z,y)=\|x\|\). The pairing with \(D/\|D\|\) is 1-Lipschitz. Thus
\(\langle D,z\rangle\le\|D\|\min(\|x\|,\|y\|)\le\|D\|\|z\|/\sqrt2\), yielding \(d(D,z)^2\ge\|D\|^2/2\). Pairing with the sum need not be zero: the two half-information points themselves add to \(I\). This is not a Hilbert direct-sum projection assertion.

**A full-record pad still does not suffice.** For any centered \(z\) on \(U\) and \(t\ge0\), [uniform opposite cancellation](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/OppositeInfo.lean#L153-L171) gives \(\langle D,z\mathbin{\dot+}tI\rangle=\langle D,z\rangle+t\langle D,I\rangle\): apply superadditivity for the lower bound and to the cancellation by \(t\mathcal I^-(U)\) for the upper bound. No reassociation is used. Also \(I\) is the full-norm digit point of the uniform \(4n\)-letter law for the mask of \(4n\) copies of the unit period, so \(\langle z,I\rangle\ge0\) by acuteness. Minimizing the quadratic lower bound from these identities gives
\[
 \begin{split}
 \inf_{\substack{x\ \mathrm{centered\ on\ an\ incomplete\ record}\\t\ge0}}
 d(D,x\mathbin{\dot+}tI)^2
   &=\tfrac34\|D\|^2+(\log5)\frac{n^2-1}{3072n},\\
 d(D,(x\mathbin{\dot+}y)\mathbin{\dot+}tI)^2
   &\ge\tfrac14\|D\|^2+(\log5)\frac{n^2-1}{3072n}
       \quad\text{for the two halves above}.
 \end{split}
\]
The first is attained with \(x=0\). The common subtracted square is \(\langle D,I\rangle^2/\|I\|^2\); the explicit correction is \((\log5)/4\) times the unnormalized variance of the \(A_j\). Thus paying arbitrary costs separately on two jointly exhaustive half-records, then adding them and even padding by nonnegative whole information, is not a cofinal witness scheme. No assertion is made for external random inputs, general cone combinations or arbitrary centered points on the full record. A genuine mixed witness or a separate penalty-uniform upper bound is still needed.

# CP397: a paid affine pairing model, and why it is not the source lift

A genuinely paid rank-filtration model on the old CP397 raw chart can reproduce the selected local pairing **on the same specimen**, including a separate two-digit test. It uses signed sheet data, not just quotient sizes. But a deterministic fixed-fibre implementation cannot also reproduce the source's independent-specimen comparison. Giving different specimen partitions separate commuting factors fixes that one comparison and then fails the actual source shear. These restrictions leave a precise construction problem rather than an identification of the affine model with the source.

## 1. The actual tangent block

Work over \(K=\mathbf Q(i)\) on the [same held chart and exact uniform specimen][source-test]. The first physical two-plane is the span of the published raw \(U=B_y,V_*=B_k\), with literal \(\kappa,c\). Use two original unused free directions \(W_0,W_1\) at the ports \(0213/2/0,0213/2/1\). These lie in the unchanged held/observer kernel, are disjoint from the support of \(U,V\), and their literal rows together with \(\kappa,c\) give an integral retraction of the block. The second digit block uses the original free \(0312/2/0,0312/2/1\) for the copied two coordinates of that digit, and \(0321/2/0,0321/2/1\) as its hidden directions. These are explicit extra recorded reads in the free raw axes; no claim is made that the unaugmented observer used those digit reads.

For a fixed specimen and digit, take its actual two signed coordinate readings \(b=(b_0,b_1)\) with balanced \(7\)-representatives. Put
\[
 L_b(x)=-b_1x_0+b_0x_1,\qquad
 w_b=W_0+(b_0+ib_1)W_1.
\]
At \(b=0\) choose a fixed nonzero row, e.g. \(L_0=(0,1)\), so a change of slope is not erased there. Place the actual raw specimen as origin of an affine torsor, with tangent the graph of \(\chi L_b w_b\) in the physical four-dimensional block. In the first block the origin is \(z(V)=\kappa B_y+cB_k\), where \(V=\kappa+ic\) now denotes the uniform specimen. In the second it is the literal copied second digit in the two free read axes. Translating between two integral lifts in the same old cap translates the origins by the actual raw difference; it does not change the tangent if the designated digits are unchanged. Requiring every translate to lie in the very same **linear** two-plane instead would be a different construction.

Let \(h=k!\), \(\nu=\log7\), \(A=\sqrt{8\nu}\), \(x\in(1,7]\), \(\mu_e=7^e x\), and \(m_e=\lfloor2A\mu_e h\rfloor\). For a sheet sign \(s=\pm1\), one may choose the slopes
\[
          \chi_{e,s,k}=s(-1)^e i+2^{q_k}7^{m_e},
             \qquad q_k\to\infty,\quad q_k=o(h).
\]
The graph is primitive in this literal split block: the \(\kappa,c\) row projection is its integer retraction, with no division by a raw divisor. We do not give the resulting tangent block the original physical metric of a source arity-one cone point; its centered filtration metric is the ordinary normalized rank metric for the explicit block.

The flags in the two digit blocks have jumps \(+A a_j/2,-A a_j/2\) at score \(a_j\). With the same specimen and two different planes, their tangent difference has one finite Smith exponent \(e_j=v_7(\chi-\psi)+v_7(\operatorname{content}L_b)\) and one infinite exponent, because \(w_b\) is primitive. The finite content is bounded in this fixed packet. The relative index of the ordinary graph lattice, after subtracting the common jump shift, contributes
\[
       \frac{A a_j}{8h}\min(\lfloor A b_j h\rfloor,e_j)
       \quad\text{to the centered local pairing, up to rounding vanishing as \(h\) grows.}
\]
Indeed the graph of the difference lies in a single primitive row direction; in a cutoff shifted by the right gap, the parameter's extra depth is the minimum of the shift and its Smith exponent. The common intersecting plane direction contributes the full index, canceled by the common shift. At distinct period levels the generic intersection is one in rank four, so the centered generic inner product is zero. In the full two-block rank eight, the squared-norm contribution is \(A^2 a_j^2/8=\nu a_j^2\).

Following the Frobenius period orbit keeps \(s(-1)^e\) fixed. For unequal period levels, same-orbit exponent divided by \(h\) tends to \(2A\min(\mu_e,\mu_f)\); opposite orbit has order zero at \(7\) before the bounded content term. For any fixed depth, the same-orbit residues of the tangent difference therefore vanish eventually, and at the dyadic prime the two rational corrections both carry \(2^{q_k}\). This is a relative cofinal cap statement, not an equality of generic graphs. The signed sheet change at fixed specimen acts on the evaluation \(\kappa+s i c\) by conjugation; alternatively reflect the physical specimen \(c\mapsto-c\) and keep the sheet sign. Doing both is not the source conjugation. In the literal held chart that reflection fixes \(\kappa,\rho\) and sends \(d\mapsto-d-14\kappa\); no dyadic reboxing is used.

The physical graph height is paid. If \(u_0,u_1\) are the original spanning vectors of the physical input plane, their graph wedge is the fixed \(u_0\wedge u_1\) plus the nonzero \(\chi\)-linear wedge along \(w_b\). It is primitive by the same literal projection, and its actual Archimedean log norm grows by \(m_e\log7+O(q_k+1)\) at each fixed specimen and sector. This is a physical slope price, not a proof of equality with the source Lipschitz-height functional.

## 2. A single comparable model for the same-specimen pairing

Use a log-uniform mesh on \((1,7]\), with \(x_r=7^{(r-1/2)/N}\), and one specified arithmetic direct sum of the above literal blocks indexed by specimen and mesh position. At each finite stage all the compared profiles use the **same** direct sum, rank and origin assignments. Normalize by its total rank and take the mesh limit; bounded interval profiles give the ordinary Riemann integral in \(dx/x\). For example one can first take the factorial limit at a fixed mesh, then refine, or choose a slowly refining diagonal sequence. The factor \(A^2/8=\nu\) cancels the \(1/\log7\) in the normalized log-mesh average. Thus on the selected same-specimen tests the model gives
\[
 \sum_j\int a_j(x)\min\{b_j(x),2\min(\mu_e,\mu_f)\}\,\frac{dx}{x}
       \quad\text{on the matched orbit, and \(0\) on the opposite one.}
\]
This is obtained from the one Smith direction per digit and the common rank normalization, not fitted as a scalar formula. With \(a_H\) and \(u\) of the actual test it gives \(8/7\) versus \(0\), and with the low input it gives \(2/7\) in the matched case. A separate profile on \((2,3]\), with left digit scores \((1,1)\) in period \(3\) and right scores \((x/2,x/4)\) in period \(0\) or its next transported period, gives \(3/4\) versus \(0\). In the source the two slopes \(x/4,x/4\) move the right polygon to period \(3\). The left profile is itself central under the complete two-digit period. Symmetric preservation of the inner product under reduction and the pairing sandwich then give the exact result; this does not interchange the two arguments of \(\beta\). Neither test defines the generic block by importing the desired source point.

These are comparable **same-specimen** pairings and congruence maps. The direct sum and mesh do not furnish a type-correct map into the source arity-one rank module or establish the source local-permutation action.

## 3. No deterministic fixed-fibre promotion

This last distinction is decisive for a broad class. Let the finite canonical specimen have \(N_0=7^8\) equiprobable values. Suppose a deterministic fixed-fibre model compares the two arms from values \(v,w\) in the same physical placements and normalizations whether the values arise by using the same sample or by feeding a fresh independent sample. Write \(e(v,w)\) for its local pairing excess over the generic inner product, averaged over any common sector if needed. Each \(e(v,w)\ge0\), by the ordinary pairing sandwich. The same-sample excess is \(N_0^{-1}\sum_v e(v,v)\); for an independent sample, it is \(N_0^{-2}\sum_{v,w}e(v,w)\). Hence
\[
      e_{\mathrm{ind}}\ \ge\ e_{\mathrm{same}}/N_0 .
\]
This inequality remains exact under positive rank averaging and limits with the same finite specimen. In the actual source test, the fresh input is uniform modulo \(7^2\) **given** the first input, so the [independent-period reduction identity][independent] gives zero reduced inner product; generic centered orthogonality also gives zero. The same-sample excess is \(8/7\). A fixed-fibre implementation that obtains this positive excess must therefore fail the independent test by at least \(8/(7\cdot7^8)\). Translating affine origins to new representatives of a fixed old cap does not by itself change the logic of this inequality. A genuinely different joint placement, functorial in how specimen variables are related, is necessary.

Nor is it enough to send each distinct sample partition into an independent commuting tensor factor. On one raw chart take independent uniform variables \(V,W\) and form their actual sum \(V+W\). The source's [change-of-variables identity][shear] identifies the cone sum of the points of \(V,W\) with the cone sum of the points of \(V+W,W\) for the same supported small profile. In a separate-factor realization the three distinct partition points live in different mutually orthogonal directions, and those two sums are different. This is an independent held-out obstruction to that proposed repair. It does not say that all possible equivariant tensor actions fail.

The remaining map must simultaneously treat the affine origin, the moving tangent, and the change of joint placements of distinct specimen variables. Neither the fitted value of one pairing, a fixed linear anchor nor assigning a separate factor to each observed partition supplies that map.

An [exact arithmetic replay][replay] checks the rank-one graph Smith comparisons, the source test integrals, and the collision factor. It does not formalize the source identities in Lean.

[source-test]: cp397-held-volume-row.md#5-a-nonzero-fixed-prime-test-on-the-original-raw-sampling-chart
[independent]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L105-L110
[shear]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L430-L455
[replay]: ../../computations/support/cp397-affine-paid-pairing.js

## 4. A linear-signature placement repairs two tests, but fails periodicity

There is a different actual finite-lattice placement which avoids the two simple failures above. Let \(R=\mathbf Z[i]_{(7)}\) and let \(L_I\) be the \(R\)-module of functions on a finite specimen pattern \(I\), modulo constant functions, with pullback under enlargement of the pattern. It is an actual finite free lattice; pullback is primitive, and the original local permutations act by permutation of the argument. Use the literal signature \(\theta(V)=[\kappa+ic]\). For two independent uniformly lifted raw specimens, evaluation differences at \((V,W)=(1,0),(0,1)\) from \((0,0)\) give an integral retraction certifying that \(\theta(V),\theta(W)\) span a primitive rank-two sublattice, also modulo \(7\). For a prescribed tangent line \(P\) put \(S=\theta(V)\otimes P\) in the positive module \(E\). In \(E^*\) use the signed negative jump on the quotient by \(S^\perp\). This is an annihilator construction, not a chosen complement or a separate constant spectator.

For two such lines \(S,T\) the resulting primal–dual flags have generic pairing \(2ab\dim(S\cap T)\), and the same formula on primitive reductions. In a discrete valuation lattice the common unit-axis calculation of the two Rees terms gives total scaled pairing \(2a\min(\lfloor hb\rfloor,m)/h\) for distinct primitive lines of relative order \(m\): in the primal term the line moves by \(\min(\lfloor hb\rfloor,m)\), and in the dual the image of the dual Rees lattice under evaluation on \(S\) has exactly that same index. The negative quotient contribution therefore has the same sign as the primal gain. These are unnormalized finite-lattice formulas; any one common rank normalization applies to both. Independent literal signatures give order zero and hence zero generic and reduced pairings. At one common profile, the primal sum and its dual annihilator are unchanged by \(\theta(V)\mapsto\theta(V+W)=\theta(V)+\theta(W)\), so this placement also obeys the corresponding shear. These checks do not make \(E\oplus E^*\) an arity-one object in the source.

The held-out periodicity test is different. Take \(M=4\cdot7^4\) and the literal representative \(V'=V+MW\) on the same raw coordinates, so it has the same original tested caps as \(V\). On the primitive two-signature sublattice the two lines are \(e_1\) and \(e_1+M e_2\), with exact relative order \(v_7(M)=4\), independent of \(h\) and of the common primitive tangent factor. Its normalized local pairing tends to zero, while its self-pairing stays positive. The actual source [box-period identity][periodic] makes this change of representative preserve the entire second pairing for a one-period profile. Thus the literal linear-signature model, including its canonical dual correction, fixes independence and the shear but not that cofinal periodicity. The same obstruction applies to varying linear signature maps if the two raw signatures stay primitively independent and a fixed profile uses the same tangent factor for the two representatives. It does not exclude higher-rank or genuinely nonlinear generic data that are not tied to a single signature line.

[periodic]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L167-L174

Even a nonlinear assignment of **one primitive projective line per specimen** encounters the same obstruction if it preserves the exact generic shear spans and primitive independence on the following literal three-specimen grid. Let \(V,W,U\) be independent original inputs with primitive signature triple \(x,y,z\); since the changes of variables below are integral unimodular completions, every pair used in a shear is jointly uniform modulo the required powers. Normalize the signatures of \(V+aW\) and \(V+bU\) as \([x+f(a)y]\) and \([x+g(b)z]\). The span equalities with \(U,W\), respectively, imply that \(V+aW+bU\) has signature \([x+f(a)y+g(b)z]\): it lies in the intersection of the two indicated planes, and primitivity of the pairs gives the normalizations. Write the signature of \(W+U\) as \([y+\lambda z]\) with \(\lambda\) a unit. The diagonal unit shear by \(W+U\) now forces
\[
  g(b+1)-g(b)=\lambda(f(a+1)-f(a))
\]
for every integer \(a,b\). Thus \(f(a)=a f(1)\), and \(f(1)\) is a unit by the primitive pair \(V+W,V\). The representative \(V+MW\) is again necessarily at exact order \(v_7(M)\) from \(V\), even if the maps vary with the stage. This argument requires exact finite-stage generic span laws and primitive placement on this entire grid; it does not apply to a rule that only satisfies asymptotic shears, to general flagged subquotients, or merely to scalar matching on isolated pairs.

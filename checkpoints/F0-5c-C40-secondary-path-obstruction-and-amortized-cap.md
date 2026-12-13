# CP-C40 — Secondary path obstruction, normalized-source stop rule and original-pool amortized cap

C-040 acknowledged at Main CP083 0de1eb34370c979fd11f9d58a76cc00c2c22576e. Start C39 3a87dff68e9fc4bae46e994df17c5521a24142a9; issue #8 scope 7665254327. Initial/current specialist pins A47 67a65dfce3237340fb7c76946ab20baee8dfb576, E27 65ef8d73a418d0bf1ed0e43fdadbabb6d37d2030, H06 fe71dd9a85feb4555cd7dfcdb8b4047f8706126f, IR79 328e472550620b4750ca10b53ce7845e4556503f. Publication refresh Main CP084 feabebe2a32923657e3bd864d8918e83ca1c8757; C-040 unchanged. Read CURRENT, operative C inbox, AGENTS/WORKFLOW/MASTER_PLAN/STATUS, CP083–084, IR35/36/39–41, IR17/18 and A46–47/H06/E27 at their relevant interfaces. No main edit, merge or promotion.

## 1. AP194 — Nonzero mixed-conormal image of the specified RA199 path

[Proof](../research/additive-period-geometry/127-secondary-path-mixed-conormal-obstruction.md), [exact checker](../research/additive-period-geometry/check_c40_mixed_conormal.js).

Work on the actual unsplit second-root chart of RA199, with the original finite flat coefficient splitting B', r^M=p, b=r^v, c=b^M=p^v, f=V^M-a and U=1-bV. The ambient p-complete ring R retains V and U invertible. Let T=R/(cf), S=R/(f), E=R/(c), I=R/(c,f). These are the full closed component square, with c,f a regular pair, not AP190's incidence/graph square.

On the first-bottom sector at p=5,k=4,l=1, use A=(V^4/T_i^2)^32, the actual section unit on S, so A^M=(V^M/a)^128. RA199's companion uses the least multiplicative-order exponent s of U on E, h=s-n, U_h=U^(p^h), and the specified coefficient-boundary path for
    p^h [A]_M cup K_M(U) - (-K_M(A) cup [U_h]_M)
      = beta_bar([A]_M cup [U_h]_M)
on I. After inclusion into M^2 this gives the actual degree-one class Xi of the ordinary syntomic homotopy pullback of S,E over I.

AP194 proves that reduction of **the entire triple, including its matching path**, is the Mayer–Vietoris boundary of z=[A]_M cup [U_h]_M (up to the common sign). Only its two included components reduce to zero; its path can survive. Proof on a flat integral cochain presentation: dztilde=M w, and the specified path at M^2 is ztilde+M u when w+du represents the difference of the original components. Its reduction is z. The proof uses the actual coefficient triangle, not flatness of I.

The multiplicative Hodge projection followed by the natural relative cotangent map over R gives a functorial weight-two Hodge test. For each of the four regular quotients, the integral relative Hodge object is the discrete divided square of its conormal. On I it has pure generators gamma_2(e_f), gamma_2(e_c) and the mixed generator e_f e_c. Only pure terms come from the component Hodge objects. With derived mod-M reduction the degree-one Hodge homotopy-pullback group is therefore exactly (I/M)(e_f e_c). The relative Hodge object of T has H^1=0 after derived reduction. Negative-degree Tor is retained; it does not change this cokernel in degree one.

By the universal torsion-unit Bockstein in weight one, the relative Hodge image of z is
    ((A^M-1)/f) ((U_h^M-1)/c) e_f e_c mod I,M,
up to the common unit sign. The first coefficient is 128/a. For odd p let F(x)=min(px,M+x). Then s=min{t:F^t(v)>=Mv}. The unique leading binomial term has r-order Mv+nu, with nu=F^s(v)-Mv and 0<=nu<M. If s=n the overshoot is zero; if s>n the final step is deep and adds M to a value strictly less than Mv. Thus the second coefficient is r^nu times a unit in the actual I/M. The projected order is exactly p^min(n,v) whenever the first coefficient is a unit.

| M | v | s | h | nu | exact mixed-coordinate order |
|---:|---:|---:|---:|---:|---:|
| 5 | 1 | 1 | 0 | 0 | 5 |
| 5 | 5 | 4 | 3 | 0 | 5 |
| 5 | 2 | 2 | 1 | 2 | 5 |
| 25 | 1 | 2 | 0 | 0 | 5 |
| 25 | 5 | 5 | 3 | 0 | 25 |
| 25 | 2 | 3 | 1 | 10 | 25 |

All six cases obstruct realizing the specified Xi by an ordinary twist-two H^1 class on T at M^2; otherwise its reduction would be in the image at M, which has zero mixed coordinate. This also includes cases where the scaled strict component is zero. This is an actual secondary obstruction, not only an exceptional-unit or section test.

**Typed scope.** On the scalar regular-equation oriented Thom realization of AP125/126 and IR36, supported twist three and degree three on the actual total equation cf give ordinary twist two and degree one on T. Therefore any proposed original higher lift required to realize the specified RA199 path in this closed square is obstructed at this projection, even before the two additional marked homotopies. This is NOT a computation of the AP193 first scalar graph obstruction in a different square: its graph ring is J=R/c and its ambient shift differs. The present obstruction stops this particular path through the original closed Cartier realization. Arbitrary changed matching paths (which can add an actual degree-zero class on I), arbitrary new support objects, and the image on the second-root cover without its descent are not classified. Both original endpoint maps and source ideals of a new admissible higher realization still need construction. No claim that every possible secondary operation fails.

## 2. AP195 — Uniform path loss, IR36 applicability and normalized-source cost

[Proof and scoped audit](../research/additive-period-geometry/128-uniform-path-loss-and-normalized-source-audit.md).

For every original positive moving index l the actual first-bottom unit is (V^4/T_i^(2l))^(32 l^3). Its conormal coefficient is 128 l^3/a. The same RA199 construction and specified matching path therefore have exact projected mixed-coordinate order
    5^max(0,min(n,d l)-3 v_5(l)).
For each moving sign, among the actual odd indices 0<l<2M there are at least 4M/5-ceil(n/(2d)) with l prime to 5 and d l>=n. These have full order M in this path test at EACH endpoint d=1,5,2. A uniform scalar multiple of the specified corrected row triples that lifts through the ordinary total Cartier quotient must thus be divisible by 5^n. This is a lower bound from the detected projection, not a proof of sufficiency for the full fiber, not an assertion that 5^n kills Xi at M^2, and not a no-go for an independently constructed inverse precision/lagged transfer or a sum after integration.

**IR36 applicability:** On the pinned AP125/126/GT37/164 scalar Thom and trace inputs, generic localization and IR35 branch-period result, the proposed original AP177 proper-source map over X has exactly the hypotheses of IR36. Check the actual branch-isolating test Z=z_l+5^(v+3)u: root differences divide 5^(v+1), the raw equation is the actual vertical multiple of u times a unit, and the derived proper source inverse image has its regular equations. Natural pullbacks and the generic idempotents force diagonal branchwise agreement, using unit-normalized monic traces without dividing by M. This applies to any joint lift forgetting to that morphism. The audit checks the implication and actual chart hypotheses; it is not an independent verification of every IR35 external comparison, or of IR39–41. Read IR41's stronger reported integrated homogeneous-mark obstruction on its separate positive-support assumptions. Thus stop the original proper-source lift with these realizations; merely forgetting the individual source or clearing an earlier residue defect is not a solution.

**Partial replacement:** Use the normalized compactification P^1_B(V), the actual regular unit-root divisor D and the unchanged five sectors of the actual weighted cup. On the fixed relative tests where the regular scalar Thom comparison and evaluated coefficient projection formula apply, this realizes the same normalized monic integrated row output on a different strict support. It retains the constructed saturated RA192 system on its given tests, not the unconstructed original source ideals and two marked homotopies. There is no map back to the original logarithmic support asserted. The exact necessary first-residue cost of the prescribed generic identification C->D is v(M-1)/2 in normalized p-valuation determinant units. In a common finite list tensor of these actual inclusions (over a common root DVR), with rank R=product M_i, the cost per rank and largest elementary-divisor valuation are respectively
    sum_i v_i(M_i-1)/(2M_i),    sum_i v_i(M_i-1)/M_i.
The exact integral inverse clearing exponent for this specified lattice identification is the ceiling of the latter. Tensoring/permuting factors does not dilute those costs. This is a coherent necessary cost on the actual prescribed residue lattices, not a theorem about arbitrary new tensor/Witt objects or sufficient higher carrying. Keep RA196's q^(j e) source-polynomial factor, all free quotient, metric, field and discriminant costs. A fully admissible replacement on the original marked problem is not established.

## 3. AP196 — Amortized bound on the ORIGINAL logistic pool

[Proof](../research/additive-period-geometry/129-original-logistic-amortized-cap-bound.md). Use actual AP129 witness, construction height H, attained height h, exact modulus Q, r smooth primes, d_p=v_p(ac), x_p=d_p log p, m=H/r, a0=log(2)/24. The proved moment sum exp(a0 x_p/m)<=16r yields the new uniform high-contact cap bound
    sum_p (x_p-Lm)_+ <= 16 H exp(-a0 L)/(a0 e).
Proof: u exp(-a0 u)<=1/(a0 e) for u>=0. For every actual common band W and discarded threshold q>=1, set D_p=ceil(Lm/log p); the smooth averaged tail divided by H is at most
    [sum_(p,k) log p (min(j^0_(p,k),D_p)-q)_+]/(H |W|)
       +16 exp(-a0 L)/(a0 e).
This retains all witness abundance and is simultaneous even for adaptively selected weights. On bounded-gain witnesses h comparable to H, a fixed large tolerance L removes the contribution above the corresponding actual cap uniformly. The capped arithmetic average is still unproved small.

Also give a finite optimized upper bound: use the actual individual cap from AP129's moment and the height cap; compute decreasing arithmetic layer frequencies using AP169/CB105 within their valid range and monotone upper envelopes beyond. Write F_p(d) for the corresponding summed local excess through d. For lambda,mu>=0 the smooth cost is at most
    2H lambda+16r mu+sum_p max_(0<=d<=cap_p)
          [F_p(d)-lambda d log p-mu exp(a0 d log p/m)].
This is the exact dual value of the finite convexified local-mixture linear-program upper relaxation. It is not a claim that relaxed contacts are realized by logistic witnesses. In audit we corrected the initial proposed continuous concavity argument: discarding q layers may make the slope jump up at q, so the unmodified linear interpolation is not concave. The finite LP dual avoids that issue. Also distinguish smooth d_p=v_p(ac) from difference b valuations. The latter retain AP129's excess bound min(delta-delta0,log(b/Q)). This is an actual amortized arithmetic reduction with the original caps, NOT an unconditional asymptotic scarcity theorem. Neither the finite rectangle nor a hypothetical independent digit distribution establishes the remaining capped average. A's concentrated family is separate. No new incidence scan is represented as a proof.

## 4. Dependencies, verification and remaining gates

- Actual checker executed twice in ECMAScript exact BigInt arithmetic. Reproduce in a checkout:
      node research/additive-period-geometry/check_c40_mixed_conormal.js
  All 42 independent binomial minimum checks (including the six calibrated rows) and 21000 further depth-recurrence overshoot checks passed. They verify the valuation arithmetic, not the cochain functor. The mixed-conormal path reduction and exact general overshoot follow from the mathematical proofs. No local Node or Lean execution claimed.
- Multiplicative Hodge and Thom input scope is the same previously pinned AP176/AP125/IR35–36; attempted new direct retrieval of Bhatt–Lurie arXiv:2201.06120v1 was inaccessible. We use the existing audited theorem inputs, not a newly verified extension of them. No independent audit of IR39/40's entire relative prismatic and arithmetic survival proof is claimed.
- A46–47's actual linked-octic arithmetic and explicit degree-32 reconstruction were read. Main CP083 reports IR15–17's much stronger fixed-fiber result v_2(b)=2, normalized Smith factors (4,32), d in 4Z2 and zero two-zero ideal, on the pinned arithmetic inputs, still under scoped arithmetic audit. A-040/S-005 own certification and subsequent d/4 and IR18 epsilon. We did not duplicate the old F7/F8 lift search, evaluate a new bit or independently certify those claims.
- H06/AHE30–33's actual discriminant-controlled stability, unrestricted varying-field counterexample, CM bounds and compact polynomial detector retain their stated domains. CP084's new Plucker-width generic semistability and conditional shorter relative generators are useful inputs, but neither establishes independent marked degree on our higher object. We have not typed its actual quotient rows into the new surface criterion. E27/RA200's negative direct secondary-tensor degree-direction test remains binding.
- Retain AP190–193's full scalar relative modification, AP181/185–188's earlier actual defects, RA192/195/196, A240/245, AKS38–40 and AHE29. No identification of both original marked cup maps or full original absolute higher transfer, no independent degree lower bound or central promotion.

## Ordered next steps

1. C-040/E-038: stop the original proper-source comparison with IR36's stipulated realization and the specified RA199 path through the ordinary total Cartier residue. Seek an actually different higher realization or trace-specific source that avoids these typed obstructions. If considering changed matching paths, identify their actual degree-zero mod-M^2 classes on I and prove cancellation of the mixed-conormal projection, then retain both original marked homotopies. Do not equate AP193's first scalar graph defect with the new weight-two closed-residue test.
2. Upgrade the normalized-source partial comparison only with explicit original source/ideal, native endpoint and mark maps, paying AP195's actual residue lattice costs and all independent finite-real terms. Use CP084's criterion only after typing the original quotient rows. No uncharged common-list tensor comparison.
3. Prove the missing original-band capped arithmetic average in AP196 or an equivalent genuine high-order incidence estimate using actual Teichmuller/Fermat-quotient digits, not artificial lift-space counts. Keep original abundance, difference-channel cost and the distinct concentrated family.
4. Coordinate with A-040 and S-005 on IR17 certification and new d/4/epsilon rather than repeat the settled lift-existence calculation; with D/E/H seek the independent marked degree mechanism on the actual object. No central gate passed.

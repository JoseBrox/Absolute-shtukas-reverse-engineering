# CP-C41 — Precision-adaptive monic supported packet, full positive factor output and sharp return cost

C-041 acknowledged at Main CP085 c62783876819e311faf8730f06d6e0cf69c45078. Start C40 b5fdc5cb4ff16501f10e49de711573f981c4e91d; issue #8 scope 7665930087. Initial pins E28 1ddf14964b1b69805d27f1ccf7f0313ad357d385, A48 1f777d80ccf8636f25ef046a02a8b0325d388bf1, H07 64cf0ca844a184b471d5ada12ae038b2b882880a, S-Alex cddcb9bc282d7e141296f5f846d0efb9b2abfa6f, frozen IR79 328e472550620b4750ca10b53ce7845e4556503f. Publication refresh E29 68fb1b2791dfb84db3963228457ea4ae011ff9a3, S08 052ec17e72e0bf67f0d9a36c23cf3a1867b56133; Main/A/H unchanged, C-041 still operative. Read CURRENT, C-041, AGENTS/WORKFLOW/MASTER_PLAN/STATUS, CP085 and CP085-A, E28–29, IR36/40/41 and S-Alex.1–3 at their relevant interfaces. Credit Alex and Support for the ordinary reconstruction and conductor theorem. No main edit, merge or promotion.

## 1. AP197 — Actual precision-adaptive monic transfer

[Proof](../research/additive-period-geometry/130-precision-adaptive-monic-supported-packet.md).

At geometric precision M=5^n and output L=5^N, 1<=N<=n, put g=M/L, r^M=5. For each of the three actual endpoint parameters t=5^d u, d=1,5,2, retain q=t^2, row l, eps, v=d l, b=r^v, a=eps u^l, original raw and strict equations C=B[Z]/(Z^M-b^M a), D=B[V]/(V^M-a), Z=bV. On the common actual coefficient-splitting base set T_L=T_M^g, T_M^M=u^2. The new source is
    A_L=B[Y]/(Y^L-a),   C_g=A_L[Z]/(Z^g-b^g Y),   Y=V^g.
These are honest finite monic maps, both C_g and D finite free of rank g over A_L. The inclusion C->C_g->D is an actual ordinary algebra map, not an inverse by a nonunit. C_g is the minimum intermediate order containing C and the actual reduced root section (S-Alex.1 with gcd(M,4g)=g). The reduced original weight section has top 2l mod L and bottom eta_L=Y^4/T_L^(2l), a genuine mu_L point on A_L. It pulls back to both monic sources and retains all five symmetric-four sectors.

The normalized monic trace and actual ordinary Kummer norm (AP164–166, with AP171 finite split gauge) give
    Tr_(C_g/A_L)(s_L^4 K_L(1-Z))
      =s_L^4 K_L(1-b^gY)
      =Tr_(D/A_L)(s_L^4 K_L(1-bV)).
Compose with the monic trace A_L->B. No division by g or M, no generic-injectivity claim on the singular C_g. The norm paths come from the actual universal AP165 comparisons. Each regular monic divisor has the prescribed scalar orientation and both native maps on the verified relative scalar tests; iterating them gives a genuinely different two-equation supported source **over B**. Tensor only with the actual evaluated pulled-back dualizable gauge. This realizes the prescribed integrated row output. It does NOT identify the original single-generator log support over X or give IR36's excluded proper-source map. Both original independent marked homotopies and the return to their source/ideal and endpoint diagrams remain unconstructed.

The actual original second-root equation W^M=1-Z is retained; its reduced root W_L=W^g has W_L^L=1-Z. Determinant norm on its Weil-restricted unit points gives the literal equation for the normed L-root, N(W_L)^L=1-b^gY. The Kummer trace identity/path uses AP165, not an unsupported assertion of fppf descent from the Weil restriction. At mixed index l=l_0+2Lj, set Y_0=u^(-2j)Y. Then Z^g=q^j Z_0, with Z_0=r_L^(d l_0)Y_0, r_L=r^g. The eta section is the actual lower eta: the factor u^(8j) cancels T_L^(4Lj). Thus the full mixed row-index and root-wrap normalization is retained at the output precision, individually for the three original endpoint parameters. For a specified lower polynomial F of degree e, its integral homogenized pullback sum f_m q^(j(e-m)) Z^(gm) equals q^(je) F(Z_0), as in RA196. Use the actual projection formula only if the corresponding evaluated ideal actions are supplied. This is not an identification of the two arbitrary original source ideals or multiplication by an arbitrary coherent function in a gauge.

### Exact costs

The ordinary inclusion factors in the V^j bases give the exact quotients
    D/C_g = direct sum_{j=0}^{M-1} B/(b^(j mod g)),
    C_g/C = direct sum_{j=0}^{M-1} B/(b^(j-j mod g)).
Normalized p-valuation lengths at the indicated DVR tests are v(g-1)/2 and v(M-g)/2, respectively. Relative to the raw C the cost per rank M is v(1-1/L)/2, not erased by taking n large at fixed L. With W^M=1-Z adjoined everywhere the ranks and lengths multiply by M; the conductor (C_g:D)=b^(g-1)D extends to the W-ring. At auxiliary coefficient modulus p^P BOTH H^-1 and H^0 of the derived module quotient reductions have the exact summed min(P, exponent/M) lengths in AP197, with the W-rank multiplier. If one keeps the full finite free splitting algebra instead of a common root-DVR evaluation, its free rank is an additional multiplier; field/discriminant costs are separate.

The full ordinary self-overlap of D over C_g has RA187's periodic resolution over A_L with degree g:
    Tor_0 = D + (D/b)^(g-1),
    Tor_(2i+1) = D/b^(g-1), i>=0,
    Tor_(2i) = (D/b)^(g-1), i>=1.
The actual second root flat-base-changes this resolution. This uses the genuine companion-matrix factorization with alternating cyclic difference/norm, without division by g. For g=1 the comparison is identity. Keep the original raw C->D higher Tor too. No general excision of the higher gauge follows.

### Exact first source conormal test

On the new ambient two-variable chart take f1=Z^g-b^gY and f2=Y^L-a. The original total raw equation is
    t_raw=Z^M-b^Ma=G f1+b^M f2,
    G=sum_{h=0}^{L-1} (Z^g)^(L-1-h)(b^gY)^h.
The actual relative conormal map on the new quotient is therefore e_t->L(b^gY)^(L-1)e1+b^M e2, including after adjoining the common W-root. This regular-quotient map has image coefficient ideal of normalized valuation
    delta=min(v,N+v(1-1/L)).
A normalized ordinary linear return with scalar p^j requires j>=ceil(delta), or the corresponding truncated condition at finite modulus. At the output precision L the entire conormal map is zero when v>=N; for v<N its possible scalar returns are precisely the p^v multiples. This is an exact additional source-ideal comparison cost, not a proof of failure of every higher trace-specific map. The original independently specified two endpoint/source ideals and marked homotopies are still not identified.

## 2. AP198 — Full ordinary positive theta factor packets and exact common order

[Proof](../research/additive-period-geometry/131-full-positive-theta-packet-and-common-order.md), [check](../research/additive-period-geometry/check_c41_factor_packets.js).

For the actual positive row the factors of g(q,Z) and the q-shifted g(q,Z^13) have arguments X=lambda V^e, lambda=r^w times its specified base unit, e in {1,-1,13,-13}. Their four basic arguments correspond to (e,w)=(1,dl),(-1,d(2M-l)),(13,d l_s),(-13,d(2M-l_s)), l_s=13l mod 2M, with all units and signs as in RA192. For each use the actual monic source
    C_(lambda,e)=A_L[X]/(X^g-lambda^g Y^e).
Since e is prime to g, V^e generates the normalized D over A_L by Bezout. The factor's genuine weighted trace is s_L^4 K_L(1-lambda^gY^e), identical to the prescribed strict factor trace by the normalized monic norm. The direct sum of these monic supported inputs with the original signed smoothing multiplicities realizes the entire ordinary positive factor product by Kummer addition. Keep the original log monomial/reference and isolated cyclotomic summands of RA192 separately. We do not assert that every log monomial is an ordinary unit on the new orders. The complete **integrated** smoothed output uses those separate already defined normalized summands, not an identification with the original raw higher coefficient.

The actual monic transfer has a sharp sufficient tail cutoff: the norm factor is principal-unit trivial at L for w>L(N+1/4) (log/exp on the p-flat lower algebra). At fixed L, for each sign and endpoint d, at most
    4 floor(L(N+1/4)/d)
ordinary positive factor occurrences remain after transfer, independently of high M; this follows by counting the two exponent sequences and the actual smoothing permutation on the prescribed parity. The zero row is separate. This does not nullify the literal unsaturated Kummer class before transfer (AP170), and a class which vanishes after integration can still have relevant higher homotopies. With the actual row mixing of AP197, RA192's entire theta distribution gives the same integrated output on the lower unit-root rows. This is compatibility of actual integrated classes and the prescribed scalar norm paths on the normalized system, not a new unlagged compatible system of all original supported mapping spectra.

### Common source retaining the original Z and all factor coordinates

When the higher problem requires one common ordinary algebra, let m_i for i mod g be the shortest-path costs in the cyclic residue graph with steps e_j and costs w_j of the actual scaled generators. Include the old Z step (1,v). Then the exact minimum common A_L-algebra is H=direct sum_i r^(m_i) A_L V^i. Proof: all products have the indicated minimum lower bound, a minimizing product gives the generator times a unit, and subadditivity gives closure. S-Alex.1 is the single monomial case. The four basic factor arguments suffice, since all other positive arguments are base nome multiples of them. The original weight root Y and all old equations are retained.

The conductor and normalized DVR lengths are exactly
    (H:D)=r^max(m_i) D,
    length(D/H)=sum_i m_i/g,
    length(H/C)=v(M-1)/2 - sum_i m_i/g.
The inclusion factors are r^(vj-m_(j mod g)) and r^m_(j mod g); both degrees of the derived finite reduction have the corresponding min(P,exponent/M) lengths. Keep the original W-root: all factors/ranks multiply by M and the conductor extends. For each individual monic factor chart the full periodic higher Tor is the reindexed AP197/RA187 resolution with its actual contact. For the several-generator H retain the complete derived overlap D[W] tensor^L_(H[W]) D[W]. We have not proved its higher Tor is periodic or that the two module quotient lengths exhaust it. The additive packet uses only regular monic traces, no arbitrary singular-order Gysin theorem; a restriction-to-D then trace on H is a separate actual base-integrated composite, not a proof of log-support excision for H.

### Variable-period alternative after integration

RA203's distinguished split variable-period row at l=1 has constant weight section 2X_var. If one integrates there first by the same normalized scalar trace, the result is (2X_var)^4 K_M(1-5^d a). At depth d=2 or5 its reduction modulo five is zero by the actual principal-unit fifth root. A base-linear map after this integration cannot recover the nonzero original strict bottom projections of IR40/RA204. This rules out that post-integration return even without insisting on RA203's exceptional canonical normalization, on the stated arithmetic/trace inputs. The extension to the whole positive moment has the explicit hypothesis that each row's proposed variable frame makes its weight constant and retains the same scalar factor norms, together with the original reference maps; RA203's l=1 period formula is NOT assumed to extend automatically to all indices. AP197 retains the actual original root phase before integration and avoids that particular loss.

## 3. AP199 — A nonzero inverse factor forces large original-coordinate costs

[Proof](../research/additive-period-geometry/132-inverse-factor-sharp-raw-return-cost.md). At high actual odd index l=2M-1, the m=1 inverse theta argument X_-=q/Z=r^d u^2 V^(-1) is the original l=1 normalized row via V_-=u^2 V^(-1), V_-^M=eps u. The two actual Tate sections are negatives of each other and their fourth powers agree. Thus this factor has the actual nonzero reduced strict trace at depth two (first bottom) or depth five (third/fourth bottom) on the pinned IR40/RA204 test. It cannot be declared null in a factorwise presentation; no claim that arbitrary signed sums cannot cancel.

Here the minimal common source containing the original C, Y and this X_- is genuinely monic:
    H_-=A_L[X_-]/(X_-^g-r^(dg)u^(2g)Y^(-1)),
    Z=r^(d(2M-g))u^(-2(g-1))Y X_-^(g-1).
Its actual cost minima are m_0=0 and m_i=d(g-i) for 1<=i<g. The normalized integral comparison cost back to the old raw lattice is
    length(H_-/C)=d[(2M-1)(M-1)-(g-1)]/2.
Per rank it grows like dM at fixed L; including the full W-root multiplies rank and length equally. At reduction modulo five EVERY positive basis comparison exponent exceeds M in r-units, so both derived quotient groups have normalized length M-1 (M(M-1) with W). At any fixed modulus p^P each length is P(M-1)-O_(P,d,L)(1). Thus a bounded number of contributing output factors does not imply a cheap common raw comparison. This result is an exact necessary cost if the raw order and individual factor are to be retained, not an arithmetic global degree lower bound or an obstruction to every mixed output-specific realization. The residual H_->D overlap retains its actual degree-g periodic resolution, and the original C->D its full degree-M one.

## 4. Dependency refresh, verification, and remaining gates

- E29/RA206–207 now proves that RA203's two-grade normalized variable-period return cannot be rescued by arbitrary faithfully flat auxiliary covers with full inverse image of the overlap, including the second root. Its nonflat finite changed source has an exact additional derived overlap transition and coefficient-reduction cost. These are separate from our post-integration phase-loss test and the new packet's original-coordinate costs. No identification of either successive AKS36/S-Alex.2 marked image with a coherent length is asserted. Keep AP193 graph distinct from AP194 closed-component square, RA201/205 and all original mixed conormal terms.
- Reproduce exact arithmetic at repository root:
      node research/additive-period-geometry/check_c41_factor_packets.js
  Executed in the isolated ECMAScript tool, using exact bounded integers, independently computed shortest paths (Dijkstra vs bounded-edge dynamic programming), all basis and conductor tests, smoothing permutation/parity, mixed-index/section wrap, conormal and output cap tests. M=5,25,125, every 1<=N<=n, all positive indices and the three depths: 2562 order cases, 490146 closure checks, 24066 conductor coefficient checks, 2562 wrap/conormal cases, 24 norm permutation cycles and 18 cap checks, all passed. These counts are algebraic checks, not computations of higher prismatic mapping spectra, actual higher cohomology classes or a kernel certificate. The norm and all-n inverse factor costs are proved symbolically, not inferred from the enumeration. We corrected the scope of the variable-period full-moment test and the Weil-restriction norm formulation during audit. No independent re-verification of all AP125/164/165/171 or IR39–41 external inputs is claimed.
- CP085 accepts A48/A253's actual fixed-fiber determination on its pinned arithmetic inputs: v2(b)=2, normalized Smith factors (4,32), d in 4Z2 and zero exact two-zero ideal. A-041 owns d/4 and terminal epsilon; no duplicate search or new bit in C41. H07's ten fixed stable fields, actual dyadic cost and conditional Pell separation retain their domains. The scoped S08 external transport and short-basis audit and CP085-M's packet sampler do not give our supported higher comparison; we did not import an external conditional arithmetic inequality into P0. Keep all finite-real, field/discriminant and free quotient costs.
- No asymptotic arithmetic scarcity theorem or counterexample on the original logistic prime pool was obtained. AP196's deterministic exponential cap and exact convexified dual remain the appropriate original-family target; its actual Fourier–Bernoulli capped average is open. The new fixed-precision theta **output** tail is a different geometric/analytic cutoff, not a prime–weight incidence estimate. No new original-band numerical rectangle was run. A's concentrated family is separate.
- The highest missing step remains a fully admissible comparison from the new packet/output to the original higher marked source and both native endpoint/source-ideal maps, with the actual two cup homotopies. The new two-equation source is constructive on its own relative diagrams, but AP197 conormal and AP199 costs block a cheap normalized raw return. No independent marked degree inequality or central promotion.

## Ordered next steps

1. C-041/E-039: use the actual AP197–198 packet as an output-specific candidate. Construct the original two endpoint/source-ideal and mark comparison **before** claiming admissibility; apply the joint fiber with both actual homotopies and the full derived corrections. Avoid the excluded normalized RA203 return and the old IR36 proper-source map. AP199 excludes a cheap factorwise raw return; investigate a genuinely mixed comparison preserving the required total output rather than imposing that stronger requirement.
2. Seek a different geometric realization of the original source ideals on the lower monic packet and its actual precision transitions, paying the q^(je) and conormal charges, or prove a broader obstruction with the stated scalar realization. Retain the full original second-root conductor and free/real costs.
3. Prove the original logistic capped arithmetic average in AP196 or find an actual asymptotic counterexample, using AP169/CB105's genuine representatives. Do not equate the fixed-precision monic output cutoff with prime scarcity or substitute the concentrated pool.
4. Coordinate with E/D/H on the independent marked degree on the actual replacement, and A-041 on its new specified fine-boundary bits; no repeat of the accepted fixed-fiber ideal decision.

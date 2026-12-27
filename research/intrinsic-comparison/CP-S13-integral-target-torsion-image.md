# CP-S13-P — The relative target integral torsion condition is attained; absolute refinement

S-014, F0.7b/F0.5c-C/E, Main CP093 9603129d23deab9d32995ed745fe58d7094222dd, scope #41. This note audits the selected comparison in [CP093-P1–2](derived-tensor-descent-and-integral-paths.md) on the actual T17 diagram and resolves its relative-over-B target torsion-image test positively. We then derive the sharper simultaneous absolute necessary condition, and exclude the weight-one-loop family from attaining it at the shallow contacts prime to 5. This is not a decision of the full actual higher-weight torsion image or of absolute larger-cup vanishing.

Inputs and credit:
- [T17, CP-T04](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/56a40e7d2a7cdd0fa1b05982a791f29061b3e2c0/checkpoints/CP-T04-true-marked-relative-and-adelic-convolution.md), [CP091-M](low-contact-syntomic-transgression.md), [CP092-M](multi-relative-absolute-obstruction.md), and CP093-P: the actual animated monic and precision-relative diagrams, finite torsion phases and Hodge projections.
- E34 [RA220–222](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c7d3def6f72ad8063e55ad51dcda2bdc1304550f/research/relative-addition-geometry/97-unit-loop-bocksteins-and-absolute-W-obstruction.md), E35 [RA223–225](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/743feea3c34eb55eec91d5b2c67ae2a927c366fc/research/relative-addition-geometry/98-integral-cross-symbol-and-all-class-W-test.md), C47 [AP215–217](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b9505383371326e6b693a1ace4cce00bb7022a52/research/additive-period-geometry/145-vertical-supported-inverse-overlap-and-high-residue.md). E's unit-loop theorem is essential, not a conclusion that weight-one classes generate higher syntomic cohomology.
- Primary references reopened: Bhatt–Lurie, [Absolute Prismatic Cohomology](https://arxiv.org/html/2201.06120v1), Theorems 7.5.6, 7.6.2 and Remark 8.4.16 (genuine animated weight one and natural Hodge comparison); Bhatt–Mathew, [Syntomic complexes and p-adic étale Tate twists](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/syntomic-complexes-and-padic-etale-tate-twists/5CEB0663B118E5CB3C2F16BD9C17CFB0), Theorem 1.8 (finite comparison on p-torsion-free F-smooth schemes); Morrow, [K2 of localisations of local rings](https://arxiv.org/html/1205.0860v1), Theorem 3.7 and §3.3 (actual fivefold stable presentation and Dennis–Stein identities). These sources do not identify higher syntomic H^0 on the singular animated overlap with a Milnor K group.

## S13-P0. Audit of the selected integral path and cross-symbol argument

Fix the actual marked-value chart, before adjoining inverse W: r^M=5, Z=r^v V, U=1-Z, V^M=a_row, M=5^n; the actual monic coefficient-splitting roots over Z_5 are retained. Write D for the normalized first factor with this base B. Use G>h>=5, G/h=k, L_2=M/G, L_1=M/h, all powers of five, L_2>=5, ell prime to 5, and 1<=v<=L_2. Then Gv<=M and hv<=M/k. In particular b=Z^h divides k, M and 5; also Z divides h. All divisions in this note are in the actual finite free p-flat ring by regular monomials times units when the depth inequality gives divisibility. They are never divisions in finite cohomology groups.

At the diagonal over first D the relative cotangent E_g is T17.1's genuine transitivity complex. Write its shift [-1] with terms q_R in degree -1, q_T,q_Z in degree 0 and omega in degree 1. Integrally change q_T to s_g=q_T-(g/Z)q_Z (g=G,h). The two blocks are
\[
 [Dq_R\xrightarrow{Z^g}D s_g]_{-1,0}
 \oplus [Dq_Z\xrightarrow{Z}D\omega]_{0,1}.
 \tag{P0}
\]
The g=G to h map sends s_G to k s_h, q_R to k Z^(G-h) q_R, and fixes the second block. Thus the split quotient P_g of T17 is even an integral direct summand of the diagonal relative complex at these contacts; the second block is isomorphically mapped and contributes an acyclic relative fiber. This splitting is on these D-linear diagonal complexes, not a splitting of the full syntomic spectrum.

For the specified canonical precision path, T17's ordinary root overlap supplies source conormal 4 and zero target path in the strict map of monic presentations. This is not true of an arbitrary relative lift. The integral triangular fiber splitting of T17.2 uses k/b in D; hence the projected V_h entry after a single k->c inclusion is (c/b)eta_j Z with no complementary P tensor v_1 term. The ordinary first-factor Kummer form contributes the base degree-one term only. Consequently applying the integral coefficient boundary to this literal representative gives eta_j Z modulo b (up to the fixed orientation). The computation of CP093-P1–2 is valid at this selected scope: the upper differential is exactly c times that vector, and not a derivative of its scalar in D. Neither the cotangent projection nor its finite coefficient reduction is an injection on arbitrary syntomic cohomology.

RA223's integral symbol argument is also sound on its stated inputs. The regular universal ring Z_5[t,t^-1,(1-t)^-1] is within Bhatt–Mathew 1.8; injectivity in degree two on its scheme cohomology follows from the fiber being in degrees >=3. The generic finite Kummer Steinberg relation follows from the finite etale norm of 1-y on y^m=t and the projection formula. Integral inverse limits can be taken here; generic H^1 at finite coefficients is finite by geometric punctured-line cohomology and local-field finite-coefficient cohomology, hence its lim^1 vanishes. The comparison and natural map to the p-complete animated affine carry this unit identity; one need not assume generic injectivity on the actual singular overlap. Morrow's fivefold stable hypothesis is met after the actual unramified degree-two base change, by CRT on the residue fields of size >=25. In the actual pi_0, x=T-1 annihilates Z, and 5x=0. The Dennis–Stein second-variable sum identity with xZ=0 gives <x,1-Z>=<x,-Z>, since <x,1>=0; the unit-slot formula identifies this with {T,U}. Antisymmetry and the second-variable sum give additivity of the first variable on Ann(Z); the product identity applied to r^v gives v<-x V r^(v-1),r>. This latter first variable is killed by 5 and annihilates r, so both conclusions in RA223.1–2 follow. Descent along the unramified degree-two cover is injective on the p-complete cohomology because its group order is invertible. No hidden wild trace division. The absolute dr omega coordinate in the genuine integral top Hodge quotient detects the exact order five for v prime to 5, while v divisible by 5 kills the symbol. This verifies RA223's use of the classical identities and its necessary cohomological hypotheses; we do not claim independent rederivation of BL/Bhatt–Mathew theorems.

RA224 then gives the genuine first-bottom integral lift by its coefficient triangle: the multiplication-triangle map for reduction G->k acts on the boundary by h, which kills the order-five cross-symbol. Its exact torsion-saturation formulation Pi in k A_int + A_int[L2] is valid. It does not lift the specified precision path, in agreement with CP093-P. The following tests sharpen that distinction without assuming generation of higher weight.

## S13-P1. The target relative-over-B Hodge torsion image is actually attained

For weight j+1, 1<=j<=4, write eta_j=-C_j j(j-1)!4^j/U, C_j=binom(4,j)(2ell)^(4-j), as in T17. In the target K_h project the integral Hodge complex at the diagonal to
\[
 C_j^{\rm base}\otimes P_h,\qquad
 C_j^{\rm base}=[DP\xrightarrow M DQ]_{0,1},
 \qquad P_h=[Dq_R\xrightarrow b D s_h]_{-1,0}.
\]
It has H^1=D/(M,b)=D/b with top coordinate Q s_h. CP093-P2 identifies the necessary target residue +/- eta_j Z if the absolute larger product vanishes. **This relative-over-B condition has a genuine integral order-five solution for every sector and all low contacts, including v=5.** The proof constructs a syntomic torsion class, not merely a Hodge vector.

Use RA220.1–3 on K_h in place of K_G. The exact same proof applies: the norm loop has H^0 of weight one image a Z s_h and annihilator Z^(h-1), and (h-1)v<M. For any actual a in D choose its genuine finite negative weight-one preimage gamma_a in H^(-1)(S_{1,5}(K_h)), with boundary the norm loop alpha_a. Its q_R coordinate is
\[
 (5/Z^{h-1})a \pmod 5 .
\]
This choice is legal by 5-divisibility and the exact coefficient sequence. Use modulus 5 here rather than the finer coefficient, so the resulting integral boundary will have order at most five. Let b_{1,5} be the actual reduction of the base torsion point to modulus 5, with relative Hodge conormal 4q_V. Let K_5(V) be the actual unit Kummer reduction. Take
\[
 x_{j,a}=\gamma_a\cup b_{1,5}^{\,j-1}\cup K_5(V)
     \in H^0(S_{j+1,5}(K_h)),
 \qquad t_{j,a}=\beta^{\rm int}_5(x_{j,a})
     \in H^1(S_{j+1}(K_h))[5].
 \tag{P1}
\]
All products are genuine finite syntomic products; the scalar a is used to specify the ring loop, not an asserted D action on syntomic cohomology. The selected degree-zero Hodge raw coordinate is (5/Z^(h-1)) a 4^(j-1)(j-1)! in Q q_R. Applying the natural integral boundary yields
\[
 \operatorname{Hodge}(t_{j,a})=\pm a\,4^{j-1}(j-1)!\, Z\pmod b .
 \tag{P2}
\]
Indeed the raw differential gives b times this coefficient divided by 5. The other possible contribution from a base conormal is divisible by M/5, which annihilates D/b here (n>=3 and hv<=M/5). This conclusion does not require the finite base torsion factors themselves to lift integrally in H^0. In particular there is no use of a nonexistent integral degree-zero torsion section on the ordinary base.

Choose a to be the indicated signed eta_j/[4^(j-1)(j-1)!], an actual element of D because all denominators here are 5-units. Formula P2 gives exactly CP093's required residue. It is nonzero and of order five, so t_{j,a} itself has exact order five. Its membership in H^1[c] at any true c=L_1 follows. Equivalently include x_{j,a} once from 5 to c; the integral boundary is unchanged by the left-identity map of multiplication triangles. This inclusion argument does not multiply the j factors separately by c/5.

The same construction for all a shows that the image of genuine order-at-most-five integral target classes in this relative-over-B Hodge projection **contains the full ideal ZD/(b)**. The reverse containment for all actual higher-weight classes is not proved, and not needed to meet P2. For j=1 there is an even simpler realization: take the integral unit-loop class alpha_a times the integral Kummer class K(V). It already has order five and the same selected residue (with the fixed sign). This supplies a true target integral torsion candidate rather than just the earlier relative finite Bockstein on the source.

This positive result is a narrowing of the remaining obstruction: the CP093 relative-over-B torsion-image condition alone cannot exclude absolute vanishing. It does NOT prove that t_{j,a}'s full integral precision connecting image equals beta_c(x_c) in CP093-P1. Equality of a projected coordinate does not imply equality of these classes.

## S13-P2. Sharper absolute target condition, and exclusion of the loop-product subgroup

At the marked-value chart retain the genuine absolute-over-Z_5 first-factor summand C_r=[q_r --M r^(M-1)--> dr]. All radicands in the other base factors are constant in Z_5 at this point. In the actual exterior summand with j-1 V-conormals and one C_r factor, quotient out the upper dlog V terms of the first factor, which form a subcomplex. This leaves a free two-term base factor with P_r=Gamma_(j-1)(q_V)q_r and Q_r=Gamma_(j-1)(q_V)dr and differential M r^(M-1), up to signs. The projection commutes with the precision map since it is on the common first factor. Use the same P_g relative quotient as T17.

The actual Kummer form of U on this summand is -v r^(v-1)V dr/U. Thus T17's specified ordinary phase lift and triangular change of coordinates give, in the chosen absolute relative fiber V_h with the shifted base factor, the coefficient
\[
 (c/b)\xi_j \pmod c,\qquad \xi_j=\eta_j v r^{v-1}V,
\]
with zero complementary P_r tensor v_1 component. This is the absolute version of CP093-P1, using the same actual square and no additional assumed homotopy. The integral base derivative is a multiple of M, hence a multiple of b. Its upper coefficient boundary is
\[
 \operatorname{Hodge}(\beta_c x_c)=\pm\xi_j \pmod b .\tag{P3}
\]
For v prime to 5 it is nonzero and has exact scalar order five, with root depth v-1. For 5|v it is zero here, not a claim about the full absolute boundary. Thus if the true absolute larger product vanishes, the connecting class t in CP093-P2 has integral c-torsion boundary that must meet **both** target residues simultaneously:
\[
 (A_V,A_r)=(\pm\eta_j Z,\ \pm\eta_j v r^{v-1}V) \pmod{Z^h}.
 \tag{P4}
\]
Signs are fixed by the common Hodge orientations, as in T17/CP092-M, so the pair obeys v A_V=r A_r with compatible signs. The previous positive solution meets the V component; at contacts prime to 5 it cannot meet the required absolute component. Forgetting the precision path of a target integral preimage without the c-torsion condition does not resolve this problem.

We can exclude a precise entire subgroup of integral target torsion. Let c=L_1 (or any of the allowed single inclusions k|c|M). Let L_w(c) in H^0(S_{w,c}(K_h)) be the subgroup generated by products of a negative degree-one-weight class gamma in H^(-1)(S_{1,c}) with any higher-weight degree-one class, and all products of weight-one classes of total degree zero. This uses the genuine actual classes and allows arbitrary higher-weight partners; it does not assert generation. Apply RA220.3 at h and modulus c. Every gamma has raw q_R coefficient in (c/Z^(h-1))D/c. Under the selected absolute projection, the raw coefficient in degree zero of any product gamma with another class has this same ideal factor; other weight-one negative factors with degree <-1 have zero Hodge image on the actual cotangent amplitude. All nonnegative degree weight-one factors in a total-degree-zero product have degree zero and no q_R term. This is exactly the amplitude/multiplicative argument of CP092-M, now on the target and with the integral boundary.

For any x in L_w(c), its Hodge integral coefficient boundary has top Q_r s_h contribution divisible by Z: the raw derivative is b times the raw coefficient divided by c; the possible base-conormal contribution is divisible by M r^(M-1)/c, which is zero modulo b. (Even when c=M the r-factor M-1 is more than hv at these charts; if using the V projection at c=M the separate contribution M/c need not vanish, so the subgroup exclusion here is deliberately the absolute r projection.) Therefore its absolute r coordinate is in ZD/b, and so is that of every class in the integral boundary subgroup beta_c^int(L_w(c)). At v=1,2, or any of the indicated contacts prime to 5, this cannot equal the second required coefficient of P4. Consequently **a genuine target c-torsion correction that kills the absolute larger cup must leave this subgroup of integral boundaries**. This is a target-side refinement of the earlier source loop-product exclusions. It is not a proof that all integral c-torsion classes lie in this subgroup.

There is also a useful exact Hodge-only control: in the projected absolute two-term base complex tensored with P_h, every coefficient of D/b is obtained by an integral H^1 class of order at most five (all possible elements are killed by 5). One can realize its raw finite Hodge preimage with coefficient (c/b) times the desired residue, since b|c. Hence purely diagonal Hodge linear algebra and torsion lengths cannot exclude P4. The distinction is the smaller actual syntomic image, as shown for weight-one loops by the extra factor Z. At v=5 the missing absolute r component in P4 vanishes, and the relative-over-B target test is genuinely attained; one must use the other absolute summands, W path and/or a genuinely higher operation, not reprove that the relative ordinary phase is nonzero.

## S13-P3. Scope and remaining work

The actual relative target torsion-image condition in CP093-P2 is attained by order-five classes on the original K_h, without a new splitting field or arbitrary Hodge-to-syntomic lift. This is substantial pruning of the proposed obstruction: do not try to prove absence of that relative target image. The combined absolute r test provides a stricter necessary coordinate on the same integral target class, including the actual phase and specified path. It excludes only the stated product-boundary subgroup, not the full higher-weight group. For the actual first-bottom source the exact RA224 torsion-saturation equivalence remains unresolved.

Retain E35/RA225's independent all-class W primitive condition at the smaller coefficient and the larger quotient (225.3). The classes in P1 need not give the required W-root deck null path. No inference of descent of a lower-coefficient invariant through that full animated nerve. No original higher supported two-mark comparison or integrated primary trace, no uniform degree theorem. The tests in the companion checker concern the actual monic valuations, selected free complexes and coefficient boundary identities; they do not compute the full syntomic spectra. No kernel replay.

Reference and proof audit scope: CP093-N1–3 are audited in the companion note; T17.1–2 and the selected integral boundary/target coefficient are checked here, as are RA223–224 at the cited standard inputs. RA225's cycle conditions on its actual Hodge quotient are consistent (the W relation contributes Z/U and v r^(v-1)V/U, and the raw relation contributes Z^G, giving the stated colon depths). We have not independently recomputed its entire higher W nerve, T18–19 entropy/field estimates, H14's Baker–Stewart and arithmetic period inputs, or A57's remaining field-specific compact pairing. These are deliberately not counted as passed audits. 


## Integration context

Credit: Support S-014 and the named project inputs, from [PR #42 at 5d48a731](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/5d48a7314a6845631a9491acefb3c0f938d2e829). The later [CP094/E37](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/checkpoints/CP-094-finite-precision-spectrum-and-all-sector-audit.md) proves the larger absolute vanishing in all four sectors under the sufficient high-precision condition N₂ ≥ 2(n − N₂) + 4. That is consistent with S13-P's restricted subgroup exclusion. The broad or low-precision comparison, prescribed relative/W null paths and both original marks are not thereby settled. The original exact checker reproduced its receipt; this does not certify syntomic spectra or Lean proofs.

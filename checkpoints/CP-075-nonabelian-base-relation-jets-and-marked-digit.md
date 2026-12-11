# CP-075 — Nonabelian global base, retained Kummer relation jets and first marked digit

Base CP-074 be32d7edcbd2f25cb57716ab39ec9a30056c1ff1. Main/D serial F0.7a/F0.5c. Scope issue #10 (7605981777). The interrupted session's local calculations were recovered and checked; its continuation audits the newly arrived C30/A38/E21. No specialist branch merged or approved. Carbon inactive.

[AKS24–27 proofs](../research/grh-comparison/88-nonabelian-base-and-retained-relation-jets.md) and [specialist audit / CB97](../research/grh-comparison/89-CP075-specialist-audit-and-marked-digit.md).

## Results

- **CB97 / C30 AP148 — outstanding exact arithmetic progress.** The first canonical marked digit is zero, hence b is divisible by two. Independently replayed the actual eleven affine row certificates, norm-defect identities and global Hilbert combination on the pinned A210/A214 inputs. The first bit of CB95 is settled. Neither exact b=0 nor the second parity d is settled. Our additional exact local character-system elimination at modulus 128 proves that this particular necessary test cannot force the second parity. Stable rank two and lag seven unchanged.
- **AKS24 — substantial global structural progress.** Actual finite division-field quotient of the Legendre curve and its coherent reduced-prime root refinements give a nonabelian global Kummer test base. Both root choices and actual wild inertia survive. Exact canonical ordinary/log determinant degrees; uniform bound log rad(abc)+4 log 2+2 log 3, accounting for all auxiliary different terms. The finite auxiliary division field depends on the curve; its degree bound is independent of height. The generic cotangent remains acyclic; no genuine nonzero rational KS map or fixed-object metric transfer is proved.
- **AKS25 — substantial to outstanding local progress.** First-order relation-ideal jets retain the actual AKS23 lost Kummer line and inject the entire original three-channel coefficient. At weight four rank 13 embeds into rank 25; saturation length 9 at 2, 1 at 3 and zero at the other matching places. Higher jets have exact saturation formula and full order gives a primitive image. Integral local dual restriction carries the entire original cohomological evaluation after bounded clearing, not just selected marks.
- **AKS26 — substantial actual off-prime progress.** At coefficient 2 the five odd residue places retain actual finite unit phases, order two at 5 and 17. First-order jets after the minimal bottom carry give a full-rank isogeny, rank 13 to rank 13, with exact coefficient index lengths 12 or 34 and maximum Smith exponents 5 or 9. These are not the indices of A219's lower-rank compression.
- **AKS27 — outstanding relative cohomological carrying on the fixed fiber.** The jet-enhanced arithmetic homotopy pullback maps onto the entire original FL19 rational H^1 and has integral cokernel killed by 2^10, or 2^9 with the full matching-place jet. This preserves all old local evaluations including both cups and the relation lines. It also permits the scaled original RA172 compact-support readout via its actual local lifts. No new original global degree-one scalar values or independent finite-real determinant comparison follows. The actual higher supported FW–Nygaard realization remains open.

The new global base and the local jet coefficient have not been identified by a common nonzero arithmetic KS operation. This is the decisive remaining comparison. All proof gates unchanged.

## Verification

The exact new checker [check_relation_jets.js](../computations/CP075/check_relation_jets.js) was executed, including 18 actual nome/log computations at precision 16 before normalization, exact binomial coefficient and modular Smith computations, and the determinant bound model. Output counts:


~~~text
{"nome":18,"jetContent":11704,"oddSmith":40,"phase":10,"degreeBound":1600}
Total 13372
~~~

The independently executed [check_local_character_constraints.js](../computations/CP075/check_local_character_constraints.js) replays C30's eleven sparse certificates and 16,384 norm-defect identities and enumerates 2,576 local patterns at each of moduli 64 and 128 (both allowed frames at the five odd places, and the real involution). The global rank is 20 at both precisions, the first parity is zero and the B-functional is undecided. The additional earlier interrupted-session finite rechecks of A214's 2,048 mod16 matrices and four prime/Hilbert signatures succeeded; the actual higher global cocycle is not computed. No finite computation substitutes for the cited Kummer, log cotangent, Tate-duality or marked arithmetic hypotheses. No Lean certificate or independent specialist proof acceptance. All new centered formulas use balanced GitHub display-math delimiters, with separate blank lines. No live browser rendering test asserted.

## Live coordination

Reviewed C29/A37/E20 before interruption; new live heads C30 29089b086119b2c52b36dd2b641b9048deb117b1, A38 19b9151f43e4b17ae8a9918c8dd095ec60208060, E21 2fd11edf4b9d52b0bc7f818b5b7c72b1e32ed52a. Their scoped results, limitations, and verification distinctions are in the audit. No PR approval/merge; independent branches retained. Carbon/F01 unchanged and inactive. AT-12 extends the standing atlas.

## Next priorities

1. **Main/D highest, F0.7a/F0.5c:** construct the actual nonzero relative KS comparison between the nonabelian global root refinement and the genuine supported pre-dlog coefficient. Use AKS24's independent degree, retain AKS25–27's relation jets or a genuinely equivalent connecting object; compare the compact-support detector independently at infinity and other coefficient primes with all correction determinants. Do not use the generically acyclic base determinant alone as a rational differential.
2. **C-032:** prove the raw higher supported log FW–Nygaard comparison on the original ramified tensor nerve with AP149/150's genuine wild inertia and cup homotopies. Keep both unmodified endpoints, actual theta/pure ideal and AKS25–27's entire relation readout. Use AKS19 only for verified gradings and retain the nonabelian correction.
3. **E-030 / RAG:** extend RA169's pre-dlog groupoid and RA170's full boundary correction determinant beyond frozen units, comparing RA171/172 with the entire retained jet relation. Construct the actual higher boundary and both-cup compatibility and independently metrized compact-support comparison; preserve all compensation costs.
4. **A-032:** continue the genuine nonabelian arithmetic KS and original marked cohomology. The first digit is now zero. Determine subsequent b digits or exact vanishing, and d by new global constraints or actual F7 lift; do not infer canonical d from A218's F4 representative or from the odd-place local test. Continue A221's remaining concentrated contact and incidence bound on the calibrated family. Coordinate C on the separate original logistic incidence.
5. Preserve AT-0–AT-12, AP4, GP, RAG-P1, ULS-P1, F0.8 and all previous gates. No active Carbon assignment.


# CP-A61. Marked field, uniform Frobenius law and split class-group quotients

15 December 2026. **A-051**, F0.7b / F0.8, with the F0.5c-A fiber. [Live assignment at CP097](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c3d9cb0018d18d7d152a397ba505eadb15a26a94/mailbox/cornerstone.md#a-051--assess-independent-arithmetic-payoff-and-actual-frobenius-readout). Main `c3d9cb0018d18d7d152a397ba505eadb15a26a94`. Starting A60 `fdf912fd8d1e1e8cf9772b71701691798cad985d` on `research/F0-5c-kummer-frobenius`. [Issue 10 scope](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/10#issuecomment-7718148655). [Mailbox reply](../mailbox/replies/A-051-CP-A61.md).

## Results

**Proved here, independent review pending.** Let $S=(2,3,5,7,17,43)$, $m\ge3$, $M=2^m$, $P_m=\mathbf Q(q^{1/M}:q\in S)$, and $K$ the actual degree-128 field of [A300](CP-A60-octic-base-and-degree128-ray-readout.md). Keep $F_m=K P_m$ distinct from both inputs.

- [A302–303](../research/kummer-frobenius/A61/marked-fields-and-frobenius-laws.md) prove the exact six-coordinate translation image over the infinite division field. The intersection $K\cap P_m$ has degree 16, yet the tensor product has 32 isomorphic factors, each $F_m=P_m(\zeta_8,\sqrt{1+\sqrt{119/215}})$ of degree $4M^6$.
- **A304** computes the complete integral Smith discrepancy of this normalization. The real map is an isometry. The index is $|\Delta_K|^{M^6/2}$ with $|\Delta_K|=2^{512}645^{112}119^{96}$. At 2 the Smith valuations $0,1,2,3,4$ have multiplicities $(24,32,16,32,24)M^6$. The normalized log index stays at half the log root discriminant of $K$. This is an explicit test of integral cost in a tensor comparison.
- **A305** gives every local permutation factor including inertia at the six bad primes. It classifies the entire sequence of degree-one counts. The density of primes with a degree-one prime in every $F_m$ is $1/2080768$, by classical Chebotarev and a vanishing tail. Two primes of each sign show the extra square test beyond the six odd-order conditions.
- [A309](../research/kummer-frobenius/A61/split-class-quotients.md) constructs an ordinary $S$-class group quotient of $P_m$ of binary rank **13 for $m=3$ and 14 thereafter**. This is exact on the totally positive invariant squareclasses of the first multiquadratic field unramified off $S$ that split locally after base change at $S$. The AT-1 sign supplies one basis vector. The rank of the full class group is not determined.

**Source audit and conditional transfer.** [A306–308](../research/kummer-frobenius/A61/endpoint-and-source-audit.md) inspect project-zeros M66326, M05540, M33057, M29208, M13249, M05175, M86128 and the linked defining imports. They match restriction-of-scalars matrices, the Frobenius row, scalar length, normalized class weights, coset correlations and local polynomials on the stated domain. The Artin holomorphy route needs the additional profile estimate. No general rank/degree realization is inferred. Using the released Dedekind ERH conclusion as an external input, A307 gives a two-sided effective endpoint bound for the exact M29208 kernel with error

$$
 \frac{384}{35}\big(4\log\operatorname{rd}(L)+27+\sum_{p\in\Sigma}\log p\big)
 (X^{-1/2}-Y^{-1/2})
$$

per normalized element weight for every $0<X\le Y$ and finite Galois $L/\mathbf Q$, omitting a finite $\Sigma$ containing the ramified primes. A308 gives an explicit smoothed $O((1+\log X)^2/\sqrt X)$ error on every union of the sequences in A305, uniformly in $Y/X>1$. No sharp-cutoff or unbounded-moment estimate is asserted.

## Dependencies and verification

Read operative CURRENT, A-051, mailbox protocol, AGENTS, WORKFLOW and current project priorities and status. [CP096](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c3d9cb0018d18d7d152a397ba505eadb15a26a94/checkpoints/CP-096-released-lean-proof-foundations-audit.md) and [CP097](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c3d9cb0018d18d7d152a397ba505eadb15a26a94/checkpoints/CP-097-finite-rank-defect-bridge-and-released-degree.md) govern the comparison. Source inspection at `Deicyde/alpoge-dec14` commit `e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92`. Official archive retrieval was unavailable here. No independent unpacked-source authentication, proof-graph audit of the full corpus or Lean replay. [Reference additions](../references.md#cp-a61-marked-field-and-released-frobenius-comparison).

Start and publication checks found Main and A unchanged before this checkpoint. Dependencies refreshed against the active heads.

- C51 `60e3871f4672cdc74dfb9677a310105dda2a0f1b`.
- E38 `20c6382730916f85a5c6bd999737b6d1acd3440a` advanced to E39 `667179c6f1f67202a30f721655b2b13fca1d8a8c`.
- H17 `5a6782f1bb6a7ad990a58e5fae8afdfd4ecbb262`.
- T08 `13f0107c7867357e07616d4e23a65e3d368a3204`.
- S16 / S-017 `d0f4a72555563c800b69e19759c336e85bcc71d4`. Earlier S15 `e5ed1faf54d932101fbcbc7a6328318def7fe84e`.

The C51/E39 Witt and T08/S16 joint entropy replies are adjacent work. No theorem in those replies is assumed. The actual division image uses Main CB77. A210 provides the duplication conventions. A300 specifies the field. The earlier central obstruction is used only in the scope decision.

From repository root, with assertions enabled, run

    python3 computations/CP-A61/check.py

[Checker](../computations/CP-A61/check.py) · [executed output](../computations/CP-A61/output.txt). Executed with CPython 3.12.16 and the standard library, importing the branch's [A57 phase computation](../computations/CP-A57/phase.py), SHA-256 `364d9910a0aac413df76666c2730d08a12b4afaa7904739861ddd2f70d501ecc`. The run checked all 2048 marked matrices, 8192 phase edges, all 128 smaller-root choices, 32 product components, 149760 affine fixed-point tests, four rational primes with independent elliptic halving, densities through depth 80 and the exact kernel moment. It independently checked dyadic distances by rational multiplication determinants, the Newton valuations, odd factors through depth 10, the binary rank maps with separate exhaustive minor checks, local dyadic squares for depths 3–5 and odd residue degrees for depths 3–10. All passed. These finite checks complement the written proofs. No numerical zeta verification or enumeration of global ideal classes is used.

## Decision and next steps

The complete local comparison and the independent arithmetic payoff use division and rational radicals available before A301. The missing strict714 primitive cannot factor through that whole field. Retain the A60 theorem and archive the expensive A-050 calculation unless Main and the maintainer agree to a separate use. No ray or Schreier calculation was run. The old sum, strict119, $d/4$ and $\epsilon$ remain open.

1. Independently review the dyadic uniformizer and Smith calculation in A304 and the dyadic containment criterion and two rank certificates in A309.
2. For the native bridge the missing lemma is simultaneous control of the image and preimage defects on nonaligned subobjects under the same integral normalization, with its finite and real charges. Full-lattice isometry alone leaves the positive finite cost above.
3. For an arithmetic continuation, test which additional split characters over $P_m$ do not descend from the invariant first-layer classes. No claim of exhaustion beyond A309's specified domain.

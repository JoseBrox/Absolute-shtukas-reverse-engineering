# CP-IR39 — A prismatic trace bound through weight p

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct inputs [AKN, *Prismatic cohomology relative to δ-rings*](https://arxiv.org/abs/2310.12770v2), Theorem 1.2 and Definition 7.8, and [AKN, *On the K-theory of $\mathbb Z/p^n$*](https://arxiv.org/abs/2405.04329v1), §§3–4. [Proof](../research/independent/41-prismatic-trace.md)

**BN-03/04, local theorem proved here on the cited prismatic inputs, subject to independent review.** For $2\le i\le p$, a ramified binomial equation $Z^p=z^p$ with $\operatorname{ord}(z)\ge i/p$ over the stated DVR has zero sum on all $p$ pullbacks of an absolute class in degree one, weight $i$, modulo $p$, after passing to the extension with compatible roots specified in (1). In particular $i=p=5$ is allowed. No logarithmic purity theorem enters this assertion.

**Reproduction.** This is a symbolic proof. In the first reference use Theorem 1.2(2), (3), (8), Corollary 6.11 and Remark 7.9 for the changes of base. In the second use Construction 3.21, Lemmas 3.24 and 3.26 and Proposition 3.30 for the monomial calculation, then Lemma 4.14 and Proposition 4.24 for its naturality. SHA-256 of the respective PDF copies used here are `6af664ff89d86cb58fdb608de98e9f8f1bb9bcd5522c0fd8c9c87e5d163320dc` and `d11976af9086d6be7015035e996467812d764b24e5586f7dc4cdec68a054fe70`.

To check the boundary at $p=5$ substitute $i=2,5$ in (6). The respective triples $(a/e,C/e,\operatorname{ord}_T h_1/e)$ must satisfy $(2/5,5/2,>11/10)$ and $(1,25/4,>17/4)$. In the second case the contribution from $P^p(W^{pk}-1)$ can meet $C$ exactly and disappears only in the sum. The cutoff on Nygaard levels is separate from the auxiliary weight cutoff.

1. Prove survival of the prescribed strict Kummer sum over a suitable extension before drawing a conclusion on the comparison.
2. Check the actual finite coefficient monic transitions, original logarithmic support orientation and simultaneous marked mixing separately. The test only constrains a trace after extension.

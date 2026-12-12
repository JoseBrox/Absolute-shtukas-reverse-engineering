# CP-IR51 — December comparison and transfer audit

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct inputs [IR49](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/78ec84ab32feaefc8ad147d735c94edaebe7eb6b/research/independent/51-jacobian-minors.md) and [IR50](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ab142f9e5f2d014a0a0b31cc4191b18b46b9de41/research/independent/52-degree-descent.md). [Principal conclusions and proofs](../research/independent/53-december-audit.md)

**BN-01, BN-02, BN-07, BN-09 and BN-10. Partial proof audit, conditional transfers, pending independent review.** No external proof is promoted to a project theorem. The following working notes preserve the checks and open dependencies by section. Each audit states the premises of the steps it examines. A check in one note can address a dependency left open in another. No Lean compilation or kernel verification is claimed.

* **abc** · [Summary and uniform balancing](CP-IR51/abc/PRIORITY.md) · [Proof audit](CP-IR51/abc/audit.md) · [Lean targets](CP-IR51/abc/lean.md)
* **Vojta** · [Summary](CP-IR51/vojta/README.md) · [Dependencies](CP-IR51/vojta/00-map.md) · [Compact proof](CP-IR51/vojta/01-compact.md) · [Geometry](CP-IR51/vojta/02-geometry.md) · [Tensor theorem](CP-IR51/vojta/03-euler-tensors.md) · [Joint counts](CP-IR51/vojta/04-joint.md)
* **Zilber–Pink** · [Summary and descent](CP-IR51/zp/AUDIT.md) · [Scope](CP-IR51/zp/00-scope.md) · [Proof search](CP-IR51/zp/07-09-comparison.md) · [Rank estimates](CP-IR51/zp/11-15-17-conditional.md) · [Packets](CP-IR51/zp/14-packets.md)
* **ERH** · [Analytic argument and transfer](CP-IR51/erh/01-analytic-and-transfer.md) · [Foundations](CP-IR51/erh/02-foundation-and-probes.md) · [Prime coefficient](CP-IR51/erh/03-prime-coefficient-and-assembly.md) · [Digits](CP-IR51/erh/04-filtered-digits-and-windows.md)

## Sources and reproducibility

[Release history](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/history.md#december-12-2026). Pinned PDF hashes follow. Use `sha256sum` on the individual PDFs. The primary papers have TeX sources under `build/main.tex` beside each linked PDF. The comparison uses [statements_only.tar.gz](https://alpo.ge/statements_only.tar.gz), SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`.

- [The abc conjecture](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/paper.pdf) · SHA-256 `6397398788d164cf8f11348445afe31452e764741f75aa04069867f339f36dbf`
- [Vojta’s conjecture and strong Bombieri–Lang](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf) · SHA-256 `b99aba8023154463ba36b3dbecee71ec1e15b29153bfe9ed57015be5e3622e7a`
- [Effective Zilber–Pink for mixed Shimura varieties](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/paper.pdf) · SHA-256 `a9b4fe50e2b1a5df9e4fd5f8b6bad495c21e7a83c908f1be6da1cd116227d53a`
- [The extended Riemann hypothesis for Dedekind zeta functions](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf) · SHA-256 `95af7eae4661b66b4a4b2e21ca84f96dcb7558a5cde6b7ef7611898bea903ac1`
- [Adelic comparison for tensors and Hodge filtrations](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf) · SHA-256 `aba24566c27884a0f6a8759927da9ba260f192465ff43f74e4b3d2bd9ab4b7d9`
- [Arithmetic tensor geometry](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf) · SHA-256 `532b755b3da3966c6bcca40d8fc0ecbace19c87170c0ee0eb41456185f763a68`
- [Monodromy companion](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/paper.pdf) · SHA-256 `8c873b401b704751da9df4a5edc7367231c7da4816bf3593f349388534adb1e2`
- [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf) · SHA-256 `7800f8d812fefb03a080baf10662fa905cb932aaa3da94c8897eb8477fc385e5`

Run [the finite checker](../computations/CP-IR51/check_windows.py) from the root with `python3 -B computations/CP-IR51/check_windows.py`. Python 3.12.14 and its standard library give

```text
28 grouped recurrences, 28 nonzero outputs
112 one-slot cancellations, 112 selected parts failing to commute with another letter
42 bit identities
```

These check small algebraic instances of ERH §19 only.

## Next independent checks

1. Reconstruct the common adelic comparison Theorem A.1, the requisite Euclidean triangle input, and the abc finite obstruction on their own hypotheses.
2. Check Vojta’s simultaneous transport and proof-search strength, and audit §§14–16 for the additional strong Bombieri–Lang claims. For the all-degree goal seek a replacement for the growing integer input dimension in the existing transfer.
3. Independently verify Zilber–Pink §§6, 10, 12 and 13 and the dependencies on arithmetic tensor geometry, comparison and monodromy. Verify the descent and Euler tensor refinements separately.

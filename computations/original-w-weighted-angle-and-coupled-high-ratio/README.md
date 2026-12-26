# Exact replay: the original weighted projection and the coupled high-only ratio

One AP28Y family includes [the divergent bare projection angle](../../research/foundations-rebuild/divergent-raw-angle-on-the-original-w-weighted-projection.md) and [the coupled high-only comparison](../../research/foundations-rebuild/conditioned-high-only-ratio-on-the-original-w-target.md). Both unchanged verifiers use only the Python standard library (tested CPython 3.12.16). This directory reproduces those two articles. The same family's [strict regular N=66 paper](../../research/foundations-rebuild/strict-regular-w-held-ratio-in-a-fixed-primitive-count.md) has its own [replay and 492-byte transcript](../original-w-strict-regular-held-ratio/README.md).

From a Git clone containing W and EX's immutable objects and the exact selected Q, S, V, and Y papers:

```sh
python3 computations/original-w-weighted-angle-and-coupled-high-ratio/replay.py
```

The read-only launcher requires exact operand lengths, SHA-256 and Git blob identities, then requires exit zero, empty stderr, and complete byte-for-byte stored stdout. Run `--mode primary` or `--mode companion` separately. For a later working tree, use an explicit full local `--document-revision` containing the guarded documents. Historical immutable objects always use their own exact commit/path below. The launcher does not fetch files, write inputs, or modify Git.

- [Primary verifier](verify-primary.py), [323-byte transcript](expected-output-primary.txt): `w,x,q,v,p,f`.
- [Companion verifier](verify-companion.py), [240-byte transcript](expected-output-companion.txt): `y,f,p`.

Each field is exact UTF-8 including its final newline. The aliases distinguish the differently used `f` and `p` keys.

| Alias | Primary field | Companion field | Exact source | UTF-8 bytes | SHA-256 |
| --- | --- | --- | --- | ---: | --- |
| `w` | w | — | [original W](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md) | 23524 | `23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1` |
| `x` | x | — | [original EX](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e6446a668833882097dcb84ba7ac63ac50c7392a/research/foundations-rebuild/one-crossed-pair-compresses-the-actual-moving-terminal-family.md) | 30877 | `b8a87c803714fdca5fd6cd2e0aa1681dd0d0543ddb274bbcc42eb1e3d48ec915` |
| `q` | q | — | [accepted final AP28Q literal-right proof](../../research/foundations-rebuild/right-exterior-cancellation-on-native-late-and-neutral-sectors.md) | 17843 | `9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe` |
| `sp` | p | — | [accepted AP28S p primary](../../research/foundations-rebuild/narrow-drifting-original-left-least-volume.md) | 17312 | `f0f5cfa2f17c2145c347d9cc461dbdac044ce896e5e0f294ad56c8ce15a7ebd6` |
| `sc` | f | — | [accepted AP28S F companion](../../research/foundations-rebuild/actual-q7-left-quotients-and-held-trim-repair.md) | 20707 | `99c085716776aa06dc308d3ad3cf7b1f7dd1537e1ce135623b6f051c45dfebca` |
| `vf` | v | f | [accepted AP28V F weighted quotient](../../research/foundations-rebuild/primitive-weighted-f-quotient-and-common-retraction-obstruction.md) | 16358 | `c768e25f0c9f5680862476e26526669b64a2198d5f2ce1bb6de74cb5908f50d5` |
| `vp` | — | p | [accepted AP28V p conditioned quotient](../../research/foundations-rebuild/bounded-original-p-repair-and-coupled-neutral-residual.md) | 15583 | `570b83b6f894e1bb4f9afce012ad82409385a59ea59446af4b3bf4f526aced58` |
| `y` | — | y | [accepted co-staged AP28Y main](../../research/foundations-rebuild/divergent-raw-angle-on-the-original-w-weighted-projection.md) | 15117 | `76666e38d0cd480c4d0aa75b61bd82afc607b4147b7b30d1a968d091206d6f71` |

No replay input is copied. The exact Q, S, V, and Y accepted scientific prefixes are recovered from the named article files. Q, the two S proofs, and the V primary also admit precisely guarded presentation variants. The S F companion must be the exact 21,902-byte whitespace-safe selection (`2b3b9f25743391c1d299caf1bcef145a7f49bb7d9a52bf5b00ecdfaf268ff250`) when a presentation inverse is needed. This inverse preserves its literal LaTeX control space and recovers the complete 21,911-byte canonical document. The superseded selection is not accepted. For each, the launcher checks the whole selected hash, reverses only its pinned byte changes, verifies the complete canonical file, and checks the accepted prefix hash. The V F and co-staged Y primary have direct scientific-prefix guards only. It refuses to guess inverses or silently accept a changed scientific prefix.

The two verifier transcripts in this directory check actual signed synthesis and binomial projection formulas, the conditioned image trap, and the high-only relative determinant inequality. These two articles do not prove strictness on the actual held target or give a numerical uniform bound on the true pair/full ratio. The separate N=66 paper proves strictness only for its chosen original primitive count.

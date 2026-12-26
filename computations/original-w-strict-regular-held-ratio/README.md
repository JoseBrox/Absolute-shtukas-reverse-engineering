# Exact replay: the original regular N=66 strict pure-late comparison

[The fixed primitive count addendum](../../research/foundations-rebuild/strict-regular-w-held-ratio-in-a-fixed-primitive-count.md) is part of AP28Y, together with [the bare angle result](../../research/foundations-rebuild/divergent-raw-angle-on-the-original-w-weighted-projection.md) and [the coupled high-only reduction](../../research/foundations-rebuild/conditioned-high-only-ratio-on-the-original-w-target.md). It does not replace the two earlier proof/replay pairs.

From a Git clone containing the exact earlier objects and selected papers:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/original-w-strict-regular-held-ratio/replay.py
```

The [unchanged verifier](verify.py) uses standard-library exact integer/rational operations and bounded NumPy signed integer matrices, not floating-point matrix decisions. The launcher validates every exact input length, SHA-256 and Git blob, then checks exit zero, empty stderr, and exact [492-byte saved stdout](expected-output.txt). The eight UTF-8 fields are `w,n,x,d,q,g,v,z`, including each source's original final newline. The launcher does not fetch files, write inputs, or modify Git. An explicit full local `--document-revision` can select an earlier coherent published Q/V/X source; historical originals remain pinned to their own immutable commits.

| Field | Exact source | UTF-8 bytes | SHA-256 |
| --- | --- | ---: | --- |
| `w` | [original W](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md) | 23524 | `23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1` |
| `n` | [original EN](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d5c3f025fb923c6b76d383b6bc1ee92f759e09e9/research/foundations-rebuild/strict-native-insertion-with-arbitrarily-many-moving-terminal-bands.md) | 21001 | `55c6ab5e648e0165fd0ad427c638642d57db93f37f6e05d26b58a1f5ec47b19c` |
| `x` | [original EX](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e6446a668833882097dcb84ba7ac63ac50c7392a/research/foundations-rebuild/one-crossed-pair-compresses-the-actual-moving-terminal-family.md) | 30877 | `b8a87c803714fdca5fd6cd2e0aa1681dd0d0543ddb274bbcc42eb1e3d48ec915` |
| `d` | [original DJ](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/939594efba7480b2aed27796a641c0ae725cb700/research/foundations-rebuild/full-native-three-row-admission-through-zero-residual.md) | 23432 | `4c8f3a525459ba54e687c524b9ab3920cbaf9e98badddade9d66cce2c785da03` |
| `q` | [exact final AP28Q primary scientific prefix](../../research/foundations-rebuild/right-exterior-cancellation-on-native-late-and-neutral-sectors.md) | 17843 | `9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe` |
| `g` | [published AP28G main, with exact layout inverse](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a10e2d1efa290979c879d1e0886583852c5a39f7/research/foundations-rebuild/actual-endpoint-compression-over-the-full-regular-w-drift.md) | 15475 | `bf30c7deac484c73dec5a786315d05bb6652ee5f09e5caa24d4a138b667c1731` |
| `v` | [accepted AP28V F weighted quotient](../../research/foundations-rebuild/primitive-weighted-f-quotient-and-common-retraction-obstruction.md) | 16358 | `c768e25f0c9f5680862476e26526669b64a2198d5f2ce1bb6de74cb5908f50d5` |
| `z` | [earlier AP28X method proof, recovered from the exact selected final scientific prefix](../../research/foundations-rebuild/finite-strict-held-row-on-the-native-nonsilent-graph.md) | 18394 | `8fa408374253eb806b27d5b6eec9b82c07c8c31e19a432a05191fd68b2d822a5` |

No replay input is copied. The AP28G immutable public edition and the exact prior AP28Q grouping edition have explicitly guarded full-file layout inverses. The AP28V F prefix must match exactly. For AP28X the checker deliberately cites the historical method text, not the later published clarification: take the exact final accepted 18,574-byte scientific prefix, verify its SHA-256 `d5da350c4c2dba83fa140259dee85b4d4636b429ab56274c9eef832afce138f7` and Git blob, reverse only the exact byte range within its one changed paragraph, then verify the 18,394-byte historical result against its original length, SHA-256 and Git blob. The earlier and later proofs are not substituted for each other, and no unknown altered prefix is accepted.

The finite replay checks 63,005 exact native regular states and their score guards. The mathematical proof transfers the strict response to the unrestricted complete held output in a chosen common primitive count. The replay does not construct an unprovided physical realization, compare to every preassigned norm, or give a word-length lower rate.

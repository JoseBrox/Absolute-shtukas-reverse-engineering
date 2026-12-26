# Exact replay: the original fixed-count rate and orbit/kernel certificates

One AP28AA family comprises [the true original length rates](../../research/foundations-rebuild/fixed-count-length-rates-on-the-original-w-target.md) and [the invariant orbit and off-line kernel certificates](../../research/foundations-rebuild/fixed-count-orbit-certificate-and-native-off-line-kernels.md). Both unchanged verifiers use Python's standard library (tested CPython 3.12.16).

From a Git clone containing the exact immutable objects and selected Q, V, and complete Y papers:

```sh
python3 computations/original-w-fixed-count-rate-and-orbit-kernels/replay.py
```

The read-only launcher requires exact operand lengths, SHA-256 and Git blob identities, then requires exit zero, empty stderr, and complete byte-for-byte stored stdout. Run `--mode primary` or `--mode companion` separately. For a later working tree, use an explicit full local `--document-revision` containing the guarded documents. Historical immutable objects always use their own exact commit/path below. The launcher does not fetch files, write inputs, or modify Git.

- [Rate verifier](verify-primary.py), [384-byte transcript](expected-output-primary.txt): `w,n,x,g,q,v,y`.
- [Orbit/kernel verifier](verify-companion.py), [281-byte transcript](expected-output-companion.txt): `w,x,q,g,v,y,a,t`.

Each field is exact UTF-8 including its final newline. In the first replay `y` is the accepted N=66 supplement, and in the second it is the original Y bare projection proof, with `t` the N=66 supplement. The aliases distinguish them.

| Alias | Rate field | Orbit/kernel field | Exact source | UTF-8 bytes | SHA-256 |
| --- | --- | --- | --- | ---: | --- |
| `w` | w | w | [original W](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md) | 23524 | `23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1` |
| `n` | n | — | [original EN](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d5c3f025fb923c6b76d383b6bc1ee92f759e09e9/research/foundations-rebuild/strict-native-insertion-with-arbitrarily-many-moving-terminal-bands.md) | 21001 | `55c6ab5e648e0165fd0ad427c638642d57db93f37f6e05d26b58a1f5ec47b19c` |
| `x` | x | x | [original EX](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e6446a668833882097dcb84ba7ac63ac50c7392a/research/foundations-rebuild/one-crossed-pair-compresses-the-actual-moving-terminal-family.md) | 30877 | `b8a87c803714fdca5fd6cd2e0aa1681dd0d0543ddb274bbcc42eb1e3d48ec915` |
| `g` | g | g | [published AP28G main, with exact layout inverse](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a10e2d1efa290979c879d1e0886583852c5a39f7/research/foundations-rebuild/actual-endpoint-compression-over-the-full-regular-w-drift.md) | 15475 | `bf30c7deac484c73dec5a786315d05bb6652ee5f09e5caa24d4a138b667c1731` |
| `q` | q | q | [exact final AP28Q primary scientific prefix](../../research/foundations-rebuild/right-exterior-cancellation-on-native-late-and-neutral-sectors.md) | 17843 | `9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe` |
| `v` | v | v | [accepted AP28V F weighted quotient](../../research/foundations-rebuild/primitive-weighted-f-quotient-and-common-retraction-obstruction.md) | 16358 | `c768e25f0c9f5680862476e26526669b64a2198d5f2ce1bb6de74cb5908f50d5` |
| `y` | — | y | [accepted co-staged AP28Y main](../../research/foundations-rebuild/divergent-raw-angle-on-the-original-w-weighted-projection.md) | 15117 | `76666e38d0cd480c4d0aa75b61bd82afc607b4147b7b30d1a968d091206d6f71` |
| `a` | — | a | [accepted AP28Y coupled high-only companion](../../research/foundations-rebuild/conditioned-high-only-ratio-on-the-original-w-target.md) | 8810 | `ef8377d95b665cdfca4c5165635c15137e5a0fd0fb6dec373ab23f0b4a9ab568` |
| `t` | y | t | [accepted AP28Y N=66 finite primitive-count supplement](../../research/foundations-rebuild/strict-regular-w-held-ratio-in-a-fixed-primitive-count.md) | 20207 | `92534c8ed873a9f66e4724d1ea73197853206b656e30d298c364360c9cb476c9` |

No earlier replay operand is recopied. The exact immutable selected G public edition has a pinned layout/navigation inverse; Q additionally admits its exact approved grouping variant. For either, the launcher checks the whole selected hash, reverses only its pinned byte changes, verifies the complete canonical file, and checks its accepted prefix hash. The V F and all three Y papers use independently hashed accepted scientific prefixes; changed science cannot pass by guessed inverse.

The first replay checks directed exact root/score motion and length-rate arithmetic. The second checks exact contingency Gram, complete row sums, small finite KKT identities, and the original local off-line signed kernel. They do not measure a strict native coupling rate, certify a metric for another physical model, or prove a magnitude bound from a kernel direction.

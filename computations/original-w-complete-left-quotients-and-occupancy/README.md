# Exact replay: the original left quotients and the signed-occupancy tail

One AP28S family comprises [the genuine narrow comparison](../../research/foundations-rebuild/narrow-drifting-original-left-least-volume.md), [the full measured lower and held-trim repair](../../research/foundations-rebuild/actual-q7-left-quotients-and-held-trim-repair.md), and [the signed-occupancy addendum](../../research/foundations-rebuild/negative-signed-occupancy-tail-at-the-original-end-carrier.md). The latter improves the first paper's word count without adding a separate result family.

From a Git clone containing the earlier immutable objects and the exact selected scientific editions:

```sh
python3 computations/original-w-complete-left-quotients-and-occupancy/replay.py
```

All three unchanged verifiers use only the Python standard library (tested CPython 3.12.16). Run `--mode primary`, `--mode companion`, or `--mode tail` separately. The read-only launcher requires exact operand lengths, SHA-256 and Git blob identities, then requires exit zero, empty stderr, and the complete saved stdout. It does not fetch files, write inputs, or modify Git. An explicit full local `--document-revision` can select an earlier exact signed-source edition, including the co-staged primary verifier. The five historical Git operands always use the precise immutable revisions linked below.

- [Primary verifier](verify-primary.py) and [306-byte stdout](expected-output-primary.txt): `w,n,x,v,h,q`.
- [Companion verifier](verify-companion.py) and [315-byte stdout](expected-output-companion.txt): `w,a,n,x,v,h,q`.
- [Tail verifier](verify-tail.py) and [185-byte stdout](expected-output-tail.txt): `a,p,s`, respectively the exact S primary proof, unchanged S primary verifier, and the entire exact six-field primary object. The tail verifier checks the primary code identity before running it.

| Operand alias | Exact source | UTF-8 bytes | SHA-256 |
| --- | --- | ---: | --- |
| `w` | [original W](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md) | 23524 | `23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1` |
| `n` | [original EN](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d5c3f025fb923c6b76d383b6bc1ee92f759e09e9/research/foundations-rebuild/strict-native-insertion-with-arbitrarily-many-moving-terminal-bands.md) | 21001 | `55c6ab5e648e0165fd0ad427c638642d57db93f37f6e05d26b58a1f5ec47b19c` |
| `x` | [original EX](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e6446a668833882097dcb84ba7ac63ac50c7392a/research/foundations-rebuild/one-crossed-pair-compresses-the-actual-moving-terminal-family.md) | 30877 | `b8a87c803714fdca5fd6cd2e0aa1681dd0d0543ddb274bbcc42eb1e3d48ec915` |
| `v` | [original FV](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f58eaf80751e8b683bc0815390a874b71a8f0e8c/research/foundations-rebuild/exact-zero-loss-drift-chamber-for-simultaneous-original-w-cuts.md) | 16225 | `e849bacdad3a6511a4dd3f25b1c6e02c8f19ed1eacaf92565f453892e1d92f87` |
| `h` | [exact AP28H main sidecar](../../computations/original-w-active-refinement-terminal-observer/inputs/accepted-ap28h-primary.md) | 16632 | `2e842d2565c04fe78bbd36e1189faf8e63e26b27bdc569e61d62fa02dd1a5d92` |
| `q` | [exact final AP28Q primary scientific prefix](../../research/foundations-rebuild/right-exterior-cancellation-on-native-late-and-neutral-sectors.md) | 17843 | `9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe` |
| `a` | [original AP-006.13b own-frame grade interpretation](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/580adc44e59386bdc8b4db82a63a86278c6b7659/research/intrinsic-comparison/one-filtration-and-three-bit-changes.md) | 28523 | `01966c98e9d0ca3c69cb9c0e685e92dd90e4f00a3356dede5c0a3ef8a35931ce` |
| `sp` | [accepted AP28S primary scientific prefix](../../research/foundations-rebuild/narrow-drifting-original-left-least-volume.md) | 17312 | `f0f5cfa2f17c2145c347d9cc461dbdac044ce896e5e0f294ad56c8ce15a7ebd6` |
| `sv` | [unchanged AP28S primary checker](../../computations/original-w-complete-left-quotients-and-occupancy/verify-primary.py) | 6272 | `7d092fb450a4fc0f4ce23de4a5cd82bc12e42ea585014ce2069f81028febd86a` |

The exact AP28H primary already exists as a prior AP28I computation sidecar. AP28Q primary and the co-staged exact AP28S primary are taken as accepted scientific prefixes of their named editions, not copied. The launcher additionally accepts their specific inverse-guarded grouping-only presentation variants. It checks each complete selected file hash, performs only the listed inverse byte changes, verifies the complete canonical file, and then checks the exact accepted prefix. Any other modified prefix fails closed instead of guessing its inverse.

The finite replays check directed Gaussian bounds and actual signed coefficient algebra, the genuine safe-word and bounded-edit estimates, and the exact signed-occupancy tail constant. They neither realize a physical joint count nor infer a strict least-lift gap, a fixed-width unrestricted bound, or a full-source bounded-edit ratio.

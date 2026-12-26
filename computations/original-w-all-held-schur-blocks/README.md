# Exact replay: the all-held fixed-count Schur blocks

[The all-held Schur supplement](../../research/foundations-rebuild/all-held-schur-blocks-in-the-same-fixed-count.md) is part of AP28AA, together with [the fixed-count length rates](../../research/foundations-rebuild/fixed-count-length-rates-on-the-original-w-target.md) and [the invariant orbit and off-line kernel certificates](../../research/foundations-rebuild/fixed-count-orbit-certificate-and-native-off-line-kernels.md). It does not replace the exact two-paper first replay bundle.

From a Git clone containing the exact guarded Q, Y and AA sources:

```sh
python3 computations/original-w-all-held-schur-blocks/replay.py
```

The [unchanged checker](verify.py) uses only Python's standard library. The read-only launcher checks all exact operand lengths, SHA-256 and Git blob identities, then requires exit zero, empty stderr, and exact [291-byte saved stdout](expected-output.txt). The three fields are `o,a,q`, exact UTF-8 strings including the original final newline. The launcher does not fetch files, write inputs, or modify Git. An explicit full local `--document-revision` can select an earlier coherent published version of the exact source paths.

| Field | Exact source | UTF-8 bytes | SHA-256 |
| --- | --- | ---: | --- |
| `o` | [accepted AP28AA invariant orbit proof](../../research/foundations-rebuild/fixed-count-orbit-certificate-and-native-off-line-kernels.md) | 16350 | `9499d81eeda0f330a24f9d1a24eef7cffeb056e85547dc64429439f8dc7f7837` |
| `a` | [accepted AP28Y coupled high-only companion](../../research/foundations-rebuild/conditioned-high-only-ratio-on-the-original-w-target.md) | 8810 | `ef8377d95b665cdfca4c5165635c15137e5a0fd0fb6dec373ab23f0b4a9ab568` |
| `q` | [exact final AP28Q primary scientific prefix](../../research/foundations-rebuild/right-exterior-cancellation-on-native-late-and-neutral-sectors.md) | 17843 | `9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe` |

No prior replay input is copied. The exact canonical Q and AA orbit scientific prefixes pass directly. Their specific grouping-only presentation variants are checked by whole-document byte identities, inverted only at the listed guarded positions, and checked against the exact canonical document and accepted prefix. The Y high-only proof has an exact direct scientific prefix guard. Any other changed scientific prefix is rejected, not silently matched.

The replay checks exact Young-image column-minor identities and a full entangled relative determinant against its Specht-weighted block product on explicit algebra controls whose ordered active admission and nonorthogonal factor Gram both remain present. It neither supplies a physical source model nor certifies nonzero native coupling through unbounded lengths.

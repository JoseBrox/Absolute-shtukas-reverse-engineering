# Exact replay: literal right exterior, neutral defect, and paid reader

This is the two-paper AP28Q family: [right exterior cancellation on specified native sectors](../../research/foundations-rebuild/right-exterior-cancellation-on-native-late-and-neutral-sectors.md) and [scored-source reader sharpness and the paid-row bound](../../research/foundations-rebuild/scored-exterior-reader-sharpness-and-polynomial-paid-row.md). Both unchanged verifiers use only the Python standard library (tested CPython 3.12.16).

From a Git clone containing the earlier immutable objects and the published scientific paths:

```sh
python3 computations/original-w-literal-right-exterior-and-paid-reader/replay.py
```

The read-only launcher requires exact operand lengths, SHA-256 and Git blob identities, then requires exit zero, empty stderr and byte-for-byte saved stdout. Use `--mode primary` or `--mode companion` to run a single verifier. For a later working tree, `--document-revision` can select an explicit full local commit containing the exact accepted earlier papers and sidecars, including this companion. The six historical Git references below always use their own immutable commits, not that option or a branch name. The launcher does not fetch files, write inputs, or modify Git.

- [Primary verifier](verify-primary.py), [392-byte transcript](expected-output-primary.txt): fields `w,x,d,n,f,h,o,c,q`.
- [Companion verifier](verify-companion.py), [353-byte transcript](expected-output-companion.txt): fields `w,d,j,x,e,h,o,p`.

Each field is an exact UTF-8 string including its original newline. The following operand identifiers are launcher aliases, not interchangeable JSON keys.

| Operand | Primary field | Companion field | Exact path or published object | Bytes | SHA-256 |
| --- | --- | --- | --- | ---: | --- |
| `w` | w | w | [original W](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md) | 23524 | `23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1` |
| `x` | x | x | [original EX](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e6446a668833882097dcb84ba7ac63ac50c7392a/research/foundations-rebuild/one-crossed-pair-compresses-the-actual-moving-terminal-family.md) | 30877 | `b8a87c803714fdca5fd6cd2e0aa1681dd0d0543ddb274bbcc42eb1e3d48ec915` |
| `dj` | d | j | [original DJ](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/939594efba7480b2aed27796a641c0ae725cb700/research/foundations-rebuild/full-native-three-row-admission-through-zero-residual.md) | 23432 | `4c8f3a525459ba54e687c524b9ab3920cbaf9e98badddade9d66cce2c785da03` |
| `dc` | — | d | [original DC](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/eca3dc955a3d26883c16226d57fa93db5bcd9604/research/foundations-rebuild/two-original-active-totals-and-a-coupled-compensation-gate.md) | 20853 | `c4abeadd0426a00c46233ca5712f9c36b1042642a8f61aa0f33cb00cc68d284e` |
| `en` | n | — | [original EN](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d5c3f025fb923c6b76d383b6bc1ee92f759e09e9/research/foundations-rebuild/strict-native-insertion-with-arbitrarily-many-moving-terminal-bands.md) | 21001 | `55c6ab5e648e0165fd0ad427c638642d57db93f37f6e05d26b58a1f5ec47b19c` |
| `fa` | f | — | [earlier whole-word gap and right-crop exhaustion](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e6446a668833882097dcb84ba7ac63ac50c7392a/research/foundations-rebuild/a-full-word-least-gap-beyond-the-actual-thin-terminal-spill.md) | 27614 | `16eeb38db305201dc6f9dca7faade9303cd3340f2752d66269cfe5b2308cca09` |
| `h` | h | h | [exact accepted AP28H main sidecar](../../computations/original-w-active-refinement-terminal-observer/inputs/accepted-ap28h-primary.md) | 16632 | `2e842d2565c04fe78bbd36e1189faf8e63e26b27bdc569e61d62fa02dd1a5d92` |
| `ho` | — | o | [exact accepted AP28H observer sidecar](../../computations/original-w-active-refinement-terminal-observer/inputs/accepted-ap28h-observer-companion.md) | 15383 | `1cd606bebc1a2b1da795d1c3ed8c468416e550e17a6e70f9a991ed9a7260314c` |
| `oc` | c | p | [exact AP28O core scientific prefix](../../research/foundations-rebuild/invisible-angle-cancellation-on-the-complete-original-lift.md) | 17077 | `ba6fa7d2cc4f3a8c4e1210062b8570729866b6aef18fa7a94890ab7a7f6c77cc` |
| `oe` | o | — | [exact AP28O companion scientific prefix](../../research/foundations-rebuild/matched-end-carrier-and-original-corridor-least-lift-tail.md) | 13968 | `b8b0750bb6c445c09f38b811f1317492173124c3fb8e0e45f6e0301330a28b3e` |
| `e` | — | e | [exact AP28E common-full-copy addendum scientific prefix](../../research/foundations-rebuild/full-held-coefficient-tensor-comparison-addendum.md) | 4906 | `a0f87a69f733532ee1e908051f3263ca9acdf6d6f95c96fc7bcf7f767b9c59de` |
| `q` | q | — | [exact AP28Q scored-reader companion scientific prefix](../../research/foundations-rebuild/scored-exterior-reader-sharpness-and-polynomial-paid-row.md) | 20868 | `31c8bba111f88f5725ba766a448d9e22177fe91667e1f70fd69aa8441aceaae1` |

The exact AP28H main and observer were already preserved as prior computation sidecars. No input is recopied here. The exact accepted scientific prefixes of AP28O and the paired AP28Q companion are recovered from their named articles and checked against the byte identities above. The AP28E addendum and AP28O matched-end article also admit their specific previously verified layout editions. In those two cases the launcher accepts only an exact selected whole-document digest, reverses only the pinned byte changes, verifies the complete canonical document digest, and then extracts the prefix. It refuses to guess inverses for other editions. The paired AP28Q companion must retain its exact scientific prefix in the selected edition; any later presentation change requires an explicit equivalent release guard or a prior exact revision.

The fixtures check exact Gaussian brackets, strict original right margins, the signed row reads, literal exterior coefficients, right deficits, and optional left-dual Grams. They are not a physical-model generator, do not assert held-preimage saturation, and do not infer a uniform neutral inverse, full left quotient, or length-uniform full least-lift ratio.

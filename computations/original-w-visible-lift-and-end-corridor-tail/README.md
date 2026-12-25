# Exact replay: the visible least-lift quotient and the matched end-carrier repair

These are the two finite checks for the same AP28O family: [invisible-angle cancellation on the full output](../../research/foundations-rebuild/invisible-angle-cancellation-on-the-complete-original-lift.md) and [the actual matched end-carrier and corridor tail](../../research/foundations-rebuild/matched-end-carrier-and-original-corridor-least-lift-tail.md).

Run in a Git clone containing the pinned historical objects and the earlier exact AP28H/AP28I computation sidecars. From the repository root:

```sh
python3 computations/original-w-visible-lift-and-end-corridor-tail/replay.py
```

The core check uses only the Python standard library. The end check additionally requires SymPy; the exact validation used CPython 3.12.16 and SymPy 1.14.0. Use `--mode core` or `--mode end` to run a single check. The launcher does not use the network, write operand files, or modify Git. It checks all required operand lengths, SHA-256 values, and Git blob identities; then it feeds the unchanged verifier UTF-8 JSON strings, verifies the exact saved stdout, and requires exit 0 with empty stderr. Obtain the historical objects through a normal full clone if they are absent from a shallow one. Do not feed a later formatted paper, a rendered line break, or a `main` URL in place of exact pinned source bytes.

## Exact input schema and sources

Core fields: `w,b,e,h,o` for [the unchanged core script](verify-core.py) and [418-byte expected stdout](expected-output-core.txt). End fields: `w,x,j,b,h,e` for [the unchanged end script](verify-end.py) and [281-byte expected stdout](expected-output-end.txt). In both modes every field is the original exact operand decoded as UTF-8, including its final newline. The four accepted-proof operands below are reused from earlier computation directories. They are replay sidecars already carried by those stages, not the editorially extended articles and not new files in AP28O.

| Field | Exact source | UTF-8 bytes | SHA-256 |
| --- | --- | ---: | --- |
| `w` | [original W](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md) | 23524 | `23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1` |
| `x` | [EX](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e6446a668833882097dcb84ba7ac63ac50c7392a/research/foundations-rebuild/one-crossed-pair-compresses-the-actual-moving-terminal-family.md) | 30877 | `b8a87c803714fdca5fd6cd2e0aa1681dd0d0543ddb274bbcc42eb1e3d48ec915` |
| `j` | [DJ](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/939594efba7480b2aed27796a641c0ae725cb700/research/foundations-rebuild/full-native-three-row-admission-through-zero-residual.md) | 23432 | `4c8f3a525459ba54e687c524b9ab3920cbaf9e98badddade9d66cce2c785da03` |
| `b` | [accepted AP28B companion](../original-w-late-angle-transport-and-observer-credit/inputs/accepted-ap28b-companion.md) | 13691 | `616802c68ad15c2f4091ea829930055231bd1447c78c94a2ee015f3c8e4bbd49` |
| `e` | [accepted AP28E primary](../original-w-late-angle-transport-and-observer-credit/inputs/accepted-ap28e-primary.md) | 16293 | `e3ad3278e6dfb9a78d746ab3e24b53144e1d761e61faafb040c2dce1e4c0c4b2` |
| `h` | [accepted AP28H primary](../original-w-active-refinement-terminal-observer/inputs/accepted-ap28h-primary.md) | 16632 | `2e842d2565c04fe78bbd36e1189faf8e63e26b27bdc569e61d62fa02dd1a5d92` |
| `o` | [accepted AP28H observer companion](../original-w-active-refinement-terminal-observer/inputs/accepted-ap28h-observer-companion.md) | 15383 | `1cd606bebc1a2b1da795d1c3ed8c468416e550e17a6e70f9a991ed9a7260314c` |

The exact Git blob identities are also locked in [the launcher](replay.py); the unchanged mathematical scripts have their own input checks. The core controls cover true corridor guards, signed rows and reductions, Schur cancellation and visible quotient volume identities. The end controls cover the actual matched extremes and earlier strip algebra, signed reconstruction and the retained last-minus, the exact scalar-row constant, and finite neutral preimage/rank checks. Neither finite check supplies a faithful physical real count, a new all-prime obstruction, native singular values, or a bound on the independent outer length factor.

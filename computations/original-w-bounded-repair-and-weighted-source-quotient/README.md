# Exact replay: the bounded original p repair and the primitive weighted F quotient

One AP28V family includes [the actual p repair and conditioned residual](../../research/foundations-rebuild/bounded-original-p-repair-and-coupled-neutral-residual.md) and [the primitive F projection and common-retraction obstruction](../../research/foundations-rebuild/primitive-weighted-f-quotient-and-common-retraction-obstruction.md). Both unchanged verifiers use only the Python standard library (tested CPython 3.12.16).

From a Git clone containing the earlier immutable objects and exact selected AP28Q/AP28S papers:

```sh
python3 computations/original-w-bounded-repair-and-weighted-source-quotient/replay.py
```

The read-only launcher requires exact operand lengths, SHA-256 and Git blob identities, then requires exit zero, empty stderr, and complete byte-for-byte stored stdout. Run `--mode main` or `--mode comp` separately. For a later working tree, use an explicit full local `--document-revision` containing the guarded Q and S documents. Historical immutable objects always use their own exact commit/path below; the launcher never uses a mutable branch name as a byte source, fetches files, or modifies Git.

- [Main verifier](verify-main.py), [324-byte stdout](expected-output-main.txt): `w,n,x,q,s,t`.
- [Companion verifier](verify-comp.py), [298-byte stdout](expected-output-comp.txt): `w,n,x,q,g,c,s`.

Each field is exact UTF-8 including its final newline. The same field `s` is the accepted AP28S primary in the main replay and its accepted F companion in the companion replay. The aliases in the table disambiguate these cases.

| Alias | Exact source | UTF-8 bytes | SHA-256 |
| --- | --- | ---: | --- |
| `w` | [original W](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md) | 23524 | `23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1` |
| `n` | [original EN](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d5c3f025fb923c6b76d383b6bc1ee92f759e09e9/research/foundations-rebuild/strict-native-insertion-with-arbitrarily-many-moving-terminal-bands.md) | 21001 | `55c6ab5e648e0165fd0ad427c638642d57db93f37f6e05d26b58a1f5ec47b19c` |
| `x` | [original EX](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e6446a668833882097dcb84ba7ac63ac50c7392a/research/foundations-rebuild/one-crossed-pair-compresses-the-actual-moving-terminal-family.md) | 30877 | `b8a87c803714fdca5fd6cd2e0aa1681dd0d0543ddb274bbcc42eb1e3d48ec915` |
| `q` | [exact final AP28Q primary scientific prefix](../../research/foundations-rebuild/right-exterior-cancellation-on-native-late-and-neutral-sectors.md) | 17843 | `9b03f7be45098230efbc06e752b75e3d82fb5a445734b30a1e26245a9233dffe` |
| `sp` | [accepted AP28S primary scientific prefix](../../research/foundations-rebuild/narrow-drifting-original-left-least-volume.md) | 17312 | `f0f5cfa2f17c2145c347d9cc461dbdac044ce896e5e0f294ad56c8ce15a7ebd6` |
| `st` | [accepted AP28S signed-occupancy addendum prefix](../../research/foundations-rebuild/negative-signed-occupancy-tail-at-the-original-end-carrier.md) | 3735 | `a743dee2a5de9c337c40612e04cd49b67ec73f55158f75a631f475ab0fcff209` |
| `g` | [published AP28G main, with exact layout inverse](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a10e2d1efa290979c879d1e0886583852c5a39f7/research/foundations-rebuild/actual-endpoint-compression-over-the-full-regular-w-drift.md) | 15475 | `bf30c7deac484c73dec5a786315d05bb6652ee5f09e5caa24d4a138b667c1731` |
| `c` | [original strict crossed apertures](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ee42dd78971c4489cae327f85c8c9d49831609e8/research/foundations-rebuild/strict-crossed-apertures.md) | 12910 | `c96abb8edf2f1547b604299a3de586a50ecdb58ff8fb0b19088aeebb1d97ced2` |
| `sc` | [accepted AP28S F companion scientific prefix](../../research/foundations-rebuild/actual-q7-left-quotients-and-held-trim-repair.md) | 20707 | `99c085716776aa06dc308d3ad3cf7b1f7dd1537e1ce135623b6f051c45dfebca` |

The original AP28G proof is recovered from one immutable selected publication: the launcher pins its whole selected file, reverses only the known grouping and citation-link presentation bytes, verifies the complete canonical document, and checks the raw accepted scientific prefix. No file is recopied here. Q and both S scientific prefixes support the exact canonical and the selected published layouts. For the published S companion, the launcher reverses precisely its script grouping and relocated explicit TeX control space, verifies the full canonical byte image, then extracts the unchanged scientific prefix. The S addendum has an exact checked prefix only. The launcher refuses to infer an inverse for an unrecognized changed scientific prefix.

The exact finite controls test original score/equation identities, conditioned finite Gram quotients, primitive weighted supports, and signed obstruction algebra. They do not measure a high-degree angle or conditional residual on unprovided physical Hilbert data, establish a strict least-ratio gap, or remove the larger full-target length dependence.

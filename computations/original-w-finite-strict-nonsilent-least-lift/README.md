# Exact replay: the original finite nonsilent least-lift witness

[The native held-row certificate](../../research/foundations-rebuild/finite-strict-held-row-on-the-native-nonsilent-graph.md) and [the quantitative fixed-count transfer](../../research/foundations-rebuild/fixed-count-transfer-to-the-complete-nonsilent-output.md) form one AP28X family. The selected final proofs use the same actual finite model and the same complete signed target.

Run the two unchanged standalone checkers from this directory. The native checker uses bounded signed NumPy integer arrays and exact rational scalars; the transfer checker uses the Python standard library. Neither checker needs stdin, a mutable source URL, or any extracted external operand. The saved stdout is byte-exact.

```sh
set -eu
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B verify.py >"$tmp/main"
cmp "$tmp/main" expected-output.txt
python3 -B verify-transfer.py >"$tmp/transfer"
cmp "$tmp/transfer" expected-output-transfer.txt
```

- [Native checker](verify.py), [349-byte expected stdout](expected-output.txt): exact directed root/score envelopes, integer state grouping and the held dual certificate. This does not construct an independent physical model.
- [Transfer checker](verify-transfer.py), [198-byte expected stdout](expected-output-transfer.txt): exact thin-band, norm and determinant/rank arithmetic. This does not provide a comparison in a separately prescribed numerical form.
- Historical mathematical inputs include [the immutable original W paired columns](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md) and [the previously selected directed endpoint checker](../original-w-two-regular-endpoints/verify.py). Their roles are provenance, not runtime operands.

The final selected primary accepted source is `d5da350c4c2dba83fa140259dee85b4d4636b429ab56274c9eef832afce138f7` (18,574 UTF-8 bytes), its verifier is `ca972a4794529d87ddafe9aefe7bc52995d6b42f1fab950d4fa52ddbfffe801c`, and the final companion is `e39f6b5ebd2e7652ade94d0fcb53fd7ba7b1079f2de7cca15482665a50cd7adc` (12,229 UTF-8 bytes). The companion's provenance cites these final primary and checker pins, not the pre-clarification draft. The complete proof prefixes and both checkers remain exact; an independently guarded publication typography overlay is a presentation edition, not a new scientific or replay object.

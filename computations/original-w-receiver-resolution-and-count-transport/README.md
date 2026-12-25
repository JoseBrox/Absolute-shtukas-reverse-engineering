# Original W receiver resolution and orthogonal count transport

This bundle accompanies [the primary CZ proof](../../research/foundations-rebuild/two-parameter-counted-resolution-on-actual-w-receiver.md) and [its companion](../../research/foundations-rebuild/three-literal-word-norms-obstruct-orthogonal-count-transport.md). Run both standard-library Python 3 verifiers from this directory:

```bash
set -o pipefail
python3 -B verify.py | diff -u output.txt -
python3 -B verify-count-transport.py | diff -u output-count-transport.txt -
```

The first checker tests moderate-cell counts, primitive disjoint receiver-array counts, literal coefficient identities and matched integer shear controls. The second tests the two genuine marked-arrow restrictions on finite coefficient fixtures, the actual synthesis and margin identities, the finite depth controls and the conditional form algebra. Transcripts are verbatim stdout, including their final line feeds. The controls do not establish native Gaussian positivity, construct a faithful physical ordinary/real W model, or supply an inherited physical norm.

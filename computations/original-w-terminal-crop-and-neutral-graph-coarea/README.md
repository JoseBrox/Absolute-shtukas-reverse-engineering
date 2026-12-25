# Original W terminal crop and neutral graph coarea

These Python 3 standard-library checkers accompany *One terminal crop controls the full least lift on a covered W head* and *Terminal preimage coarea on one original neutral graph*. Run both from this directory:

```bash
set -eo pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-neutral-graph.py | diff -u expected-output-neutral-graph.txt -
```

The first checks exact reflected thresholds, rational score margins, literal synthesis and the left coefficient norm. The second checks marked row identities, original right-loss bounds, word multiplicities and weak Gram algebra. They do not measure the terminal-to-earlier block, supply a faithful full-word real form, or evaluate a native crossing rank. The reflected zero-third-row result, unreflected unit terminal graph and EB's early zero-terminal comparison are different tests.

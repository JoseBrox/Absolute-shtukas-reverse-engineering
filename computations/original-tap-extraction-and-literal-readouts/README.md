# Exact replay: original tap extraction and literal readouts

This same-landing bundle accompanies **An index-four extraction of three original tap images** and **Literal tap visibility and common coordinate compression**. The first checker requires Python 3.10 or later (standard library only); the second requires Node.js and no external packages. Run in Bash from this directory:

```bash
set -o pipefail
python3 verify.py | diff -u output.txt -
node verify-compression.js | diff -u output-compression.txt -
```

The two outputs are byte-identical to their accepted transcripts. The primary checks visibility, 240 Walsh minors, 36 actual forward fibre tests, the marked quotient and its exact counting Gram. The companion independently checks visibility cosets and literal coordinate cases, the stipulated common merge, mod-2 failure, and the obstruction to retaining all three original tap arrows. These tests are on finite original word labels and exact incidence, not on the native signed W score flags.

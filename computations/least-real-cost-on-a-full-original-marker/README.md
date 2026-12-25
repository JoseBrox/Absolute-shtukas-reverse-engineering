# Exact controls for least real cost on a full original marker

Run the independent Python 3 scripts using the standard library only:

```sh
python3 verify.py
python3 verify-opposite.py
```

- `verify.py` checks rational normal quantile brackets, 15,360 weighted right-roster tests, 4,941 left-roster margin cases, 24,543 weighted energy/coarea controls and 42 primitive whole-marker raw-depth controls.
- `verify-opposite.py` independently checks the literal-left-only margin, 32 actual two-sign/full-marker right controls and 560 row-relaxation energy controls, including fixed full primitive synthesis and the wedge bracket.

[output.txt](output.txt) is the exact combined transcript. The finite controls check the proof algebra; they neither define a numerical geometry on the continuous W paths nor prove an exact early full-output least lift.

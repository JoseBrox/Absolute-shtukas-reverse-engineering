# Exact controls for moving original spectator cutoffs

Run the two independently written Python 3 scripts using the standard library only:

```sh
python3 verify.py
python3 verify-opposite.py
```

- `verify.py` checks rational margins for the true cutoff, 18,600 finite same-literal sign-envelope tests, 366 coupled overlap tests, 289 exact individual-versus-common score-gap cells, 13,122 division-free full-row and raw depth controls, and an opposite-complement control.
- `verify-opposite.py` independently checks the original rail rosters and cutoff margins, and 2,015 exact finite signed-pair and raw-pair-plus-individual output controls.

The exact replay transcript is in [output.txt](output.txt). These controls are not finite realizations of the continuous Gaussian carrier and do not supply a numerical physical norm.

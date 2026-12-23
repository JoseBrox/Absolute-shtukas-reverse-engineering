# Exact checks for survival on a full original terminal band

Run the two independently written Python 3 scripts with the standard library only:

```sh
python3 verify.py
python3 verify-opposite.py
```

- `verify.py` checks the full-band and true-filler margins, 18 rational balance controls, 270 finite meshes, 7,608 interval cells, 91,296 coefficient/depth controls, the three original full coefficient quotients, and 10,125 marked integral-section and fixed count controls.
- `verify-opposite.py` concerns the **different** all-negative filler. It checks its exact earlier-path exclusion and margins, 2,727 terminal gate controls, the original six right and 24 full columns, and 48 exact ordinary meet-versus-common-source depth controls.

The finite checks do not replace the analytically proved same-frame continuum calculation. They neither realize the continuum in a single finite Hilbert model nor assert equality for the possible paid islands of a true finite full meet.

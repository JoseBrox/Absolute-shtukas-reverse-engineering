# Exact replay: restricted Jacobians and finite marked source volume

From the repository root, run:

    python3 computations/restricted-jacobian-on-marked-orbits/verify.py

Compare the result with [output.txt](output.txt). The only nonstandard dependency is SymPy. The archived replay used Python 3.12.16 and SymPy 1.14.0. It reads no input files and makes no network requests.

The first check verifies the rational optimal prices of the two coefficient factors and the induced product incidences on nine pairs of parameters. It also checks the rational numerator of the Gaussian exponent \(43/(114\pi)\); the printed decimal comparisons are informational. The second check verifies the original dual coordinate matrices, representative integer lifts of raw coordinate axes, and a rational certificate for \(7\log(2/\sqrt3)>1\). These checks concern the explicit algebra and constants. The [mathematical proof](../../research/foundations-rebuild/restricted-jacobians-on-padded-marked-orbits.md) supplies the conditional Gaussian comparison, proves the finite integral isomorphism for all right-hand sides, and handles arbitrary power lengths and relaxed lifts. The finite step flags are not declared to be Gaussian cuts.

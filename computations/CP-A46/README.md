# CP-A46 computation suite

The exact positive checks are mixed.py, binary_lift.py, localmask.py, reference.py, corestr_scalar.py and field64.py. Use Python 3, NumPy and SymPy. All operate on the pinned A210/A238/AP182 arithmetic inputs. cups.py records the exploratory solver leading to the explicit recurrence, and central.py/norm_orbits_cyclo.py are restricted negative overgroup tests. Inconsistent finite-overgroup equations do not exclude an actual arithmetic lift.

The primitive element polynomial may be printed by `python field64.py --polynomial`. This is a defining polynomial only. No ray or ideal class group computation is performed.

Key executed outputs:
- actual octic phases checked 2048; roots (0,1322),(0,2349)
- mixed action and centrality: 32768 matrices
- mixed binary lift: 163840 section edges
- three norm identities and all seven local Hilbert sums verified
- p=5 broad correction masks {1:64,0:64}, refined linked frame {1:8}
- reference linked octic residues and coefficient transport verified
- reference u-k1 character (-1,lambda,mu,2) = (0,0,1,1), w character = (0,0,0,1)
- scalar span 1540 generators; H size 16384; J_K size 512; indices 64 over Q, 32 over K
- P_A and P_B degree8 irreducible; P64 monic irreducible degree64, 65 coefficients, maximum coefficient bits 1451

No numerical value of d/2 is asserted.

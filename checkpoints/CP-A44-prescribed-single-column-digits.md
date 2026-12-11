# CP-A44 — Prescribed-class normalization and sharp single-column next-digit tests

Cornerstone A, F0.5c-A/F0.7a. Parent CP-A43 36349a876d18607f906ea2a5fc79bfbfb010cde9 had been published during the delivery timeout. Main CP080 adb70887a6a3c0533b3d169d1b91439bb3ed592a, A-037 acknowledged; scope issue #10 comment 7622129048. This short continuation reruns A43 and deduces the following sharper stopping test on the pinned A43 arithmetic inputs. No merge or promotion.

## A242. Exact prescribed integral-class shadows and the next scalar bits

Use the actual fixed curve E_(96/215), the marked basis, S, L,T, F_n and K of A210/A211/A214/A223/A238–239. In particular K/torsion has rank two. A43 proves Delta=delta_4(y_low)=0 for the prescribed global class y_low=e3 kappa_4(mu). Consequently choose Y in K reducing to that class. By subtracting the integral coboundary of a lift of the mod-four coefficient vector, its cocycle representative can be chosen to reduce **pointwise** to e3 kappa_4(mu) modulo4 in the global frame. Its residual equals the third stable direction c3 modulo the five integral torsion reductions, by A214. We use the same normalized A214 five-character notation (A,B,D,R,E), with squareclasses 1 denoting zero binary characters. Since the literal mod-four representative is fixed, D=E=1: its e1 coordinate is zero mod4 and its e3 coordinate is the prescribed quartic Kummer character. The A210 normalized quartic phase e_mu is b_g/2 mod4, since d_g=1 mod4. This uses the actual signed quartic root for mu of A218, not an arbitrary independent local root.

The other three A223 shadows are now uniquely determined. Here is a direct replay specialized to this prescribed class. At each odd original prime use the two marked frame cosets and the exact tame relation on its dual cochain (F,I) at modulus256, namely the matrix (1-D_I^p,D_F-sum_{j=0}^{p-1}D_I^j), where D_g is the ordinary fourth symmetric dual action. At the real place use 1+D_conj with the pinned marked eigenframe. Impose every coordinate of Y mod4 on the generators, and the three pure mod16 projection conditions from A214, testing the possible three binary shadows. The actual integral cochain is included by the A210 local frame argument; no sufficiency of independent local data is claimed. The allowed union patterns have cardinalities 2,8,2,8,2,1 in place order 3,5,7,17,43,infinity. Each is affine: the checker tests membership against every affine parity relation. Transfer these affine constraints to the 21 global squareclass bits on (-1,2,3,5,7,17,43). Also impose A223's three global Bockstein constraints, now (lambda,w2)=(mu,w2)=(-1,w2)=0 at all seven places, where w2=A+B+R+chi_2+chi_mu in additive character notation. Exact binary elimination gives rank21, with the unique solution

$$
(A,B,R)=(1,25585,2).
$$

The bit masks are (0,120,2). In particular the pure projections of the actual normalized integral representative have the following fixed pointwise mod16 values (r0 is the norm-correcting sign of A214):

$$
Y_0=0,\qquad Y_4=12\chi_\mu,\qquad
\langle Y,(x+y)^4\rangle=8(r_0+\chi_2)\pmod {16}.
$$

No other components of a mod16 or higher global cocycle are constructed. The uniqueness is on the necessary system, together with the actual existence established by A43, so it is an actual restriction on every normalized integral lift.

### All three marked evaluations on the prescribed lift are zero modulo sixteen

Apply A214's exact local CB76 computation of the divided pairings, not a local-global liftability inference. At two the class mu is a square (indeed an eighth power), the A and D characters are trivial, and R is the squareclass 2. The A214 norm correction has Hilbert symbol (s(1+s),-5)_2=(2,-5)_2=1; changing the sign of s does not affect that symbol. Hence

$$
\begin{aligned}
\eta(Y)/8&=(A,10)_2+(D,10)_2=0,\\
H'(Y)/8&=(A,-1)_2+(R,-5)_2+1=0,\\
Z'(Y)/8&=(B,2)_2=0
\end{aligned}
\qquad(\bmod2).
$$

The evaluations are divisible by 8 on this shifted residual, by A184/A214. Thus all three are in 16 Z2. This assertion concerns the actual prescribed class and the original marks. In particular no assumption is needed that the globally chosen fourth root of mu restricts to a *pointwise* trivial local Kummer cochain at 2; it is locally trivial as a class. A214's local computation already handles the correct representative and the norm sign.

Put w=H'-eta. Choose y1 with eta(y1)=4 as in A211. Since eta(Y) belongs to 16Z2, the primitive element of the eta-kernel obtained as

$$
Y'=Y-(\eta(Y)/4)y_1
$$

differs from Y by a multiple of 4y1. Its residual is still c3 modulo torsion, so it is a primitive generator of the eta-kernel in K/torsion. On K the w and Z' evaluations are multiples of 8. Therefore subtracting this multiple changes neither w nor Z' modulo32. A43 and CB97 give even b,d; changing the primitive kernel generator by a unit has no effect on b/2 or d/2 modulo2. Thus

$$
b/2\equiv w(Y)/16\pmod2,\qquad
d/2\equiv Z'(Y)/16\pmod2.
$$

These are single-column identities. No second stable-basis lift and no value of eta(Y)/4 beyond its divisibility by4 are needed.

### Sharp sufficient finite precisions for these specified next-digit tests

For any actual finite lift Y_n in F_n of y_low, subtract the reduction of Y. Coefficient exactness gives

$$
Y_n-\bar Y=4z,\qquad z\in F_{n-2},
$$

where the right-hand side denotes coefficient inclusion, not an asserted injectivity of inclusion on cohomology. The normalized marks are integral local primal classes, so their pairings commute with inclusion and reduction. A211/CB80 gives w(F_m) contained in 8Z/2^m for m>=5; A210/A184 gives Z'(F_m) contained in 8Z/2^m for m>=6. Consequently

$$
\boxed{
\begin{array}{ll}
b/2\bmod2=w(Y_7)/16\bmod2,&Y_7\text{ any actual prescribed lift at modulus }128,\\
d/2\bmod2=Z'(Y_8)/16\bmod2,&Y_8\text{ any actual prescribed lift at modulus }256 .
\end{array}}
$$

Every such prescribed lift exists by A43's exact boundary vanishing. This improves the earlier AP156 sufficient precision512 and two-basis requirement for these particular next bits, because we now have the additional actual prescribed-class normalization. These stopping levels are minimal for using these raw evaluation formulas on **arbitrary** prescribed lifts: at n=6 use a class in F4 with w nonzero modulo8 (CB76's full mod-eight image), and add its coefficient inclusion multiplied by4, changing w(Y_6) by16 modulo32 while preserving y_low. At n=7 do the same with a class in F5 with Z' nonzero modulo8 (A184's c1+c2 functional), changing Z'(Y_7) by16 modulo32. The two higher levels eliminate precisely these ambiguities. This is not a minimality statement for all possible algorithms, and does not compute either bit. Both digits can be read from a single prescribed lift in F8.

## Executed verification

Reexecuted all four published A43 scripts in the resumed session (Python 3.13.5, exact integer/Fraction arithmetic and NumPy/SymPy) and checked their Git hashes against the parent commit:
- good_chars.py: 7b0dfa1f7dc98a6f18ec6f7949bdc3db730fb534, trace10 at 41; case2 excluded.
- lambda8.py: 63cb336c67131bd806acfb4cb2e70feae887979c, all 2048 marked mod16 matrices, normalized eighth-root phase.
- artin.py: 19dd60f10875c0830ce9c5927f87db043f454194, singleton values (5,6,4,1) modulo8 from (16,8,16,8) cases, sum zero.
- artin119.py: f06ba29c929fbdbd056bbd2c51c4dcd28a103e11, singleton values (0,64,64,0) modulo128 from eight cases at each place, sum zero.

The new exact checker is computations/CP-A44/check_prescribed_shadows.py, importing the pinned CP-A41 helpers, hash 3b3f1b221f7bb7e5d0ae1309b07f306f8292432a. It solves the six local pattern systems (both frame cosets at each odd place), verifies the returned cochains by direct substitution, enumerates the affine parity constraints, and obtains the rank21 global system and the three zero dyadic evaluation parities. It uses no larger global splitting field or guessed lift. Rerunning the numerical certificates is not independent validation of A43's geometric leading Tate-phase arguments or of all the pinned duality inputs; that review is still requested.

## Remaining work

1. Highest: independently audit A238–239's arithmetic identifications and construct any actual F7/F8 lift of the now integrally liftable prescribed y_low, or its requisite marked evaluations, using A242's normalized cochain projections. Compute b/2 and d/2 and later bits if needed; the exact two-zero ideal is still zero if b is nonzero and 16d Z2 if b=0. No claim of exact b=0 or d=0.
2. Keep A236/A240 and current C/E's raw/saturated comparisons distinct. The actual higher supported coefficient, both original endpoint arrows and both integral cup homotopies remain to be identified.
3. Prove the actual remaining weighted sums in A233/A237/CB105 with A241's fixed-tolerance common envelope; no new asymptotic incidence estimate in this short continuation.
4. Establish the independent degree lower bound on CB100/CB98's actual line; no metric or degree theorem inferred from these fixed-fiber arithmetic digits. Preserve AT-0–17, all previous gates and independent H work.

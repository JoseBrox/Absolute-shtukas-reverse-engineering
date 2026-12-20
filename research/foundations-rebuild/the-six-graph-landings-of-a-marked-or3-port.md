# The six graph landings of a marked OR3 port

**Scope.** This note shrinks one input used by the four-pole OR3/K comparison. For each declared eligible type, the \(64\times44\) raw OR3-to-E landing arrow no longer needs a supplied coefficient table. On the fixed typed quarter stock, a rank-one arrow out of the rebuilt \(f_3\) port which is required to land in the original four graph charts is forced, after a one-coordinate orientation. There are exactly six eligible E target slots. This does not construct the entire old 85-reader boundary, the old comparison inverse or a matching between receiver copies and eligible targets.

## 1. Inputs smaller than the landing table

Use the released E44 stock with its literal graph/scalar compartment labels, its three heads and its signed marks, in the same normalization as the max11 quarter. The four graph charts are the original four rank-four packets, in raw coordinates \(0,\ldots,15\). The other 28 lines are the scalar completion. This decomposition is read from the stock construction, before opening any landing file: `exceptionalGraphCoordinatePacket` appends four rank-one coordinates to the original graph quartet, and `complementaryCoordinatePacket` then appends six four-line scalar packs. The E type normalization permutes the original first 16 coordinates within that set. It does not turn a scalar lane into a graph lane. Write \(G=\mathbb Z^{16}\times0^{28}\) for the labeled graph submodule. \(G\) is a support condition on the **landing**; the equations still use the full released 44-dimensional heads, not head truncations to \(G\).

The two E types are indexed \(0,2\) on their positive signs and \(1,3\) on the true opposite signs. Keep their inherited order and the actual quarter's stock multiplicities \(4,4,2,2\). The source is each physically rebuilt OR3 chart, with the marked primitive port
\[
 f_3=-(E_1+E_2-E_3)\otimes E_4
\]
on its horizontal words; the indices here are relative physical words, so they are not reused as numerical addresses after a pole move. Use the fixed native relative carry marks \(\{1,4,5,8,9,12,13\}\). The theorem concerns arrows in this specified rank-one port, not general strict intertwiners or a change to the set of carry marks.

The original graph compartment of the E landing is an explicit old-interface obligation; it is **not** forced by the head and mark equations alone. Orientation can be specified by demanding \(t_5=1\) for the landing row. Equivalently over \(\mathbb Z\), once graph support is imposed, select the primitive nonzero row with positive first nonzero coordinate. No released landing coefficient is used to solve the equations.

## 2. Equation and exact solution

Write \(C=f_3\otimes t\) in row action. For each of the native OR3 tag, and the four independently rebuilt poles used in the marked comparison, the source heads send the covector \(f_3\) to \(0,0,f_3\), respectively. The covector is primitive and the source path normalizes its chosen read to 1. Thus the strict second head and first/fourth companion equations reduce to
\[
 tQ_1=0,\qquad tQ_2=t,\qquad tQ_4=t.
\]
Only marks \(4,8,9,12,13\) read \(f_3\) nontrivially among the seven. Each of those five has an actual source mark row which reads \(+1\) or \(-1\), in every chart. Consequently its carry forces \(t\) to lie in the corresponding E mark even after base change to an arbitrary commutative ring. The other two mark equations are vacuous for this port. In the exact calculation these target mark conditions are the rows of the actual opposite annihilator lists. Both signed spans for each relevant mark are primitive complementary annihilators; this is also checked with exact rank, orthogonality and unit Smith factors.

For either negative E type, the unrestricted raw landing system has the following **entire** solution over \(\mathbb Z\), with the same coordinate formula over any commutative ring:
\[
\begin{aligned}
 t&=a\,g+b\,c+d\,s,\\
 g&=e_1+e_5+e_9+e_{13},\\
 c&=2e_1+2e_{13}+e_{16}+e_{17}+e_{18}+e_{19},\\
 s&=e_{36}+e_{37}+e_{38}+e_{39},\\
 (a,b,d)&=(t_5,t_{16},t_{36}).
\end{aligned}
\]
Here and throughout the raw subscripts are zero-based. The replay starts with the three freely named coordinates and eliminates the other 41 using a coefficient \(+1\) or \(-1\) each time. It checks every unused equation on the three returned rows. Thus the elimination is an identity of linear equations over any ring, not an inference from rational nullity. Independently the full raw equation matrix has exactly 41 nonzero Smith entries, all units.

Graph support forces \(b=d=0\) by the two actual scalar coordinates 16 and 36, and \(t_5=1\) then forces \(t=g\). For all four E types the graph-supported equation matrices, using all raw output equations, have Smith profiles
\[
 1^{16},\quad 1^{15},\quad 1^{16},\quad 1^{15}
\]
in type order \(0,1,2,3\). Thus the positive E types have no graph-supported route even over a prime-power ring, not just no nonzero rational route. Counting the negative type copies in the quarter recovers exactly targets \(4,5,6,7,10,11\), with true opposite mates \(0,1,2,3,8,9\). This recognizes the eligible target set from stock, not which OR3 receiver is intended to land in each eligible copy.

## 3. Opposite signs, actual pole moves and controls

For each physically rebuilt source, the signed mate is the literal \(-C^\top\). The relevant target and source opposite mark spans are the actual primitive annihilators; the opposite heads are \(I-Q_h^\top\). The signed equations therefore hold for this mate, and the checker also tests both arrows directly on the original raw generator and dual generator rows. All six physical edges between the four rebuilds carry the newly computed \(f_3\) and its normalized source read under the actual horizontal word permutation, with the E boundary axes fixed. On the native chart the two independently solved sparse matrices have source rows 12 and 20 equal to \(-g\) and row 28 equal to \(g\). Only after the solver returns does the checker open the pinned native landing file and compare every one of these coefficients and the eligible slot list.

The two completion directions are real allowances of the unrestricted seven-mark system. For example \(g+s\) agrees with \(g\) on the **entire** graph projection, has the same positive primitive normalization and satisfies the same raw-head and seven-mark conditions including the opposite mate, yet differs at actual scalar coordinate 36 in every modulus. Omitting either of the scalar-coordinate conditions leaves a true independent parameter. On the other hand, silently changing the carry problem to all fifteen marks does not make the prime-power solution more canonical: it kills the entire checked unrestricted negative-type class, hence also the graph-supported candidates. Already the extra marks with unit \(f_3\) readings cut the remaining three parameters by a matrix of Smith \(1,1,1\).

As a distinct hostile check on confusing physical names with numerical addresses, use the pole-2 numerical \(f_3\) on the pole-1 OR3 source without rebasing. Its product with the graph landing fails the strict source head at raw position \((12,5)\) with value \(-1\). This failure is visible modulo every prime. The correct landing still annihilates both dyadic raw radical testers, since each tester evaluates to zero on the correctly rebuilt \(f_3\); this is not a reconstruction of the independent hidden common-clock graph or a proof that either completion variant leaves the full repaired return unchanged.

## 4. Replay and provenance

From `research/foundations-rebuild`, run
\[
 \texttt{node ./rebuild-or3-graph-landings40.js ../intrinsic-comparison}.
\]
The replay pins the literal graph stock source `sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js` (blob `5bfdcda3130ace3ce3671444882e0fb5add23fe7`), its source normalizer `sixteen-letter-adjoint-compatible-incoming-and-outgoing.js` (blob `602c0238065c1cd5e7b4c4ba733b8b33533b4353`), and the accompanying clean stock helper (blob `4f8479776deb26dcb086e4b751b2b1c1ad38b71a`). The native landing file `sixteen-letter-integral-incoming-U-and-W.json` (blob `5022436fd73ff13e757d9444be7af8877f1e451c`) is an output control only. These are all available in the pinned native comparison at commit `c0f393b98f966e9a48aa042d21852684ad008264`. The program runs neither the max11 inverse nor the native packed comparison or repair weights. It credits the existing OR3 physical word decoder and the original graph stock, not a reconstruction from an untyped abstract register.

In the checker, independent prime-power row reductions use \(p=2,3,7\) and depths 1 through 7 for the four graph-restricted systems and both full negative systems (126 replays). The unit eliminations and split Smith conditions, rather than the finite sample, give the all-ring conclusion. Exact coefficient-by-coefficient checks match the two recovered arrow types to their pinned native matrices in the original coordinate convention; exact check counts include 251,520 signed carry pairings, 240 signed head checks, 63 primitive signed mark checks and 147,456 transported head entries on the six direct four-pole edges.

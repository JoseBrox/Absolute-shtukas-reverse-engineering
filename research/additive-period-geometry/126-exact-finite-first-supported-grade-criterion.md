# AP193 — Exact finite first-supported-grade lift criterion after the total logarithmic modification

C39 / C-039, Main CP082 `a8adec04d058dcc97df31891845b288eeced5bef`. Inputs AP125, AP181, AP186–188 and AP190–191. Dependency refresh: E27 `65ef8d73a418d0bf1ed0e43fdadbabb6d37d2030` (RA195–200). This sharpens the first scalar support comparison, including its derived finite reduction. No whole-residue Frobenius section or excision of the higher gauge is asserted.

## 1. The actual scalar supported complex has only its Cartier residue in degree two

Use AP190 notation, with the original ambient chart $A$, $c=b^M=p^v$, $f=V^M-a$, $t=cf$, and the full two-chart log modification $Y$. The extra second-root relation, if present, is $W^M=1-bV$. The common logged base is $B$. Write
$$
T=A/(cf),\qquad D=A/(f),\qquad J=A/(c).
$$
Here $T$ is the original pulled-back total Cartier residue on the ambient blowup, NOT the incidence scheme $Y$. The branch intersection in $Y$ is the graph with coordinate ring $J$, whereas the intersection of the two closed Cartier components in $T$ is $A/(c,f)$.

Let $X_{\rm ord}$ be the actual first derived Nygaard grade of the ambient $A$ with no new Cartier log generator (keeping the common base log coordinates). Let $X_Y$ be that of the modified log diagram in AP190. Work on the indicated fixed relative integral bounded prism; use the same common orientation/twist throughout. AP181's relative cotangent comparison from the ordinary to the total logified chart has cofiber $T$ in degree zero: its relative presentation for the additional generator is the two-term multiplication-by-$cf$ complex, and $cf$ is regular. This follows by cancellation of the common cotangent terms, not by specializing $f$ or $W$ to a reduced value. By the first two conjugate stages of the Hodge–Tate comparison, the degree-zero ring layer cancels in the first Nygaard graded comparison. Thus AP190 identifies
$$
K_{\rm true}:=\operatorname{Fib}(X_{\rm ord}\to X_Y)\simeq T[-2].
$$
The common twist is understood in this and the following equations; at this first grade it is the same as the oriented scalar residue identification of AP125/AP181. This is an equality on the fixed relative test of the indicated complexes as derived base modules, before any subsequent shifts for coefficient sectors or the marked cups.

## 2. Split correction triangle as base complexes

Use the full branch pullback of AP191, with its strict section, exceptional projective line and graph intersection, and write $K_{\rm branch}$ for its ambient support fiber. AP191 gives the exact triangle
$$
T[-2]\longrightarrow K_{\rm branch}\longrightarrow J[-1]\xrightarrow{\partial}T[-1].
$$
Moreover AP191 proves that the connecting homomorphism $J\to H^2(K_{\rm true})=T$ is zero, using the actual relation pair $c(s-f)$, common relative derivative $dc=0$, and its global gluing. Since the source and target of $\partial$ are ordinary modules placed in the *same* degree, the homomorphism determines the derived morphism: $\operatorname{Hom}_{D(B)}(J[-1],T[-1])=\operatorname{Hom}_B(J,T)$. Therefore $\partial=0$ in $D(B)$.

Consequently this particular scalar support triangle splits as a triangle of derived $B$-modules:
$$
K_{\rm branch}\simeq T[-2]\oplus J[-1].
$$
The equivalence can be chosen to identify the first map with the first-summand inclusion and the second map with projection to the second summand. It need not be canonical, and no splitting natural in all choices, compatible with multiplicative cup maps, or lifting to both full prismatic endpoints is proved. In particular this is not the excluded normalized whole-residue Frobenius section of AP185. The proof does not need $B$ to be a DVR or hereditary; it uses only the actual concentration of the two complexes and vanishing of the connecting map.

## 3. Complete derived reduction and the thick lift image

For every $N\ge1$ set $X_N=X\otimes_{\mathbf Z_p}^L\mathbf Z/p^N$. Applying this exact functor to the split triangle gives the actual finite first-grade comparison. No assertion is made that taking ordinary underived quotients of the logification first computes this reduction. Its cofiber is $J_N[-1]$, with
$$
H^0(J_N[-1])=J[p^N],\qquad H^1(J_N[-1])=J/p^N.
$$
Using $0\to J\xrightarrow{f}T\to D\to0$ and $D$ p-flat on the actual monic chart (also with the monic $W$-root), we get
$$
T[p^N]=f\,J[p^N]\subset T.
$$
The map $J[p^N]\xrightarrow f T[p^N]$ is an isomorphism: the quotient $D$ has no p-torsion, and the original injection $J\xrightarrow f T$ is injective. The full cohomology and comparison maps at finite precision are therefore as follows, with all other degrees zero:
    
| degree | true support | branch support | comparison |
|---|---|---|---|
| 0 | 0 | $J[p^N]$ | zero |
| 1 | $fJ[p^N]$ | extension of $J/p^N$ by $fJ[p^N]$ | injective, image the kernel of the actual obstruction |
| 2 | $T/p^N$ | $T/p^N$ | isomorphism |

The degree-one extension splits as $B$-modules by the derived splitting, but no particular splitting is part of the intrinsic lift criterion. In degree one a branch-supported class lifts if and only if its canonical obstruction in $J/p^N$ vanishes, and the lift at the level of cohomology classes is then **unique**, even at finite precision. In particular the possible lower-degree indeterminacy left by AP191's general comparison triangle does not produce a kernel in $H^1$ on this actual scalar test. In degree zero the extra branch term has order exponent $p^{\min(v,N)}$, as does the obstruction module $J/p^N$ wherever the chart is nonempty:
$$
J[p^N]=p^{\max(v-N,0)} A/p^v A,\qquad J/p^N=A/p^{\min(v,N)}A.
$$
The extra modules are not replaced by reduced exceptional functions.

There is also a natural compatibility test with the strictly logified chart: the genuine total-to-strict restriction on the true supported grade is the actual residue map $T[-2]\to D[-2]$. After finite reduction its $H^1$-map is zero (the target $D$ is p-flat), and its $H^2$-map is the usual quotient $T/p^N\twoheadrightarrow D/p^N$. The kernel in degree two is $J/p^N$, embedded by multiplication by $f$; this follows by tensoring the above exact sequence, with the p-flat quotient ensuring injectivity after mod-$p^N$. These identities give the complete first scalar grade local comparison without treating $T\to D$ as a reverse section. The finite degree-one support contribution is purely thick exceptional; it is not a degree-one strict residue.

## 4. Typed use of E27; the genuine next task

RA195 independently gives the complete *global* coherent contribution on the actual proper unsplit blowup, including the additional $B/b$ term for separated generators. AP190–193 concern the different toric modification of the single total logarithmic equation on its actual local ambient chart. We retain RA195's global correction, RA196's restricted inverse precision transfer, RA197's Hodge obstruction and RA199's constructed first-bottom correction at enlarged precision.

RA199 gives a class in the ordinary syntomic homotopy pullback of the **closed** component square
$$
A/(cf)\to A/(f)\oplus A/(c)\to A/(f,c),
$$
before the actual second-root trivialization. This is not the branch comparison square of $Y$ used in AP191. In particular the latter graph intersection is $J=A/(c)$, not $A/(f,c)$, and the exceptional component is an entire projective line over $J$, not the closed Cartier component alone. Also the ordinary degree-one weight-two syntomic class in RA199 is not automatically a degree-one class in the first *ambient supported grade* calculated above. It must be evaluated using the actual Gysin shift, coefficient grade and both native maps. The split scalar criterion proves that if an actual degree-one branch-support class in this grade is supplied, at its actual precision, there is a single explicit thick compatibility obstruction and no ambiguity in the cohomology-class lift. The hypothesis that the original marked sector has this identified support comparison is not yet verified.

The new task is therefore to map RA199's actual coefficient-boundary path (with its precision inclusion) and the original other coefficient sectors into the full modified supported diagram of AP190, evaluate the obstruction on the graph, and compare the two given marked cup homotopies on that actual diagram. In particular no reduction of the enlarged-precision class to an original unscaled class follows. AP192's sharp exceptional Kummer order and RA199's distinct exact multiplicative order must both be retained; the latter does not clear the former. AP185–188's noncartesian conductor test, all actual derived Tor and the precise homogeneous source cost of RA196 remain binding. No full higher comparison, exact new arithmetic digit, asymptotic original-family scarcity or independent degree lower bound follows.

Verification: formal exact-triangle and regular-relation proof on the fixed relative scalar tests of AP125/AP181/AP190–191, not a computation of the full supported mapping spectra. No claim of an independently reviewed or machine-kernel-verified proof.

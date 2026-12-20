# Actual diagonal–Frobenius evaluation at \(5\)

**Scope.** This is an exact classical finite-field sheaf benchmark, not a phase fit, an intrinsic absolute-shtuka identification, or an elliptic \(L\)-function bound. It instantiates the construction in [OpenAI family 386, lines 429–474](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L429-L474).

## One source, two actual Frobenius powers

Let \(C\) be the good reduction of \(E:y^2=x^3-x\) at \(5\), and \(O=(0:1:0)\). The discriminant \(64\) is a \(5\)-adic unit. Let \(L=\mathcal O_C(3[O])=\mathcal O_C(1)\) in the plane cubic embedding: near \(O\), with \(u=X/Y,\ v=Z/Y\), the equation \(v(1+uv)=u^3\) shows that the line at infinity cuts \(3[O]\). The sections \(1,x,y\) are the basis of \(H^0(C,L)\) (pole orders \(0,2,3\)); in homogeneous coordinates use \(Z,X,Y\). Use one universal evaluation
\[
  H^0(C,L)\otimes\mathcal O_{C\times C}\longrightarrow
           \operatorname{pr}_1^*L\oplus\operatorname{pr}_2^*L.
\]
For \(q=5^j\), pull back along \((F^j,\operatorname{id})\), with \(F\) the actual 5-power map of the curve. This gives
\[
    \mathrm{Ev}_j:H^0(C,L)\otimes\mathcal O_C
                  \longrightarrow (F^j)^*L\oplus L
\]
from the same three sections for \(j=1,2\). The identity evaluation is the same second component each time. On \(Z\ne0\) the two rows are \((1,x^q,y^q)\) and \((1,x,y)\); on \(Y\ne0\) they are \((v^q,u^q,1)\) and \((v,u,1)\). These are a map of sheaves, with the transition of the first bundle raised to the \(q\)-th power. In particular \((F^j)^*L=\mathcal O_C(3q[O])\) has degree \(15,75\) respectively, not degree \(3\) as in a coefficient-only change of scalar. The power is coherent on the same reduction, not chosen independently for two incidence matrices.

## Exact support and scheme length

Eliminate the common unit column on either chart using integral row operations. The two-site cokernel is the local ring modulo \((x^q-x,y^q-y)\) or \((u^q-u,v^q-v)\). These are the equalizer ideals, and their support is exactly the \(F^j\)-fixed point scheme \(Z_j\). Globally the identification is
\[
      \operatorname{coker}\mathrm{Ev}_j \simeq i_{j*}(L|_{Z_j}),
      \qquad i_j:Z_j\hookrightarrow C.
\]
The map is given on the equalizer by the difference of the two evaluations in their canonically identified copies of \(L\); the local elimination proves there is no further torsion. At a fixed affine geometric point, smoothness makes at least one centered coordinate a uniformizer \(t\), and the difference contains \(t^q-t\) up to sign. It generates \((t)\). At \(O\) the same works with \(u\). Equivalently \(dF^j=0\) and subtraction of the identity is transverse. Hence every closed point contributes local length one, weighted by its residue degree over \(\mathbf F_5\); the geometric points are reduced. The kernel is a line bundle of degree \(\deg Z_j-3(q+1)\), namely \(-10,-46\), as a secondary exact check (its divisor class is \(Z_j-3(q+1)[O]\)). The cokernel is torsion in sheaves on the **curve**, not a Smith valuation of a constant lattice at the arithmetic prime \(5\).

Explicitly write \(\mathbf F_{25}=\mathbf F_5[\tau]/(\tau^2-2)\); \(F(a+b\tau)=a-b\tau\) on field values. Directly count \(y^2=x^3-x\) for the twenty-five possible \(x=a+b\tau\). For \(b=0,1,2,3,4\) the lists of numbers of \(y\) as \(a=0,1,2,3,4\) are:
\[
 (1,1,2,2,1),\quad (0,2,2,2,2),\quad
 (0,2,0,0,2),\quad (0,2,0,0,2),\quad (0,2,2,2,2).
\]
The point \(O\) is added once. This gives \(8\) points over \(\mathbf F_5\) and \(32\) over \(\mathbf F_{25}\); the second support comprises eight degree-one closed points and twelve degree-two closed points over \(\mathbf F_5\), all multiplicity one. The cokernel lengths over the base field are \(8,32\), not \(8,20\) (the latter confuses number of closed points with weighted length). The traces are therefore \(5+1-8=-2\) and \(25+1-32=-6\). They also satisfy the two-power relation \(a_2=a_1^2-2\cdot5\), used only as a check, not to infer the second incidence support. The exact replay enumerates all closed orbits, double-checks counts using the \(\mathbf F_{25}/\mathbf F_5\) norm-square test, and computes all \(2\times2\) minors at the same 32 points: \(j=1\) has 8 rank-one and 24 rank-two fibers; \(j=2\) has all 32 rank-one fibers. The latter is nevertheless generically rank two. In particular the repeated identity evaluator produces the same point table as \(F^2\) at these 32 points, but has a nonzero generic cokernel rather than the reduced torsion sheaf. Even at their common fixed points the literal Frobenius on the completed parameter is \(t\mapsto t^{25}\), not \(t\mapsto t\).

## The first native identification that would realize this benchmark

The classical evaluator is not missing. The first unproved native comparison for this particular target is a **single sheaf-level specialization diagram**: one intrinsic section object with common evaluation source, and identifications of its three frequency-marked line targets under specialization at \(5\) with \(L,F^*L,(F^2)^*L\), carrying the three native evaluation arrows to \(\mathrm{ev},F^*\mathrm{ev},(F^2)^*\mathrm{ev}\) after identifying the common section source. These arrow identifications must commute with the \(Z\ne0,\ Y\ne0\) transition and with the repeated Frobenius step, so the two actual difference ideals and their cokernels descend, not merely their ranks. Equivalently a necessary local test is to recover the same \(t\mapsto t^{5^j}\) and ideal \((t^{5^j}-t)\) on the actual curve chart at each fixed point, with the stated bundle transition on overlaps. The existing constant coefficient-lattice maps, scalar Witt/Adams compares, first coefficient Frobenius overlap, and finite Q8 Hasse carriers do not supply this evaluator or its line-bundle specialization. They can encode finite row tables; those tables cannot distinguish the repeated identity map just exhibited. This is a missing map for the **specified evaluator**, not a no-go theorem for other intrinsic implementations. The source's subsequent global height/symmetry and prime-uniform positivity are separate, untouched steps.

## Local two-term module and fibre correction

Over the local DVR \(R=\mathcal O_{C,P}\) at a closed fixed point (or its completion), choose the row in which the centered-coordinate difference generates the maximal ideal \((t)\). The first unit and that uniformizer reduce all other entries by elementary row/column operations, giving the genuine \(2\times3\) form \(\left[\begin{smallmatrix}1&0&0\\0&t&0\end{smallmatrix}\right]\) after unit rescaling. The kernel over \(R\) is the line \(R\) from the zero column; the cokernel is \(R/(t)\). On the **closed point of the reduced curve**, the specialized matrix has two-dimensional kernel, with one dimension the reduction of that kernel line and the other canonically the correction \(\operatorname{Tor}_1^R(R/(t),R/(t))\); this follows also from the exact sequence through the locally free image. This is not arithmetic-base torsion modulo \(5\): in the optional classical \(\mathbf Z_5\) lift the cokernel, the pushed-forward line on a finite étale fixed-point scheme, is \(\mathbf Z_5\)-flat. The fibre/Tor distinction is therefore visible without conflating the curve's local parameter with the prime \(5\).
[Exact finite-field replay](../../computations/elliptic-five-evaluation.js).

The [three-evaluation comparison](elliptic-five-triple-evaluation.md) adds the shifted pair and the full simultaneous image on the same curve. It distinguishes a pairwise lift from a joint lift and records the exact maps a native specialization must preserve.

For $y^2=x^3-x$ at $5$, [the integral pole-graded construction](elliptic-five-pole-graded-evaluator.md) now builds both evaluation maps from one set of coefficient multiplication laws. Explicit localization recovers the actual charts and Frobenius pullbacks after reduction, with cokernel lengths $8$ and $32$. This gives the analogue on this one curve; it does not supply a general intrinsic localization theorem or integral Frobenius. The naive power map already fails modulo $25$.

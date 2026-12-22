# The native carry on a primitive quotient with its raw prime cost

The [native carry calculation](a-native-test-for-the-leblanc-carry.md) recovers the first exact framed coefficient and its digit from the same integer marks. On the fixed chart below, that carry has both an exact raw prime cost and a real Jacobian in a common original counting metric. Replacing literal matching by its primitive saturation preserves every digit-prime observation of the carry and the real linear map, but changes the raw prime cost. This is a finite statement about the specified primitive quotient, not a transfer of the \(H,J\) pricing or Proposition 8.1 of Le Blanc.

## 1. One restricted chart with literal simultaneous sharing

Use the original signed repair and primitive rank-16 integral return \(F\) of [the integral overlap calculation](gluing-overlapping-marked-receivers.md), §§1–3, blob 44492ef842b47e5fdaaaeabf69c32f60d2f75934. Its native source checker at c0f393b98f966e9a48aa042d21852684ad008264 is blob 984bad3db25c0fa9158bcd861f72a9f73ff74a09. All separately named probes are kept zero. Let \(f_j\) be the original receiver mark and let \(a_0,b_0\) be the integral stable half-port readings at receiver 0. Put
\[
  \lambda_1=f_1-18a_0,\qquad
  \lambda_4=f_4+14a_0,\qquad
  \eta=f_0-4a_0,\qquad \theta=a_0\bmod 7 .
\]
They are return readings: the exact mark image of the native return kernel adds \(7g\) to \(a_0\), \(126g\) to \(f_1\), \(-98g\) to \(f_4\), \(28g\) to \(f_0\), and independently changes \(b_0\). Here \(\theta\) is a torsion reading, not a real functional. The half-port itself is defined on the integral stable lattice; none of these formulas divides a raw congruence by two.

Take copies \(A,B\) with the following fixed restrictions on their actual returns:
\[
 A:\quad \lambda_4=0,\quad\eta=0,\quad\theta=0;
 \qquad
 B:\quad \lambda_1=0,\quad\theta=0 .
\]
Read \(x=\lambda_1(A)\) and \(y=\lambda_4(B)\). The resulting observed quotient \(W=\mathbf Z^2\) is primitive: the original \(D_4\) unit row supported at receiver 1 in \(A\), or receiver 4 in \(B\), is an integral section of the respective observed coordinate. The congruence \(\theta=0\) changes integral admissibility but not either real span. In fact it cuts index \(7\) in each of the lattices defined by the preceding real equations: the original receiver-0 rows \(D_2-D_6\) and \(D_4-D_2\) give \((f_0,a_0,b_0)=(0,1,0)\) and \((1,0,0)\), respectively. Add four copies of the latter return and \(18\) and \(-14\) copies of the supported receiver-1 and receiver-4 unit returns to the former. This kills \(\lambda_1,\lambda_4,\eta\) while retaining \(\theta=1\).

Require \(A,B\) to share their literal raw receivers 1 and 4 **integrally**. Also require \(A\) to share its literal receivers 0 and 1 with a zero-return copy **modulo \(q^N\)**, for a prime \(q\) and \(N\ge1\). These are different depth requirements: the first is exact integer matching, and the second is only a single specified prime-power comparison. They are imposed on the same representatives.

This joint condition has a direct witness proof. First use the \(\theta=0\) restrictions and kernel parameters to set \(a_0=0\) in both copies. On \(A\) set \(b_0=0\) as well. Then \(A\)'s raw receiver at 0 can be set to zero, its receiver at 1 to \(xD_4\), and its receiver at 4 to zero, by supported stable mark-zero adjustments, which do not change the return or the probes. In \(B\) initially the marks at 1 and 4 are \(0,y\). Consequently matching \(A\) with \(B\) forces
\[
                  (x,y)=(126t,98t)=14t(9,7)
                  \quad(t\in\mathbf Z).
\]
Conversely add the literal native kernel lift \(tk_g\) to \(B\), using [the cyclic overlap witness](different-receiver-overlaps-and-the-cycle-obstruction.md), §3, blob 1ef45d2bd90def6142dd174dc1e9191a8501db21. Its two shared marked rows change by \(126t,-98t\); supported radical adjustments of \(B\) make the full raw shared rows agree without changing \(A\). The extra zero-return comparison is therefore possible on these same representatives exactly when \(q^N\mid x\): necessity follows by preservation of \(\lambda_1\), and sufficiency follows from the unchanged supported row \(xD_4\) and the zero receiver at 0. This computation uses the stated return restrictions. Observing only these two values on unrestricted \(F\oplus F\) does not determine the original overlap.

## 2. Two lattices, one carry and one metric

Put \(v=(9,7)\), \(S=\mathbf Z v\), and \(Q=W/\mathbf Z(0,1)\). Both the source saturation \(S\) and the target quotient \(Q\) are primitive. Write \(d=\gcd(126,q^N)\). The above joint matching has actual raw image
\[
           L_N=14(q^N/d)\mathbf Z v\ \subseteq S ,
              \qquad
           C:L_N\longrightarrow Q,\quad C(x,y)=x/q^N .
\]
Use the original signed output of the four integer entries \(w,U_1,U_2,U_3\) as \((x,y)\); the signed row is \([1,-1,-1,-1]\) on these native observations. Then \(x\) is exactly the signed integer value of their \(\lambda_1\)-readings, and the dividing condition is the literal \(q^N\) share just proved. By the supplied chapter-65 operations of the native carry test, the linear framed coefficient is \(qx=q^{N+1}C\) on this same array. There is no cancellation modulo a nonunit.

The raw target image is \((126/d)\mathbf Z\) in \(Q\simeq\mathbf Z\). Thus at any prime \(p\) and depth \(h\) its lost length is exactly
\[
           \min\{h,v_p(126/d)\}.
\]
This is the loss of the **direct reduction of the integer carry image**, not the result of solving a newly divided presentation at that depth. The uncapped index is \(126/d\).

For the common real metric, equip \(F\) with the quotient of the original counting word metric on the stable reader space by the actual signed return kernel. Restrict on \(A\) to the real equations \(\lambda_4=\eta=0\), on \(B\) to \(\lambda_1=0\), take the direct sum, and then take its quotient metric on the observed \(W\). The congruence \(\theta=0\) does not change this real construction. No independently chosen metric on the embedded supported \(D_4\) representatives is used.

The cotangent Gram values \(s=124/315\), \(t=124/315\), \(u=509/315\) for the actual pair \(f_3,A_{83}=2a_0\) are those of [the original word metric calculation](word-metric-reverses-the-fixed-short-orientation43.md), §2, blob 54b7e1bd649224af5f3dd527ef414f498176472e. Its [checker](rebuild-or3-word-energy43.js), blob d649e2239f94f4f450564efddc6d7ebf69026dd8, computes them directly on the native stable rows and ports before the alternative signed-energy comparisons. Distinct receiver copies are orthogonal; the marked cotangents vanish on the return kernel, so their norms are unchanged by passing to its quotient. Hence the cotangent Gram for \((\lambda_1,\lambda_4,\eta)\), multiplied by \(315\), is
\[
 \begin{pmatrix}
 41353&-32067&8046\\
 -32067&25065&-6258\\
 8046&-6258&1664
 \end{pmatrix}.
\]
Taking the two indicated Schur complements gives the squared norms of the restricted cotangents:
\[
 A_*=\|\lambda_1|_{\ker(\lambda_4,\eta)}\|^2
       =\frac{712504}{718515},\qquad
 B_*=\|\lambda_4|_{\ker\lambda_1}\|^2
       =\frac{913384}{1447355}.
\]
The observed value metric is \(\operatorname{diag}(1/A_*,1/B_*)\). Give \(S\) its restriction and \(Q\) the induced primitive quotient metric. The common-metric real Jacobian is therefore
\[
 J_C=\frac{9}{q^N}
       \frac{\sqrt{1/A_*}}{\sqrt{81/A_*+49/B_*}},
       \qquad
 J_C^2=\frac{6124272867}{11945824148\,q^{2N}}.
\]
Equivalently, the raw source covolume is
\(14(q^N/d)\sqrt{81/A_*+49/B_*}\), and the actual target image covolume is
\((126/d)\sqrt{1/A_*}\). Their ratio is exactly \(J_C\). Thus the prime and real terms are evaluated on the same original carry map, with the primitive quotient metric accounted for. This prices the signed output and its quotient, not the creation or copying of the four entry arrays.

## 3. What the digit-prime observation cannot certify

Keep the same restricted chart, the same real metrics, and the same additional zero comparison at \(q^N\). Replace the exact integral matching of receivers 1 and 4 by its primitive named return equation \(7x=9y\). This is a different raw stage, not another proof of literal sharing. Put \(d_0=\gcd(9,q^N)\). In this stage the source is \((q^N/d_0)\mathbf Z v\) and the carry image becomes \((9/d_0)\mathbf Z\). The inclusion of the literal-match source in this saturated alternative has index
\[
                \frac{14d_0}{d}=\frac{14}{\gcd(14,q)} ,
\]
which is a \(q\)-adic unit. Under the same integral map to the observable tuple \((x,y,C)\), the two stages have identical direct reductions at **every** \(q\)-power depth. They also have the same real linear map \(S_{\mathbf R}\to Q_{\mathbf R}\) and real Jacobian. Yet at every prime in \(\{2,7\}\) other than \(q\), the actual integer image has one more lost digit than the saturated stage. If \(q\) is coprime to \(126\), the raw images are \(126\mathbf Z\) and \(9\mathbf Z\); the entire difference at \(2,7\) survives. This compares observed carry graphs, not all literal witnesses. The distinction cannot be recovered by asking for the next digit, or even all digits, at one prime.

Exact independent controls checked the two Schur complements, 310 literal arithmetic membership cases from the anchored receiver equations, 200 finite carry images and 20 complete digit-prime observed graph comparisons. The proof uses the installed marked signed reader and the supplied Witt normalization; it does not identify a broader arithmetic base or the \(H,J\) costs of a three-share tensor.


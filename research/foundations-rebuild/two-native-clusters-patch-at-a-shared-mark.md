# Two raw receiver clusters which must use the same return mark

**AP-007.25z.3.** Two original OR3/K overlaps can pass their literal raw tests separately and still have no common witness for the shared return. On the fixed chart below the missing condition is exactly one digit of the original shared return mark \(a_B\bmod7\). Keeping this mark makes the two clusters patch; forgetting it costs one digit only when both clusters expose it. The joint calculation also has a genuinely mixed real metric: multiplying the separate real prices gives neither of the correct joint volumes described below.

## 1. The actual shared stable chart

Use the original transported \(A,B,C\) charts with poles \(8,1,2\), from [the four-pole comparison](a-common-marked-or3-k-comparison-on-all-four-poles.md), §§1–2 (blob 6976924c), and [its coordinate replay](rebuild-labelled-four-pole-diagram39.js) (blob fcf70503). The frames are \((8,9,4,2),(1,9,2,4),(2,3,4,8)\); the actual axis images on \(AB\) and \(BC\) are \((8,4,2,1)\) and \((2,4,8,1)\), with \(CB\) using the inverse of \(BC\). All original probes are fixed to zero, so the stable integral marked kernel and the transported supported sections of [the native overlap theorem](gluing-overlapping-marked-receivers.md), §§1–3 (blob 44492ef8), apply. These are matches of the actual positive raw words with their given signed return geometry.

On each chart let
\[
  \eta=f_0-4a,\qquad \lambda_j=f_j-2y_ja\ (j>0),\qquad \theta=a\bmod7,
  \qquad y=(2,9,-37,17,-7,83).
\]
Here \(a=A_{83}/2\) is the original integral stable half-port, not division in a residue ring. A genuine zero-return gauge changes \(a\) by \(7t\) and \(f_j\) by \(14y_jt\), and independently changes \(b=A_{91}/2\). Thus \(\eta,\lambda_j,\theta\) are readings of the actual return. Put \(\eta=0\) on all three charts. Freeze \(\theta_A=\theta_C=0\), but initially forget \(\theta_B\) from the observed output. Use the fixed real equations and outputs
\[
\begin{array}{c|c|c}
&\text{fixed equation(s)}&\text{observed original readings}\\ \hline
 A &\lambda_4=0 &x=\lambda_1\\
 B &\lambda_1=\lambda_2=0 &y=\lambda_4,\quad y'=-\lambda_3\\
 C &\lambda_3=0 &x'=-\lambda_2 .
\end{array}
\]
The ambient observation lattice \(W=\mathbf{Z}^4\) in order \((x,y,x',y')\) is primitive. The original supported unit \(D_4\)-row on each relevant receiver gives a section of the indicated coordinate (use its negative for a reading with a minus sign). The sections keep all the other listed equations and \(\theta\)'s fixed. Representatives with any allowed \(a\) can be supplied literally: use \(a\) times the transport of \(T_0=D_2-D_6+4(D_4-D_2)\) at receiver 0, with \((f_0,a,b)=(4,1,0)\), and a coefficient \(\lambda_j+2y_ja\) of the transported unit \(D_4\)-row at each receiver \(j>0\). This allows a mixture of the stated outputs and a prescribed \(\theta_B\) without changing the other specified readings. It is not a claim that one can change \(\theta_B\) while keeping a full return fixed.

The first cluster compares \(A\) and \(B\) at original receivers \(1,4\). The second compares \(C\) and \(B\) at original receivers \(2,3\). Both use the same stable chart \(B\) and the same original return mark \(\theta_B\), but their sets of raw coordinates at \(B\) are disjoint. Put \(d_1=a_B-a_A,\ d_2=a_B-a_C\) for any joint representatives. The exact raw cluster equations are respectively
\[
        (x,y)=(18,14)d_1,\qquad (x',y')=(74,34)d_2.                  \tag{1}
\]
For example, \(f_1(A)=x+18a_A,\ f_1(B)=18a_B\), and \(f_4(A)=-14a_A,\ f_4(B)=y-14a_B\). For the second cluster \(f_2(C)=-x'-74a_C,\ f_2(B)=-74a_B\), and \(f_3(C)=34a_C,\ f_3(B)=-y'+34a_B\). The unchanged native probes agree; the supported unit rows just described have equal transported raw values when these marks agree. With other already fixed full return coordinates one uses the usual supported mark-zero radical adjustments instead, which do not alter any return.

## 2. Patching, exact finite reductions, and the sharp obstruction

Each separately feasible cluster gives a forced value \(d_i\bmod7\) of \(\theta_B\). The two clusters patch **if and only if** these values are equal. Necessity follows from \(\theta_A=\theta_C=0\). For sufficiency, choose a single \(a_B\) of the required residue and set \(a_A=a_B-d_1,\ a_C=a_B-d_2\). The literal supported representatives above then match. If a single exact \(B\) return with the common \(\theta_B\) is already given, choose a representative of it with the suitable \(a_B\) by its actual gauge, and adjust \(A,C\) independently; the supported radical corrections on disjoint \(B\) slots do not conflict. Thus no extra compatibility is needed after retaining the one **actual** shared mark; asking two copies to match the same unseen return is stronger than asking their unmarked projections to pass independently.

The separate exact lattice in \(W\) has parameters \(\mathbf{Z}^2\) in (1); the actual joint exact lattice has \(d_1\equiv d_2\pmod7\). On the primitive real plane lattice with generators \(v=(9,7,0,0)\), \(w=(0,0,37,17)\), the separate lattice is \(2\mathbf{Z} v\oplus 2\mathbf{Z} w\), of index \(4\); the joint lattice is generated by \(2(v+w),14w\), with Smith factors \(2,14\), hence index \(28\). There is precisely one added \(7\)-adic digit in the joint matching and no added digit at any other prime. The original two dyadic digits in the primitive carrier do not come from patching.

For exact-match reductions at \(7\), let \(r_x,r_y,r_{x'},r_{y'}\) be independent observed coordinate depths. The first parameter becomes visible modulo \(7^{\beta_1}\) and the second modulo \(7^{\beta_2}\), where
\[
     \beta_1=\max(r_x,(r_y-1)_+),\qquad
     \beta_2=\max(r_{x'},r_{y'}).
\]
Each computed residue uses the fixed integral generator of the coordinate's image before reducing; no nonunit is divided inside the residue ring. If both lengths are positive, the separate reductions are \(R_{\beta_1}\oplus R_{\beta_2}\) with \(R_j=\mathbf{Z}/7^j\), and the actual joint reduction is the kernel of \(d_1-d_2\bmod7\) on this group. Its invariant factors are \(R_{\max(\beta_1,\beta_2)}\oplus R_{\min(\beta_1,\beta_2)-1}\). The quotient \(R_1\) splits off the separate group exactly when \(\min(\beta_1,\beta_2)=1\): a coordinate of length one gives a section, while if both lengths exceed one every element annihilated by \(7\) maps to zero. If either length is zero, every separate observation is a reduction of a joint match, by choosing the fresh unseen residue to agree with the seen one. These statements concern reductions of the fixed exact matches; the next paragraph describes the different finite sharing operation.

## 3. Mixed literal sharing and later projections

Now impose only the stated original raw equations and fixed marks, with free other return coordinates, and allow distinct sharing clocks \(\ell_x,\ell_y,\ell_{x'},\ell_{y'}\) on the four slots in (1). Each clock is at most the horizons of both endpoints of that raw edge; each retained observation depth \(r_i\) is at most the horizon of its output chart. Use only zero-probe stable witnesses. An upper raw match means each equality of (1) at its own clock. Project these upper witnesses onto the retained observations of depths \(r_i\); there is no condition on the unobserved higher coordinate digits except being lifts of the fixed stage. Set \(k_i=\min(\ell_i,r_i)\). The exact finite characterization is as follows.

* For each coordinate with coefficient \(c_i\in(18,14,74,34)\), require the observed coordinate to be divisible modulo \(p^{k_i}\) by \(p^{\min(k_i,v_p(c_i))}\). When the resulting effective length \((k_i-v_p(c_i))_+\) is positive, read \(d_1\) or \(d_2\) to that length via the fixed integral generator \(c_i\). The two determined readings within each cluster must agree to their shorter effective length.
* At \(p=7\) additionally impose agreement of the two cluster residues modulo \(7\) exactly when both effective lengths
\[
      \beta_1=\max(k_x,(k_y-1)_+),\qquad
      \beta_2=\max(k_{x'},k_{y'})
\]
are positive. If \(\theta_B\) is retained, impose agreement with its recorded value on each cluster that determines a residue. At other primes the integral \(\theta\) constraints do not couple the local readings.

The fixed primitive \(D_4\) sections prove the sufficiency of using \(k_i\): once compatible \(d_1,d_2\) and a common \(a_B\) are chosen, each coordinate can be lifted to its sharing clock while preserving the finitely observed digits and all the stated exact conditions, including the other observed marks on the same \(B\). For example, lift the coordinate to satisfy its one residue condition modulo \(p^{\ell_i}\), then use the corresponding supported unit section. There is no assumption that arbitrary **additional fixed full return coordinates** can be held through such a higher lift. \(\theta_A=\theta_C=0\) constrains relative \(a\) differences modulo \(7\); at primes other than \(7\) a chosen local representative can also meet those integral residue constraints by the Chinese remainder theorem. The marked quotient of separate upper-image observations by the joint image is again exactly one \(7\)-digit if both effective lengths are positive. All other retained high digits are unconstrained by this last test; splitting those extra fiber coordinates is not needed for the quotient calculation.

The use of upper sharing clocks rather than fresh lower sharing clocks is substantive. At \(7\) let all endpoints have horizon at least two; retain \(y=\lambda_4(B)\bmod49\) at zero and \(x'=-\lambda_2(C)\bmod7\) at \(74\). With \(AB\) clocks \((1,1)\) at receivers \(1,4\), and both \(CB\) clocks at least one, there is a literal lower fresh match: take \(d_1=d_2=1\), \(a_B=1,a_A=a_C=0\), and \((x,y,x',y')=(18,0,74,34)\). Receiver 1 matches exactly, the discrepancy at receiver 4 is \(-14\) and vanishes at its clock, and receivers 2 and 3 match exactly. The supported representatives in §1 realize these with zero probes. Raising **only** the upper \(AB\#4\) clock to two prohibits any common lift descending to the specified two observations—even with unobserved coordinates free—because they force \(d_1=0\bmod7\) and \(d_2=1\bmod7\), respectively. Each upper cluster still admits its own witness. Thus the same retained observations can pass a fresh lower check and fail actual descent. This is not a change of threshold on a single isolated graph gauge: the conflict is between different raw reading pairs on one actual shared return.

## 4. The exact shared real price

Use the original stable counting word metric, take its quotient by the native signed return kernel, restrict by the listed real equations, then push to the four observed coordinates \(W\). All these real readouts annihilate the original return kernel. The fixed residues \(\theta_A,\theta_C\), and the separately tested or common \(\theta_B\), do not change the real spaces. Let \(s=124/315\) and \(A_0=341/14976=2387/104832\). From [the original word metric calculation](word-metric-reverses-the-fixed-short-orientation43.md), §2 (blob 54b7e1bd), \(\|f_3\|^2=s,\ \langle f_3,2a\rangle=s,\ \|2a\|^2=509/315\). The Schur complement at \(\eta=0\) yields \(\|a|_{\ker\eta}\|^2=A_0\). The native \(f_j\) on separate slots are orthogonal. Conditioning on the remaining fixed readouts gives cotangent variances on \(A,C\)
\[
 M_A=s+18^2\frac{sA_0}{s+14^2A_0},\qquad
 M_C=s+74^2\frac{sA_0}{s+34^2A_0}.
\]
On the shared \(B\), the joint Gram matrix of \((y,y')\) is not diagonal:
\[
      \Sigma_B=sI+A_B bb^{\mathsf T},\qquad
      b=(14,34)^{\mathsf T},\qquad
      A_B=\frac{sA_0}{s+(18^2+74^2)A_0}.
\]
Indeed \(y=f_4+14a,\ y'=-f_3+34a\) at their distinct receivers, and both see the same \(a\) after imposing \(\lambda_1=\lambda_2=0\). The inverse Gram is the fixed observation metric. In the exact \((d_1,d_2)\) coordinates of (1), the common plane therefore has metric matrix
\[
   H=\operatorname{diag}(18^2/M_A,\,74^2/M_C)
           +\operatorname{diag}(b)\,\Sigma_B^{-1}\operatorname{diag}(b).
\]
Here \(H_{12}=-1717375275/21391364\), and
\[
        \det H=\frac{1213797451230198548555625}{304825790540542102}.
\]
The exact separate covolume is \(\sqrt{\det H}\). The actual patched covolume is \(7\sqrt{\det H}\); equivalently the primitive plane \(\mathbf{Z} v+\mathbf{Z} w\) has covolume \(\sqrt{\det H}/4\). This gives a joint real price and the extra \(7\)-adic cost on the same witnesses and metric.

Two natural separate real procedures fail in opposite directions. Multiplying individually **restricted** line lengths in the common \(H\) gives \(\sqrt{H_{11}H_{22}}>\sqrt{\det H}\). Multiplying individually **projected** line lengths, first discarding the other cluster's \(B\)-coordinate, gives
\[
  \sqrt{\bigl(18^2/M_A+14^2/\Sigma_{B,11}\bigr)
         \bigl(74^2/M_C+34^2/\Sigma_{B,22}\bigr)}
         <\sqrt{\det H}.
\]
For the latter strict inequality expand \(\det H\) in the two positive terminal terms: the inverse diagonal entries of the genuinely mixed \(\Sigma_B\) are larger than the reciprocals of its diagonal entries, and its inverse determinant is larger than the reciprocal of their product. The price comparison cannot be derived by using two independent \(B\) word metrics.

An independent modular replay at \(2,3,7,37\) checked 600 sharing/observation profiles and 12,000 candidate retained tuples by directly enumerating \(a_A,a_B,a_C\), with the same \(a_B\) in both clusters. It found 11,038 separately feasible and 10,352 jointly feasible observations (686 false positives when the marker was hidden), and 883 lower-fresh but non-descending controls, with all allowed common marker values checked. For a finite replay, enumerate those three \(a\)-values modulo \(p^H\), with \(H\) at least all tracked clocks and \(a_A,a_C\) divisible by \(7\) at \(p=7\). Test the four congruences and record possible \(\theta_B\)'s. An independent native derivation and a rational Gram calculation confirmed the phase tests and real constants.

This result applies to the fixed split native stage and the stated literal receiver maps. It compares genuine raw compatibility, not saturation, reconstruction of unstated hidden return coordinates, or a general metric mixing theorem.

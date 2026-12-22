# A selected degree on conditional two-site cuts, and the obstruction to zero origins

**AP-007.25s.** The selected split degree of AP-007.20c can be used on a genuine two-site affine cut after a specified primitive separation. The unreduced terminal object need not itself split. On the retained nonproduct cut, a further separation by original scalar bands makes the actual map preserve its labels on every cell. This yields an exact collective metric and prime-depth comparison. A second calculation on the same original kind of two-site chart shows that the zero one-row origins cannot be required to satisfy the full scalar map inequality. The two calculations distinguish a permissible conditional extension from an impermissible global normalization.

## 1. An actual two-site affine cut and its marked predecessor

Use two independent original three-line blocks of [AP-007.20d §1](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths). On each block write \(d=U_3(0)\), \(e=U_1(0)\) for its named coefficient axes, so the remaining original line \(U_2(0)\) is \(d-e\). All statements about the axes mean the actual integral chart and its inverse from the zero-cut graph, not separate representatives of equal rank. The products of these graphs are the marked chart \(\mathbb A^4\), where \(\mathbb A\) is the product of the two residual one-row objects. Write \(a=r(\mathbb A)\), \(x=de\), \(y=ed\), \(\delta=x+y\), and \(W=dd\,\mathbb A\oplus ee\,\mathbb A\). Adjoin an independent controller with its original primitive complementary cuts \(R,R^c\), of ranks \(\theta,1-\theta\), respectively. A named zero half gives \(\theta=1/2\).

Use as predecessor, with the original integral inclusions,
\[
   P=(W\boxtimes M_{\rm ctrl})
     +\big((d-e)(d-e)\mathbb A\big)\boxtimes R .
\]
This is a fixed marked predecessor made from the original three lines. The last vector is \(dd+ee-\delta\); modulo \(W\) its direction is the primitive line \(\delta\). Thus \(P\) is primitive: on \(R^c\) it is \(W\), and on \(R\) it is \(W+\delta\mathbb A\), with the latter a direct summand in the literal integral chart.

Let \(Z\) be the true elementary affine cut
\[
                        S_3^{(1)}+S_3^{(2)}\ge t                       \tag{1}
\]
on the two sites, with full controller and \(t>0\). In the actual pair frame \(d,e\), the sign-\(d\) magnitudes are denoted \(a_d\ge0\), and the sign-\(e\) magnitudes \(a_e\ge0\); the latter enter \(S_3\) with a minus sign. These notations specify the actual one-frame bands on their respective sign objects, pulled back by the zero graph. They do **not** assert a common scalar value of \(a_d,a_e\) on the residual. Modulo \(W\), the cut (1) is \(xX+yY\), with the original residual labels
\[
 X:\ a_d^{(1)}-a_e^{(2)}\ge t,\qquad
 Y:\ -a_e^{(1)}+a_d^{(2)}\ge t .
 \tag{2}
\]
Indeed the \(ee\) sector is empty and the \(dd\) sector is already in \(W\). In each sector the expression is an ordinary affine cut in its own original pair frame. This use of the split signs is valid at every depth by [AP-006.3 §1](../intrinsic-comparison/balanced-tests-and-all-physical-flags.md#1-binary-input) and the primitive product rule [AP-007.5c (1)–(2)](primitive-products-at-every-depth.md#1-statement).

Put \(C=X+Y\) generically. On \(R^c\) the terminal primitive object \(E=P+Z\) has quotient by \(W\) equal to \(xX\oplus yY\). On \(R\) it is
\[
                 \delta\mathbb A\ \oplus\ xC                          \tag{3}
\]
in the fixed integral basis \((\delta,x)\). This follows by eliminating \(y=\delta-x\), not by identifying \(X\) with \(Y\). In the raw integral image the second summand of (3) uses \(\Lambda X+\Lambda Y\), which need not be \(\Lambda C\). The conditional splitting leaves this distinction in place.

## 2. Why the global terminal is not covered by the split theorem

Choose \(t\) large enough that the marginal half-normal probability of exceeding \(t\) is less than \(1/2\). Then \(r(X),r(Y)<a/2\): in each respective frame a first positive term must exceed \(t\). Hence \(C\) is proper. There is also a positive actual subobject of \(X\) disjoint from \(Y\). On site \(1\) take the original \(d\)-magnitude band \(a_d>2t\). On site \(2\) take the intersection of the actual pulled-back low bands \(a_d<t\) and \(a_e<t\). Both low bands have rank greater than half of the same residual object, so this intersection has positive rank by modularity. The primitive product \(L\) of these two indicated subobjects satisfies \(L\subseteq X\), since \(2t-t=t\), and \(L\cap Y=0\), since the second positive term in \(Y\) is strictly less than \(t\). Swapping the two sites gives a nonzero \(L'\subseteq Y\) disjoint from \(X\). These comparisons use each elementary inequality in its own actual sign frame, not a simultaneous magnitude law.

Let \(J=E/W\) with the controller retained. For any nonzero actual residual subobject \(B\) define the coefficient fibre test
\[
                F_J(B)=\{v\in\mathbb Q^2:vB\subseteq J\}.              \tag{4}
\]
If \(J\) had a split presentation in two coefficient rows, \(F_J(B)\) would be the span of precisely those independent presentation columns whose labels contain \(B\). This follows by applying a rational scalar left inverse to the columns: a nonzero rational coefficient acts bijectively on the residual subobject. It is an inclusion test on actual subobjects, not a pointwise assignment of simultaneous Gaussian values.

On \(B=L\boxtimes R^c\) the fibre is \(\mathbb Qx\), and on \(B=L'\boxtimes R^c\) it is \(\mathbb Qy\). On \(B=\mathbb A\boxtimes R\) it is \(\mathbb Q\delta\): by (3), a component transverse to \(\delta\) would require a nonzero rational multiple of \(\mathbb A\) to lie in the proper \(C\). These are three distinct compulsory lines in dimension two. Thus \(J\) is nonsplit. The full terminal \(E\) cannot be split either. In any putative split presentation, the full residual coefficient fibre contains \(W\) and is spanned by the columns having full labels. By changing the basis among those full columns one can put \(W\) first. The quotient by \(W\) would then split, a contradiction.

There is nevertheless a **controller-conditional** use of the selected degree \(f^\circ\) of [AP-007.20c](an-absolute-product-degree-for-split-relations.md#1-formula-and-scope). Use its split value on each of \(R,R^c\) after removing the independent controller, and weight by the controller ranks. These restrictions are actual primitive constraints, and (3) makes the active cell nested. Split presentation independence holds separately on each retained cell. This conditional choice gives no AP-007.20c split presentation of the unsliced \(E\).

## 3. Absolute conditional values and exact raw losses

In the orthonormal reference metric **of the stated \(d,e\) coefficient chart**, \(W,x,y\) are orthogonal, and \(\|\delta\|^2=2\). On \(R^c\) both the predecessor and terminal have coordinate labels, so the selected quotient value is zero. On \(R\) the predecessor is \(W+\delta\mathbb A\), and the terminal is (3) together with \(W\). By AP-007.20c's exact nested formula, the difference of the two absolute split values is
\[
                         -\tfrac12 r(C)\log2.                         \tag{5}
\]
Here and below the quotient value means the difference of the two selected absolute values on the primitive pair, not a new selected one-row origin for the quotient.

In the canonical symmetric physical metric \(Q\otimes Q\), \(Q=(1/\sqrt3)\left(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\right)\) in the original \((U_1(0),U_2(0))\) axes, use its **transport** to the \(d,e\) axes. The off-diagonal entry then has the opposite sign. The quotient metric after removing the full \(W\) has matrix
\[
                 M=\begin{pmatrix}4/5&-1/5\\-1/5&4/5\end{pmatrix}
                          \quad\text{in }(x,y).                       \tag{6}
\]
This is the Schur complement of the \(dd,ee\) block. One can perform the elimination on the split objects by the fixed rational shear into the full \(W\). Its signed index is zero: after clearing denominators the projection to the unchanged complementary labels and the kernel on \(W\) account for exactly the scalar denominator index. In the active cell \(\|\delta\|_M^2=6/5\), and the squared quotient norm of \(x\) modulo \(\delta\) is \(\det M/(6/5)=1/2\). Thus the active selected value is again (5), now in the **one common physical metric**, not in a separate orthogonal normalization for the active cell. On the passive cell, \( (3/5)I\preceq M\preceq I\) gives the bound between \(\tfrac12(r(X)+r(Y))\log(3/5)\) and zero for its selected quotient value. No joint absolute height for the unsplit terminal has been used.

The primitive quotient has rank
\[
                  \rho=(1-\theta)(r(X)+r(Y))+\theta r(C).
\]
Its unscaled raw defect at depth \(h\) is exactly \(\theta\) times the defect of \(\Lambda X+\Lambda Y\) in \(\Lambda C\) at that depth. Indeed the passive axes give a primitive image, and in the active quotient \(y=-x\). The same actual preimage directions give this sum with its raw witnesses; it is not replaced by a fresh finite-depth solution. If the current input is multiplied by a nonzero integer \(b\), write \(v=v_p(b)\). Its raw capped loss in this primitive quotient is
\[
           e_{p,h}(b)=\rho\min(h,v)+e_{p,(h-v)_+}(1),\qquad e_{p,0}=0.
 \tag{7}
\]
This follows from the actual multiplication window in the primitive quotient, as in AP-007.25r. It does not assert that the background unscaled defect vanishes.

### A nonproduct retained part where the map comparison is exact

Use the original \(d\)-magnitude bands \(H_d=\{a_d\ge t/2\}\) and \(L_d=\{a_d<t/2\}\) in each actual common residual. Retain the primitive lifts of
\[
 X'=X\cap(H_d^{(1)}\boxtimes L_d^{(2)}),\qquad
 Y'=Y\cap(L_d^{(1)}\boxtimes H_d^{(2)}).                                 \tag{8}
\]
One retains the primitive lift of the generic constrained subobject in (8), not a newly solved intersection after reduction. These are parts of the true affine cut (1). The two primitive cells are disjoint, so \(X'+Y'\) is a primitive direct sum under the two inclusions, including at the finite levels. By physical interchange of the two equal blocks the common rank \(u=r(X')=r(Y')\) is the same.

For sufficiently large \(t\), the retained \(X'\) is positive and is **not** a product of two residual conditions. Choose fixed \(0<b_0<b_1<b_2\) such that each of the marginal \(e\)-bands \(a_e\le b_0\) and \(b_1\le a_e\le b_2\) has positive mass. With \(t\) large, both masses exceed the mass of \(H_d\), so each band meets \(L_d\) positively by modularity on the actual residual. On site \(1\) the \(d\)-bands \(t+b_0<a_d<t+b_1\) and \(a_d>t+b_2\) both have positive rank in \(H_d\). The first with the low second band is admitted; the second with the high second band is admitted; the first with the high second band is excluded. A product containing the two admitted boxes would contain the missing cross, by the primitive product rank rule. This proves nonproductness on the actual two-site chart without a joint radial assumption. It also supplies the positive and separated fibre witnesses from §2 for the trimmed version, with \(X'+Y'\) proper since it lies in two of the four radial cells.

Keep the controller and these four actual radial cells as part of the comparison. In each cell there is at most one retained current label. After the \(W\) quotient, the next map is either the inclusion of that label or its scalar-coordinate projection off \(\delta\). Its one-row label persists on the image and the kernel is zero in both cases. This is precisely the multiset-preserving map case of [AP-007.20c §5](an-absolute-product-degree-for-split-relations.md#5-maps-and-other-origins), applied **inside each marked cell**. Refining a cell in a way that retains the same label and map preserves the calculation by rank additivity.

The actual trimmed prime-depth loss for a coefficient \(b\) is now exactly
\[
                          2u\min(h,v_p(b))                            \tag{9}
\]
at every prime and depth, since the background sum is pure also on the active controller. For \(b=14\) this gives \(2u\) at both \(2\) and \(7\), and zero at other primes, at every positive depth. In the common metric (6), the selected conditional grade value is
\[
               (1-\theta)u\log(4/5)-\theta u\log2 .                    \tag{10}
\]
On a passive radial cell the norm squared of the one admitted axis is \(4/5\); on an active radial cell it is \(1/2\) after the primitive quotient, giving these two terms. The source of this **post-\(W\) map** has selected conditional value \(u\log(4/5)\) with the induced metric (6). Thus its collective log Jacobian, with the same actual \(b\)-scaled raw index, is exactly
\[
                   2u\log|b|+\theta u\log(5/8).                        \tag{11}
\]
This is the conditional value with the source metric *after* removing \(W\), not the value obtained by measuring the source in the unprojected four-coefficient metric. The latter would also include the first projection's contribution \(u\log(3/5)\). Equations (9)–(11) certify the same actual retained labels and raw primitive quotient; the controller and radial separations do not give a new AP-007.20c degree on the unsplit terminal.

## 4. A unit-entry two-site obstruction to full one-row zero origins

There is a separate necessary map condition on any proposed extension of this selected normalization. It already fails on primitive pieces clipped from two **original true affine sums**, using no scalar amplification in the preliminary coefficient map.

For this calculation on both sites take the original \(e_0=U_1(0),e_1=U_2(0)\) axes, with \(U_3(0)=e_0+e_1\). In the residual chart on a site let \(A_1(s),A_3(s)\) be the actual positive original level-\(s\) cuts pulled back under the zero graphs. Choose \(s=\sigma/4\), where \(\sigma^2=2\log2\). Their intersection \(D_j\) is positive: both have rank \(Q(1/4)=1-\Phi(1/4)>2/5\) while the entire one-site residual has rank \(1/2\). This normal tail bound follows by \(\phi(x)\le 1/\sqrt{2\pi}<2/5\). No equality of the cuts is used. On two distinct sites take the actual primitive common product \(D=D_1\boxtimes D_2\), of rank \(d_0>0\). The pieces
\[
        e_{00}D,\qquad
        (e_0+e_1)\otimes(e_0+e_1)\,D
\]
are primitive parts of the two original true affine cuts \(S_i^{(1)}+S_i^{(2)}\ge2s\) for \(i=1,3\): each local transported high cut lies above \(s\) on the appropriate original axis.

In the **actual** four-coordinate chart of [AP-007.20d §2](rational-projective-heights-inside-one-row.md#2-a-full-family-of-scalar-tests), apply the fixed named scalar matrix
\[
 \pi(e_{00})=e_{00},\qquad
 \pi(e_{01})=\pi(e_{10})=\pi(e_{11})=e_{01}.
\]
It is a literal integral coefficient map in that chart, so inside the original one physical row it is given by the zero-graph witness maps, the indicated three-term addition, and the return chart; its primitive kernel consists of the two coefficient differences \(e_{01}-e_{10},e_{01}-e_{11}\). In particular no entry \(3\) was supplied as a row scaling. The original two clipped pieces have images \(aD\) and \((a+3b)D\), where \(a=e_{00}\), \(b=e_{01}\). Each coefficient vector extends to a unimodular basis and \(D\) has a primitive compatible lift. Thus both images are primitive in the same original one-row object; the primitiveness also follows by applying the chart inverse and the unit-coordinate witness. The primitive sum is \(aD\oplus bD\). The **raw** addition has the two-coordinate block
\(\left(\begin{smallmatrix}1&1\\0&3\end{smallmatrix}\right)\)
on \(D\). Its exact finite-place charge is \(d_0\log3\), with capped length \(d_0\) at \(3\) for every \(h\ge1\) and zero at the other primes.

If one requires the AP-007.20c one-row zero origins to satisfy the **full AP-006.5 (5) map inequality** on these actual objects, apply that inequality to their ordinary scalar addition \([1\ 1]\) at the unit metrics on the original rows. The preliminary coefficient map \(\pi\) is not the map whose real norm is being tested. The input height is zero by additivity of the two assumed one-row origins, the output primitive sum is also one row and of height zero, and the kernel is zero. The top \(2d_0\) fractional singular-value contribution of addition is \(2d_0\log\sqrt2=d_0\log2\). Thus this requirement would give \(d_0\log3\le d_0\log2\), a strict failure by \(d_0\log(3/2)\). This tests admissibility of the one-row origins for additional maps; it is **not** a contradiction to AP-007.20c, which makes the map claim only if the multiset of one-row labels is preserved. Here two positive labels become one.

## 5. Exact controls and scope

The unit-entry collapse gives Smith factors \(1,3\) directly. Exact Gram calculations give (6), its primitive quotient norm \(1/2\), and the ratio \(5/8\) in (11). The positive comparison does not imply a pure untrimmed sum. As a finite original-word check, make the two effective sites from triples of the original planes with weights \((3,2,2)\) and \((4,3,2)\). In the zero pair chart their positive magnitude lists are \((7,1,3,3)\) and \((9,1,3,5)\); in both cases the remaining native zero graph matrix in the complementary sign word bases is
\[
       F=\begin{pmatrix}2&1&1&1\\-1&0&-1&-1\\-1&-1&0&-1\\-1&-1&-1&0\end{pmatrix}.
\]
For true summed cutoff \(2\), generate \(X\) by \(f_i\otimes F^{-1}f_j\) when the first magnitude minus the second is at least \(2\), and \(Y\) by \(F^{-1}f_i\otimes f_j\) under the reverse inequality. The respective ranks are \(5,8\), the sum has rank \(12\), and the raw sum has Smith factors \(1^{11},4\). Thus the active untrimmed controller can genuinely retain extra dyadic depth in an original finite plane-word example. This exact integer test and 109 mixed finite chart controls check the proof algebra; the case of continuous original scores uses the actual primitive bands and one-frame laws above, not a replacement by the finite example.

The positive result is conditional on the specified marked separation, and the arithmetic concerns the same predecessor quotient and raw witnesses throughout. It neither aligns the original magnitudes globally nor supplies the missing unrestricted absolute degree. The obstruction identifies a necessary change to the selected one-row origins or to the proposed map class, rather than a failure of the original split theorem.


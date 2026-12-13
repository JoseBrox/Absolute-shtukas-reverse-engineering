# CP-S12-P/O — Phase and multiplicative transition audit

Assignment S-009; base CP087, e05592a7a6fb3b4920572abd3effc5baac9a22b9. This note refines the actual fixed-geometric-precision monic overlap of [CP087-O](multiplicative-overlap-transitions.md), and connects its residual extension to the character calculation of [CP087-P](derived-root-phase.md). Credits: Main for CP087-P/O, C for AP200–202, E for RA208–210, A for A268–270, Support S11 for the earlier invariant-order audit. The arguments below are ordinary algebra and explicit derived-module comparisons. They do not identify a syntomic higher map or prove that either original prescribed marked homotopy factors through these models.

## S12.1. Audit and a phase normalization

For a character $\mu_m\to\mu_l$, $x_l\mapsto x_m^b$, the condition is $m\mid lb$. In the two-term identity cotangent complexes, with conormal in degree 1 and differential in degree 0, the map is $(lb/m,b)$: indeed $m(lb/m)=lb$. Replacing $b$ by $b+m$ changes this map by the chain homotopy with coefficient 1. This verifies CP087-P on its stated scope, including the case $l\mid m$ with $b=(m/l)a$. In derived reduction modulo $l$ the conormal component $a$ distinguishes those character classes even when ordinary coherent evaluation forgets them. The power-five endomorphism of a fixed root group induces $(5,5)$ on its identity cotangent; this calculation is NOT a computation of the divided Frobenius of the original filtered coefficient. It must not be used to divide a genuine prismatic map by 5 without establishing its domain and filtration.

AP202's closed-point phase loss and A268's group-scheme realization are compatible: the former forgets gauge morphisms, whereas the latter retains an ordinary Hopf algebra. The affine translation on the fixed splitting cover and the moving splitting convention of AP200, RA208 and A269 are restrictions of the full root-times-deck action, not interchangeable after forgetting the deck. CP087-P does not assert such an interchange. Its linearized group bar computation concerns the additive identity-cotangent diagram (the normalized complex is concentrated in group degree one), not all nonlinear bar chains.

CP087-O's periodic DG model and strict transition, the coefficient-ring-linear nullhomotopy on its high blocks, and the residual Ext witness are correct. The distinction between that homotopy and a homotopy linear over the degree-zero cyclic algebra is essential (§S12.5 below).

## S12.2. A bounded multiplicative quotient, not a multiplicative splitting

Use the actual notation of CP087-O at fixed geometric precision $M=5^n$: the normalized coefficient algebra $D$ includes $V$ with $V^M=a_{\rm row}$ a unit, $r^M=5$, $Z=r^vV$ a nonzerodivisor, $v=d_i\ell>0$. Retain the original $W$ extension and any unit-root splitting extension by the stated monic flat base changes. Write $h=g_1\ge2$, $m=g_2=kh$, $k=5^s>1$, $L_1=M/h$, $L_2=M/m$. Thus the strict transition goes from the coarser output $L_2$ to the finer output $L_1=kL_2$. Put

$$A_g=D[T]/(T^g-1),\quad I_g=\ker(\operatorname{aug}),\quad N_g=\sum_{i=0}^{g-1}T^i.$$

The DG algebra $K_g$ has terms $A_g\gamma_j$ in degree $2j$ and $A_ge\gamma_j$ in degree $2j+1$, with $\gamma_0=1$, $e^2=0$, divided-power multiplication on the $\gamma_j$, and differential

$$de=Z(1-T),\qquad d\gamma_j=Z^{g-1}N_ge\gamma_{j-1}.$$

We use homological grading. These are precisely the models in CP087-O. The transition $F:K_m\to K_h$ is $T\mapsto T$, $e\mapsto e$, $\gamma_j\mapsto c^j\gamma_j$, where $c=kZ^{m-h}$.

Define the high ideal $\mathscr T_g$ to be $I_g\gamma_1$ in degree 2, all terms in degrees at least 3, and zero below. It is a differential graded ideal: $N_g I_g=0$, and $d(A_ge\gamma_1)=ZI_g\gamma_1$; the differential of every higher term has degree at least 3. Multiplication by degree zero preserves $I_g$ and multiplication by any positive degree increases degree. The same ideal respects the divided-power operations in this explicit model (nontrivial higher powers of degree-two elements already have degree at least 4). Thus

$$Q_g=K_g/\mathscr T_g=(A_g,\ A_ge,\ D\gamma_1)_{0,1,2}$$

is an actual bounded DG algebra with free terms over $D$, not merely a list of homology groups. The action of $A_g$ on its degree-two term factors through augmentation. All products of two positive-degree terms are zero, and the differential is the displayed one above, restricted to these terms. The low free subcomplex in CP087-O projects isomorphically to $Q_g$ as a complex; its inclusion back into $K_g$ is not being asserted multiplicative. Over $D$, $H_0,H_1$ agree with those of $K_g$ and $H_j(Q_g)=0$ for $j\ge2$ by regularity of $Z$. The same equations, including the differential, hold on derived reduction by $5^P$ because its terms are free. The reduced $H_2$ need not vanish.

The actual $F$ preserves the high ideals and induces a unital DG algebra map $Q_m\to Q_h$. This supplies a strictly multiplicative model of the **low quotient comparison**, preserving the extension below. It does not assert that the full comparison factors through this quotient as a DG algebra map to $K_h$.

There is an exact distinction. Set $w=MP$, $C=Ms+v(m-h)$, so $c$ is a unit times $r^C$. Over $D$ every $F(e\gamma_j)$ is nonzero. Over $D_P=D/5^P$, put $J=\lceil w/C\rceil$. Then $F$ vanishes in degrees at least $2J$, and $F(e\gamma_{J-1})\ne0$. Indeed $r$ is regular on the monic coefficient algebra and $r^M=5$; the divisibilities and nondivisibilities survive its free monic extensions. The literal reduced DG map factors through the quotient by degrees $\ge2J$ together with their differentials in degree $2J-1$. This is a differential ideal by nonnegative grading and the derivation law. Its retained maximal degree $2J-1$ is sharp for any strict factorization of the literal graded map through a bounded graded object. This particular quotient constructed after reduction need not be free over $D_P$ or be obtained by derived reduction of a quotient over $D$. In particular the literal reduced $F$ factors through the free low quotient $Q_m\otimes D_P$ to $K_h\otimes D_P$ if and only if $c=0$ in $D_P$: necessity follows already from $e\gamma_1$, sufficiency by the definition of the high ideal. Over $D$ it cannot do so. These are strict model statements, not obstructions to all homotopy-equivalent algebra models or all maps in a derived category of algebras.

## S12.3. Complete low arrow, primitive extension, and exact cone

In $A_g$ set $P_j=1-T^j$, $S_j=\sum_{i=0}^{j-1}T^i$, for $1\le j<g$. Set $P_0=S_0=0$. The $P_j$ are a basis of $I_g$; $S_j$ form a triangular basis of a complement $J_g$ to $DN_g$ in $A_g$, and $(1-T)S_j=P_j$. Consequently $Q_g$ splits as a complex into a free $D$ in degree 0, $g-1$ blocks

$$ E_Z=[D\xrightarrow{Z}D]_{1,0},$$

and one block $O_g=[D\xrightarrow{Z^{g-1}}D]_{2,1}$ in the basis $\gamma_1,N_ge$.

For $j=th+r$, $0\le r<h$, the exact arrow in these bases sends

$$P_j\mapsto P_r,\quad S_je\mapsto S_re+tN_he,\quad
N_me\mapsto kN_he,\quad \gamma_1\mapsto c\gamma_1.$$

This describes *all* off-diagonal entries before any basis change. It also composes correctly: for an intermediate divisor $u$ with $h\mid u\mid m$,

$$\lfloor j/h\rfloor=(u/h)\lfloor j/u\rfloor+\lfloor(j\bmod u)/h\rfloor.$$

To normalize the arrow, for $j\ge h$ subtract the source pair indexed by $r$. Its degree-zero component now maps to zero; its upper component maps to $tN_he$. Keep the pair indexed by $j=h$ (coefficient 1), and subtract $t$ copies of this pair from every remaining such pair. These triangular operations, together with the identity maps for $j<h$, give the full normal form of $Q_m\to Q_h$ as an arrow of $D$-complexes:

- the identity on the free degree-zero summand and on $h-1$ copies of $E_Z$;
- $m-h-1$ copies of $E_Z\to0$;
- exactly one coupled arrow $E_Z\oplus O_m\to O_h$, with degree-one row $(1,k)$ and degree-two coefficient $c$.

In particular the primitive extension is a single *necessary* component, not a separate obstruction for each of the $m-h$ kernel pairs. The identity on the free part and the identity blocks contribute contractible cones.

For the coupled cone, with the homological convention $d(y,x)=(dy+Fx,-dx)$, the remaining consecutive differential matrices are

$$
d_3=(c,0,-Z^{m-1})^{\mathsf t},\qquad
d_2=\begin{pmatrix}Z^{h-1}&1&k\\0&-Z&0\end{pmatrix}.
$$

The unit pivot removes a contractible block. The reduced differentials are the row $(Z^h,kZ)$ and the column $(c,-Z^{m-1})^{\mathsf t}$. Let $\rho$ be either $k$ or $Z^{h-1}$, whichever generates $(k,Z^{h-1})$. This is possible in the actual algebra because they are monomials in $r$ times units. Put

$$t=\min(Ms,v(h-1)).$$

Then $\rho$ is a unit times $r^t$. Factoring the row by $Z\rho$ leaves a primitive row with a unit entry and kernel generated by $(k/\rho,-Z^{h-1}/\rho)^{\mathsf t}$. The column is exactly this generator times $\rho Z^{m-h}$. This proves a free two-term-block decomposition, and the exact low cone homology is

$$
H_1=D/(Z\rho)\oplus(D/Z)^{m-h-1},\qquad
H_2=D/(\rho Z^{m-h}),\qquad H_i=0\quad(i\notin\{1,2\}).
$$

All basis changes preserve the genuine grading, since $T,Z,k,\rho$ and their indicated ratios have degree zero. This is the low quotient cone, **not** the whole cone of $K_m\to K_h$: the latter retains the high summands from both source and target after CP087-O's coefficient-linear homotopy. The two low homological lengths per coefficient rank over the root DVR are both $v(m-h)+t$ in $r$-units. The extension merges depths $v,t$ into one depth $v+t$, rather than two independent cyclic pieces.

For derived reduction by $5^P$, set

$$x=\min(MP,v+t)+(m-h-1)\min(MP,v),\qquad
y=\min(MP,t+v(m-h)).$$

The exact lengths in degrees $1,2,3$ are $x,x+y,y$ per coefficient rank over the root DVR, with zero elsewhere. Multiply by the actual free rank of $D$ over that DVR (including monic $W$ and splitting-root ranks as appropriate). In units normalized to $5$, divide these lengths by $M$. The degree-three contribution is mandatory. These formulas follow by reducing each free two-term block, which has kernel and cokernel of equal truncated length. The change in truncated length of the degree-one merged pair versus two separate factors is
$\min(MP,v)+\min(MP,t)-\min(MP,v+t)\ge0$ (separate minus merged).

Taking grade zero remains exact on the explicitly graded blocks. For the unsplit invariant monomial basis indexed by $j=0,\ldots,M-1$, multiplication by an invariant $5^\ell Z^a$ has exponents $\ell+\lfloor(([vj]_M)+va)/M\rfloor$ with respect to the permuted target basis; the sum of their truncations at $P$ is $\min(MP,M\ell+va)$. Indeed the residue multiset is uniform on the multiples of $\gcd(v,M)$, and $va$ is divisible by this gcd. For the moving split lift the same argument includes the splitting grades; their residues give the full normalized upstairs average (as in A269 and S11). Keep the full deck invariance when descending. This computes the actual degree-zero low cone, without identifying it with a higher gauge cone. The case $h=1$ has no nontrivial target norm extension: after contracting $Q_1\simeq D$ the positive cone homology is $(D/Z)^{m-1}$ in degree 1 and $D/Z^{m-1}$ in degree 2, with the same two-term reduction convention.

## S12.4. The actual finer Tate phase determines the residual extension

On the coarse overlap $K_m$ there are two copies of the *finer* reduced root point of AP197/A269,

$$\eta_{L_1}(V)=V^{4h}/T_{i,L_1}^{2\ell},\qquad
\eta_{L_1}(V')=(VT)^{4h}/T_{i,L_1}^{2\ell}.$$

The original splitting parameters are the same in these two copies. Their ratio is $U^4$, where $U=T^h$ and $U^k=1$ in $A_m$. It becomes 1 in $A_h$. The actual relative phase character factors through $\mu_m\to\mu_k\to\mu_{L_1}$, where the first map raises to the $h$th power and the second is inclusion ($k\mid L_1$).

More generally for any integer $a$, $1-U^a$ in $I_m/ZI_m\subset H_0(Q_m)$ has a canonical lift from $E_Z$: its degree-zero entry is $1-T^{ha}$ and its degree-one entry is $S_{ha}e$, with the geometric sum interpreted as a signed Laurent sum for negative exponents. The identity $(1-T)S_{ha}=1-T^{ha}$ proves the chain equation. Under $F$, the lower entry is zero and the upper entry is $aN_he$. Replacing $a$ by $a+k$ adds $N_m$ to the lift and adds $k$ times the upper generator in the target. For every lift of the same specified $H_0$ element over $D$, the residual extension is therefore

$$a\pmod{(Z,k)}.$$

Indeed after making the lower entry equal by a chain homotopy, the difference of the upper entries is a cycle, hence a multiple of $N_me$ by regularity of $Z$. Its image has norm coefficient divisible by $k$. Homotopies on the odd target block change the coefficient by an element of $(Z,Z^{h-1})=(Z)$. This also explains CP087-O's lift independence without a chosen kernel basis.

The intermediate character $\mu_m\to\mu_k,\ T\mapsto U^a$ has identity conormal coefficient $a$ and differential $ha$ by S12.1. The residual Ext is exactly its conormal coefficient reduced in $D/(Z,k)$. The full character into $\mu_{L_1}$ instead has conormal coefficient $L_2 a$ and differential $ha$. The intermediate phase is indispensable: projecting only the full conormal coefficient can lose the extension (e.g. $v=1$ and $L_2$ divisible by 5). This is an explicit bridge on the actual monic overlap and actual phase **coordinate**; it does not identify that lift with a prescribed syntomic nullhomotopy.

For the finer weight-four section modulo at least two bottom factors, the first-bottom difference is $4(2\ell)^3$ times the difference of the two additive Tate points. Thus its unit-coordinate ratio is $U^{16(2\ell)^3}$. Reduction of the top representative modulo $L_1$ does not change this character modulo $k$. If $5\nmid\ell$, the coefficient is a unit and the residual Ext is nonzero. The raw point ratio has coefficient 4, also a unit. With $a\ne0$, the additive order of the residual class is

$$5^{\max(0,\lceil\min(v,Ms)/M\rceil-v_5(a))}.$$

Here and below $r$ is regular and the quotient by a positive power of $r$ is nonzero on the actual finite free root algebra.

**Finite lift distinction.** The canonical lift itself survives derived reduction by $5^P$, and its projected odd-block coefficient class is $a$ in $D_P/(Z)$. If, instead, we allow arbitrary new lifts in the reduced low free models inducing the same $H_0$ element, there is an extra source of changes. Adjust the lower entry by a homotopy to the literal $1-U^a$. The difference of the upper entries lies in

$$D_P N_me\oplus \operatorname{Ann}_{D_P}(Z)J_me.$$

The first part maps to $k$ times the norm generator. The second has norm coefficient in $\operatorname{Ann}(Z)$, and every such coefficient occurs because $S_h$ belongs to $J_m$ and maps to $N_h$. Homotopy of the projected map $E_Z\otimes D_P\to O_h\otimes D_P$ changes its coefficient precisely by $(Z)$. Consequently the exact residual for arbitrary new lifts **on these low models** lies in

$$D_P/(Z,k,\operatorname{Ann}_{D_P}Z).$$

For $v<MP$ this is $D/(r^{\min(v,Ms,MP-v)})$; for $v\ge MP$ it is zero. At such a completely killed $Z$, one may cancel the residual by a new reduced upper lift, although the original canonical lifted arrow can be nonzero. This does not contradict CP087-O's claim about persistence of the specified witness after reduction. Nor does it assert that these arbitrary reduced lifts are the actual allowable changes of either prescribed cup homotopy.

## S12.5. Exact stricter high-tail homotopy obstruction

CP087-O's nullhomotopy uses the coefficient ring $D$ and its additive decomposition of the cyclic algebra. Suppose we require the homotopy to commute with the action of the *actual* degree-zero algebra $A_m$ (acting on the target through $A_m\to A_h$). This requirement is stronger than preserving the root grading, since $T$ has grade zero. For $R=D$ or $D_P$, the restriction of $F$ to $\mathscr T_m$ is nullhomotopic by $A_m(R)$-linear chain maps into $K_h(R)$ **if and only if**

$$c\in h Z^{h-1}R+ Z\,\operatorname{Ann}_R(k). \tag{S12.5}$$

Proof: put $\alpha=1-T$ and use $I_m=A_m\alpha$ with annihilator $RN_m$ (equivalently the ideal $(N_m)$). A degree-two homotopy entry sends $\alpha\gamma_1$ to $ue\gamma_1$ for $u\in A_h(R)$; it is well-defined precisely when $kN_hu=0$, or $k\operatorname{aug}(u)=0$. Write the degree-three homotopy entry on $e\gamma_1$ as $d\gamma_2$, $d_0=\operatorname{aug}(d)$. The homotopy equation in degree three is

$$Zu+Z^{h-1}d_0N_h=c\cdot 1.$$

Augmenting gives the necessary criterion with $\eta=\operatorname{aug}(u)\in\operatorname{Ann}(k)$. The degree-two equation follows by multiplication by $\alpha$.

Conversely choose $\eta,d_0$ witnessing $c=Z\eta+hZ^{h-1}d_0$. Since $c/Z=kZ^{m-h-1}$ is an actual scalar even before reduction, choose $u=(c/Z)1-Z^{h-2}d_0N_h$ and add $(\eta-\operatorname{aug}(u))1$. This correction is killed by $Z$, and now $k\operatorname{aug}(u)=0$. This gives the two lower homotopy equations. Because $\operatorname{aug}(cu)=0$, choose $a_2\in A_h(R)$ with $(1-T)a_2=cu$ (the augmentation ideal is generated by $1-T$). Extend the homotopy by sending

$$
\gamma_j\mapsto c^{j-2}a_2e\gamma_j\quad(j\ge2),\qquad
e\gamma_j\mapsto c^{j-1}d_0\gamma_{j+1}\quad(j\ge1)
$$

on the free higher terms. The even and odd equations follow from $kZ^{m-1}=cZ^{h-1}$ and $Zu+Z^{h-1}d_0N_h=c$. This proves sufficiency without division by a nonunit.

Over $D$ the criterion becomes $C\ge M\log_5 h+v(h-1)$. Over $D_P$ it becomes

$$C\ \ge\ \min(MP,\ M\log_5 h+v(h-1),\ v+\max(MP-Ms,0)).$$

This follows since all three generators in the ideal calculation have the indicated monomial depths, and the actual monic coefficient rings remain free over the root DVR.

A depth-one original row ($d_i=\ell=1$) already gives a counterexample at the required finer output: take $M=3125$, $h=25$, $m=125$, $k=5$, so $L_1=125$, $L_2=25$, $P=3$, $v=1$. Then $C=3225$, whereas the reduced criterion requires $C\ge6251$. Equivalently multiplying the necessary scalar equation by $k$ gives a nonzero left side of $r$-depth 6350 but zero right side (depth at least 9399, reduced modulo $r^{9375}$). The ordinary coefficient-linear homotopy exists, yet this strict cyclic-algebra-linear one does not. This obstructs one specific promotion of the low comparison to a structure-preserving homotopy. It does NOT prove nonvanishing in the derived category of $A_m$-modules: the high ideal is not supplied with a projective resolution over $A_m$ in this argument. Still less does it prove nonexistence of all possible algebra or gauge factorizations.

## Scope of the proposed bridge

The low quotient is multiplicative, its strict transition has a fully computed cone, and the actual finer Tate phase gives a canonical residual extension. A successful construction of the original higher comparison must either identify the marked filtered maps on an appropriate low/derived algebra realization (and retain this phase and its allowable-change data), or retain the high transition and justify a different truncation. No actual original higher supported operation, independent degree inequality, Frobenius/marked compatibility, or Lean proof replay is claimed here.

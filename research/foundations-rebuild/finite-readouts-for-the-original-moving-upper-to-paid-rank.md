# Finite readouts for the original moving upper-to-paid rank

**AP27AM.** The [canonical left conductor](canonical-left-conductor-from-one-original-mod-three-projection.md) on the [nonfactorized prime aperture](ordinary-clocks-on-a-nonfactorized-prime-aperture.md) leaves one projected mod-three rank on the [original AP20d physical row](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths). We bound the error when that rank is read at a finite dilation of the **same signed spectral table**. At each phase the certificate needs one mixed spectral value; the remaining terms are explicit Gaussian integrals. The estimate concerns the last dilation in the construction. It neither evaluates the mixed value from finite words nor determines the limiting tangent of the rank.

## 1. The original test and its finite readout

Use the original signed paths \(S_1,S_2,S_3\) in standard normal units, with the original pairwise integral opposition. Write
\[
 P_t=\{S_1\ge-t\},\qquad Q_t=\{S_2\ge t\},\qquad R_t=\{S_3\ge t\}.
\]
Fix \(A>V>0\), \(s,x\ge0\), and set \(E=P_A\cap Q_{A-s}\), \(K=P_{V-x}+R_V\). The rank of interest is
\[
 \gamma_{A,V}(s,x)=w_{3,1}\big((E+K)/K\big).
\]
Here the cuts are the original ordinary names read at depth one, the intersection in the source is the true primitive S1/S2 band, and lengths are normalized to one physical row. In particular \(\gamma\) is the rank of the **image** of that band, not the difference of the projected ranks of two prefixes.

Fix a single signed upstream score construction and its origin \(O\), as in [AP-006.14d §§2–3](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#2-two-point-rigidity-and-the-common-raise). For \(h\ge1\) and \(L>0\) read a cut \(Y\ge t\) in the fixed module \(O/3^hO\) by
\[
 U^L(Y,t)=
 \big((L_{LY}(-Lt)\cap O)+3^hO\big)/3^hO .
\]
Write \(w^L\) for the normalized length of an \(L\)-template in this same module; the superscript does not change the valuation or origin. The scalar height in the original path is
\[
 f_{L,h}(a;t)=\max\{-h,\min\{0,L(a-t)\}\}.
\]
Indeed truncation by the two translates of the unit computes the corresponding scalar min and max. The same-path order in [AP-007.11e §3, after (5)](scalar-disintegration-from-residue-ranks.md#3-cutting-an-arbitrary-presentation-by-one-event), and the elementary-pair calculation of [AP-006.14a (3)–(5)](../intrinsic-comparison/cube-rigidity-for-the-local-volumes.md#1-statement) give the order of these clips, not just their separate lengths. For \(L'\ge L\), the common-path meet has the same length as the \(L'\) clip, since \(f_{L',h}\le f_{L,h}\). Thus the \(L'\) clip is contained in the \(L\) clip modulo length zero in the fixed readout. All containments below may be read in this faithful length quotient. No common scalar representation of three paths is used.

For comparison, the finite length of one cut is \(h+\mathbb E f_{L,h}(Y;t)\). Its excess over the ordinary step is exactly
\[
 e_h(L,t)=\int_0^{h/L}(h-Lu)\phi(t-u)\,du
 \le \frac{h^2\phi(0)}{2L},
\]
where \(\phi,\Phi\) are the standard normal density and distribution. The finite directed difference for \(L'\ge L\) is \(e_h(L,t)-e_h(L',t)\). This is a one-name error. Bounding the error of the image of four names just by contraction would charge all four such errors. The quotient below has a tighter signed estimate.

## 2. Compare the two dilations before taking the limit

Let \(E_L\) and \(K_L\) be the same intersection and sum of the four finite readouts, in order \(P_A,Q_{A-s},P_{V-x},R_V\). On the original S1/S2 pair, \(E_L\) is the pointwise minimum, with old interval \([-A,-A+s]\) in the \(S_1\) coordinate. On the original S1/S3 pair, \(K_L\) is the pointwise maximum, with old gap \((-V,-V+x)\) in that coordinate. The extra lengths of the two finite objects over their ordinary limits are respectively
\[
\begin{aligned}
 e_{E,h}(L;A,s)
   &=\int_0^{h/L}(h-Lu)
        [\phi(-A-u)+\phi(-A+s+u)]\,du,\\
 B_{K,h}(L;V,x)
   &=\int_0^x(h-L\min(y,x-y))_+\phi(-V+y)\,dy .
\end{aligned}
\tag{1}
\]
In the first case there are two soft tails, one outside each end. In the second, only the old gap contributes, and the two tails inside it take their maximum when they overlap. Each error is at most \(h^2\phi(0)/L\). The formulas include \(s=0\) and \(x=0\); at \(x=0\) the denominator is already full.

First compare \(L\) and \(L'\ge L\) in the fixed upstream module. We have \(E_{L'}\subseteq E_L\) and \(K_{L'}\subseteq K_L\), with directed length changes
\[
 \Delta_E=e_{E,h}(L)-e_{E,h}(L'),\qquad
 \Delta_K=B_{K,h}(L)-B_{K,h}(L').
\]
The cross-frame sum changes by a length between \(0\) and \(\Delta_E+\Delta_K\). For the upper bound, the sum of the two individual quotients surjects onto the quotient of the sums. This is the only cross-frame comparison in the proof. In particular it uses neither commuting projectors nor a new scalar law for this sum.

Writing \(\gamma_{L,h}=w^L(E_L+K_L)-w^L(K_L)\), subtract the exact denominator change to get
\[
              -\Delta_K\le\gamma_{L,h}-\gamma_{L',h}\le\Delta_E.
\]
Only now let \(L'\to\infty\), using the fixed-formula convergence of [AP-006.14d §4, (3)–(5)](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#4-every-formula-has-an-ordinary-limit). No limiting primitive module is embedded into a finite test module in this step. At \(h=1\) the result is
\[
 \boxed{\quad \gamma_{L,1}-e_{E,1}(L)\le
        \gamma_{A,V}(s,x)\le\gamma_{L,1}+B_{K,1}(L).\quad}
 \tag{2}
\]
The finite denominator error is exactly \(B_{K,h}\). The mixed top join error lies in \([0,e_{E,h}+B_{K,h}]\); it need not vanish. At larger depth the same argument controls the indicated **length difference**, not \(h\) times a rank unless purity is known independently.

## 3. One mixed signed value per phase

On the four original readouts use the two-row matrix
\[
 B=\begin{pmatrix}1&-1&0&0\\1&0&1&1\end{pmatrix}.
\]
The horizontal projection is already full at every finite readout: the opposite upper cuts cover because \(s\ge0\). Its vertical kernel is exactly \(E_L+K_L\), by the first-row equation \(u_1=u_2\). The same formula holds in the ordinary limit. It does not result from commuting a fresh modular kernel with reduction.

The single mixed volume to be read is the signed \(f_3\) of the valid fixed matrix
\[
 \mathcal C=\begin{pmatrix}I_4&I_4&0\\B&0&I_2\end{pmatrix}
\]
with its first four columns carrying scores \(LX_i\) and shifts \(-Lt_i\), where
\[
 X=(S_1,S_2,S_1,S_3),\qquad t=(-A,A-s,-V+x,V).
\]
The next four names are zero with shift zero, and the last two are zero with shift \(-h\) in the local normalization \(v_3(3O)=-1\). Denote this value by \(F_{L,h}\). The first four output rows of the augmentation have volume
\[
 L H(t),\qquad H(t)=\sum_{i=1}^4\big[\phi(t_i)-t_i(1-\Phi(t_i))\big].
\]
This follows from the four independent coordinate factors \(L_{LX_i}(-Lt_i)+O\) in the *presentation*, not stochastic independence of the scores. In (5) of AP-006.14d one may put \(B\) on the first or the second block of four columns: on the upper kernel the two variable lists are negatives of one another, and so their image submodules agree. Thus (5) gives \(w^L(BU)=2h+F_{L,h}-LH(t)\). Subtracting the full horizontal row of length \(h\) gives the length of the mixed top join.

Put \(\omega=\Phi(V)-\Phi(V-x)\). The ordinary denominator has length \(h(1-\omega)\) by the genuine opposite pair. Define
\[
 U_{L,h}=h\omega+F_{L,h}-LH(t).
\]
Then \(\gamma_{L,h}=U_{L,h}-B_{K,h}(L)\). In particular
\[
 U_{L,1}-e_{E,1}(L)-B_{K,1}(L)
 \ \le\ \gamma_{A,V}(s,x)\ \le\ U_{L,1}.
 \tag{3}
\]
The upper endpoint \(U_{L,h}\) is nonincreasing with \(L\), by the nested mixed joins, and the same exact Gaussian denominator is used throughout. At depth one this bracket can be intersected with \([0,\min(\Phi(-A+s)-\Phi(-A),\omega)]\), using just the original source size and receiving codimension.

## 4. A certified phase mesh for the moving anchors

The conductor uses the genuinely moving anchors, not the rank at fixed \(A,V\). For \(0\le z\le1/2\) set
\[
\begin{gathered}
 A_z=A+z/T,\qquad V_z=V-z/T,\qquad
 s_z=2z/T,\qquad x_z=(1-2z)/T,\\
 I_T=\int_0^{1/2}T\gamma_{A_z,V_z}(s_z,x_z)\,dz .
\end{gathered}
\]
Take \(T\) large enough for these to be the original separated marks of the conductor. The source grows with \(z\), and the denominator also grows. Multiplying by \(T\), each change in length is at most \(2\phi(0)|\Delta z|\). They act with opposite signs on the projected rank, which is therefore \(2\phi(0)\)-Lipschitz after multiplication by \(T\). This is a bound for the ordinary arc, not a regularity assumption on the unknown mixed spectral value.

Take the \(J\) midpoints \(z_j=(j+\tfrac12)/(2J)\), \(0\le j<J\), at the same finite dilation \(L\). Let \(U_j,e_j,b_j\) be \(U_{L,1}, e_{E,1}, B_{K,1}\) at their respective moving parameters. The exact enclosure is
\[
\boxed{\begin{aligned}
 \frac{T}{2J}\sum_j(U_j-e_j-b_j)-\frac{\phi(0)}{8J}
     &\le I_T\\
     &\le \frac{T}{2J}\sum_j U_j+\frac{\phi(0)}{8J}.
\end{aligned}}\tag{4}
\]
Indeed the integrated distance to the midpoint is \(1/(16J)\) on the entire phase interval, and (3) bounds the sampled values. With \(L=\kappa T\), the certificate width is at most \(\phi(0)/\kappa+\phi(0)/(4J)\). At fixed \(\kappa>0\), (1) also gives uniformly on the arc
\[
\begin{gathered}
 T e_j=\frac{\phi(A)}{\kappa}+O_\kappa(T^{-1}),\qquad
 T b_j=\phi(V)b_\kappa(1-2z_j)+O_\kappa(T^{-1}),\\
 b_\kappa(u)=
 \begin{cases}
 u-\kappa u^2/4,&u\le 2/\kappa,\\
 1/\kappa,&u\ge 2/\kappa .
 \end{cases}
\end{gathered}
\]
For example, the phase integral of \(b_\kappa(1-2z)\) is \(1/4-\kappa/24\) for \(\kappa\le2\), and \(1/(2\kappa)-1/(3\kappa^2)\) for \(\kappa\ge2\). The expression comes from integrating \((1-\kappa\min(y,u-y))_+\) over \(0\le y\le u\). These scalar refinements do not use estimates for mixed Gaussian ranks.

At each phase the input list for the one mixed value \(F_{\kappa T,1}\) is precisely
\[
 \kappa T(S_1+A,S_2-A,S_1+V,S_3-V)
              +\kappa(z,z,-(1-z),z).
\]
The matrix and the six constant names remain fixed. This is a specified affine ray in the original signed spectral table, not a replacement by independently phased flags.

## Scope of the certificate

The original word and hub limits, and the common positive raise used to construct the signed volume, **precede** this readout. The error bounds do not give rates for any of those operations. If using the optional [normalized-copy compactness of AP-006.14d §6](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#6-recovery-of-the-balanced-comparison), any specified countable collection of finite readouts can be kept by refining the same compatible subsequence. The bound holds before this refinement and survives it. This does not claim that a finite signed table is uniquely determined by the ordinary finite-window table alone. A finite number of queries here means a finite number of values of the specified signed table, not an algorithm to evaluate those values from finite words.

The first-order mixed term of this signed ray, and hence a tangent for the moving canonical rank, remain undetermined. The certificate is for the common-phase arithmetic of the original left conductor. It makes no identification with the fractional score interpolation of [AP24b](one-cut-formula-for-the-full-mixed-determinant.md), no claim about fixed-separated actual windows, and no change of the original coefficient metric.

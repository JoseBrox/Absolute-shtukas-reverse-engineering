# Ordinary tensor meets across a swapped paid axis

A pair of original strict readings has a genuine \(3\)-adic plane on which the images cannot be diagonalized in the same ambient basis. The ordinary tensor meet is nevertheless given by an exact weighted Boolean matrix. Its capped index can be compressed with error \(O(6^N\log(N+1))\), yielding a strict critical-window limit. The calculation does not apply to actual score-restricted windows.

## 1. The original swapped pair

Use the [nonfactorized prime aperture](ordinary-clocks-on-a-nonfactorized-prime-aperture.md) with its fixed original \(q=(2,3,7,2,3,7)\). The readings are \(x=z=0,\ u=-b,+b\), where \(b=1/48000\). Work at \(3\), write \(M=6^N\), and use the original full target \(X_N\). The common one-slot mean is \(\mu=5/27\). As in the [critical-depth pair](critical-depth-meets-on-the-original-compensated-pair.md), the right terminal is fixed. Clear only the identical earlier spill of its genuine \(R_{t_3}\) graph on the first two right rows, retaining the original third-row \(Q_{t_3}\). This integral shear acts trivially on earlier right bands. On the separate left carrier use the original \(q\)-free upper graph chart, including the earlier paid axes, transverse upper axes and triangular graph correction. The two maps commute on separate physical factors; neither changes the inherited real metric.

Put \(v=2/3,\ d_A=1/60\) and \(L_\pm=40b/(31\pm36b),\ K_\pm=16b/(31\pm36b)\). The old pair-1 and pair-3 central masses are \((v-L_-,v+K_-)\); the new ones are \((v+L_+,v-K_+)\). The potentially 3-paid names are \(1-,3+\), in that order. Their genuine left transitions have ranks
\[
\begin{array}{c|c@{\qquad}c|c}
\text{old to new}&\text{rank}&\text{old to new}&\text{rank}\\ \hline
11\to11&v-L_--d_A&01\to11&L_--K_+\\
01\to10&K_-+K_+&00\to10&L_+-K_-\\
00\to00&2-v-L_+-d_A&10\to10&d_A\\
01\to01&d_A&&
\end{array}
\]
The two last single-paid widths are the different original upper axes; the central thresholds are nested on their own path. The pair-2 left marks only refine these atoms, since their \(q\)'s are 3-units. The five common right widths, in order, are \((2/3,1/12-b,2b,1/12-b,1/6)\). At the top and terminal the common triples are \((b_1,b_2,b_3)\) and \((e_1,e_2,e_3)\). In the stable upper and lower middle bands they are \((e_1,b_2,b_3)\) and \((e_1,e_2,b_3)\). In the swept band the latter changes to the former. These are the literal right triples on the original refined paths.

Write \(e=e_1,f=e_3,g=e_2,n=b_2=e+g+f\), and \(b_3=e+3f\). On a **stable** middle \(01\to10\) atom the unchanged unit third column \(g\) or \(n\) splits off. Its other two-dimensional plane carries the original images
\[
                   E=\langle e,9f\rangle,\qquad
                   T=\langle e+3f,9f\rangle .
\]
Each own Smith list is \((0,2)\); the relative list is \((-1,1)\). A common ambient diagonal would require the relative list to be \((0,0)\) or \((-2,2)\), so it cannot exist. The plane's total normalized rank weight, counting both axes on the two stable middle bands, is
\[
           \lambda=\frac{(1/6-2b)(K_-+K_+)}{3}
                   =\frac{165292}{138383999919}.
\]

The **swept** \(01\to10\) atom is not another twisted plane. Its old and new lattices are \(\langle e,g,9f\rangle\) and \(\langle b_3,g-2f,9f\rangle\). They use the common unit axis \(2e+3g=2b_3+3(g-2f)\); in the ambient unit basis \((2e+3g,g,g-2f)\) their exponent triples are \((0,0,2)\) and \((0,2,0)\). For all other middle transitions put \(t=e+f\), choose \(c'=e\) if state \(01\) occurs, and choose \(c'=b_3\) otherwise. The paid plane \(\langle3^ie,3^jb_3\rangle\) then has exponents \(r=1+\max(i,j),s=ij\) on \((t,c')\). This follows from \(3t-b_3=2e,\ 9t-3b_3=6e\) and the corresponding \(c'=e\) identities. On an unchanged middle band add the original unit third column; on a swept band use \((g,n,c')\), with old and new exponent triples \((0,r_0,s_0)\), \((r_1,0,s_1)\). The outer bands use their literal common unit triples. This gives every scalar pair on its own actual common primitive block.

Let \(w_{ab}\) be the total normalized scalar-axis weight of exponent pair \((a,b)\), multiplying the displayed right and left widths and dividing by six per axis. This includes the separated unit axes of the two stable twisted atoms. Thus \(\sum w_{ab}=1-\lambda\), and
\[
                        w_{00}=\frac{251742184619557}{301928727096000}.
\]
The [exact replays](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/swapped-paid-axis-tensor-meets) check these weights with the original integer matrices and their unit bases.

## 2. Exact weighted Boolean matrices before reduction

A mixed product block has \(m\) twisted slots and scalar old/new exponent sums \(A,B\). Its normalized rank weight, including all \(2^m\) axes of that twisted product, is
\[
 \omega_N(m,A,B)=[Z^mX^AY^B]
                \left(\lambda Z+\sum_{a,b}w_{ab}X^aY^b\right)^N.
\]
Use the [genuine disjoint primitive products](primitive-products-at-every-depth.md#1-statement) of the physical factors. On one twisted plane the basis \(e,3(e+3f)\) is a basis **of \(E\)**, not of its ambient lattice. The new image is diagonal relative to it with exponents \(+1,-1\). On \(m\) such factors let \(v_S\) use \(e+3f\) on \(S\subseteq[m]\) and \(e\) elsewhere. The two relative bases consist of \(3^{A+|S|}v_S\) and \(3^{B+m-|S|}v_S\), respectively. Taking larger or smaller exponents in this relative basis gives the ordinary meet or sum.

Expand in the actual ambient basis with \(f\) at positions \(T\). The ordinary generating matrices of the meet and sum are
\[
\begin{gathered}
 H^\pm_m(A,B)_{T,S}
    =3^{|T|+r_\pm(|S|)}\,1_{\{T\subseteq S\}},\\
 r_+(s)=\max(A+s,B+m-s),\qquad
 r_-(s)=\min(A+s,B+m-s).
\end{gathered}                                                        \tag{1}
\]
This is a weighted Boolean incidence matrix, not an ambient diagonal. Splitting the subset indices by the last slot gives the matrix recurrence
\[
 H^\pm_{m+1}(A,B)=
 \begin{pmatrix}
 H^\pm_m(A,B+1)&H^\pm_m(A+1,B)\\
 0&3H^\pm_m(A+1,B)
 \end{pmatrix},\qquad
 H^\pm_0(A,B)=[3^{r_\pm(0)}].
\]
In the last formula \(r_\pm\) uses \(m=0\). For any full-rank matrix over the local DVR, let \(c_h(H)\) denote the sum of its clipped ambient Smith exponents \(\min(h,e_i(H))\). It can be computed by eliminating unit pivots modulo 3, dividing the remaining divisible block by 3, and iterating until depth \(h\).

For the whole strict ordinary meet \(J_N^{\rm str}\), the ambient cap is exactly
\[
 \frac{C_h(J_N^{\rm str})}{M}
    =\sum_{m,A,B}\omega_N(m,A,B)\,2^{-m}c_h(H^+_m(A,B)),                \tag{2}
\]
where \(C_h(B)=hM-\ell_3((B+3^hX_N)/3^hX_N)\). The fresh intersection of the **separately reduced strict images** has a different formula. Its conditional capped missing length on the \(2^m\)-axis block is
\[
 \sum_{S\subseteq[m]}
 \bigl(\min(h,A+2|S|)+\min(h,B+2|S|)\bigr)-c_h(H^-_m(A,B)).
\]
Indeed ordinary sums commute with reduction, and the length identity for a sum and intersection applies in the reduced target. The same weights as in (2) give the full fresh cap. Neither formula is a claim about a freshly solved modular relation kernel.

## 3. Component persistence and full-carrier first depth

On a mixed block the least ambient Smith exponent of the ordinary meet is the least entry valuation of \(H^+\), attained in its empty row:
\[
                  d_*=\max\bigl(A,B,\lceil(A+B+m)/2\rceil\bigr).
\]
Choose \(|S|\) closest to \((B+m-A)/2\) in \([0,m]\) to see this. Thus the ordinary meet reduces to zero at \(h\le d_*\). The last digit of the fresh intersection has dimension
\[
                \sum_{j\le (h-1-\max(A,B))/2}\binom mj
\]
with zero when the upper limit is negative: each own last-digit span contains just its basis axes of charge at most \(h-1\), and the elementary shear is the identity on that residue digit. In particular with \(A=B=0\) the repeated genuine twisted plane has a fresh class \(3^{h-1}e^{\otimes m}\ne0\) at every \(1\le h\le\lceil m/2\rceil\), while the reduced ordinary meet vanishes. For two repeats, for example, the ordinary caps at depths 1 through 4 are \((4,7,9,10)\), while the fresh caps are \((3,7,8,10)\). The persistence statement is a linear-depth gap on a **product component**, not a full-carrier linear-depth rate.

Separately, at depth one the **full-carrier** normalized ordinary and fresh image ranks are exactly \(w_{00}^N\) and \((w_{00}+\lambda/2)^N\). A scalar axis contributes only in state \((0,0)\). An \(m\)-twist component with scalar charges zero contributes no ordinary rank for \(m>0\), but contributes one common fresh residue axis out of \(2^m\). This proves the claimed finite whole-array gap without extending the component bound to the full carrier at greater depths.

## 4. Harmonic-chain compression with its integral error

On the Boolean subset module over \(\mathbb Z_{(3)}\), let \(V_k\) be grade \(k\), and use the raising and lowering operators \(U,D\). They are adjoint for the standard subset pairing and \([D,U]\) acts by \(m-2k\) on \(V_k\). This pairing is only for the finite Boolean calculation. For \(j\le m/2\), the primitive harmonic kernel \(H_j=\ker(D:V_j\to V_{j-1})\) has rank \(q_j=\binom mj-\binom m{j-1}\), with the second binomial zero at \(j=0\). Indeed \(U\) is rationally injective below the middle grade since \(\|Uv\|^2=\|Dv\|^2+(m-2k)\|v\|^2\); adjointness gives surjectivity of the corresponding \(D\). The integer divided operators \(U^{(r)},D^{(r)}\) satisfy, on \(h_0\in H_j\),
\[
 D U^{(r)}h_0=(m-2j-r+1)U^{(r-1)}h_0.
\]
Thus the rational harmonic chains run through grades \(j,\ldots,m-j\), and then vanish by adjointness. In each grade the different chains are orthogonal: move the divided raising powers to the other factor to pair a raised vector against a harmonic vector at the larger base grade. Their dimensions sum to the grade dimension.

The integral comparison is quantitative. At grade \(j\), the rational harmonic projector is
\[
 P_j=\sum_{r=0}^{j}
       \frac{(-1)^r U^{(r)}D^{(r)}}{\binom{m-2j+r+1}{r}}.
\]
Commuting \(D\) to the right cancels successive terms, and the operator is the identity on \(H_j\). It is self-adjoint, so it is the harmonic projector. At grade \(k\) the coefficient of the \(j\)-chain is recovered by \(P_jD^{(k-j)}/\binom{m-2j}{k-j}\); the same identities give the identity on that coefficient and zero on the others. Each denominator binomial with upper argument \(\le m+1\) has 3-valuation at most \(\ell=\lceil\log_3(m+1)\rceil\): the factorial valuation has one floor-difference of 0 or 1 per possible power of 3. Thus
\[
\begin{gathered}
 V'_k=\bigoplus_{j\le\min(k,m-k)}U^{(k-j)}H_j,\qquad
 3^{2\ell}V_k\subseteq V'_k\subseteq V_k .
\end{gathered}
\]
Write \(V=\bigoplus_kV_k,\ V'=\bigoplus_kV'_k\). Replacing both source and target by \(V'\) changes the cap of \(H^+\) by at most \(4\ell\,2^m\). In fact the column change costs at most \(\ell_3(V/V')\) by injection of the full-rank map. For the ambient change the kernel and cokernel of the map between the capped quotients are each bounded in length by \(\ell_3(V/V')\), comparing their floors by \(3^hV/3^hV'\). This is only an estimator with a bounded integral defect, not an assertion that the original ambient lattice equals its chain splitting.

Weighted incidence preserves the rational chains and the indicated chain lattice. For \(j\le t\le s\le m-j\) the divided lowering identity is
\[
 D^{(s-t)}U^{(s-j)}h_0
    =\binom{m-j-t}{s-t}U^{(t-j)}h_0 ,
\]
and contributions below \(j\) vanish. Consequently on the chain of length \(d+1\), \(d=m-2j\), the actual restricted matrix, repeated \(q_j\) times, has entries
\[
   3^{j+k+r_+(j+i)}\binom{d-k}{i-k}
                   \quad(0\le k\le i\le d),
\]
and zero for \(k>i\). Let \(\rho_0\le\cdots\le\rho_d\) be the increasing rearrangement of \(r_+(j),\ldots,r_+(m-j)\), and put \(E_k=j+k+\rho_k\). Every size-\(r\) minor has valuation at least the sum of the \(r\) smallest row weights and the \(r\) smallest column weights. For the reverse bound choose rows \(0,\ldots,r-1\) and consecutive columns with the \(r\) smallest column weights; such an interval exists because \(r_+\) is V-shaped. The remaining Pascal minor has determinant
\[
       \frac{\prod_{i\text{ chosen}}\binom di}
            {\prod_{k=0}^{r-1}\binom dk}.
\]
Indeed factor off \(\binom di\) from each column and \(1/(d)_k\) from each row, leaving the falling-factorial Vandermonde on consecutive integers. The nonnegative valuation of this integral determinant is at most \(r\ell\). By determinantal divisors, the sum of the \(r\) smallest chain Smith exponents lies between the corresponding sum for the \(E_k\)'s and that sum plus \(r\ell\). Taking the minimum of these partial sums plus \((d+1-r)h\) proves the chain capped error at most \((d+1)\ell\).

It follows that replacing the true cap of \(H^+\) by the multiplicity-weighted caps of the \(E_k\)'s costs at most \(5\ell\,2^m\), uniformly in \(h,A,B\). In (2) this gives \(O(M\log(N+1))\) error and only polynomially many type counts, chains and sorted weights. No efficiency assertion about the exact Boolean elimination is needed.

## 5. The strict critical limit

Sample independently the original weighted slot types in (2). For a scalar slot assign its pair \((a,b)\); in a twisted slot assign the auxiliary mean pair \((1,1)\), since each own twisted spectrum is \((0,2)\). Both means of this auxiliary pair equal \(\mu\). For the type counts \((m,A,B)\), set
\[
 G_{0,N}=(A+m-N\mu)/\sqrt N,\qquad
 G_{1,N}=(B+m-N\mu)/\sqrt N .
\]
The joint limit \(G\) is centered Gaussian with one-slot auxiliary covariance, and \(m/N\to\lambda\) in probability. The exact covariance entries from the native table are
\[
\begin{aligned}
 \operatorname{Var}G_0&=84675364250837/448364159737560,\\
 \operatorname{Var}G_1&=84675765988157/448364159737560,\\
 \operatorname{Cov}(G_0,G_1)&=677295066934758289/3586913277900480000 .
\end{aligned}
\]

Conditional on \(m\), choose chain \(j\) with probability \((d+1)q_j/2^m\), \(d=m-2j\), and then \(k\) uniformly in \(0,\ldots,d\). This is the normalized multiplicity in the sorted estimator. The mass at \(d\) is the symmetric binomial mass at \(j\) times \((d+1)^2/(m-j+1)\). The local binomial limit with mesh \(2/\sqrt m\) then gives \(d/\sqrt m\Rightarrow\chi_3\), the norm of a standard three-dimensional Gaussian. Tightness and uniformly bounded second moments follow from the same exact factor and the bounded normalized fourth moment of the symmetric binomial. Since the conditional law depends only on \(m\) and tends to a fixed law along every \(m\to\infty\), \(d/\sqrt N\) tends jointly to \(R=\sqrt\lambda\,\chi_3\), independent of \(G\). For example test bounded products and condition on the type counts, using \(m/N\to\lambda>0\).

Take an independent uniform \(U_0\) on \([0,1]\) and use \(k=\lfloor(d+1)U_0\rfloor\). The sorted part \(\rho_k\) is the \(k\)-th order statistic of
\[
      (A+B+m)/2+\bigl|(i-d/2)-(B-A)/2\bigr|,
                        \qquad 0\le i\le d.
\]
The uniform grid couples within one to the continuous uniform on \([-d/2,d/2]\); the absolute-value map and the corresponding quantile functions preserve that bound. The row \(j+k\) differs from \(m/2+d(U_0-1/2)\) by at most one. For a uniform \(V\) on \([-R/2,R/2]\), the quantile of \(|V-\Delta|\) at \(U_0\) is \(\max(RU_0/2,RU_0-R/2+|\Delta|)\); this follows by counting the two sides of the interval. Centering the sorted exponent at \(N\mu\) and dividing by \(\sqrt N\) now gives the limit
\[
\begin{gathered}
 W=\max(G_0,G_1)+2R(U_0-\tfrac12)\\
 \hspace{8mm}+\left(\tfrac R2(1-U_0)-\tfrac12|G_1-G_0|\right)_+ .
\end{gathered}                                                        \tag{3}
\]
The approximating centered exponents have bounded second moments by the preceding bounds on \(G_{s,N}\) and \(d/\sqrt N\) and the uniform grid error. Thus the clipped tests are uniformly integrable. The deterministic compression error is \(o(M\sqrt N)\), and for each finite \(c\)
\[
 \frac{C_{\lfloor N\mu+c\sqrt N\rfloor}(J_N^{\rm str})-NM\mu}
      {M\sqrt N}\ \longrightarrow\ \mathbb E\min(c,W).
\]
The convergence is uniform for \(c\) in compact intervals by the clipping Lipschitz bound and rounding error.

The pair \(G_s+2R(U_0-1/2)\), \(s=0,1\), is a **noncanonical auxiliary coupling** with the correct own limiting marginals. At each grade the chain dimensions add up to its binomial multiplicity, so choosing the weight \(2(j+k)\) in a twisted block gives that own spectrum. Equivalently \(2R(U_0-1/2)\) has the law of one coordinate of an isotropic three-dimensional normal of component variance \(\lambda\). This marginal is independent of \(G\), **not** of its radius \(R\). It does not supply a simultaneous ambient diagonal. The positive-part term in (3) increases the capped expectation over the maximum of this particular coupled pair at every finite \(c\): with positive probability \(G\) is bounded, \(R\) is sufficiently large, and \(U_0\) is sufficiently close to zero. On such an event both values are below \(c\), and the term is positive.

For the uncapped check, average the absolute-distance quantile first. The uniform chord \(R(U_0-1/2)\) has variance \(\lambda/4\) and is normal after averaging its Gaussian radius. It is independent of \((G_1-G_0)/2\), not of \(R\). Hence
\[
             \mathbb EW
               =\sqrt{\frac{\operatorname{Var}(G_1-G_0)+\lambda}{2\pi}} .
\]
This agrees with the uncapped relative Smith calculation, where a twisted slot has relative exponents \(-1,1\). The strict capped result required (1)–(3), not just that consistency check.

The two exact replays check the native primitive matrices and finite caps by separate methods. Their finite graph dimensions are not substituted for the Gaussian rank weights. Nothing here compares actual scored windows, proposes a physical lift norm, or changes the original coefficient metric.

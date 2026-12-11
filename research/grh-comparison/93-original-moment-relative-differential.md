# AKS31 — Original theta-moment relative derivative and integral two-root lifting obstruction

F0.7a / F0.5c-D, CP-077. Base CP-076 dd50e4b451912048d4f1bec251647048728e47d7. Use the actual finite moment constructions AP19/34/42, their family versions RA157/165/169, the rational filtered comparison AP63/67, the genuine relative Kummer deformation AKS28, and the new C31/AP152–155 and E22/RA174–176 inputs. This is a relative de Rham comparison and an explicit integral root-chart test on the original moment rows, not a proof of the raw supported FW–Nygaard comparison.

## 1. The actual row and its unit torsor before differentiation

Fix a matching coefficient prime p in a genuine small Tate chart, including the dyadic domain of AT-1. Let t be the actual half-nome, q=t², and use the actual row in AP34/42, of index l>0 and sign epsilon. At order M=p^n, n>=1, the row is Z^M=epsilon t^l and the unit is 1-Z. Before forming any moment trace, adjoin its actual Kummer root. On a sufficiently deep integral chart of RA165 this gives the finite free complete-intersection ring

$$
S=R[Z,W]/(Z^M-\varepsilon t^l,\ W^M-(1-Z)).
$$

Here R is the p-complete depth-restricted parameter ring and t is topologically nilpotent. Thus Z is topologically nilpotent, 1-Z is a unit, and W is a unit. The first equation is the actual row root torsor on the generic punctured chart, the second is the actual finite Kummer unit of that row. Both roots and their multiplication laws, not just the residue valuation, are kept. Finite level positive-order sums are justified by the original uniform tail estimate of RA165; we do not assert that this two-equation ring alone is the whole supported theta source.

Let B be the integer ring of a finite extension containing chosen actual roots at a classical point, and equip it with the original vertical log structure and the specified row chart. Consider a square-zero logarithmic unit variation t -> t(1+e c), e²=0, c in B. In fixed root frames, deformations that reduce to the specified roots have the form Z -> Z(1+e a), W -> W(1+e b). In the fixed-characteristic-monoid log chart the two equations are **exactly**

$$
Ma=lc,\qquad
Mb=-\frac{Z}{1-Z}a .
$$

Indeed expand the two powers and cancel the original equations, using the nonzero root Z and unit W on B. Equivalently these are the unit directions in the log Jacobian of the two regular equations. The triangular comparison matrix and its elementary divisors in uniformizer normalization are

$$
\begin{pmatrix}M&0\\ Z/(1-Z)&M\end{pmatrix},
\qquad
\min(\mu,\lambda),\ 2\mu-\min(\mu,\lambda),
$$

where mu=v_B(M), lambda=v_B(Z)>0. This follows from the gcd of entries and the determinant M². It retains the second unit equation instead of replacing its obstruction by that of the first root alone.

In the p-normalized valuation put gamma=v_p(lc) and d_Z=v_p(Z)=l v_p(t)/M. For c nonzero, the least nonnegative integer h such that the variation scaled by p^h lifts in this **fixed integral square-zero unit chart** is precisely

$$
h=\max\{0,\ \lceil n-\gamma\rceil,\ 
                    \lceil 2n-\gamma-d_Z\rceil\}.
$$

Both constraints are necessary and sufficient, by the displayed triangular equations and the fact that B is a valuation ring of characteristic zero. In particular at a fixed nonzero tangent, index l=1 and increasing n the lifting exponent grows as 2n+O(1). This is an obstruction to a bounded integral lift in these specific ordinary/root unit frames. It is not a no-go theorem for divided-power, derived log-prismatic or other carrying modifications. The latter must account for the actual relation and unit torsor. Both original Frobenius endpoints have their own t and c in this test, not AKS12's modified endpoint.

The norm of the unit 1-Z on the row is 1-epsilon t^l. Its generic characteristic-zero logarithmic differential can be taken without choosing a root. Indeed in the finite algebra of degree M, if w=epsilon t^l then (1-Z)^{-1}=(1+Z+...+Z^{M-1})/(1-w); the trace of Z^j is zero for 1<=j<M. Thus

$$
\operatorname{Tr}\frac{Z}{1-Z}
    =\frac{M w}{1-w},\qquad
\operatorname{Tr}\left(-\frac{Z}{1-Z}\frac{lc}{M}\right)
    =-\frac{l c\, w}{1-w}.
$$

This proves exact cancellation of M for the scalar top-unit norm of the actual row, not for arbitrary weighted higher moments or its integral root-lift obstruction. The underlying moment traces retain their coefficient maps. Unit multiplication, composition of root changes and ordinary finite norms give these identities for either genuine endpoint on their original charts.

## 2. Relative differential of the original marked higher extensions

Work on a small smooth vertical formal disk about the actual classical Tate point, with x replaced by x(1+z) and z restricted to a sufficiently small p-adic disk. For each of the three original maps put x_* = x, x_0=x^p, x_1=1-(1-x)^p, with actual half-nomes t_i and squared periods q_i. In the following statement use the actual normalized Tate moment family given by AP34/42 and RA165/169: its finite root rows and their coefficient maps are pulled back to this disk. All half-nome depths stay positive, so the uniform finite moment tail construction applies on the disk. In particular this is a family of the original Tate Eisenstein rows, not an interpolation of a scalar period at one point.

Use AP63b's covariant sign convention for the Hodge-adapted de Rham frame of the Kummer coefficient. The relative de Rham comparison on these small smooth vertical charts is the one of AP63/67 (Liu–Zhu tensor, pullback and strict filtration on the actual local systems; all their classical Tate extension stalks are semistable as in AP63a). In the frame of the joint Kummer module with common bottom b and three top lifts A_i the actual connections are

$$
\nabla b=0,\qquad \nabla A_i=b\,d\log q_i .
$$

AKS28 used the opposite convention on its formal covariant path generator; taking the corresponding change of basis fixes the sign and leaves all order statements unchanged.

For one of the individual original moment classes E_j on the i-th Tate family, use AP42's isolated/moving labels j=isolated,+,-, and its actual constants b_k,r_k,C_{p,k}, index sets I_j and signs epsilon_j. Write r_j=1 at the isolated label and r_j=r_k at moving labels. The actual extension by the constant top has a unique filtration-zero de Rham lift f_{i,j} of 1, since the pure coefficient Sym^k H(q_i)(1) has strictly negative Hodge degrees. The filtration-minus-one line of the pure coefficient is precisely A_i^k times the final Tate frame tau. By Griffiths transversality the derivative of f_{i,j} lies in this line. Its coefficient is determined by the actual top Kummer projection, not by a choice of a higher period frame.

For the projected positive-order terms the finite norm identity of section 1 and AP42's actual top coefficient (2l)^k give the Kummer units 1-epsilon_j t_i^l with multiplier -(2l)^k/(2 k!). The reference term has actual top class b_k r_j kappa(t_i); the constant bottom row projects to zero for k>0. These statements hold for the actual family moments by the finite trace formula and the monomial reference calculation of AP42/RA157, with the original constants and the finite-level tail. Applying the Kummer relative de Rham differential (AP63b) to this top projection yields the actual relative connection

$$
\nabla f_{i,j}
 =
 \left(b_k r_j+
   \frac{2^{k-1}}{k!}\sum_{l\in I_j}
     \frac{l^{k+1}\varepsilon_j t_i^l}{1-\varepsilon_j t_i^l}\right)
          A_i^k\tau\,d\log t_i .
$$

The series converges on the actual small disk since t_i has strictly positive depth; its differentiated coefficients have no growing denominators in l. This connection computation uses the full original extension and the fact that the projected filtration-minus-one map is an isomorphism, exactly the method of AP63b. It is not a construction of the integral FW/Nygaard comparison by scalar logarithms.

In particular form the original normalized moving difference X_i of AP42b. Its reference and constant terms cancel by the actual class identities there. With

$$
u_k=\frac{2^k}{k!\,b_k(1-r_k)},\qquad
S_k(t)=\sum_{n>0,\ n\ {\rm odd}}\sigma_{k+1}(n)t^n ,
$$

the filtration-zero lift of the actual X_i-extension has connection

$$
\nabla f_{X_i}=u_k S_k(t_i) A_i^k\tau\,d\log t_i .
$$

This follows either by subtracting the two displayed original connections, or differentiating the actual first Kummer logarithm of AP42b. The equality concerns the connection on a higher extension, not an arbitrary top-coordinate functional on H^1. In the x-log direction its coefficient is u_k S_k(t_i)c_i with c_i the exact AKS28 derivative of log t_i. Since S_k(t)=t+O(t³) has integral coefficients, its order is exactly v_p(u_k)+v_p(t_i)+v_p(c_i). On AT-1, c_* and c_1 are units, and v_p(c_0)=1, by the nome formula of AKS28 (also at 2). At weight four the exact AP19 normalization is b_4=-4/189, r_4=-31/32, u_4=-16. Thus the original moving-row derivative orders, in channel order root, first lift, second lift, are

$$
\begin{array}{c|ccc}
p&*&0&1\\ \hline
2&5&11&6\\
3,5,7,17,43&1&p+1&2
\end{array}
$$

These are distinct from AKS28's derivative of the frozen rank-one Kummer relation, whose squared-period order is 5 at 2 and zero at odd p. Both types of derivative now occur in the same genuine relative de Rham coefficient diagram.

For the original marked plane on each channel use the actual fixed normalized labels of CB38/RA157: eta is the sum direction and v is the homogeneous marked direction. Their projected reference coefficients are 1 and n_i, respectively (n_i here is the signed homogeneous coordinate of the isolated cusp, not the channel index). The above formula by linearity therefore gives their full filtration-zero derivatives: the leading reference terms are respectively 1 and n_i in the t-log direction, and the remaining terms are the specified convergent positive-order series. The bottom cyclotomic class is still part of the extension, even though its relative derivative is zero in this filtration-minus-one projection. In particular the pure ideal (t_i) is stable with the selected **residue-zero moving** extension as in AP36, after the fixed scalar clearing of u_k; it does not automatically carry the uncentered eta reference term. The relative-ideal argument must keep the actual reference connecting arrow. This recovers the original selected-row pure/source ideal at the rational log-connection level, not its raw integral Nygaard or higher supported lattice. Never identify (t_*) with (t_0) or (t_1).

## 3. A retained-jet operation on the actual mixed extension

Take the full unmodified common-bottom coefficient J=Sym^k H(1), with the original three inclusion maps. Push out the actual two-top marked extension in each channel to J and combine their marked top directions by the common pure pushout. This is an actual relative de Rham mixed extension E on the indicated disk, with all original marked columns and the actual filtration-zero lifts. One may also include the original moving difference as a separate marked column. Its connection on these lifts is the one just computed, by naturality of the pushout and exactness of the relative de Rham comparison.

Freeze the actual primitive matching-place relation vector of AKS23 at the marked point. Write Z for the corresponding fixed top combination in the Hodge-adapted frame (with any fixed bottom correction), I for its principal homogeneous ideal. By the actual relative connection, its derivative is b times the genuine squared-period relation differential of AKS28, which is nonzero at the marked point. Thus the connection on J satisfies the exact inclusion

$$
\nabla(I^{L+1}J)\subset I^L J\otimes\Omega^1
$$

for every L>=0, where I^a J means its degree-k component. It follows by Leibniz that the connection on E gives a canonical adjacent-jet differential from E/(I^{L+2}J) to E/(I^{L+1}J) tensored with log one-forms, with the Leibniz rule relative to the natural projection. The original top labels and connecting maps are retained. The new term on the relation line is the actual term of AKS28 with the present sign convention. This is a differential lowering the relation filtration, not an ordinary horizontal connection on a fixed truncated quotient. On the full actual relative de Rham diagram the connection is compatible with tensor maps and evaluation by the tensor Leibniz rule; for the filtered quotients use the corresponding summed filtration. This does not establish an integral comparison of the two original *supported cup homotopies*, or identify any cup nullhomotopy in the missing raw FW–Nygaard diagram.

This provides a higher-extension relative KS calculation on the **original local Tate moment families**, in addition to the pure Kummer calculation of AKS28. The remaining hard step is to identify it with the original raw supported theta/source-ideal diagram and both genuine FW/Nygaard arrows on C31/AP153–154's unit-sensitive ramified prism tests, with the full integral relative root obstructions and AP149–150 nonabelian corrections. RA174's log 1-motive realization is a useful exact pure input on its saturated log-DVR site. Rational semistability of the higher AP70 mixed extension does not by itself prove an integral log-prismatic crystal realization of that mixed lattice or its higher cup homotopies; those assertions need their own comparison theorem. The WZ log-prismatic Dieudonné result is about log p-divisible groups, not arbitrary marked symmetric-moment mixed extensions. Preserve this distinction in RA174's fixed-fiber scope.

References and scope: AP34/42 and AP63/67 (actual moment decomposition and relative filtered comparison), RA165/169 (finite family roots and tails), AKS28 (actual three endpoint derivatives), AP36 (pure/source ideal), C31/AP153–155 and E22/RA174. For the background log 1-motive torsion construction see Würthen–Zhao, arXiv:2003.09907 and their log-prismatic Dieudonné paper arXiv:2310.15732; the latter's abstract confirms its log-DVR scope, but the full versioned PDF was not retrievable in this continuation. No new application of its detailed proposition beyond the cited specialist scope is asserted. The new row and derivative proofs are explicit on the named inputs. No integral original supported comparison, global degree, or proof-gate promotion.

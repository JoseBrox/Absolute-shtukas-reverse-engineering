# Exact raw caps along a nested chain of left apertures

On one original left carrier, any finite chain of strict apertures has a common integral target frame. The literal graph lifts compose without loss, but imposing intermediate raw images can shrink the domain of the correspondence between the endpoints. We compute this loss at every ordinary prime depth. If the endpoint moduli already account for the least common multiple of the chain, the extra loss is bounded by the total aperture width, independently of the number of apertures. Otherwise, a new intermediate prime can cost a full digit on the original band even as the aperture width tends to zero.


This strict-left lattice calculation is distinct from [simultaneous tests in the full cyclic orbit](nested-aperture-subdivisions-and-simultaneous-cuts.md), where both score thresholds are imposed on each word before generating the image.

## 1. The original source lists

Fix one left tower as in [the two-aperture calculation](the-two-literal-left-aperture-graphs.md). Choose a finite sequence
\[
  0<V<U_0<\cdots<U_k,\qquad k\ge 2,
\]
in its strict range, with \(2(U_k-U_0)<t_2-t_1\) in the original cyclic setting. All apertures use the same physical marks and the same ambient left module \(M_L\). Put
\[
 \begin{split}
  P_j&=\{S_1\ge -U_j\},\qquad Q_j=\{S_2\ge U_j\},\qquad R_j=\{S_3\ge U_j\},\\
  P'&=\{S_1\ge -V\},\qquad R_V=\{S_3\ge V\},\qquad H_0=P_0\cap R_V.
 \end{split}
\]
For each \(j\) use the original four labels on the indicated source pieces:
\[
 e_1P_j,\qquad e_2Q_j,\qquad wR_V,\qquad (e_1+q_j e_2)P',\qquad
 w=e_1+e_2,\quad q_j\in\mathbb Z\setminus\{0\}.
\]
Write \(L_j\) for the integral span of these sources in \(X=\mathbb Z^2\otimes M_L\), before saturation or right multiplication. The coefficients \(q_j\) are the declared, fixed coefficients of the labels. Variable assignments below change these coefficients explicitly; they are not implicit replacements inside a given right orbit.

## 2. A common frame from the literal graphs

For \(1\le i\le k\) let
\[
 D_i=P_i\cap R_{i-1},\qquad E_i=P_i\cap Q_{i-1}.
\]
The same primitive opposite-frame decompositions used for two apertures give, upon restricting the original nested bands,
\[
 \begin{split}
 P_j &= P'\oplus H_0\oplus\bigoplus_{i\le j} D_i,\qquad P_i=P_{i-1}\oplus E_i,\\
 R_j &= \bigoplus_{i>j}D_i\oplus R_k,\qquad Q_j=\bigoplus_{i>j}E_i\oplus Q_k,\qquad
 M_L=P_k\oplus Q_k .
 \end{split} \tag{1}
\]
Here and below an empty sum is zero. No direct-sum decomposition is asserted to contain both \(D_i\) and \(E_i\) as distinct cells. Projection along \(P_{i-1}\) identifies \(E_i\) integrally with \(D_i\), and its literal inclusion is
\[
 e_i(d)=d+\sum_{\ell<i} A_{\ell i}d+\kappa_i(d),
 \qquad A_{\ell i}:D_i\to D_\ell,\quad \kappa_i:D_i\to P_0.                 \tag{2}
\]
The \(D\)-coordinates of all \(E\)-leaves form the upper unitriangular block matrix \(T\) on \(\bigoplus_iD_i\), with blocks \(A_{\ell i}\) above the diagonal. Set \(\kappa_i'=\pi_{P'}\kappa_i\). These projected maps are jointly primitive: in the \(S_2,S_3\) opposite frame, \(Q_0\) and \(R_V\) are disjoint tails with the complementary original interval \(C_0=\{-V<S_2<U_0\}\). Refine \(Q_0\) as in (1). Projection along \(R_V\) in \(M_L=P'\oplus R_V\) then gives
\[
 P'=\bigoplus_{i=1}^k\kappa_i'(D_i)\oplus F,\qquad
 F=\pi_{P'}(Q_k\oplus C_0).                                                \tag{3}
\]
In fact the \(D_\ell\) and \(H_0\) components of \(e_i(d)\) lie in \(R_V\), so the projected original \(E_i\) is exactly \(\kappa_i'(D_i)\). Thus primitivity is a statement about the original embeddings, not an inference from equal ranks.

Let \(r_j:Q_j\to R_j\) be the original graph lift along \(P_j\). Write \(r_k(x)=x+g_k(x)\) for \(x\in Q_k\). Then
\[
 \begin{split}
 r_j(x)&=x+\pi_{P_j}g_k(x) && (x\in Q_k),\\
 r_j(e_i(d))&=d+\sum_{j<\ell<i}A_{\ell i}d && (i>j).
 \end{split} \tag{4}
\]
For the first identity the displayed vector is in \(R_j\) by (1), and differs from \(x\) by an element of \(P_j\). The same argument applies to the second vector and \(e_i(d)\). Moving to an earlier aperture deletes exactly the intervening \(D\)-components, so successive graph transport agrees with direct transport. For a direct strip from \(U_r\) to \(U_s\), its literal \(E\)-lift in \(P_s\cap Q_r\) for a prescribed \(D\)-vector \(b_{(r,s]}\) has parameters
\[
     \lambda_{(r,s]}=T_{(r,s],(r,s]}^{-1}b_{(r,s]} .                       \tag{5}
\]
The block is the principal block for the whole interval. Its inverse includes the contributions through intervening blocks; separate one-leaf corrections need not give this inverse.

To compute \(L_j\), first clear the common \(wR_k\) graph in \(X\): in basis \((w,e_2)\), subtract \(w g_k(x)\) when \(x\) is the \(Q_k\) component of the \(w\)-coefficient. The correction lands in \(wP_k\), has square zero, and fixes the other admitted source types. It sends \(wR_V\) to \(w(H_0\oplus\bigoplus_iD_i\oplus Q_k)\). Let \(b_i\) be the \(e_2\)-coefficient on \(D_i\) in this basis. Earlier coordinates \(b_i\), \(i\le j\), are unrestricted by \(e_1D_i+wD_i\). Later coordinates are supplied by \(e_2E_i\): their parameters are \(T_{>j,>j}^{-1}b_{>j}\). If \(\lambda=T^{-1}b\), these are exactly \(\lambda_{>j}\), since \(T\) is block upper triangular. Earlier spills are absorbed by the available \(e_1D_i+wD_i\) and by \(e_1H_0+wH_0\).

On \(P'\), let \(y\) be the standard \(e_2\)-coefficient. The columns \(e_1P'\) and \((e_1+q_je_2)P'\) supply an unrestricted \(e_1\)-coefficient and \(q_jP'\) for the remaining residue. The original sources therefore give precisely
\[
       y-\sum_{i>j}\kappa_i'(\lambda_i)\ \in q_jP'.                         \tag{6}
\]
Every other coordinate is attained: \(e_2Q_k\) and the cleared \(wQ_k\) supply the two bottom coordinates, and the earlier absorbed coordinates have primitive spans as above. Write \(y=\sum_i\kappa_i'(z_i)+y_F\) using (3), and set \(t_i=z_i-\lambda_i\). The passage from \((z,b)\) to \((z,t)\) is integral and invertible, since \(b=T(z-t)\). Thus the same ambient integral frame gives all the exact raw images:
\[
 \boxed{
 L_j:\quad z_i\in q_jD_i\ (i\le j),\qquad
 t_i\in q_jD_i\ (i>j),\qquad y_F\in q_jF,
 }
                                                                            \tag{7}
\]
with all other coordinates free. No completion or saturation creates any of these lifts.

## 3. Exact caps and sharp width dependence

The identity relation on common raw outputs between consecutive levels has domain \(L_{j-1}\cap L_j\). Its composition through all intermediate levels has domain \(J=\bigcap_{j=0}^k L_j\), while the direct endpoint relation has domain \(J_e=L_0\cap L_k\). These are not the physical graph maps in (4).

Write \(\delta_i=r(D_i)=r(E_i)\), \(\Delta=\sum_i\delta_i\), \(a_V=r(P')\), and \(f=a_V-\Delta=r(F)\). These are ordinary ranks in a finite lattice realization, or the corresponding ranks in the unit left row. In Gaussian normalization, \(\delta_i=a_{U_i}-a_{U_{i-1}}\), where \(a_t=\Phi(t/\sigma_L)\), so \(\Delta=a_{U_k}-a_{U_0}\).

For a prime \(p\) fix \(h\ge1\), put \(c(v)=\min(h,v)\), and let
\[
 \begin{gathered}
 v_j=v_p(q_j),\qquad A_i=\max_{j<i}v_j,\qquad B_i=\max_{j\ge i}v_j,\\
 G=\max_{0\le j\le k}v_j,\qquad H=\max(v_0,v_k),\qquad g=\min(v_0,v_k).
 \end{gathered}
\]
For full-rank \(B\subseteq A\) write \(C_{p,h}(A,B)\) for the missing length of \(B\) modulo \(p^h\) in the axes of \(A\). Formula (7) gives the ambient cap and the relative cap:
\[
 \begin{split}
 C_{p,h}(X,J) &= a_V c(G)+\sum_i\delta_i\,c(\min(A_i,B_i)),\\
 C_{p,h}(X,J_e)&=a_V c(H)+\Delta c(g),\\
 C_{p,h}(J_e,J)&=\sum_i\delta_i\{c(A_i-v_0)+c(B_i-v_k)\}+f\,c(G-H).
 \end{split} \tag{8}
\]
Indeed the \(z_i,t_i\) axes of \(J\) have valuations \(B_i,A_i\), respectively, while the paired axes of \(J_e\) have valuations \(v_k,v_0\). In (8) the expression \(A_i-v_0\) belongs to the \(t_i\) axis and \(B_i-v_k\) to the \(z_i\) axis. The axes of \(J_e\) on \(F\) have valuation \(H\), while those of \(J\) have valuation \(G\). For the first line use \(\max(A_i,B_i)=G\). The second and third lines distinguish a difference of ambient caps from taking the cap in \(J_e\) itself; they need not give the same additional loss at shallow depth. Ordinary intersections commute with ordinary reduction here, since the ideals on each common axis are nested at a fixed prime. The endpoint and full sums fill all paired axes and leave only the endpoint gcd and the full gcd, respectively, on \(F\).

For the simultaneous uncapped index let
\[
\begin{gathered}
 Q=\operatorname{lcm}_{0\le j\le k}|q_j|,\quad
 Q_e=\operatorname{lcm}(|q_0|,|q_k|),\quad g_e=\gcd(|q_0|,|q_k|),\\
 G_i=\gcd\!\left(\operatorname{lcm}_{j<i}|q_j|,\operatorname{lcm}_{j\ge i}|q_j|\right).
\end{gathered}
\]
In a finite realization, multiplying the ordinary indices (or taking normalized logs) yields
\[
             \log[J_e:J]
      =a_V\log(Q/Q_e)+\sum_i\delta_i\log(G_i/g_e).                           \tag{9}
\]
For each pair the product of the prefix and suffix least common multiples is \(QG_i\), and the corresponding endpoint product is \(Q_e g_e\); on \(F\) the ratio is \(Q/Q_e\). This proves (9) with precisely one common-band contribution. In particular, if \(Q=Q_e\), its right side is at most \(\Delta\log(Q_e/g_e)\), independently of \(k\). A fixed finite allowed set of integers gives a uniform bound on the width coefficient in (9) even when \(Q\ne Q_e\), by taking the least common multiple of that set. A per-stage bound that does not bound the joined prime support is not such a hypothesis.

More precisely, if \(G=H\) and \(v_0\le v_k\), only \(A_i-v_0\) can be positive in the relative cap, and \(A_1=v_0\). Hence
\[
            C_{p,h}(J_e,J)\le(\Delta-\delta_1)c(v_k-v_0).
\]
This is attained by placing the higher clock at the first interior aperture. If \(v_k\le v_0\), the analogous sharp bound is \((\Delta-\delta_k)c(v_0-v_k)\), attained with that clock at the last interior aperture. In general, with prescribed \(G\) and endpoints, the sharp upper bound is
\[
 (\Delta-\delta_1)c(G-v_0)+(\Delta-\delta_k)c(G-v_k)+f\,c(G-H),
\]
attained by placing the peak at the first and last interior levels, which may coincide. Where all gaps have positive rank, the direct and chained domains agree at \(p\) exactly when all interior valuations are at most \(\min(v_0,v_k)\); the global condition is that each interior modulus divide \(g_e\).

## 4. Fixed-parameter examples and scope

With fixed moduli \((2,7,2,7)\) on four apertures and the two endpoints held, at any \(h\ge1\) the relative loss is \(\Delta-\delta_3\) at \(2\) and \(\Delta-\delta_1\) at \(7\). The first and last intervals may be made arbitrarily small inside the strict range, so both primes may approach the full aperture width. Conversely, with fixed moduli \((2,7,2)\), at \(7\) the endpoints impose no condition and the single interior aperture costs \(a_V\) at every \(h\ge1\), regardless of the total width. Here (9) puts the whole \(7\)-part of the loss in \(a_V\log(Q/Q_e)\). No estimate by width alone can hold if such a prime is allowed. In contrast, if all moduli coincide, the composition costs nothing relative to the direct endpoint meet even though its actual aperture graphs can differ. The [three-aperture calculation](three-aperture-raw-composition.md) gives examples with specified original right labels; the examples here are strict left source lists, not extra supporting profiles for that right orbit.

These statements concern one fixed native tower, a finite chain of strict thresholds, its declared integral coefficients, and ordinary raw output before applying a right section. The formulas and width bounds are independent of the finite cut count under the stated modulus hypotheses. They do not prove simultaneous support for an arbitrary number of windows, identify the raw output of a new right array, assert any uniform Gaussian approximation for growing families, or bound any Gram determinant or norm of a lift.

**Exact replay.** The [integer verifier](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/nested-left-aperture-chain) constructs finite lattices with actual four-label source lists, nonzero earlier graph blocks and a noncoordinate primitive complement. It checks the source and sum Hermite normal forms, the all-prime relative index, and the ambient and relative caps. The six models range from two to eight gaps: they give 91 principal-interval checks, 476 source and 168 sum Hermite normal forms, 84 all-prime relative index identities, and 2,352 prime-depth cases. The replay verifies the integral algebra; the common physical origins of the bands follow from (1)–(3), not from the models.

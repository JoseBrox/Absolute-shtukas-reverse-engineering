# Three original apertures: exact graph composition and an intermediate raw digit

On one original left carrier, three ordered strict apertures admit one integral target chart. Their graph lifts compose, but requiring a middle raw congruence can cost an extra prime digit. The inputs come from [the two-aperture raw calculation](the-two-literal-left-aperture-graphs.md); the [separate coefficient comparison](three-companion-apertures-on-the-cyclic-rectangular-orbit.md) treats the cyclic right orbit. This section does not bound physical lift norms or arbitrary further cuts.

## 1. Literal transverse pieces and a primitive complement

Fix \(0<V<U_0<U_1<U_2\) in the strict range, and on the original left support let
\[
 P_j=\{S_1\ge-U_j\},\quad Q_j=\{S_2\ge U_j\},\quad R_j=\{S_3\ge U_j\},
 \qquad P'=\{S_1\ge-V\},\quad R_V=\{S_3\ge V\}.
\]
The strict source list at \(j\) is \((P_j,Q_j,R_V,P')\) on the literal labels \(e_1,e_2,w=e_1+e_2,e_1+q_j e_2\), with nonzero integral \(q_j\). Write \(H_0=P_0\cap R_V,\ D_i=P_i\cap R_{i-1},\ E_i=P_i\cap Q_{i-1}\) for \(i=1,2\). The original opposite-frame splits give \(P_0=P'\oplus H_0\) and
\[
\begin{gathered}
 P_2=P_0\oplus D_1\oplus D_2=P_0\oplus E_1\oplus E_2,\\
 R_0=D_1\oplus D_2\oplus R_2,\qquad
 Q_0=E_1\oplus E_2\oplus Q_2,\quad Q_1=E_2\oplus Q_2.
\end{gathered}
\]
The adjacent quotients identify \(E_i\) with \(D_i\). In the \(D\)-frame the original lifts are
\[
 e_1(d_1)=d_1+\kappa_1(d_1),\qquad
 e_2(d_2)=d_2+A(d_2)+\kappa_2(d_2),
\]
where \(\kappa_i:D_i\to P_0\), \(A:D_2\to D_1\), and the \(e_i(d_i)\) here denote graph lifts, not coefficient axes. The earlier component \(A\) is not presumed zero.

Let \(\kappa_i'=\pi_{P'}\kappa_i\). On the original \(S_2,S_3\) opposite frame, \(Q_0\) and \(R_V\) are the disjoint tails \(S_2\ge U_0\), \(S_2\le -V\); their sum has the literal primitive middle-interval complement \(C_0=\{-V<S_2<U_0\}\). Refine \(Q_0\) using its displayed split and project along \(R_V\) to \(P'\). The projection is the primitive quotient isomorphism from \(P'\oplus R_V\); \(D_i,A(D_2),H_0\) project to zero. Consequently
\[
 P'=\kappa_1'(D_1)\oplus\kappa_2'(D_2)\oplus F,\qquad
 F=\pi_{P'}(Q_2\oplus C_0)
\]
is an actual primitive split at every ordinary depth. Let \(a_V=r(P')\), \(\delta_i=r(D_i)=r(E_i)=a_{U_i}-a_{U_{i-1}}\), and \(f=r(F)=a_V-\delta_1-\delta_2\). These identities do not identify a \(D\) band with its \(E\) band as a physical subobject.

## 2. Graph composition versus raw composition

Let \(r_j:Q_j\to R_j\) be the original graph lift along \(P_j\). If \(r_2(x)=x+g_0+d_1+d_2\) on \(Q_2\), the older lifts subtract \(d_2\) and then \(d_1\), exactly as the direct lift. On \(E_1,E_2\) the identities are
\[
 r_0(e_1(d_1))=d_1,\qquad r_1(e_2(d_2))=d_2,\qquad
 r_0(e_2(d_2))=d_2+A(d_2).
\]
In particular the direct outer strip lift of \((d_1,d_2)\) is \(e_1(d_1-A(d_2))+e_2(d_2)\). The original graph maps compose with their earlier spill, without a prime-dependent change.

Let \(L_j\) be the strict ordinary raw output inside the one integral coefficient target \(X=\mathbb Z^2\otimes M_L\), before saturation. The identity-on-common-output relation of two levels is the diagonal graph on their raw intersection. Composing through level 1 therefore has domain \(L_0\cap L_1\cap L_2\), whereas direct endpoint comparison has domain \(L_0\cap L_2\). Those domains can differ even when the primitive graph maps compose.

## 3. One common integral chart

In \(M_L=P'\oplus H_0\oplus D_1\oplus D_2\oplus Q_2\), write \(r_2(x)=x+g_2(x)\). Clear \(w r_2(x)\) by subtracting \(w g_2(x)\) read from the \(w\)-coefficient on \(Q_2\) in basis \((w,e_2)\). The correction squares to zero, so this is one invertible integral shear, not a metric replacement. No other admitted source type has a nonzero \(w\)-component on \(Q_2\). The image of \(wR_V\) is now \(w(H_0\oplus D_1\oplus D_2\oplus Q_2)\).

Let \(y\) be the standard \(e_2\)-coefficient on \(P'\) and \(b_i\) the \(e_2\)-coefficient on \(D_i\) in basis \((w,e_2)\). If \(i\le j\), \(b_i\) is free from \(e_1 D_i+wD_i\); for \(i>j\), it is supplied by the actual \(e_2 E_i\). The contributions in \(H_0\) are absorbed by \(e_1H_0+wH_0\). Thus at level 0 the \(E_i\) parameters are \(b_1-A b_2,b_2\); at level 1 only \(E_2\) is used, and its earlier component in \(D_1\) is absorbed there by the primitive span. The exact restrictions are
\[
\begin{array}{ll}
L_0:& y-\kappa_1'(b_1-A b_2)-\kappa_2'(b_2)\in q_0 P',\\
L_1:& y-\kappa_2'(b_2)\in q_1 P',\\
L_2:& y\in q_2 P'.
\end{array}
\]
All other coordinates are attained by those same source lists. In particular on \(Q_2\), original labels 2 and 3 supply the two primitive directions, and \(e_1P'+(e_1+q_j e_2)P'\) supplies exactly the earlier ideal \(q_jP'\).

Set \(b_1'=b_1-A b_2\), write \(y=\kappa_1'(z_1)+\kappa_2'(z_2)+y_F\), and put \(t_1=z_1-b_1'\), \(t_2=z_2-b_2\). This is one unimodular target frame on the actual primitive summands. In \((z_1,t_1,z_2,t_2,y_F)\) the constraints are simply
\[
 L_0:\ t_1,t_2,y_F\in q_0;\qquad
 L_1:\ z_1,t_2,y_F\in q_1;\qquad
 L_2:\ z_1,z_2,y_F\in q_2,
\]
where “in \(q_i\)” means in \(q_i\) times the indicated coordinate lattice. Their ranks are \(\delta_1,\delta_1,\delta_2,\delta_2,f\). At each prime the reduced ideals on each coordinate are nested, so intersections of these particular strict images commute with ordinary reduction. This is not a general interchange law.

## 4. Exact ordinary and relative caps

Write \(v_j=v_p(q_j)\), \(c(x)=\min(h,x)\) at depth \(h\ge1\), \(J_{02}=L_0\cap L_2\), and \(J_{012}=L_0\cap L_1\cap L_2\). The ambient missing lengths are
\[
\begin{aligned}
 C_h(X,J_{02})&=a_V c(\max(v_0,v_2))+(\delta_1+\delta_2)c(\min(v_0,v_2)),\\
 C_h(X,J_{012})&=a_V c(\max(v_0,v_1,v_2))\\
 &\quad+\delta_1c(\min(v_0,\max(v_1,v_2)))+
 \delta_2c(\min(\max(v_0,v_1),v_2)).
\end{aligned}
\]
Indeed on each coordinate take the highest valuation of its imposed ideals. In the endpoint lattice's own axes, the relative cap is
\[
\begin{split}
 C_h(J_{02},J_{012})&=\delta_1c((v_1-v_2)_+)+\delta_2c((v_1-v_0)_+)\\
 &\qquad+ f c((v_1-\max(v_0,v_2))_+).
\end{split}
\]
These relative caps take each difference before clipping. Extra ambient cap instead takes each difference after clipping the two valuations, so the two notions can already differ at shallow depth. When both bands have positive rank the endpoint and middle-enforced domains agree at \(p\) exactly if \(v_1\le\min(v_0,v_2)\).

**Same six-name fixture.** Take left Gaussian masses \((v,u,m,w)=(2/3,5/6,101/120,17/20)\), with \(W,M,U\) on pairs 1,2,3 and original \(q=(2,7,7,2,2,7)\) in pairwise plus/minus order. Both gaps have normalized rank \(1/120\). The original endpoints are \(U/3+\) with \(q_0=2\), \(W/1-\) with \(q_2=7\). Through \(M/2-\) with \(q_1=2\) the extra raw digit has weight \(\delta_1\) at 2; through \(M/2+\) with \(q_1=7\) it has weight \(\delta_2\) at 7. Both occur already at depth one, in different middle routes, and the untouched \(F\) block obeys the middle ideal. For the first route, take \(z_1=b_1'=7d\) with \(d\) primitive mod 2 and all other tested entries zero. For the second, take \(z_2=0,b_2=2d\) with \(d\) primitive mod 7 and all other tested entries zero. The inverse ambient frame gives literal endpoint witnesses, with \(b_1=A b_2\) in the second. These fail the middle congruences respectively. The separate permissible strict-left control \((q_0,q_1,q_2)=(2,14,7)\) realizes both losses on one route; it is not a coefficient substitution in the cyclic Gram fixture.

In a faithful finite integral realization with a single fixed transported positive definite metric, the relative uncapped covolume difference of these full-rank lattices is their log index. This holds for the same target metric, not as a physical lift-norm estimate. For the two fixed strict output lattices, tensoring propagates the relative index by \(N2^{N-1}\) (two left rows), with depth eventually untruncated once it dominates \(N\) times the one-slot exponents. This does not interchange intersections and tensoring for actual clipped word orbits.

The [exact replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/three-aperture-raw-composition) verifies 54 HNF comparisons of literal generators, 432 ambient and relative prime-depth caps, and both endpoint and middle residue witnesses. It checks the fixed finite graph algebra, not the physical Gaussian ranks.

# AP130. Four- and eight-torsion in both discrete fine groups

## Exact four-torsion in both discrete fine groups

Use $E_{96/215}$, $T=\operatorname{Sym}^4T_2E(1)$, $L=T^*(1)$, $G=G_{\mathbb Q,S}$ and $D_N=N[1/2]/N$. Put $S=\{2,3,5,7,17,43,\infty\}$. Write $K(N)=\ker[H^1(G,D_N)\to\bigoplus_{v\in S} H^1(\mathbb Q_v,D_N)]$. Then
$$
  K(T)[4]\simeq K(L)[4]\simeq(\mathbb Z/2)^2\oplus(\mathbb Z/4)^2 .
$$
In each case $K(N)[2]$ has dimension four and the image of doubling from $K(N)[4]$ has dimension two. Representatives with zero localization modulo two at the coefficient prime are
$$
\begin{array}{c|l}
N& \text{basis for }2K(N)[4]\\ \hline
T &m_0\chi_{-119},\quad m_0\chi_{-215}+m_2\chi_{25585}\\
L &e_1\chi_{-15},\quad e_3\chi_{25585}.
\end{array}
$$
In particular $K_2$, the torsion in the kernel of global-to-local $H^2(G,T)$, has exactly two order-two cyclic factors and $2-u_D$ more of order at least four. Poitou–Tate identifies the full compact kernel with $K(L)^\vee$. Both displayed primal classes belong to $J_4$, by the three extreme rows and the invariant boundaries of AP124. Thus $2K(T)[4]$ is exactly the kernel of the two order-eight-layer fine boundaries on $K(T)[2]$.

### Simultaneous local triviality

Represent any $k\in K(N)[2]$ by $x\in H^1(G,N/2)$. Subtracting a global invariant boundary kills the localization at 2. Indeed the global boundaries surject onto the local ones there, with ranks five for $T$ and four for $L$. The AP124 fine calculation leaves four normalized residual dimensions for $T$ and five for $L$. The unique normalized global invariant for $L$ is $e_1\chi_{25585}$. Every normalized representative occurs on even primal rows or odd dual rows. Each such row transforms modulo four by the cyclotomic character, by the mod-four elliptic representation in CB72. Hence replacing each character $\chi_d$ by its quartic Kummer lift $\kappa_4(d)$ gives a global $N/4$-cocycle $c_x$ above $x$. All its other lifts are obtained by adding $2z$ for $z\in H^1(G,N/2)$. The image of $c_x+2z$ in $H^1(G,D_N)$ doubles to $k$. Conversely, any four-torsion fine preimage of $k$ has such a representative. To arrange its reduction equal to the chosen $x$, lift the difference in $H^0(G,D_N)/2$ by the surjection from $H^0(G,D_N)/4$.

For each odd bad prime use a local Tate frame with inertia acting by $\left(\begin{smallmatrix}1&2\\0&1\end{smallmatrix}\right)$, up to a common quadratic twist, and corrected Frobenius $f^*=\tau^h f$ acting diagonally by $(p,1)$. The globally framed $E[8]$ matrices of AP123 give these coordinate changes. Each $S$ gives the local bottom and top vectors as columns in the global frame, modulo four.
$$
\begin{array}{c|ccccc}
p&3&5&7&17&43\\ \hline
 S\text{ (row-major)}&(0,1,1,0)&(1,1,1,0)&(1,0,2,3)&(1,0,2,3)&(1,1,1,0)\\
 h\bmod4&2&3&0&0&3 .
\end{array}
$$
The script checks by conjugation modulo eight, up to elliptic signs, the standard inertia and the diagonal corrected Frobenius. Relative to any genuine integral Tate frame, the inertia equation says the change matrix centralizes $E_{12}$ modulo four. Its diagonal entries coincide and are odd, its lower-left entry vanishes, and its upper-right entry is arbitrary. Such a change lifts to an integral centralizer of the transvection. A change congruent to the identity modulo four commutes modulo eight with the elliptic matrices, which are the identity modulo two. In the new integral frame the Frobenius upper-right entry is even and is killed by an inertia shift with the displayed exponent modulo four. The fourth symmetric power removes the common elliptic sign.

In the resulting primal or dual Tate frame let $U,F$ act on $N$ and let $v_j$ be its basis vectors. At each odd place the discrete invariant generators of finite order $2^{s_j}$ are $v_j/2^{s_j}$ as computed in AP124. The dual divisible invariant line contributes nothing modulo four. The local four-torsion class vanishes in $H^1(D_N)$ precisely when its two evaluations belong modulo four to the span of
$$
  ((U-1)v_j,(F-1)v_j)/2^{s_j}
$$
for the finite generators, together with all coefficient coboundaries. The mod-two reductions of the finite generators are independent. For a fine residual pair subtract a compatible sum of these generators, divide by two, and reduce modulo the span of their reductions and the half-coboundaries. This gives the local equations on $z$.

In global coordinates the evaluation pair of a quartic character on one allowed row is $(v_p(d), f_d+h\,v_p(d))$ modulo four. Here $f_d$ is its arithmetic Frobenius value on the unit part of $d$ with $f$ fixing the chosen eighth root of $p$. For $p=5,17$ its value is the quartic residue logarithm using the reduction of $i=\zeta_8^2$, respectively 3 and 13. For $p=3,7,43$ its parity suffices since the two lifts of this parity differ by a local coboundary.

At 2 each normalized $d$ is a square. Thus $c_x$ equals twice the corresponding $N/2$-class with character of $\sqrt d$, up to a local coboundary. Its correction is tested by the local residual fine equations, since the inclusion $N/2\to D_N$ gives exactly this class after applying $N/4\to D_N$. The dyadic squareclass of $\sqrt d$ can be found from $d\bmod32$ up to sign, and $\chi_{-1}$ is locally allowable on each occurring row.

At infinity $B_4$ is on the identity component of $E(\mathbb R)$, so choose $B_8$ real. The point $A_4$ is negated by conjugation. The elliptic matrix on $E[8]$ therefore has diagonal $(-1,1)$, zero upper-right entry and lower-left entry divisible by four. On each allowed coefficient row the plus projector $(1+c)/2$ vanishes modulo four. For the primal the exponent $4-j$ on an even row is even. For the dual the possible correction to row $j-1$ on odd input $j$ is a multiple of $4(5-j)$, zero modulo eight. The real eigenlattices split integrally since $c\equiv1\bmod2$. The quartic lift on these rows has trivial image in the real discrete group, so only the residual correction needs testing there.

The 35 simultaneous correction columns have rank 26 for each coefficient. The finite calculation in **check_c26_fine_four.py**, using **check_c26_primal.py** and **check_c26_fine_filtration.py**, enumerates every normalized residual. The survivors before removing normalized invariants are the two displayed primal classes and the three dual classes $e_1\chi_{-15},e_1\chi_{-15351},e_3\chi_{25585}$. The product of $-15$ and $-15351$ has squareclass $25585$. Quotienting the unique normalized dual invariant yields the asserted two fine classes.

The local mod-four inputs originate in [CB72](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f9d3f3bba1fc0000b550c33fa067bb01a4386497/research/grh-comparison/50-actual-dyadic-selmer-lifting.md), [CB73](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f9d3f3bba1fc0000b550c33fa067bb01a4386497/research/grh-comparison/52-exact-global-modulus-eight.md), and [CB74](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f9d3f3bba1fc0000b550c33fa067bb01a4386497/research/grh-comparison/53-marked-dyadic-quotient-and-c25.md). The mod-eight global frames, real fourth-division choices, and odd discrete-invariant formulas are those in [C26/AP123–124](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6b7cba9a155a42a00b8c985e0654f043d2689d92/research/additive-period-geometry/68-primal-lifting-and-the-fine-boundary.md).

## Fine eight-torsion and the strict lifting test

On the Legendre fiber $E_{96/215}$, retain $K(T),K(L)$ and the monomial frames of the four-torsion calculation. Then
$$
 K(T)[8]\simeq(\mathbb Z/2)^2\oplus(\mathbb Z/8)^2,\qquad
 K(L)[8]\simeq(\mathbb Z/2)^2\oplus\mathbb Z/4\oplus\mathbb Z/8 .
$$
Thus the full torsion kernel $K_2$ of CB64 has exactly two order-two cyclic factors, one exact order-four factor, and $1-u_D$ factors of order at least eight. The duality statement here concerns the full tuple at every place in $S$. Its quotient by the primal fine boundary and the further marked scalar are different invariants.

Both primal doubles from the four-torsion calculation survive another doubling. On the dual side $e_3\chi_{25585}$ survives, whereas $e_1\chi_{-15351}$ fails even after **every** possible globally compatible correction. These two classes form a basis modulo the normalized global invariant. In particular any nonzero rational fine dual line must reduce in the discrete fine group to $e_3\chi_{25585}$.

### Global representatives and odd division matrices

The primal mixed residual $m_0\chi_{-215}+m_2\chi_{25585}$ is equivalent in $K(T)[2]$ to $m_0\chi_{-215}+m_4\chi_{1290}$ by a global invariant boundary. Both it and $m_0\chi_{-119}$ lift globally by replacing the extreme characters with octic Kummer cocycles. The extremes transform by the cyclotomic character modulo eight. This also applies to their sum, with squareclass $25585$ in row zero.

For the dual classes the additional mod-eight terms are essential. Put $d_+=25585$, $a_+=1290$, $d_-=-15351$, $a_-=25585$. Take
$$
 u_+=(215+\sqrt{d_+})/4,\qquad u_-=5117+\sqrt{d_-}.
$$
Their norms are $a_+$ and $32^2a_-$, since $215^2-25585=16\cdot1290$ and $5117^2+15351=32^2\cdot25585$. Use $z_+=1,z_-=32$ and set
$$
 g\sqrt{u_\pm}=(-1)^{h_\pm(g)}(\sqrt{u_\pm})^{(-1)^{\chi_{d_\pm}(g)}}
                    (z_\pm\sqrt{a_\pm})^{\chi_{d_\pm}(g)} .
$$
Then $dh_\pm=\chi_{a_\pm}\cup\chi_{d_\pm}$. The CB73 odd-column identities give the global cocycles
$$
 c_+=e_3\kappa_8(d_+)+4(e_1+e_2)h_+,\qquad
 c_-=e_1\kappa_8(d_-)+4(e_2+e_3)h_- .
$$
Both are unramified outside $S$, by their radical formulas and norms.

At the five odd places use the global fourth-division frame $A_4=(r,ir(r-1)), B_4=(1+s,s(1+s))$, $r^2=\lambda$, $s^2=1-\lambda$, $i=\zeta_8^2$. The compatible roots in the positive calculation are $(\sqrt[8]{25585})^4=215s$ and $\sqrt{1290}=24/r$. In the negative calculation $\sqrt{25585}=215s$. The negative octic radical can be chosen independently over the fourth-division radicals: $X^8+15351$ is Eisenstein at 3 over $\mathbb Q(\zeta_8)$, and its cyclic splitting field there has unique quadratic subextension generated by $\sqrt{-15351}$. The classes of $\lambda,1-\lambda$ are independent modulo this class, as follows from their valuations at $3,5,7,43$. For the positive octic radical the fourth power is prescribed; $\sqrt\lambda$ is independent by its odd valuation at 3, which is unramified in the positive splitting field. Changing the sign of $\sqrt{u_\pm}$ leaves the cochain unchanged.

The code halves the fourth-division points twice in the certified degree-eight unramified extension with $\pi^8=p$ used in AP123. For each of the two elliptic generators, its Galois transform has four candidate labels in $E[16]$, because the mod-eight labels are known. Evaluation accepts only a unique candidate. The tame and Frobenius matrices and the two cochain evaluations are listed in **check_c27_fine_eight.py** and reproduced by **check_c27_fine_frames.py**. In the following table the pair $S,h$ gives the elliptic change to local Tate coordinates and the shift to diagonal Frobenius $\tau^h f$.
$$
\begin{array}{c|ccccc}
p&3&5&7&17&43\\ \hline
S\bmod8\ \text{(row-major)}&(4,1,1,0)&(1,1,5,4)&(1,0,2,3)&(1,0,6,3)&(1,1,5,0)\\
h\bmod8&2&3&4&4&3
\end{array}
$$
The two normalized matrices are checked modulo sixteen, including the common quadratic splitting twist. Centralizing $2E_{12}$ modulo sixteen determines a genuine integral change of Tate frame modulo eight by the centralizer argument of the four-torsion note. Independently chosen local halves above the same global fourth-division points change the elliptic basis by $1+4X$ at level eight. Its dual action on an odd input is scalar by $1+4\operatorname{tr}X\bmod8$. The resulting alteration of $c_\pm$ is four times its residual class. This class has zero local image in $H^1(D_L)$ at every place. The dual eight-torsion computation uses the full local discrete conditions. For the primal strict calculation the extreme columns modulo eight and the even columns modulo four depend only on the elliptic basis modulo two, so this issue does not arise.

### The dyadic and real conditions

For the mixed primal extreme the class at two simplifies inside the actual Tate representation. Its bottom $b$ reduces to the marked point $B=(1,0)$, as in CB77. Write $t^2=q$ for the Tate parameter with $v_2(t)=1$ and choose a top $a$ whose cocycle has shear $2\kappa(t)$. In the primal lattice, modulo eight one has the half-integral principal coboundary
$$
 (g-1)(b^3a)/2=\kappa_8(t)(g)b^4 .
$$
Indeed $g(b^3a)=\chi(g)^4(b^3a+2\kappa(t)(g)b^4)$ and every odd fourth power is $1\bmod16$. The common elliptic twist disappears. Moreover $b^4=m_4\bmod8$. One may therefore replace the row-four radicand $1290$ by $1290/t$ at two, both in the discrete group and after one coefficient inclusion in a strict finite test. Choosing the other sign of $t$ adds the half-integral coboundary from $b^4$, since $(\chi^5-1)/2=(\chi-1)/2\bmod8$.

The dyadic computation uses $j^{-1}=\lambda^2(1-\lambda)^2/[256(1-\lambda+\lambda^2)^3]$. Modulo $2^{18}$ it is 75364, and inversion of the ordinary Tate series $j=E_4(q)^3/[q\prod_{n\ge1}(1-q^n)^{24}]$ gives $q\equiv250340$. Because $v_2(q)=2$, terms of degree at least nine vanish at the stated precision. With the sign for which $1290/t$ is a square the result is $1290/t\equiv1105\bmod8192$. All remaining extreme radicands in the primal test are dyadic squares.

Both dual radicands are dyadic squares. Choose a root of $d_+$ congruent to 1753 modulo 4096 and a root of $d_-$ congruent to 2557 modulo 4096. Then $h_\pm$ restricts to the quadratic character of $u_\pm$. For the positive class this has the squareclass of $215+1753$, and for the negative class it has the squareclass of $5117+2557$. The two products have valuations small enough that the root precision determines their unit classes. The normalized dyadic eight-torsion test now uses ordinary quadratic characters, after fixing the intermediate quartic corrections to cancel the squareclasses of $\sqrt d$. All local invariant corrections at this leading step come from global invariant boundaries by AP124, so one may impose actual vanishing of the leading localization.

At infinity take the positive real choices for $c_+$. For $c_-$ take $\sqrt{d_-}$ purely imaginary, $\sqrt{25585}>0$, and the root of $u_-$ of positive real part. Conjugation then gives $h_-=0$. Its octic Kummer component is supported on $e_1$, whose plus projector vanishes modulo eight: choose $B_{16}$ real and use $cA_{16}=-A_{16}+4kB_{16}$. The possible correction to row zero on dual input $e_1$ is a multiple of $16$. The same fourth-power expansion gives this vanishing for the primal extreme inputs, with the final twist. The doubled quartic corrections have the real behavior proved at modulus four.

### Exhaustiveness and finite strictness

Every other octic lift of the same residual differs by twice a global class modulo four. On $T$, these classes have arbitrary even residual rows and are represented by sums of the corresponding quartic Kummer cocycles plus twice arbitrary global quadratic classes. On $L$ the residuals are arbitrary odd rows and possibly $e_4\chi_{10}$. The latter is excluded here: after division by two at the dyadic place the octic base class has only odd residual rows, the row-four localization of $\chi_{10}$ is nonzero, and every local fine residual lies on odd rows. No choice on the odd rows or among the local invariant boundaries can cancel it. This leaves the quartic corrections on rows $1,3$ and the final arbitrary $35$ quadratic coefficients.

At an odd place the full cone of locally trivial pairs modulo eight is the span of the invariant vectors in the four-torsion calculation at the new precision. For a strict test after $b\ge1$ coefficient inclusions, multiply the generator with denominator $2^{s_j}$ by $2^{\max(s_j-b,0)}$. Indeed the needed coboundary at precision $2^{k+b}$ can use precisely the invariant classes of denominator at most $2^b$ at level $k$; the ordinary coboundaries are among these columns. The checker subtracts the matching pair modulo four, divides the difference by four, then tests all remaining linear equations on a single global $35$-bit correction. At 2 all relevant finite invariant generators have order two, so one inclusion suffices. For the positive and negative dual classes, 32 middle terms each pass the low-digit odd tests. Exactly eight and zero, respectively, admit the simultaneous final correction. Additivity and the four-torsion theorem determine the full dual eight-torsion group. Four inclusions suffice for primal discrete vanishing at all places, by the maximal odd denominator 16.

Write $S_n=\ker[H^1(G,T/2^n)\to\bigoplus_v H^1(\mathbb Q_v,T/2^n)]$. These strict groups embed compatibly into $K(T)$. Indeed the kernel of the map from finite cohomology to discrete cohomology comes from global invariants and is detected at 2, where the global-to-local invariant map is an isomorphism. Use the residual basis
$$
 R_1=m_0\chi_{-7},\quad R_2=m_0\chi_{17},\quad
 R_3=m_0\chi_{-215}+m_2\chi_{25585},\quad R_4=(m_2+m_4)\chi_{-15}.
$$
For $A(n,k)=2^{k-1}S_n[2^k]\subseteq K(T)[2]$, list a basis by binary masks on $R_1,\ldots,R_4$, in ascending bit order. The columns give the padding $b=n-k$.
$$
\begin{array}{c|cccc}
 k\backslash b&1&2&3&4\\ \hline
1&(7,8)&(2,5,8)&(2,5,8)&(1,2,4,8)\\
2&(7)&(7)&(7)&(3,4)\\
3&(7)&(7)&(7)&(3,4)
\end{array}
$$
At padding zero a class of full order $2^k$ in $S_k$ has locally trivial residual. The $S$-unit squareclasses have injective total localization, so this never occurs. The two later columns for $k=2,3$ determine both primal fine eight-torsion directions. CB77 independently gave a strict octic representative of the direction $m_0\chi_{119}$ at modulus 128, which is the same discrete fine class as $m_0\chi_{-119}$.

There is only one possible strict order-sixteen direction at $S_5$: its eightfold multiple must have mask 7, already realized by a strict order-eight class at $S_4$. It is represented by $m_0\chi_{25585}+m_4\chi_{1290}$ modulo invariant boundaries. By finite Poitou–Tate in A173 and CB77, $(W_n/I_n)^\vee=S_{n-1}/(2S_n)$ in the compatible strict embedding. For $n\ge5$, $\dim W_n=11$ and $\dim S_n[2]=4$. Thus $\dim I_n=7+\log_2|S_n|-\log_2|S_{n-1}|$. The table gives $\log_2|S_4|=5$, and the order-at-most-eight part of $S_5$ has logarithm six. There can be no order 32 in $S_5$. Consequently $\dim I_5=9$ exactly if mask 7 occurs at order sixteen in $S_5$. Otherwise $\dim I_5=\dim I_6=\dim I_7=8$ by CB77. The positive strict order-sixteen certificate is constructed in [AP133](75-strict-order-sixteen-and-dual-modulus-thirty-two.md).

**Reproduction.** Run **check_c27_fine_eight.py** beside the four-torsion and C26 primal scripts. Its finite checks use the Python standard library. Run **check_c27_fine_frames.py** beside the C26 finite-field and middle-coordinate scripts to reconstruct the actual elliptic and radical inputs with integer ball arithmetic. The checked sixteen-division frames refine the same model used for C26. The strict Poitou–Tate identity, earlier strict class, and toric labeling at two are from [CB77](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f9d3f3bba1fc0000b550c33fa067bb01a4386497/research/grh-comparison/56-division-field-and-primal-lifting.md). The odd-column cocycle identities and the local invariant calculations are detailed in [CB73](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f9d3f3bba1fc0000b550c33fa067bb01a4386497/research/grh-comparison/52-exact-global-modulus-eight.md) and [AP123–124](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6b7cba9a155a42a00b8c985e0654f043d2689d92/research/additive-period-geometry/68-primal-lifting-and-the-fine-boundary.md).

[A183–185](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/503076a7b35f36b67a8150b3237ac936dd0abeca/checkpoints/F0-5c-A34-simultaneous-fine-lifts.md) independently compute the same primal fine four- and eight-torsion. They exhibit representatives of both order-eight roots liftable globally to modulus sixteen, with strict multiples at sixteen and at 128 respectively. The dual fine groups and the simultaneous filtration computed here enter [AP131](73-pairing-and-the-integral-lifting-defect.md).

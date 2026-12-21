# Which marked cuts descend through the signed equations?

Proposed by @artuskg (AI-assisted research)

**F0.7a / F0.7b · AP-007 rebuild · D-019.** Paper proof proposed for independent review. Local integer computations accompany it. No Lean verification. The input is the relative pole-8 CHAIN45 chart at `540c04cd93488258cf1023d8cbe32976c2393401`. The marks, equations and stopping rule are supplied.

The distinction is between taking **images of a flag** and requiring its **projectors to act on a quotient**. For the 304-column signed prefix, a first hit costs exactly $\mathbf Z^2\oplus\mathbf Z/2$ per affected suffix for the projectors. One can instead retain this much extra information before the quotient and recover every projected reading. The same minimum governs the matched lowering coefficients, although different matchings that give the same original flag can cost more.

There is a measurable obstruction in the separate [modulo-four experiment](reading-the-joint-price-on-the-original-probe-modulo-four.md). At its central thresholds the original limit is $1/4$. Requiring all projectors for the two scored receivers to descend through the prepayments gives a largest possible limit of **either $341/1876$ or $373/1876$**, decided by one restriction modulo four. Both values occur with the same ordered integral prefix submodules, the same five displayed rows in the primitive frames and the same prepayment submodule away from two. With all stopping counts through $n$ required on the same word space, the larger value disappears. This last requirement is an additional axiom.

## 1. The universal constructions (SD1)

Work over a commutative ring. Write $q:W\to M=W/K$ and let a finite family of commuting idempotents act on $W$. Use the simultaneous decomposition $W=\bigoplus_\alpha W_\alpha$ with projections $e_\alpha$, products of the given idempotents and their complements. Zero pieces can be omitted. The finest quotient of $M$ on which the original idempotents act, and the coarsest intermediate quotient of $W$ carrying them and still mapping to $M$, are respectively
$$
 M^\downarrow=W/K^+,\qquad K^+=\bigoplus_\alpha e_\alpha K,
 \qquad
 M^\uparrow=W/K^-,\qquad K^-=\bigoplus_\alpha(K\cap W_\alpha).
$$
Indeed an invariant submodule splits into its $e_\alpha$ parts. Thus $K^+$ is the least invariant submodule containing $K$, and $K^-$ the greatest one inside it. Every admissible further quotient factors uniquely through $M^\downarrow$. Every admissible intermediate quotient maps uniquely onto $M^\uparrow$ over $M$. These constructions commute with maps intertwining the marked projections and carrying relations into relations, by the formulas. In particular the target of a further quotient may mix suffixes.

Without any endomorphism requirement a decreasing flag $F$ gives $qF$ on $M$. This is the least flag making $q$ filtered. A linear map out of $M$ is filtered for $qF$ precisely when its composite with $q$ is filtered. For a specific operator $P$ the value $q(Pw)$ can always be computed on $M^\uparrow$ and then mapped to $M$. A flag of images alone need not specify that value from $q(w)$.

For two summands $W=A_0\oplus A_1$, write $\pi_b$ for the coordinate projections and put
$$
 M_b=q(A_b),\qquad J=M_0\cap M_1,\qquad B_b=A_b/\pi_b K .
$$
The two exact sequences are
$$
 0\longrightarrow J\xrightarrow{j\mapsto(j,-j)}
 M_0\oplus M_1=M^\uparrow\xrightarrow{+} M\longrightarrow0,
 \qquad
 0\longrightarrow J\longrightarrow M\longrightarrow
 B_0\oplus B_1=M^\downarrow\longrightarrow0.                 \tag{1}
$$
Indeed $q\pi_0K=J=q\pi_1K$ by subtracting representatives. Equivalently $M^\downarrow$ is universal for maps out of $M$ carrying the two images into disjoint summands. This also explains why the two image flags may separately split while failing to be opposite.

There is an intermediate condition. For a family of diagonal operators with values $a_i,b_i$ on the two summands, the least loss in $M$ is $I J$ for the ideal $I=(a_i-b_i)_i$. Their images on $K$ force this loss, and $K+I\pi_0 K$ is stable under them all. In particular an unscaled integer score with values $c+1,c-1$ costs $2J$, while an idempotent separating the values costs $J$.

## 2. The actual raw and signed prefixes (SD2)

Use [CHAIN45 §1](a-native-column-chain-for-the-Alpoge-comparison45.md) with zero-based columns $v_i=d_i f_i$ in the tracked primitive frame. Its covector lattice $Y$ has 85 old coordinates and six tagged 64-coordinate receivers $A_j$. All relations are unsaturated. In one receiver write $A=A_0'\oplus A_1'$ for the two 32-coordinate bit classes of [CUT46 §1](first-nonconstant-native-Alpoge-column-cut46.md). Here $e_{8x+y}$ belongs to bit $[x\ge4]$. In (1) use $A_b'$ for the bit summands. Let $L$ be the span of the 113 local raw rows and $f=-e_{10}-e_{34}+e_{42}$ the local landing. Denote its copy in receiver $j$ by $\gamma_j$. The two local quotients needed below are
$$
 M=A/L\quad\text{and}\quad M=A/(L+\mathbf Z f).
$$

**Why the second quotient is the signed prefix.** The first 288 payments give the six $L$'s. The next 16 give the entire lifted old alternating image on the stable readers. This image contains each landing separately. To see it, take the old radical lifts supported off the four $B_i$ in [the target form §2](a-single-marked-target-form43.md). Project their displayed right outputs onto the six catalogue marks. They include
$$
 (1,1,0,1,0,0),\quad 2e_1,\quad e_2,\quad 2e_3,\quad e_4,\quad e_5
$$
with positions numbered from zero. The old left output vanishes. The $a$ column comes from the added repair and is absent in the old form. The varying $B_i$ rows do not enter these lifts. Thus after the catalogue permutation the old image contains every $2\gamma_j$. Its nonzero Smith factors are $1^{14},7,7$, so its cokernel has no element of order two. Each $\gamma_j$ already belongs to the image, and the CHAIN45 section lifts it literally. Conversely all right outputs are combinations of these landings, as the right-right block is zero. Subtracting them splits the relations into a purely old part and the six local parts. The old quotient has rank $75$ with torsion $(\mathbf Z/7)^2$ and is untouched by splitting the local bits.

Write $T=\mathbf Z/2$, $r=0$ for the raw prefix and $r=1$ for the signed one. Then (1) has
$$
\begin{array}{c|c}
 M & \mathbf Z^{16-r}\oplus T^2\\
 B_0,\ B_1 & \mathbf Z^5\oplus T,\quad\mathbf Z^{9-r}\\
 J & \mathbf Z^2\oplus T\\
 M^\uparrow & \mathbf Z^{18-r}\oplus T^3\\
 M^\downarrow & \mathbf Z^{14-r}\oplus T\\
 M/2J & \mathbf Z^{14-r}\oplus T^4 .
\end{array}                                                     \tag{2}
$$
For $r=0$ use the raw Smith factors $1^{46},2,2$ and the [restricted factors](native-binary-fibre-exchange-obstruction.md) $1^{26},2$ and $1^{23}$. The literal probes $P_1,P_2$ (written $P_{j,1},P_{j,2}$ in receiver $j$) give the two torsion generators. Both have representatives supported in bit zero. Their images in $B_0$ generate $T$ and zero respectively. For $r=1$, $e_{10},e_{34}\in L$ and
$$
 d_*=-e_{40}+e_{42}+e_{43}+e_{44}+e_{45}
$$
annihilates $L$ and both probes, has bit-one support and reads $f(d_*)=1$. Killing $f$ removes one free summand on that side. The surjection $M\to B_0\oplus B_1$ splits by lifting the torsion generator to $P_1$ and lifting free generators in their own bits. Hence $J$ has torsion generated by $P_2$, and the pair of images is isomorphic to $(B_0\oplus J,B_1\oplus J)$ inside $B_0\oplus B_1\oplus J$. This proves (2) and justifies tensoring the two-image description over any base, even a nonflat one. No canonical choice of the lifts is needed. The score alone retains both probes. All cuts lose $P_2$.

The terminal 469 payments are a different test. At two their local quotient is just $T^2$ with coordinates given up to signs by the two CHAIN45 detectors. The column pairs at local indices $(23,19)$ and $(39,35)$ both give the two unit vectors, one pair in each bit. Thus $M_0=M_1=J=T^2$ here. Requiring the two bit projectors kills **both** probes. This observation concerns only the terminal dyadic component.

## 3. Stopping, thresholds and matched operators (SD3)

Use the family of [AP-007.21c §§1–2](a-reading-on-the-original-word-powers.md) and [AP-007.22y §3](the-coefficient-filtration-on-the-original-word-powers.md). In $Y^{\otimes 2l}$ only the first physical letter is quotiented, with all other letters free. For a fixed receiver a hit is a consecutive pair in that receiver. Count $+1$ for equal bits and $-1$ for unequal bits at the first $n\ge1$ hits, using all if fewer occur. A cut projects to scores at least its threshold. The equations act on each suffix separately.

For (2) fix the second letter in the same receiver. The first pair is a hit throughout this local block. On each remaining suffix the total has values $C+1,C-1$ on the two bits. All its cuts therefore give exactly (1). A nonhit contributes no loss on that block. The universal constructions can be computed suffix by suffix because both the relations and the projectors split there. No assumption on an arbitrary subsequent quotient is needed.

**How many thresholds matter?** Let $\theta=64/469$ and $l=1+\lceil4n/\theta^2\rceil$. Normalize by the number of suffixes. For a single receiver, among $m$ global thresholds the maximal fraction incurring the loss $J$ is
$$
 \theta\,\Pr\{R_{n-1}\text{ lies in its }m\text{ most probable atoms}\}
       +O(\theta e^{-n}),                                         \tag{3}
$$
where $R_a$ is a sum of $a$ independent uniform signs, $R_0=0$. Use all atoms if $m$ exceeds the support. Indeed, except for probability at most $e^{-n}$ the later pairs contain at least $n$ hits, by the binomial lower-tail bound with mean at least $4n$. Conditional on locations, their signs are independent and fair. An integer threshold $k$ separates the two values exactly when $C\in\{k-1,k\}$. Only one has the required parity, and any atom can be selected. The binomial probabilities are unimodal, so if $m/\sqrt n\to a\in[0,\infty]$ the limit is $\theta(2\Phi(a)-1)$ by the central limit theorem, with $\Phi$ the standard normal distribution function. The central $m$ atoms have spacing two. Thus every bounded list has vanishing normalized cost while the full flag has cost $J$ on the exact fraction $\theta$. Here cost means rank or length of the kernel in (1), counted per suffix.

**A matched coefficient.** On a hitting pair write $E_{=}$ and $E_{\ne}$ for the equal and unequal summands. Let $N:E_{\ne}\to E_{=}$ be any isomorphism, zero on $E_{=}$, and let $K$ now denote the local first-letter relations tensored with the free 64-letter partner. For the single matched lowering action $1+tN$ the extremal invariant relations are
$$
 K+NK,\qquad K\cap N^{-1}K.
$$
Each change has size $\ell((K+NK)/K)$ by the first isomorphism theorem, with $\ell$ dimension over a field or length over $\mathbf Z/p^h$. Writing $P_{=}$ and $P_{\ne}$ for the projections gives the exact formula
$$
 \ell((K+NK)/K)=64\,\ell(J)+
 \ell\left(\frac{K\cap E_{=}}{(K\cap E_{=})\cap N P_{\ne}K}\right).       \tag{4}
$$
In fact $P_{\ne}K$ and $P_{=}K$ have equal length by the balanced partner counts, and the image of $P_{=}K$ modulo $K$ is one copy of $J$ per partner. Thus subtracting the length of $N P_{\ne}K\cap(K\cap E_{=})$ from that of $P_{\ne}K$ gives (4). The two extreme relations remain exact for the **same** stopped action on all selected hits. On the block in question the first coefficient is $N\otimes 1+1\otimes D_1'$ with $D_1'$ on the suffix. Its second term preserves the original relations. Thus its images force $NK$ in any enlargement, and any stable subrelation lies in $(K\cap N^{-1}K)$ tensored with the suffix. Conversely both extremes are stable under every coefficient $1\otimes D_i'+N\otimes D_{i-1}'$, with missing coefficients zero. No division by a factorial is involved.

Fix one permutation of the partner coordinates interchanging the two bits, independent of the physical letter. Its restriction from unequal to equal sends $P_{\ne}K$ exactly to $P_{=}K$. For this choice both extremes coincide with (1) on each partner. Indeed a projected unequal part lands in the original relations after switching partner precisely when that part was already a relation. Every such partner switch therefore attains the minimum in (4), and the same two extremal relations work for the whole family.

Now flip the first physical bit, $i\mapsto i\mathbin{\mathrm{xor}}32$ in the local chart. For partner bit $b$ identify either half with the same 32 addresses. Put $\mathcal P_b=\pi_b L_r$, $C_b=L_r\cap A_b'$, $L_r=L+r\mathbf Z f$. The enlarged relation in the equal half is $C_b+\mathcal P_{1-b}$. The accompanying integer check gives
$$
 \mathcal P_b\subseteq C_b+\mathcal P_{1-b},\qquad
 \mathbf Z^{32}/(C_b+\mathcal P_{1-b})\simeq\mathbf Z^2\oplus T
$$
for each choice of $r,b$. Thus the quotient is $B_{1-b}\oplus(\mathbf Z^2\oplus T)$. At the signed prefix the ranks are 10 and 7 for partner bits zero and one, against 13 for the partner switch. The surviving original torsion probe is $P_1$ in both cases. The additional order-two summand for bit one does not restore $P_2$. These matchings are interchangeable for the original optimal flag in 22y. They are distinguishable after imposing the equations.

Even equality in (4) need not force the cuts. In the toy example with two coordinates per bit, relations $e_0-e_2,e_1$ and one partner per bit, index a pair by twice the physical index plus the partner bit. Match unequal indices $(1,3,4,6)$ to $(2,5,7,0)$. The three forced equal directions are $2,5,7$, including the only pure equal relation $2$. This attains the bound. The relation at indices $0,4$ still fails the equal projection since index $0$ survives.

If every lowering matrix unit of 22y is required, $e_{10}\in L$ gives an unequal unit input with a bit-one partner. Every equal output is forced into the enlarged relations. Killing the whole equal summand suffices, leaving $E_{\ne}/P_{\ne}K$ on hits. Requiring the reverse units as well kills the entire hit. These conclusions use the specified operators, without any assumption that the original construction required them after quotienting.

## 4. The named modulo-four probe (SD4)

Here the prepayments change. Use exactly [21a §§1–2](reading-the-joint-price-on-the-original-probe-modulo-four.md), before activating $E$ or $H$. Pay $B=e_{112}$, $L'=e_{128}$ and every $v_i$ except $v_{303}$. In the coordinates
$$
 (x,x',w,y,z)=(f_0,f_1,f_{301},f_{302},f_{303})
$$
the scales are $(2,2,1,7,7)$. The input table, up to paid unit coordinates, is
$$
 \begin{array}{c|rrrrr}
 E=e_{132}&-1&0&0&0&0\\
 H=e_{319}&0&0&1&d&c\\
 B&-1&-1&0&0&0\\
 L'&0&-1&C&b&a\\
 e_{127}&0&0&C&b&a
 \end{array}
 \qquad
 \begin{array}{l}
 (a,c)\equiv(6,19)\pmod {32},\\
 (b,a,d,c)\equiv(203,105,63,329)\pmod {343}.
 \end{array}
$$
Thus $x=-x'=-az$ and $2az=0$. At $2^h$, $h\ge2$, the prepayment quotient consists of a cyclic order-four summand on $z$ and the other ten independent order-two probes. Write $\rho$ for this quotient map. In this quotient
$$
                  x=2z=-E=2H\ne0 .                                \tag{5}
$$
At depth one the probe vanishes already. For the rest of this section suppose $h\ge2$. In receiver 3 let $A_{3,0}$ denote its bit-zero coordinates. Define
$$
       \epsilon=[x\in\rho(A_{3,0})]
            =[\eta_{303}|_{A_{3,0}}\not\equiv0\pmod4],               \tag{6}
$$
where $\eta_i$ denotes the vector dual to the primitive $f_i$. Indeed the only possible other terms on those letters are the two receiver-3 probes, since the dyadic detector pairs are local. Both have bit-zero representatives there. Subtract them. Any nonzero coefficient modulo four then generates $2z$. Conversely zero coefficients give no $x$. This test is independent of $h\ge2$.

**What is required.** Fix the word space from §3. Require all threshold projectors of receivers 0 and 3 for stopping counts in a set $D\subseteq\{1,\ldots,n\}$ containing $n$. The ordinary single-count question uses $D=\{n\}$. First pass to the universal further quotient of the prepayments carrying those projectors. Then activate $E,H$ at count $n$ when their own scores reach $s,t$, with scale $\sigma/\sqrt n$, $\sigma^2=\log 2$. These additional relations are coordinate vectors on individual suffixes, hence are stable under all the projectors. Let $q^\downarrow_n$ be the length of the remaining image of $x$ on the suffix space divided by its rank $469^{2l-1}$. By SD1 this bounds the corresponding length for **every** such further quotient carrying the same named probe and activations.

Write $d_0=|D|$, $G_n(s)=\Pr(\sigma R_n/\sqrt n<s)$ and
$$
 H_{n,d_0}(t)=\Pr\{\sigma(d_0 U+R_{n-d_0})/\sqrt n<t\}
$$
for a fresh independent fair sign $U$. Then
$$
 \left|q^\downarrow_n-G_n(s)
 \left((1-2\theta)G_n(t)+(1-\epsilon)\theta\,2^{-d_0}H_{n,d_0}(t)\right)\right|
 \le 2e^{-n}.                                                     \tag{7}
$$

**Proof.** Fix the second letter and the remaining pairs. Only a suffix where both inputs are inactive can contribute, by (5). For such a suffix there are three cases.

* Outside the two receivers the second letter cannot give a first hit for either score. All physical letters have the same cut signature. The probe survives.
* In receiver 0 the representatives $x=P_{0,1}$ and $-E$ are supported in opposite bits of that receiver. Their scores differ by two unscaled units. Some cut separates them, so their common image is zero by SD1. Even the first lowering coefficient for a partner switch forces this loss on the whole set of such suffixes. Apply it to the relation $E+x$. The later terms remain relations, and precisely one of the two representatives moves to the switched partner.
* In receiver 3 let $u$ be the first sign for $H$ and let $u_k$ be the $k$-th later sign for receiver 3, interpreted as zero when missing. The score difference between $H$ and the nonhit representative $x$ at count $k$ is $u-u_k$ before scaling. If any difference is nonzero, a cut kills $x=2H$. Otherwise every $u_k$ for $k\in D$ equals $u$. The two signature classes are exactly $A_{3,0}$ and its complement, since $H$ has bit one. The second class contains $x$. By (1) the probe then survives precisely for $\epsilon=0$.

This is an exact suffix test, including short words. Conditional on later hit locations with enough hits for both receivers, the signs are independent fair signs. In the third case the tie has probability $2^{-d_0}$ and forces $d_0$ of the $n$ signs used by $H$ to equal the first sign, counting the first itself since $n\in D$. Its conditional sum is $d_0 U+R_{n-d_0}$. The score of $E$ is independent of it. The outside case has probability $1-2\theta$. The two later hit counts fail the required lower bound with probability at most $2e^{-n}$ in total. This proves (7).

With $D=\{n\}$ the limit is
$$
 \left(1-2\theta+(1-\epsilon)\theta/2\right)
      \Phi(s/\sigma)\Phi(t/\sigma).                               \tag{8}
$$
In particular at zero the universal value is $373/1876$ for $\epsilon=0$ and $341/1876$ for $\epsilon=1$. If $|D|\to\infty$ the second term in (7) vanishes, giving $341/1876$ at zero in either case. The original order of operations in 21c gives $1/4$. Exact descent of all the cuts through these prepayments is therefore incompatible with retaining that reading. This is a restriction on a proposed extra axiom.

## 5. The ordered submodules do not decide (6) (SD5)

Both cases of (8) can be forced by integral changes of primitive completion, even starting from the same tracked frame. Only the 165 completion vectors may change. Here is the construction.

Write $\lambda$ for the receiver-3 component of the **vector** $\eta_{303}$. It is stable, since it annihilates the 288 paid raw rows. It evaluates to $c$ on local $e_{42}=H$ and hence on $f$, by $e_{42}-f=e_{10}+e_{34}\in L$. Besides $d_*$ use $u_*=e_3$ in this same receiver. It is stable, supported in bit zero and evaluates to zero on $e_{42}$ and $f$. Both vectors annihilate both raw probes. These are literal integer identities checked below.

For $i=0,1$ put
$$
 \delta_i=c d_*+2i u_*-\lambda,\qquad m=-a/2 .
$$
Extend $\delta_i$ by zero outside receiver 3. Its $f$ evaluation is zero, so it is in the old stable radical by the landing factorization in §2. Thus **all** $f_j$ for $j\le303$ annihilate it, including the two primitive seven-directions, by torsion-freeness of $\mathbf Z$. Write $\delta_i=\sum_{j\ge304} t_j\eta_j$. Change just the dual vector $\eta_{303}$ to $\eta_{303}+m\delta_i$. This is unimodular. On the covector side the only changes are
$$
 f'_j=f_j-mt_j z,\qquad
 v'_j=v_j-(m/7)t_j v_{303}\qquad(j\ge304).                          \tag{9}
$$
These are valid stable completion lifts, since they are combinations of the same section applied to a complementary basis modulo the primitive signed image. The congruences give $7\mid m$ and $m\equiv1\bmod4$. The frame map on covectors is $v\mapsto v-m\,v(\delta_i)z$. Equation (9) preserves **every ordered prefix submodule over $\mathbf Z$**, including the terminal one. Moreover each of $E,H,B,L',e_{127}$ annihilates $\delta_i$, so its whole primitive coordinate list is unchanged. In either frame the prepayments contain $2az=-4mz$ by the displayed table and $7\mid b$. Therefore the prepayment submodules themselves coincide over $\mathbf Z[1/2]$ by (9) in both directions. Their marked pre-activation computations agree abstractly even at two, under the frame isomorphism fixing the five displayed rows and probes.

But the new restriction is $cd_*+2i u_*$ modulo four. Its bit-zero part is $2i u_*$ modulo four, giving exactly $\epsilon=i$. Between the two new frames the transvection is $v\mapsto v-2m\,v(u_*)z$. It fixes all physical identity columns except $e_{280}$, the local index 3 in receiver 3. Since $z(u_*)=0$, its inverse has the plus sign. The two arrays even agree modulo 2. More generally multiply $m$ throughout by any odd multiple of a prescribed odd modulus, choosing the sign to make this multiplier $1\bmod4$. The proof still works since $4m$ remains a multiple of $2a$. This gives agreement modulo the prescribed odd modulus as well. This is no assertion that the transvection is a Euclidean isometry.

Consequently one moved physical basis element suffices. A linear comparison fixing all 469 of them would be the identity and would preserve all the projectors. This proves sharpness within the family of completions and locates the missing input. Even preserving the full ordered chain, the five rows and the odd-place prepayment data cannot replace compatibility with the physical bit projection. The changed completions are distinct labelled arrays. This argument does not assign either branch to the fixed published array.

A comparison can instead keep the map $M^\uparrow\to M$ from SD1 and perform the cuts before forgetting the extra data. For a common model the substantive next question is whether these intermediate quotients can be chosen compatibly with the required signed maps and products across presentations. None of the arguments produces the binary marks from unmarked equations or settles the general sixteen-letter construction.

## 6. Inputs and exact replay

The proof base above pins every relative link. The signed-prefix argument takes the old Smith factors and section of [CHAIN45](a-native-column-chain-for-the-Alpoge-comparison45.md) and the projected radical rows of [the target form](a-single-marked-target-form43.md) as inputs. Sections 4–5 take the five rows and congruences of [21a](reading-the-joint-price-on-the-original-probe-modulo-four.md) as inputs. The [signed mate calculation](signed-mate-obstruction-to-a-shared-binary-read.md) concerns a common two-class read. Here we test actions on the physical pair modules and their quotients. The proof does not require optimality of a filtration on a torsion module.

The [standalone checker](check-signed-cut-descent.py) builds the local lattice from the formulas of [routing41](rebuild-or3-routing41.js#L37-L84) and [its opposite closure](rebuild-or3-routing41.js#L336-L366). In the relative frame $(8,9,4,2)$ use the one-letter routes $T_1,T_2,T_4$ in row convention and $Q_i=((1-T_i)^\top)^{\otimes2}$. The rows are $1-Q_2$, the 16 even-even axes and a basis of the closure under $Q_1,Q_4$ of the even-even axes times $Q_2$ together with $V^{\otimes2}$. For clarity, the one-letter cut $V$ is orthogonal to the taps for $9,8,12,14$, where the tap for $s$ has coordinate $[j=0]-[\operatorname{popcount}(s\mathbin{\&}j)\text{ odd}]$. Solving gives
$$
 V=\{(0,-a-b-d,-a+c+d,a,-b-c-d,b,c,d):a,b,c,d\in\mathbf Z\}.
$$
The other cut has only positions 0 and 1 left by the two coordinate restrictions at masks 4 and 6. The taps for 10 and 9 force these to vanish. These one-letter equations apply on both legs. The free parameters give a split basis, hence the tensor cut is integral. The checker takes the span using $1,Q_1,Q_4,Q_1 Q_4$, with no saturation. Here $P_1=(e_1+e_2-e_3)\otimes e_2$ and $P_2=e_2\otimes(e_1+e_2-e_3)$.

From this directory run `python3 -I -B check-signed-cut-descent.py`. Only the standard library is needed. Output with CPython 3.12.16 was

```text
raw ranks M/cover/cuts/flip0/flip1 16 18 14 11 7
signed ranks M/cover/cuts/flip0/flip1 15 17 13 10 7
shear coordinate checks 1536 dyadic depths 1..12
toy matchings [(2, 18), (3, 6)] through degree 3
signature checks 107940 budgets 63 central 341/1876 or 373/1876
OK
```

The toy tests enumerate all $4!$ matchings with two further selected standard pairs. The signature test enumerates $1\le n\le6$, all $D$ containing $n$, later sign lists of lengths zero through $n$, the four marked partner cases and the outside case, and four residues for an added bit-zero generator. It computes the invariant quotient by projecting every relation in a $\mathbf Z/4\oplus\mathbf Z/2$ control and checks the conditional count. The shear tests use residue arithmetic, nine sample odd moduli and the stable witnesses. These finite tests do not establish the limiting argument or reconstruct the full 181-reader return or tracked 469-frame. For the latter frame the remaining branch check is exactly (6), the 32 entries at physical indices 277 through 308 of $\eta_{303}$ modulo four.

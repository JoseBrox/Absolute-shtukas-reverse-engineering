# CB82. The dyadic norm at the first excluded root level

Work on the actual A113/A146 marked Tate coefficient at $q=t^2$, $t=(-1)^\delta 2^d5^v$, $v\in\mathbb Z_2$, $4\mid k$, $n=v_2(k)$. A181 evaluates a positive signed root trace at precision $2^N$ for $N\le n+1+\lfloor\log_2(d-1)\rfloor-1$. The first excluded level at every even depth is computed below. Its correction cancels identically at $d\ge8$. At four it changes two of the actual marked orders; at six its polynomial is explicit. The last subsection gives a separate bound at every weight without any root-index normalization at the much higher precision $d-1$. [A113 and its signed root polynomials](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/58072129cf157f502f8d6fab814867a759e169a6/checkpoints/F0-5c-A22-all-prime-full-theta-transfer.md) · [A181’s lower-precision norm, integral classes and fixed-weight bound](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/dee753ded025b1ada4a0b45c316da0e57eb9ce28/checkpoints/F0-5c-A33-subthreshold-dyadic.md).

## The critical positive trace at all even depths

Put $h=\lfloor\log_2(d-1)\rfloor$, $N=n+1+h$. For a positive row choose $w=\pm t^\ell$, $\ell\ge1$, and its prescribed parity label $\epsilon_0$. Write its coefficient section as $P_j=(\ell e_0+(\epsilon_0+2j)e_1)^k$ and put $U=\ell e_0+\epsilon_0e_1$, $y=e_1$. For every even $d\ge8$ the row still has its rational norm value $P_0\log_5(1-w)c_5$ modulo $2^N$, where $c_5$ represents the Kummer class of $5$. The same holds for $d=4,6$ when $\ell>1$. At $\ell=1$ the extra integral cocycles at these two depths are respectively
$$
 d=4:\quad 2^{N-1}(U^{k-1}y+U^{k-2}y^2)c_5,\qquad
 d=6:\quad 2^{N-1}U^{k-2}y^2c_5 .
$$
These are positive-row assertions. The cyclotomic row retains its own precision.

**Two elementary quadratic descents.** By A181's projection along the finite root fibers the trace first descends to $\alpha^{2^h}=w$. Indeed changing the root label by $2^h$ changes the polynomial by a multiple of $2^{n+1+h}$, and the norm of the Kummer unit along the fiber is $1-\alpha$. All roots here have valuation $d\ell/2^h>1$. Write $U_j(b)=\exp(2^{-j}\log(1-b))$ when $v_2(b)>j+1$, and $U_0(b)=1-b$. For the root $b=\alpha^{2^j}$ the symbol $U_j(b)$ exists for every $j\ge1$ since $2^j d\ell/2^h>j+1$. Its paired norm is $U_j(b^2)$. At $j\ge2$ its canonical square root $U_{j+1}(b)$ also exists because $2^j d\ell/2^h>j+2$.

At the first two stages the square root of the unit itself may fail. On a two-root fiber let $s,s'$ be the two units at that stage and let $b_0$ denote the chosen scalar square root of $ss'$ on the lower fiber. Set
$$
 \lambda=(s+s'+2b_0)/4,\qquad V=(s+b_0)/(2\lambda).
$$
Then $s=\lambda V^2$ and $VV'=b_0/\lambda$. At stage zero take $s=1-\alpha$, $b_0=U_1(\beta)$, $\beta=\alpha^2$. At stage one (when $h\ge2$), take $s=U_1(\beta)$, $b_0=U_2(\gamma)$, $\gamma=\beta^2$. In each case $\lambda$ is a unit by the power series below. Everything is equivariant, including on nonsplit fibers.

Let $j$ be the stage number, zero or one, and $M=2^{h-j-1}$. Upon splitting off the Kummer class of $\lambda$, pairing the roots, and taking the norm of $V$, the residual coefficient of that lower-field Kummer class on orbit label $i$ is $2^j(P_{i+M}-P_i)$. The rest is the usual next trace with coefficient $2^{j+1}P_i$ and unit $b_0$. To see the coefficient directly, the split rational-over-the-pair contribution has coefficient $2^j(P_i+P_{i+M})$, while the norm $b_0/\lambda$ contributes $-2^{j+1}P_i$ on $\lambda$. The doubled section is invariant on the pair at precision $N$ by the binomial shift. Modulo $2^N$ the difference is $2^{N-1}$ times an invariant mod-two vector independent of $i$. It equals $U^{k-1}y$ when $h-j\ge2$, and $U^{k-1}y+U^{k-2}y^2$ when $h-j=1$. Indeed the shift in the linear form is $2^{h-j}y$. For $l\ge2$ the binomial term has valuation at least $n-v_2(l)+(h-j)l+j$; only $l=2$ at $h-j=1$ can contribute at $N-1$ besides $l=1$. The projection formula therefore leaves just this invariant vector times the mod-two rational Kummer norm of $\lambda$ from the entire lower fiber.

**The two rational squareclasses.** They can be compared without adjoining the individual Kummer radicals. At stage zero the lower element at $\beta=4z$ is
$$
 F_0(z)=(1+\sqrt{1-4z})/2=1-z+\cdots\in\mathbb Z_2[[z]] .
$$
Here integrality follows from the Catalan expansion. At stage one, write $\gamma=16z$. The lower element is
$$
 F_1(z)=\frac12\sum_{r\ge0}
 \left(16^r{1/2\choose 2r}+(-16)^r{1/4\choose r}\right)z^r
       =1-3z+\cdots\in\mathbb Z_2[[z]] .
$$
This is obtained by adding the two series $U_1(\beta),U_1(-\beta)$ and $2U_2(\gamma)$, then dividing by four. For $r\ge1$ the two bracketed terms have valuations $s_2(r)$ and $r+s_2(r)$, where $s_2(r)$ counts binary ones. Thus both functions take values in units on all the needed roots. The power series are evaluated only at positive valuation.

At each stage $z^M=W=w/2^{2^h}$ with the *same* $W$, of valuation at least two by evenness of $d$. For any $F\in1+z\mathbb Z_2[[z]]$ the norm from $z^M=W$ is a series $N_F(W)\in1+W\mathbb Z_2[[W]]$. Indeed take the determinant on the finite free algebra with relation $z^M=W$, completed in $W$. At $W=0$ the determinant is one by nilpotence. Modulo two the corresponding extension of Laurent-series fields is purely inseparable, so the norm is $F(z)^M=\bar F(W)$. Both $F_0$ and $F_1$ have odd linear coefficient. Consequently their two norms have the same rational squareclass: both are 1 modulo eight if $v_2(W)\ge3$, and both are 5 modulo eight if $v_2(W)=2$. This uses the ordinary square criterion on odd dyadic integers.

When $h\ge3$, the coefficient vectors at the two stages coincide and the two mod-two Kummer contributions cancel. All later stages descend by A181's canonical roots. The last coefficient $2^hP_0$ is invariant modulo $2^N$ and the rational unit is $U_h(w)$, giving the asserted rational norm value. When $h=2$ (even $d=6,8$), the coefficient difference between the two stages is $U^{k-2}y^2$; only $d=6,\ell=1$ gives $v_2(W)=2$. Finally $h=1$ is $d=4$, so there is just the first stage, with the two-term binomial vector. This gives both claimed exceptions.

## Resulting marked orders

Let $d\ge8$ be even, $a=v_2(d)$, $h=\lfloor\log_2(d-1)\rfloor$. On the divisible-unit chamber $v\in d\mathbb Z_2$, put $h_v=v_2(A_d(v)-v/d)$ with $A_d$ as in A174 and $c=n+1-a$. All five A174 entries now hold for $n\ge\max(a,d-1-h)$, or already for $n\ge\max(a,d-2-h)$ if $k$ is a nonpower or $h_v\ge c$. Indeed the first case needs the divided positive signed difference modulo four, thus positive raw precision $d$. The second only requires its residue modulo two, thus positive precision $d-1$. The derivative-cap tests on $Z'$ retain their original precision at most $n+1$.

On $u=v_2(v)<a$ and $a\ge2$, all five A174 entries hold for $n\ge\max(a+1,d+a-2-u-h)$. The top-row argument of A181 needs positive raw precision $d+a-1-u$ for $H'$. The critical norm supplies it. More explicitly the divided relation is known modulo $2^{a+1-u}$, at least four. In a plane or mixed test modulo $2^j\le2^{a+1}$ its multiplier $m$ satisfies $v_2(m)\ge\min(u,j-1)$ by the translation top row, so all unknown digits disappear. Positive tests choose $m$ divisible by $2^u$. A large-support assumption on the binomial coefficients is unnecessary. The remaining translation coefficient in row $i>0$ is a multiple of $2^u\binom ki$; the CB78 rational correction has diagonal error of valuation at least $n+1$ and higher translation errors of valuation at least $n$. The initial test on the relation alone modulo two uses the corresponding bounds $n+1-u$ and $n$. The other two residues are needed only modulo $2^{a+1}$ for $Z'$ and $2^a$ for $\eta$, within their original bounds. All A174 diagonal obstructions, choices of multipliers, and the restoration of the marked scales apply. For $d=8$ and $u=0,1,2$ the three thresholds are respectively $7,6,5$. For $d=12$ they are $9,8$ at $u=0,1$. For $a=1$ and $v$ odd the slightly better threshold $n\ge d-1-h$ follows from the reduced mixed test below. [A32’s odd-unit proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c79e72d0aa6e0c1473897feede7d03ab0b49c654/research/kummer-frobenius/A32/dyadic-odd.md) · [A174’s full high-weight table](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c8b173ac3ff9e8c38e35aa94d2c6738ee4181e2c/checkpoints/F0-5c-A33-all-even-depths.md) · [CB78’s coefficientwise correction](57-dyadic-weight-thresholds.md).

Now take $d=4$. For the signed difference, the additional term before division by $2^{d-2}$ is $2^{n+1}Ec_5$ modulo $2^{n+2}$, where over $\mathbb F_2$
$$
 E=y[(x^{k-1}+(x+y)^{k-1})+y(x^{k-2}+(x+y)^{k-2})].
$$
It is invariant under $x\mapsto x+y$, has zero top coefficient and has no term of degree one in $y$. For $v\in4\mathbb Z_2$ the five entries of A174's divisible-unit formula now hold at **every** $4\mid k$, including $k=4$ and $h_v<c$. Only this last weight/chamber was missing from A181. Here $X_0=X^*/4$ has the effective precision-four polynomial $P+2E$, with $P$ as in A174. Its constant in the polynomial $x/y$ is odd, all positive powers are even and its leading coefficient has valuation exactly one because $E$ has zero top coefficient. Thus both the primitive-direction test and the necessary positive even coefficient in A174's quotient proof apply unchanged. Its codomain, derivative ceiling, and the all-weight third-mark split are as before.

For $u=v_2(v)=1$ every weight is now determined. For $u=0$ every weight with $n\ge3$ is determined. Above their boundary $n=3-u$ the answer is CB78. At that boundary **every** weight, including the pure power $k=2^{3-u}$, has
$$
                  (s,b,b_{\rm mix},w_2,w_3)=(6,1,1,7,8).
$$
In particular $t=400,k=4$ and $t=80,k=8$ each have $w_2=7$, while extrapolation of the power-of-two high-weight entry would give eight.

**Proof of the boundary.** Use the CB78 basis $b_i=(e_0-\delta e_1)^{k-i}e_1^i$, $d'=4/2^u$, $v'=v/2^u$, $z=v'c_5$, $\tilde c=d'c_2+z$. Its four generators and their actions are as in CB78. The effective coefficient of $z$ in $\widetilde H=H'/4$ is
$$
             h_{\rm eff}= h + 2^{2-u}E/v'\pmod {2^{3-u}},
$$
where $h$ is CB78's normalized first-row polynomial. Replacing $e_0$ by $e_0-\delta e_1$ leaves $E$ unchanged modulo two. The $\rho/4$ correction vanishes at these precisions. The $Z'$ and $\eta$ residues used in the test still hold: $n\ge2$ supplies the cyclotomic row modulo eight and the reference correction modulo four. The relation alone has order one after division by four and $Z'$ is primitive in its quotient, by CB78’s top and bottom tests (the top of $E$ is zero). The positive first plane test modulo four uses $2^u\mid m$, so the correction vanishes there. Its translation errors vanish at that modulus since $n\ge2$.

For a positive second plane or first mixed increment CB78 tests respectively $2\eta-m\widetilde H$ or $4Z'-2l\eta-m\widetilde H$, $l$ odd, modulo eight. Its top forces $v_2(m)=u$, also when $\widetilde H$ is known only modulo four. All lost digits are thereby killed. At $S,F,U$ the critical correction contributes zero: the only nonzero $z$ at these generators is a multiple of the even $d'$. The original diagonal obstruction from an odd interior binomial therefore still rules out both tests for every nonpower.

For the two powers $k=4,8$, at $D_5$ the correction adds $4E$; in both cases its $b_3$ coefficient is four. Indeed $E=x^2y^2+xy^3$ for $k=4$, and $E=x^6y^2+x^5y^3+x^3y^5+xy^7$ for $k=8$. In either test the ordinary $b_3$ contribution vanishes modulo eight because $2^u\binom k3$ is a multiple of eight. Thus the translation target in row three is four. For a rational witness $Q=\sum Q_i b_i$, $S$ forces $Q_i\in4\mathbb Z_2$ for even $i$, and the row-one $F$ equation has zero target, giving $Q_1\in\mathbb Z_2$ since $v_2(5^2-1)=3$. For $k=4$ the translation step is four. The row-three coboundary from $Q_0,Q_1,Q_2$ is then zero modulo eight. For $k=8$ the step is two. The row-two target is a multiple of four by $4\mid\binom82$ and the correction $4E$. Its coboundary is $14Q_1$ modulo four, so $Q_1$ is even. The row-three coboundary has coefficients $8\binom83$, $4\binom72$, and $2\binom61$ on $Q_0,Q_1,Q_2$, respectively, so again it is zero modulo eight. This contradiction proves $c_{\rm pl}=1$ and $b'_{\rm mix}=0$. Restoring the markings gives the assertion.

**Depth two modulo four, including the critical row at six.** For even $d\ge6$ with $v_2(d)=1$ and $v$ odd, A32’s entries
$$
          (s,b,b_{\rm mix},w_2,w_3)=(d+2,1,1+\epsilon,d+2,d+3+\epsilon)
$$
hold for $n\ge d-1-h$, where $h=\lfloor\log_2(d-1)\rfloor$. Use the same signed basis as CB78 with $u=0$. The needed raw positive precision is just $d$, giving the divided relation $\widetilde H$ modulo four. At $d=6,n=3$ its signed coefficient acquires $2E_6/v'$, where $E_6=y^2(x^{k-2}+(x+y)^{k-2})$. This vector is unchanged by the sign-basis switch, has zero top, and is supported at even indices. When $n>3$ this correction vanishes modulo four. In all cases the top of the divided row has valuation one and the bottom is odd.

As above $\widetilde H$ has order one and the bottom quotient is primitive by the modulo-four tests. Positive plane order would require $2\eta-m\widetilde H=0$ modulo four up to rational coboundary. The top forces $m$ odd and then the $S,F$ bottom equation $dm h_k=0\bmod4$ fails. Thus $\bar\eta$ itself is primitive after removing $H'_{\rm sat}$. A positive mixed-normalized increment is therefore simply $2Z'-2l\eta-m\widetilde H=0$ modulo four up to rational coboundary, with $l$ odd. This clears just the one power of two in the relation; the valuation bounds the increment by one. The top requires odd $m$. The necessary diagonal equation is $2\mathbf1_{i=k}+dm h_i=0\bmod4$ at every even index. It fails on an interior binary digit for every nonpower. For a power of two every nonbottom coefficient is even and these equations hold. Choose $l=1$, $m$ odd satisfying the top row. The CB78 translation correction on the ordinary binomial rows works since $n\ge2$. For the extra $2E_6$ at six its nonzero translation targets have even index $i>0$ and are multiples of two. Dividing such a target by $2(k-i+1)$ gives an integral coefficient on $b_{i-1}$, fixed by $S,U$ and with $F$-coboundary zero modulo four since $i$ is even. Each translation step beyond the first has coefficient a multiple of $2^2$. For the second step this uses even $k-i$; at all steps $l\ge3$, $l-1-v_2(l)\ge1$. This gives the required witness and proves the entries.

At $d=6$ with $v$ even, A174’s full divisible-unit table also holds for all $n\ge3$. At the added precision-four boundary $n=3$ the effective precision-four polynomial is $P+2E_6$. The odd constant, all nonconstant parities and the valuation-one leading coefficient are as in the divisible case at four. The derivative ceiling and all-weight plane split carry over. The same coefficient calculation applies at the nonpowers with $n=3$. Thus the full table at depth six now covers all unit exponents whenever $8\mid k$.

## A lower mixed-order bound at every even depth and every weight

Let $d\ge4$ be even and put $e=\min(v_2(d),v_2(v))$. For both signs and every $4\mid k$, the original mixed order satisfies $b_{\rm mix}\ge e$, including unit exponents outside $d\mathbb Z_2$. In particular unbounded mixed order already occurs at **fixed weight on nondivisible unit exponents**, for example with $d=2^a$, $v=2^{a-1}$.

Indeed A181's cancellation of the actual cyclotomic row gives $\eta-KZ'\in2^e\Lambda$ with $v_2(K)=1$. All positive rows vanish modulo $2^e$ by its positive-root argument at precision $e\le v_2(d)$. Its explicit signed rational reference coboundary leaves coefficients divisible by $dc_2+vc_5$, hence by $2^e$. In $Q=\Lambda/H'_{\rm sat}$ write $\bar Z'=2^{b'} z$ with $z$ primitive. If $b'\ge e-1$, its image modulo the saturated $\bar\eta$-line is already divisible by $2^{e-1}$ (the case $e=0$ is immediate). Otherwise $\bar\eta/2^{b'+1}=(K/2)z+2^{e-b'-1}Y$ is primitive. Killing this vector makes $\bar Z'$ divisible by $2^{e-1}$ again. The original scaling adds one. This does not evaluate arbitrary lower-weight mixed orders on the nondivisible chambers.

There is also a fixed-weight upper bound in this nondivisible family. Write $a=v_2(d)$ and $K_{\rm abs}=k+1+v_2((k+1)!)$. If $K_{\rm abs}\le e<a$, then
$$
                         e\le b_{\rm mix}\le a .
$$
For the upper bound apply A181's Hodge-coordinate estimate to $H'=X^*-\rho Z'$. It requires $2^{a+1}>k$. The diagonal containment of A172 holds for every unit part, and AP65's first terms give $s'\ge d-K_{\rm abs}$, $v_2(\ell(H'))=d-1$, $v_2(\ell(Z'))=2d+k$ for the top unit logarithm divided by four. These estimates use only the valuation $d$ of $t$. A32 §2.4 gives primitive $Z'$ for $v_2(v)<a$. If $b'>0$, the multiplier of the primitive $H'/2^{s'}$ in the quotient test for $Z'$ is odd, so $b'\le d-1-s'\le K_{\rm abs}-1$. This bound holds also at $b'=0$. In particular $b'+1\le e$ and the earlier relation gives $c_{\rm pl}=\operatorname{ord}(\bar\eta)\ge b'+1$. For the valuation map on $Q$, the two primitive vectors $y=\bar\eta/2^{c_{\rm pl}}$ and $z$ have valuations $d/2^{c_{\rm pl}}$ and zero. If $z$ is divisible modulo $y$ at positive order $t_0$, the multiplier of $y$ must be odd, so $t_0\le a-c_{\rm pl}$ by valuation. The original scaling gives $b_{\rm mix}=1+b'+t_0\le a$. For fixed $k$ and $v_2(v)=a-1\ge K_{\rm abs}$ this leaves two consecutive possible values for the actual mixed order. [A172’s directional inverse for arbitrary unit parts](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/934a173aaa329cc77f01643fbdf5803fa9032158/checkpoints/F0-5c-A33-absolute-period-kernel.md) · [A32, §2.4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c79e72d0aa6e0c1473897feede7d03ab0b49c654/research/kummer-frobenius/A32/dyadic.md).

The remaining unit-exponent case at depth four has $v$ odd and $k\equiv4\pmod8$; the new complete depth-six range leaves $k\equiv4\pmod8$ open in general. At greater depths the next positive trace involves roots of valuation at most one. The unrestricted distinguished cyclotomic mean and independent marked finite-real lower bound remain open.

## Unbounded dyadic mixed order on A186's discounted radical family

For each sufficiently large real $H$, take A186's $z=\kappa H^{1/5}/(\log H)^2$ with fixed $\kappa>0$ small, and put
$$
 A=\left\lfloor\log_2\frac{\log H}{\log\log H}\right\rfloor .
$$
There exists a primitive positive $a+b=c$, with $a,c$ odd and $z$-smooth, and $(1-1/\log H)H<h=\log c\le H$, for which all three bounds hold on the same triple:
$$
 \log(c/b),\ v_2(b)\log 2\ \ge (2-o(1))z,\qquad
 \Delta-\sum_{p>z}(v_p(abc)-1)_+\log p\ \ge (3-o(1))z,
 \qquad \Delta=h-\log\operatorname{rad}(abc).
$$
In addition, the original dyadic mixed order is at least $A-1$ **simultaneously for every $4\mid k$**, and lies in $\{A-1,A\}$ for each $4\mid k$ satisfying $K_2(k+1)\le A-1$, in particular eventually at every fixed such weight. The actual dyadic unit exponent has $v_2(v)=A-1<v_2(d)=A$ here. A second family with $v\in d\mathbb Z_2$ instead gives $b_{\rm mix}=A$ for every $4\mid k$ with $K_2(k+1)\le A$, by A181. The two families can be constructed separately at each $H$. [A186's collision and discounted radical theorem](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/503076a7b35f36b67a8150b3237ac936dd0abeca/checkpoints/F0-5c-A34-discounted-radical.md) · [A181's fixed-weight equality](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/dee753ded025b1ada4a0b45c316da0e57eb9ce28/checkpoints/F0-5c-A33-subthreshold-dyadic.md).

**Calibrating the depth and the leading unit.** Let $M=2^{A+1}$, $B=A+3$, $G=2^{M+B}$ and use the smaller precursor height $H_0=H/(G\log H)$. Since $\log G=o(\log H)$, its logarithm is still $(1-o(1))\log H$. For the odd primes $S$ up to $z$, let $r=|S|$, $\vartheta_S=\sum_{p\in S}\log p$ and $N=\lfloor H_0/\vartheta_S\rfloor$. The PNT gives $r\sim z/\log z$, $\vartheta_S\sim z$ and $\log(N+1)=(4/5+o(1))\log H$. Hence $J=r\log(N+1)-2\log H=(4+o(1))z$. Partition the logs of the $(N+1)^r$ smooth exponent-box points into intervals of width $e^{-J/2}$ and record residues modulo $2^{\lfloor J/(2\log2)\rfloor}$. At most $(1+H_0)e^J<(N+1)^r$ labels occur. After removing the odd gcd, the colliding points give coprime $a_0<c_0$ with $h_0=\log c_0\le H_0$. Write $y=1-a_0/c_0$, $D_0=v_2(y)$. Then $0<y<e^{-J/2}$ and $D_0\log2\ge J/2-O(1)$.

Choose $0\le s<M$ with $D_0+s-4\equiv 2^A\pmod M$. Write $u=2^s w$, $w$ odd. For every $u\ge1$,
$$
 \frac{1-(1-y)^u}{uy}\equiv1\pmod {2^{D_0-1}},
$$
since its terms of degree $j-1\ge1$ have coefficients $(-1)^{j-1}\binom{u-1}{j-1}/j$ and $(j-1)D_0-v_2(j)\ge D_0-1$. Thus for $c=c_0^u$, $a=a_0^u$, $b=c-a$, the difference chart $\lambda=b/c$ has valuation $D_0+s$. The actual signed half-Tate parameter satisfies $\lambda=16t V(t)$ with $V\in1+t\mathbb Z_2[[t]]$. Consequently $d=v_2(t)=D_0+s-4$ and, since $d,D_0-1\ge B$ eventually,
$$
 \frac{t}{2^d}\equiv w\,\frac{y}{2^{D_0}}\pmod{2^B}.
$$
The chart is the small real chart as well because $b/c\le uy$ below. [A81's normalized Legendre chart](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c55237c91314bc6c64e27409e7fdb5257073c8d8/checkpoints/F0-5c-A16-relative-tate-moments.md).

Set the right side to $5^{2^{A-1}}\bmod 2^B$, determining one odd residue of $w$. The group $1+4\mathbb Z_2$ modulo $2^B$ is generated by $5$ with order $2^{B-2}$, so for $t=(-1)^\delta2^d5^v$ this forces $v_2(v)=A-1$. Setting the residue to $1$ instead forces $2^A\mid v$. In both cases choose the largest $u$ in the resulting residue class modulo $2^{s+B}$ below or equal to $H/h_0$. It is positive and $0\le H-u h_0<G h_0\le H/\log H$. Also $u\le H/\log2$, so $b/c\le uy$ gives the claimed cusp with loss $O(\log H)=o(z)$. The dyadic saving survives because $v_2(b)=D_0+s$. Coprimality and the unchanged smooth endpoints give the exact identity
$$
 \Delta-\sum_{p>z}(v_p(abc)-1)_+\log p
 =\log(c/b)-\log\operatorname{rad}(ac)+\sum_{p\le z}(v_p(b)-1)_+\log p.
$$
Using $\log\operatorname{rad}(ac)\le\vartheta_S$ and retaining just the dyadic saving gives the claimed surplus. The two local order conclusions now follow on the *actual* parameters from the preceding section and A181.

For any cutoffs $B_j\ge z$ at these actual heights, any $q_j\ge1$, $T_j>q_j$, and any weights, A186's distinguished residual inequality (2) survives pointwise. At each contributing $p>B_j$, the corrected depth is $d'_p=v_p(abc)$ and $(\min(d'_p,j^0_{p,k})-q_j)_+\le(v_p(abc)-1)_+$, including $j^0_{p,k}=\infty$. This controls its simultaneous window means by $\Delta-(3-o(1))z$. Applying this to a fixed-tolerance common band requires choosing $\kappa$ below its cutoff constant. On a growing band the displayed conclusion requires its actual lower cutoff to dominate the chosen $z$. No unconditional $o(h)$ estimate of those means or estimate for twice the full repeated-factor charge follows.

## Verification

Run the following command from the repository root, with the same digest-checked A32 dependency as CB78. The optional `--a32 /path/to/check_dyadic.py` selects an explicitly supplied copy of the pinned source.

```sh
python3 -B research/grh-comparison/check_critical_dyadic_root_trace.py
```

The standard-library program checks 36 exact square-root norm identities in $(\mathbb Z/2^B)[s]/(s^{2^h}-U)$ for signed units $U$, including nonsplit root algebras. The binomial series there has the integral expansion $\sqrt{1-4z}=1-2\sum_{i\ge1}\mathrm{Cat}_{i-1}z^i$, and $(1\pm s)^{2^h}$ is divisible by two, giving finite precision bounds. It additionally checks 200 exact determinants for the first two rational norms, 6,290 coefficients of the transfer differences, and 121 original-monomial rational-cohomology certificates on 26 inputs at depths four, six and eight. The latter use A32’s original monomial action and its independently verified primal witnesses or dual obstructions. They retain the actual root correction before the lattice division. The two permissible scalar residues modulo eight at depth eight are $K=2,6$; these test instances supplement the proof uniform in $v_2(K)=1$. [Checker](check_critical_dyadic_root_trace.py) · [Pinned A32 dependency](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c79e72d0aa6e0c1473897feede7d03ab0b49c654/computations/A32/check_dyadic.py).

The powered endpoint tests cover 96 exact calibrations on coprime powers of three and five, including both target exponents and both signs. The checker bounds the height error by integer inequalities and lifts the modular lambda product bit by bit. All 80 even-power cases attain the sharp binomial error valuation $D_0-1$. At extra digits all 96 actual half-nomes differ from $\lambda/16$, while attaining the prescribed unit residue. These tests check the local and height calculations independently of the asymptotic collision argument.

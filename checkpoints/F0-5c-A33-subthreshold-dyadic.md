# Dyadic mixed orders below the common weight threshold

Use $d\ge4$ even, $a=v_2(d)$, $k\ge4$ with $4\mid k$, $n=v_2(k)$ and $t=(-1)^\delta 2^d5^v$. Keep the original and normalized marked classes and notation of the complete dyadic table. The following three improvements cover weights outside its common threshold.

**1. Intervening exponents.** If $a\ge3$ and $1\le e=v_2(v)<a$, all five orders in the first chamber, equivalently $s'=d-1,\ b'=0,\ c_{\rm pl}=1,\ b'_{\rm mix}=a-2+\epsilon_k$, already hold for
$$
 n\ge d+a-2-e .
$$
For example $d=16,e=3$ needs only $n\ge15$, as opposed to $n\ge18$ for the common table.

Retain $\widetilde H=H'/2^{d-2}$, $d'=d/2^e$, and the $S,F,U,D_5$ coordinates from the intervening-exponent proof. The actual precision now available for $\widetilde H$ is $2^L$ with $L=a+1-e\ge2$: the raw norm requires $d-2+L=d+a-1-e\le n+1$. Thus
$$
 \widetilde H=z h-R_*c_2 b_k\bmod 2^L .
$$
The residues of $Z'$ modulo $2^{a+1}$ and of $\eta$ modulo $2^a$ are valid as before; in particular $n\ge d-1\ge 2a$ in this range. We may choose a representative of $\widetilde H$ which has top $D_5$-coefficient of valuation one, since this already holds for $h_0\bmod4$. The calculations of $s'$ and $b'$ require only this precision four. For the witnesses modulo two and four the support needed for the $D_5$-correction follows from $n\ge2a$ and $e<a$; at these levels, terms actually requiring translation correction for $s'$ use just $h\bmod2$, while $b'$ uses only its necessary top and bottom rows.

For the plane test put $J=2^{c+1}$, $c=1,2$. On the top row of $D_5$ only $2^{e+1}-m\widetilde H(D_5)_0$ occurs, so $v_2(m)\ge\min(e,c)$. For the mixed test write $J=2^{t_0+2}$, $1\le t_0\le a-1$, with $l$ odd. Here the top row forces
$$
 2^{e+1}l+m\widetilde H(D_5)_0=0\bmod J,\qquad
 v_2(m)\ge\min(e,t_0+1).
$$
Consequently the unknown error of order $2^L$ in $\widetilde H$ vanishes after multiplication by $m$ in both tests. For example $L+\min(e,t_0+1)\ge t_0+2$. These necessary conditions hold for every admissible rational coboundary because the translation leaves the top row zero. Thus in upper bounds one can replace $m\widetilde H$ by its known norm residue. For all lower bounds choose the same explicit $m$ of valuation $e$ as in the intervening-exponent theorem.

For these lower bounds the translation target $A\mathcal U-mh$ modulo $M=2^{a+1}$ is supported on indices divisible by $2^{a+e}$. Indeed $2^e$ divides both coefficients and for indices outside that threshold $v_2\binom{k}{j}\ge n-a-e+1\ge a+1-e$. The translation corrections and diagonal estimates of the intervening-exponent proof therefore apply unchanged. At the final upper test $J=M$ the top equation still determines $v_2(m)=e$ since $e<a$, leaving the same odd-binomial contradiction for nonpowers. This proves the claimed reduced threshold without assuming a larger root-constant modulus.

**2. The borderline $n=d-2$ with integral $v/d$.** Suppose $v\in d\mathbb Z_2$, $n=d-2$, and write $N=n+1-a$, $h=v_2(A_d(v)-v/d)$. The complete divisible-unit formula continues to hold if $k$ is not a power of two, or if $h\ge N$. In these two cases $b'=\min(N,h)$, the remaining orders being $s'=d-2,\ c_{\rm pl}=\min(a,b'+1),\ b'_{\rm mix}=\max(b',a-1)$.

Indeed $n+1=d-1$ now supplies $X_0=X^*/2^{d-2}\equiv c_5P\bmod2$ via the signed norm calculation. Its constant coefficient is still a unit, so $X_0$ and $H'/2^{d-2}$ are primitive by the same trivial-action or diagonal tests, which need only precision two. For a nonpower test up to the first failed level $B=\min(N,h)+1$; for $h\ge N$ test up to $B=N+1$. When $v/d$ is even, the same invariant top or constant condition forces $v_2(\lambda)\ge\min(h,B)\ge B-1$ in the quotient congruence $Z'-\lambda X_0$. Thus the precision-two norm suffices even at the last test. If $v/d$ is odd then $h=0$, so in the stated cases $k$ is a nonpower and the required precision is only two. The even-binomial obstruction for nonpowers, the $x/(2d)$ lower bound and the $F,U$ derivative ceiling now give $b'$. Here $n=d-2\ge a$, so the mixed-plane argument below applies. At $d=4$, for instance, this gives every nonpower weight $k\equiv4\bmod8$ and every even-divisible exponent $v\in4\mathbb Z_2$.

**3. The valuation split at much smaller weights.** Let $v\in d\mathbb Z_2$ and assume only $n\ge a$. Then for the actual single-relation quotient order $b'$, irrespective of its value or of $s'$, one has
$$
 c_{\rm pl}=\min(a,b'+1),\qquad b'_{\rm mix}=\max(b',a-1).
$$
Indeed in this argument the positive-row norms are needed only modulo $2^a$, and the root coefficients are constant there since $n+1\ge a$. Each positive logarithmic norm has depth at least $d-2\ge a$. Every $j>0$ binomial reference coordinate has valuation at least $n$, and the sign in the remaining $c_t e_0^k$ is a rational coboundary to the same precision. Hence $\eta-u Z'\in 2^a\Lambda$ with $v_2(u)=1$. Its quotient by $2^a$ has valuation $d/2^a$, a unit. After killing the saturated $H'$-line, the same primitive-pair computation gives the assertion. This proves the exact contribution of the third marked class at arbitrary higher even contact depths with $v_2(d)\le v_2(k)$; determining the two underlying single-relation orders still matters for absolute numerical values.

## Descending the positive-root trace further by canonical square roots

Define $g(d)=\lfloor\log_2(d-1)\rfloor-1$ for $d\ge4$. For a positive row, meaning an A113 signed parameter $w=\pm t^\ell$ with $\ell\ge1$, the rational norm formula for that row holds at each precision
$$
 N\le n+1+g(d).
$$
The cyclotomic row has no positive valuation, and retains its previous precision $n+1$.

Here is the finite-level argument. At precision $2^N$ the signed moving row is the trace from the scheme of $2^N$-th roots of $w$ of the Kummer class of $1-\alpha$ with equivariant coefficients
$P_j=(\ell e_0+(\epsilon+2j)e_1)^k$. Two indices congruent modulo $2^m$ have coefficients congruent modulo $2^{n+1+m}$, since
$v_2\binom{k}{i}+(m+1)i\ge n+1+m$ for every $i\ge1$. Thus the coefficient section descends through the power map to the $2^h$-th root scheme, where $h=\max(0,N-n-1)$. The projection formula for each finite étale root fiber and $\operatorname{Nm}(1-\alpha)=1-\alpha^{2^b}$ replace the original Kummer units by $1-\alpha$ at level $h$.

If $h=0$ this is the usual norm calculation. Otherwise $d/2^h>2$. After $j$ more descents, $0\le j<h$, the orbit at level $h-j$ carries coefficient $2^j P$ and Kummer unit
$$
 U_j(\alpha)=\exp\big(2^{-j}\log(1-\alpha)\big).
$$
Initially $U_0=1-\alpha$. One can take its canonical square root $U_{j+1}(\alpha)$ in the root's own field: $v_2(\alpha)=\ell d/2^{h-j}>2^{j+1}\ge j+2$, so both the log and exp converge and the latter is evaluated at valuation $>1$. The root is equivariant under all embeddings. Moving the extra factor of 2 from Kummer to the coefficient allows descent by one more root level, since $2^{j+1}(P_i-P_{i'})$ is zero modulo $2^N$ for indices congruent modulo $2^{h-j-1}$. On the two-root fiber over $\alpha^2$, the product of the new units at $\alpha$ and $-\alpha$ is exactly $U_{j+1}(\alpha^2)$ by the log identity. This also covers a nonsplit fiber by the field norm. Induction therefore gives the stated trace as the rational coefficient $2^hP_0$ times the Kummer class of the principal rational unit $U_h(w)$. In the 5-generator this is precisely $P_0\log_5(1-w)c_5$. Although $P_0$ itself need not be invariant at this modulus, $2^hP_0$ is invariant there, which is sufficient for the projection formula. No splitting-field descent allowance is being assumed or discarded.

Consequently part 1 holds more generally for
$$
 n\ge\max(2a,\ d+a-2-e-g(d)),\qquad 1\le e<a,\ a\ge3 .
$$
Indeed the only previous use of $n\ge d+a-2-e$ was the positive norm of $\widetilde H$ at $N=d+a-1-e$. Positive components of $Z'$ and $\eta$ need no larger precision, and $n\ge2a$ suffices for their original cyclotomic and reference calculations. The same argument for odd $v$ gives the deep table under $n\ge\max(2a+1,d+a-2-g(d))$, using the support threshold on $h\bmod2^{a+1}$ from the odd-exponent theorem.

For $v\in d\mathbb Z_2$, all five orders in the divisible-unit theorem hold when $n\ge\max(a,d-1-g(d))$. Only the mod-four residue of $X_0$ required positive raw precision $d$. For nonpowers, or at $h=v_2(A_d-v/d)\ge n+1-a$, the argument in part 2 uses only positive raw precision $d-1$, giving instead $n\ge\max(a,d-2-g(d))$. Throughout, the derivative ceiling uses $Z'$ only to its previously certified precision $n+1$. For example, at $d=8,n=5$ this completely determines the marked orders for each nonpower weight with that weight valuation and $v\in8\mathbb Z_2$; the earlier common threshold was $n=9$.

## The third mark for every weight divisible by four

In fact part 3 holds **without the assumption $n\ge a$**. For every $4\mid k$, every even $d\ge4$ and $v\in d\mathbb Z_2$, the two exact formulas for $c_{\rm pl}$ and $b'_{\rm mix}$ in terms of $b'$ remain valid. This includes any fixed weight at arbitrarily large contact depths.

To remove the weight condition, retain the actual cyclotomic class $c'_k$ in both columns: its coefficient in $\eta$ is $u$ of valuation $v_2(k+2)=1$, and its coefficient in $Z'$ is one. Hence it cancels *before reduction* in $\eta-u Z'$. All other terms apart from the reference $R$ are integral combinations of positive rows by A141/A146. The positive-root lemma applies at $N=a$ even if $n<a$. Indeed if $h=a-n-1>0$, then $d/2^h\ge2^{n+1}>2$. If $h\le0$ ordinary root constancy suffices. Every resulting norm has depth at least $d-2\ge a$ and so vanishes. No assertion about a cyclotomic norm outside its certified range is required.

For the reference, let $x=e_0/e_1-\delta$, $m=k+1$, $W=d c_2+v c_5$, so $c_t=W+\delta(\chi-1)/2$. The full binomial formula gives
$$
 R(g)=\frac{(x+2W(g)+\chi(g)\delta)^m-(x+\delta)^m}{2m}.
$$
The polynomial $Q_\delta=((x+\delta)^m-x^m)/(2m)$ has degree at most $k$; it is therefore an allowed rational cochain for the original coefficient. Its action is $gQ_\delta(x)=\chi^m Q_\delta((x+2W)/\chi)$. Direct subtraction gives
$$
 R(g)-(g-1)Q_\delta=\frac{(x+2W(g))^m-x^m}{2m}.
$$
All coefficients on the right are divisible by $W(g)$, since $m$ is odd. The original reference is integral at two and $W(g)\in2^a\mathbb Z_2$, so the displayed coboundary is integral and this class lies in $2^a\Lambda$. The primitive valuation splitting now follows exactly as in part 3, at every stated weight.

## Absolute mixed order at fixed weight and unbounded depth

There is also a numerical consequence when the weight is fixed, far below the preceding high-weight bounds. Use the actual AP63/AP65 rational positive-moment comparison and the corrected absolute inverse theorem. For $4\mid k$, $v\in d\mathbb Z_2$, set
$$
 K=K_2(k+1)=k+1+v_2((k+1)!).
$$
If $a=v_2(d)\ge K$, the original marked mixed order is exactly
$$
 \boxed{b_{\rm mix}=a .}
$$
In particular this holds at weight four for every $256\mid d$, with both signs and every $v\in d\mathbb Z_2$. The conclusion determines the mixed order even though the separate $s'$ and $b'$ need not have been evaluated.

Indeed $v_2(v_2(q))=a+1$, hence $2^{a+1}>k$. The directional inverse for the actual Hodge-frame lattice implies that it contains $\bigoplus_j2^{K+j+1}\mathbb Z_2b_j^H$. By AP65.1 and A136's $X=\pm (u_k/2)X^*$, the normalized coordinates of $X^*$ are $\pm2(-2)^j(k)_j F_j(t)$, where the odd-index series $F_j$ has integral dyadic coefficients and leading term $t$. All these coordinates have valuation at least $d+j+1$, giving $\operatorname{ord}_L X^*\ge d-K$. Since $H'=X^*-\rho Z'$, $v_2(\rho)=d+2$ and $Z'$ is integral, $s'\ge d-K$ as well.

Project to the top Kummer logarithm and divide its scalar by four, giving an integral linear functional $\ell$ on $L$, because the principal-unit logarithms on $\mathbb Q_2$ land in $4\mathbb Z_2$. AP65.1 gives $v_2(\ell(X^*))=d-1$. The cyclotomic bottom of $Z'$ projects to zero, and $G_0(t^2)$ in AP65.2 has exact valuation $2d$; since $v_2(u_k)=4$ and $v_2(Q_k)=1$ in this weight range, the top formula gives $v_2(\ell(Z'))=2d+k$. Thus $v_2(\ell(H'/2^{s'}))=d-1-s'\le K-1$. By A32 §2.4 the single class $Z'$ is primitive: its capped single order is zero since $a>v_2(k)$. If $b'>0$, quotient divisibility requires $Z'-mH'/2^{s'}\in2^{b'}L$ with $m$ odd. Applying $\ell$, its exact top valuation is $d-1-s'$ since $2d+k$ is larger. Hence $b'\le K-1$ (also true if $b'=0$). The unthresholded primitive valuation splitting gives $b'_{\rm mix}=\max(b',a-1)=a-1$. Restoring the original scale gives the formula.

**Reproduction.** The extra threshold modes of `check_intermediate_unit_dyadic.py` each verified 654 simultaneous rational witnesses and 534 necessary-row obstructions on the normalized finite systems. Run with `--reduced` or `--extended` for the two different boundary weight grids. The new `check_subthreshold_dyadic.py` verified 455 exact formal canonical-root product coefficients, 34,048 exact signed-reference coefficients and 162 finite generator-system certificates at subthreshold parameters. The derivative, period comparison, root-orbit projection, and all-depth assertions are proved above. The exact numerical check uses A32’s modular solver; its optional positional argument gives the directory containing the A32 program.

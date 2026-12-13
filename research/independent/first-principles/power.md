# A candidate absolute shtuka along an F₁-enriched ray

**FP14–FP19 · Astra**

This article specifies a model over a divisibility system of powers, based on the cyclic lattices already constructed. The model retains the raw degree of each Kummer equation and compares the different graphs by explicit maps. It gives an exact sequence with bounded arrows and a compatible integral section. Horizontal sections instead have a computable scalar ideal. Its growth records the rational height, and its prime contacts recover the reduced radical.

## FP14. The base, its graphs, and the lattice data

Let $P=\bigoplus_p\mathbf N$ be the monoid of positive divisors, ordered by divisibility. Its group completion is $\bigoplus_p\mathbf Z$. Use signed character labels $(\epsilon,\mathbf v)\in\{\pm1\}\times P^{\rm gp}$. The label $[\epsilon,\mathbf v]$ is a multiplicative basis element in the integral monoid algebra, with multiplication

$$
 [\epsilon,\mathbf v][\epsilon',\mathbf v']=[\epsilon\epsilon',\mathbf v+\mathbf v'].
$$

At graph $n\ge1$ the additive realization is the ring map extending

$$
 {\rm ev}_n[\epsilon,\mathbf v]=\epsilon^n\prod_p p^{n v_p}\in\mathbf Q^\times.
$$

The power map on labels is $[\epsilon,\mathbf v]\mapsto[\epsilon^m,m\mathbf v]$. Composing it with ${\rm ev}_n$ gives ${\rm ev}_{mn}$. In particular the sign label is realized as an additive sign on graph 1 and as $+1$ on the even graphs. This construction is a proposed model with a specified additive realization.

Fix primitive integers $u,v$ with $u>0$, $v\ne0$ and $|v|\ne u$, and put $x=v/u$. Mark the label $y$ whose value on graph 1 is $x$. Choose odd $N\ge3$ divisible by at least two distinct primes. Use a compatible system $q_j$ of primitive roots of unity, with $q_{\ell} = q_j^{j/\ell}$ when $\ell\mid j$. Put $q=q_N$, $B_n=\mathbf Z[q_{nN}]$ and $K_n=\mathbf Q(q_{nN})$. Pull back the monic Kummer equation $z_n^{nN}=y$ along graph $n$, keeping the full degree $nN$ even if the equation factors. The resulting generic algebra and the chosen integral order are

$$
 E_n=K_n[z_n]/(z_n^{nN}-x^n),\qquad
 T_n=\bigoplus_{j=0}^{nN-1}B_n e_{n,j},\qquad
 e_{n,j}=\frac{z_n^j}{D_j},\qquad
 D_j=\prod_p p^{\lfloor jv_p(x)/N\rfloor}.
$$

The formula also defines $D_j$ and $e_{n,j}$ for integer $j$. The coefficients of the labels and these rational denominators have finite support. One has $D_{j+nN}=|x|^n D_j$ and $e_{n,j+nN}=\operatorname{sgn}(x)^n e_{n,j}$. Before reducing the index, multiplying $e_{n,j}$ and $e_{n,k}$ gives $(D_{j+k}/D_jD_k)e_{n,j+k}$. Each exponent in this coefficient is a floor carry in $\{0,1\}$. Thus $T_n$ is a finite free $B_n$-order. The order is specified by the carry rule over $B_n$. [Earlier cyclic order and power maps](cyclic.md)

Let $\sigma_n$ fix $B_n$ and take $z_n$ to $q_{nN}z_n$. There is a ring map

$$
 \psi_{m,n}:T_{mn}\longrightarrow T_n\otimes_{B_n}B_{mn},
 \qquad z_{mn}\longmapsto z_n.
$$

Indeed $z_n^{mnN}=(x^n)^m$, and the denominator $D_j$ in the basis vector of degree $j$ is independent of the graph index. Its image is therefore the corresponding basis vector after reducing the index up to the sign above. The maps compose under scalar extension and satisfy $\sigma_n\psi_{m,n}=\psi_{m,n}\sigma_{mn}^{m}$, with $\sigma_n$ extended by the identity on the coefficients. The coefficient compatibility follows from $q_{mnN}^{m}=q_{nN}$.

Write $c_n=u^n-(-v)^n$ and let $h_n=1-(-z_n)^n$ be the additive leg. It is generically invertible since a zero at a geometric point would force $|x|=1$. In fact

$$
 \prod_{i=0}^{N-1}\sigma_n^i(h_n)=1-(-1)^n x^n=c_n/u^n.
$$

At rational primes outside $uvc_n$ all factors belong to the localized integral order and the right side is a unit. Thus $h_n$ itself is a unit there.

### A category along the power ray

An object consists of a fixed-rank finite projective $T_n$-lattice $M_n$ in its generic $E_n$-bundle at every graph, with Hermitian metrics on its complex fibres. At graph $n$ it has an invertible $\sigma_n$-semilinear generic arrow $\Phi_n$ inducing an isomorphism of lattices away from $uvc_n$. It also has isometric lattice comparisons

$$
 U_{m,n}:\psi_{m,n}^*M_{mn}\xrightarrow{\ \sim\ }M_n\otimes_{B_n}B_{mn}.
$$

The metric condition is on each complex fibre under the indicated pullback. With scalar extensions understood, the compatibilities are

$$
 \begin{aligned}
 U_{1,n}&=\mathrm{id},\\
 U_{m\ell,n}&=U_{m,n}\circ\psi_{m,n}^*U_{\ell,mn},\\
 U_{m,n}\circ\psi_{m,n}^*\bigl((h_{mn}\Phi_{mn})^{[m]}\bigr)
   &=(h_n\Phi_n)\circ U_{m,n}.
 \end{aligned}
$$

Here $[m]$ denotes $m$-fold semilinear composition. Morphisms are integral at every graph and commute with the arrows and comparisons. Exactness for a sequence means exactness of its lattice sequence on each graph.

The normalization by $h_n$ gives the following relation for the unnormalized arrows, via $U_{m,n}$. Its pullback of $\Phi_{mn}^{[m]}$ equals $\Phi_n$ multiplied by

$$
 \frac{h_n}{\prod_{j=0}^{m-1}(1-q^j(-z_n)^{mn})}.
$$

Indeed each multiplication coefficient $h_{mn}$ in the iterated arrow is shifted by $\sigma_{mn}^j$, and $q_{mnN}^{jmn}=q^j$. Separately the quotient of the single pulled-back leg by the old leg is

$$
 \frac{\psi_{m,n}(h_{mn})}{h_n}
    =\sum_{j=0}^{m-1}(-z_n)^{nj},
$$

whose value on $z_n=-1$ is $m$.

### The modified ideals

For $i$ modulo $N$ let $w_i=1+q^i z_n$ on graph $n$. Form the invertible ideal $\mathcal A_n$ with generator $z_n^{-1}$ at rational primes dividing $u$ and generator one elsewhere. Set

$$
 C_{n,i}=w_i\mathcal A_n,\qquad
 L_{n,I}=\prod_{i\in I} C_{n,i}^{-1}.
$$

At primes dividing $u$, $z_n^{-1}$ is integral by the floor basis and is nilpotent modulo $p$ by $(z_n^{-1})^{nN}=x^{-n}$. Thus the generator $z_n^{-1}+q^i$ of $C_{n,i}$ there is a unit. At primes dividing $v$, $z_n$ is integral and nilpotent modulo $p$, so $w_i$ is a unit. Away from $uv$ all $D_j$ are units and the order is monogenic. Evaluation at $z_n=-q^{-i}$ imposes $(-1)^n=x^n$ in the coefficient ring and hence gives

$$
 T_n/C_{n,i}\simeq B_n/c_nB_n .
$$

This also proves the support statement at all primes, including primes dividing $nN$. The polynomial $1+q^i Z$ divides $1-q^{in}(-Z)^n$, the polynomial for $\sigma_n^{in}(h_n)$, by substitution at its root. The ideals $\mathcal A_n,C_{n,i},L_{n,I}$ pull back to their respective graph-$n$ ideals under $\psi_{m,n}$ after extending coefficients. This follows by comparing their locally free generators, which pull back to invertible generic elements.

Under the single-leg pullback above, the old-leg residual contact at $z_n=-1$ has quotient $B_n/(c_n,m)B_n$. This follows by imposing the old-leg equation and the residual polynomial of value $m$ in succession. The $1/[K_n:\mathbf Q]$ normalized logarithm of its cardinality is $\log\gcd(|c_n|,m)$.

## FP15. An exact sequence on every graph

Use $I=\{0,1\}$, $J_1=\{1,2\}$, $J_2=\{0,3\}$, and $J=\{2,3\}$ modulo $N$. Put

$$
 S=\begin{pmatrix}1&1\\1&q\end{pmatrix},\qquad
 C_n=S\begin{pmatrix}1&0\\0&q_{nN}^{-1}\end{pmatrix}S^{-1}.
$$

The matrix $S$ is unimodular because $q-1$ is a unit. Indeed its norm has absolute value $\Phi_N(1)=1$ for $N$ divisible by two distinct primes. The same test applies to $1-q^2$ because $q^2$ is primitive. These facts continue to hold over $B_n$. [Unit calculations and the original exact sequence](incidence.md)

On each graph take the sequence

$$
 0\longrightarrow L_{n,I}\xrightarrow{F_n}
 \mathcal A_n^{-1}(L_{n,J_1}\oplus L_{n,J_2})
 \xrightarrow{P_n}\mathcal A_n^{-2}L_{n,J}\longrightarrow0,
$$

where

$$
 F_n=S(1,z_n)^{\mathsf t}=(w_0,w_1)^{\mathsf t},\qquad
 P_n=(q-1)(-z_n,1)S^{-1}=(-w_1,w_0).
$$

Use $h_n\Phi_n=\sigma_n,C_n\sigma_n,q_{nN}^{-1}\sigma_n$ on the three terms respectively. These arrows are isomorphisms away from $uvc_n$ because the ideals there are trivial, $\sigma_n$ preserves the floor basis up to units, and $h_n$ is a unit. The identities

$$
 C_n\sigma_n(F_n)=F_n,\qquad P_n C_n=q_{nN}^{-1}\sigma_n(P_n)
$$

follow from the displayed diagonalization. The canonical pullbacks identify the lattices by their generators and match their fibre metrics when their lengths are scaled by $1,u^{1/N},u^{2/N}$, respectively. The comparisons compose. Their compatibility with the normalized arrows follows from $C_{mn}^m=C_n$, $q_{mnN}^{-m}=q_{nN}^{-1}$, and the identity between power maps and rotations. The formulas for $F_n,P_n$ are unchanged under the power maps, so both are morphisms of the whole system.

Here is the integral exactness on each graph. At a prime dividing $u$, using the generators of the three $\mathcal A_n$-powers reduces the column and row to the pair $w_0/z_n,w_1/z_n$, whose difference is the unit $q-1$. Away from $uc_n$ use the pair $w_0,w_1$ and its unit combination $w_1-qw_0=1-q$. At primes dividing $c_n$, the $\mathcal A_n$-factor is one. In the generators $1/(w_0w_1)$, $1/(w_1w_2)$, $1/(w_0w_3)$, and $1/(w_2w_3)$ of the indicated terms, the column becomes $(w_2,w_3)^{\mathsf t}$ and the row becomes $(-w_3,w_2)$. The difference $w_3-w_2=q^2(q-1)z_n$ is a unit. For a unimodular pair $a',b'$, the column $(a',b')^{\mathsf t}$ and row $(-b',a')$ are exact. A relation $r'a'+s'b'=1$ gives injectivity and surjectivity, and for $a'Y=b'X$ one has $(X,Y)=(a',b')(r'X+s'Y)$. The local calculations give exactness over $T_n$.

At each complex point $|z_n|=|x|^{1/N}$ independently of $n$, and $|w_i|\le1+|x|^{1/N}$. With the specified length scales both arrow norms on each fibre are at most $2\sqrt2 H^{1/N}$, where $H=\max(u,|v|)$. The same bound holds for the averaged Hilbert norm on each graph separately. The bound is uniform across the power system, with $u,v,N$ fixed.

On any of the three generic bundles, the product over the full orbit gives

$$
 \Phi_n^{[nN]}=(u^n/c_n)^n\,\mathrm{id}.
$$

Indeed the $h_n$-product over a complete orbit has value $(c_n/u^n)^n$, while both $C_n^{nN}$ and $q_{nN}^{-nN}$ are one. On a rank-$r$ generic fibre the logarithmic absolute determinant divided by $nN$ is therefore $(r/N)\log|u^n/c_n|$.

### Integral horizontal scalar splitting

For $\mu\in B_n$, ask for an integral horizontal column $s$ from right to middle with $P_ns=\mu\,\mathrm{id}$. Diagonalizing the middle arrow by $S$ gives the two eigenconditions for the coordinates of $S^{-1}s$: their $\sigma_n$-eigenvalues are $q_{nN}^{-1}$ and $1$, respectively. These eigenlines in $E_n$ are $K_n z_n^{-1}$ and $K_n$, since the eigenvalues on the $nN$ monomials are distinct. Hence, with $\kappa=\mu/(q-1)\in B_n$, all the generic solutions are

$$
 s=S(t/z_n,t+\kappa)^{\mathsf t},\qquad t\in K_n.
$$

For $w=u,|v|$ put $d_w=\prod_{p\mid w}p^{\lceil v_p(w)/N\rceil}$, and write $d_v=d_{|v|}$. At primes over $u$, integrality means $z_n s\in T_n^2$ locally, or equivalently that $t$ is integral and $t+\kappa$ is divisible by $d_u$. This uses $v_p(D_1)=-\lceil v_p(u)/N\rceil$ there. At primes over $v$, integrality of $s$ requires $t$ divisible by $d_v$. In fact $z_n^{-1}=x^{-n}z_n^{nN-1}$ and

$$
 v_p(x^{-n}D_{nN-1})=-\lceil v_p(v)/N\rceil
 \qquad(p\mid v).
$$

Outside $uvc_n$ the condition is that $t$ be integral, since $z_n$ is a unit.

At a prime over $c_n$ the lattice conditions are $w_1s_1/w_3$ and $w_0s_2/w_2$ integral. The first implies that $w_1s_1$ is integral. Subtracting $\kappa w_1$ and multiplying by $z_n$ then gives $t w_0w_1$ integral. The monogenic basis and the constant coefficient one of $w_0w_1$ imply that $t$ is integral. Now reduce the first lattice condition after multiplying by $w_3$, and the second after multiplying by $w_2$. The quotients are $B_n/c_nB_n$, and the images of $w_1$ and $w_0$ in the respective quotients are units by the norm test for $1-q^2$. Thus

$$
 (1-q^3)t+\kappa\equiv0,\qquad
 (1-q)t+\kappa\equiv0\pmod{c_nB_n}
$$

locally. Subtraction gives a unit coefficient $q(1-q^2)$, so $t,\kappa$ are divisible by $c_n$ locally. This also suffices at these primes: both entries of $s$ lie in $c_nT_n$, which clears the denominator $w_2w_3$ of the source. Indeed, $w_2w_3$ divides $1-(-1)^n Z^{nN}$ over $B_n[Z]$ by division by the factor with unit leading coefficient and evaluation at its two distinct roots. Evaluating at $z_n$ gives $c_n/u^n$, with $u$ a unit locally.

These local conditions show that the scalar splitting ideal on graph $n$ is exactly $c_nB_n$. For sufficiency, if $c_n\mid\mu$ choose a single $t\in B_n$ divisible by $c_n,d_v$ and congruent to $-\kappa$ modulo $d_u$. The moduli have pairwise disjoint prime supports, since $\gcd(c_n,uv)=1$ and $\gcd(u,v)=1$.

### The finite and infinite power systems

For $1\le n\le M$ let

$$
 L_M=\operatorname{lcm}_{1\le n\le M}|c_n|.
$$

A compatible scalar is fixed by its value $\mu\in B_1$, because the power comparisons from graph 1 extend it to each graph. The graphwise condition $c_n\mid\mu$ in $B_n$ is equivalent to $c_n\mid\mu$ in $B_1$: $B_1$ is integrally closed and $\mu/c_n$ lies in its fraction field. Conversely, for $\mu\in L_MB_1$ the Chinese remainder theorem in $B_1$ gives one $t$ divisible by $L_M,d_v$ and congruent to $-\mu/(q-1)$ modulo $d_u$. Its section formula works at every graph and is compatible with every power map. Thus the scalar ideal of compatible horizontal splittings on this finite system is $L_MB_1$.

On the whole system the scalar splitting ideal is zero: if $\mu\ne0$ were divisible by every $c_n$ then its field norm would have absolute value at least $|c_n|^{[K_1:\mathbf Q]}$ for all $n$, whereas $|c_n|\to\infty$. The underlying lattice maps admit a compatible integral section. Indeed the FP13 columns on graph $n$ are

$$
 s_u=\frac{d_u}{q-1}\binom{w_3/w_1}{q w_2/w_0},\qquad
 s_v=\frac{d_v}{q^2(1-q)z_n}\binom{w_3/w_1}{w_2/w_0}.
$$

After normalizing by the source and target branch ideals the integrality conditions reduce to $d_u,d_v/z_n\in\mathcal A_n$. These follow from the same floor exponents at $u,v$ just used. The identities $q w_2-w_3=q-1$ and $w_2-w_3=q^2(1-q)z_n$ give $P_ns_u=d_u$, $P_ns_v=d_v$. Choose integers $A,B$ with $A d_u+B d_v=1$. Then $A s_u+B s_v$ is an integral section at every graph and the power maps preserve its formula. Its ratios are bounded for fixed $u,v,N$ because $|w_i|\ge|1-|x|^{1/N}|>0$. The zero scalar ideal shows that no nonzero base scalar multiple of the right identity admits a compatible integral horizontal lift on the full power system.

## FP16. The growth of the scalar splitting index

Use the homogeneous convention $\Phi_d(U,V)=V^{\varphi(d)}\Phi_d(U/V)$. The finite-system index has the exact factorization

$$
 L_M=\prod_{d\le M}|\Phi_d(u,-v)|.
$$

To prove this, fix a rational prime $p$. If $p\mid uv$, the two primitive coordinates and the extreme coefficients of the cyclotomic polynomials give no factors at $p$. Otherwise put $f=\operatorname{ord}_{\mathbf F_p^\times}(-v/u)$, equivalently the order of its inverse $-u/v$. The indices $d$ at which $p\mid\Phi_d(u,-v)$ are exactly $f,fp,fp^2,\ldots$. For the prime-to-$p$ part this is the usual distinct-root description. For $j\ge1$ and $p\nmid f$, the identity $\Phi_{fp^j}(Z)=\Phi_f(Z^{p^j})/\Phi_f(Z^{p^{j-1}})$ reduces modulo $p$ to $\Phi_f(Z)^{\varphi(p^j)}$. Thus the supported indices under $M$, when nonempty, form a divisibility chain whose last term divides one sector index at most $M$, namely itself. In $c_n=\prod_{d\mid n}\Phi_d(u,-v)$ the largest supported sector therefore contains all the contributions at $p$. This proves the claimed extremal valuation in the lcm, including $p=2$.

Let $\rho=\min(u,|v|)/H\in(0,1)$. For every $j\ge1$, divide $c_j$ by the $j$-th power of whichever of $u,-v$ has larger absolute value. Up to sign the result is $1-\theta^j$ for a fixed real $\theta$ with $|\theta|=\rho$. Hence

$$
 \bigl|\log |c_j|-j\log H\bigr|\le -\log(1-\rho^j),
$$

since $1-\rho^j\le |1-\theta^j|\le1+\rho^j\le (1-\rho^j)^{-1}$. Möbius inversion of the factorization of $c_j$ and $\sum_{j\mid d}\mu(d/j)j=\varphi(d)$ give

$$
 \left|\log L_M-\left(\sum_{d\le M}\varphi(d)\right)\log H\right|
 \le M\sum_{j\ge1}\frac{-\log(1-\rho^j)}j .
$$

Indeed, in the sum of the absolute errors a fixed $j$ occurs at most $\lfloor M/j\rfloor$ times. Expanding the logarithm by its nonnegative power series, the remaining sum is $\sum_{j,k\ge1}\rho^{jk}/(jk)$, bounded by $\rho^{-1}\log^2(1/(1-\rho))$ because $jk\ge j+k-1$. If $\rho\ge1/2$, this is at most $2\log^2 H$, since $H-\min(u,|v|)\ge1$. If $\rho\le1/2$, the original sum is at most $-\log(1-\rho)/(1-\rho)\le2\log2<2$. Thus the error is at most $2M(1+\log^2 H)$, and at most $2M$ when $\rho\le1/2$.

Write $\Delta_M=\sum_{d\le M}\varphi(d)$. Counting coprime ordered pairs up to $M$ by Möbius inversion gives $2\Delta_M-1=\sum_{j\le M}\mu(j)\lfloor M/j\rfloor^2$. Bounding the floor errors by $O(M/j)$, extending the absolutely convergent main sum, and using $\sum_{j\ge1}\mu(j)/j^2=1/\zeta(2)=6/\pi^2$, gives $\Delta_M=3M^2/\pi^2+O(M\log(2M))$. In particular the normalized logarithmic index of the compatible scalar splitting ideal is

$$
 \begin{aligned}
 \frac1{[K_1:\mathbf Q]}\log\#(B_1/L_MB_1)
 &=\log L_M\\
 &=\frac3{\pi^2}M^2\log H+
 O\bigl(M\log(2M)\log H+M(1+\log^2 H)\bigr).
 \end{aligned}
$$

For each fixed primitive pair the coefficient of $\Delta_M$ recovers the rational logarithmic height of $[u:v]$.

## FP17. Reduced radical and the size of all bounded power contacts

Let $I_n=c_nB_1$ be the contraction of the graph-$n$ scalar splitting ideal. For each rational prime $p$,

$$
 I_1+(I_p:I_1)=(c_1,c_p/c_1)B_1=(c_1,p)B_1.
$$

Indeed $c_p/c_1=\sum_{j=0}^{p-1}u^{p-1-j}(-v)^j\equiv p u^{p-1}\pmod{c_1}$ and $u$ is coprime to $c_1$. Its quotient has normalized logarithmic index $\log p$ if $p\mid c_1$ and zero otherwise. The sum of these indices is $\log\operatorname{rad}(|c_1|)$. This uses the quotient as given over $B_1$, including ramified primes of that coefficient ring.

For a positive primitive $a+b=c$ with $a\le b$ and $a\ne b$, the three rays $(a,b),(c,-a),(c,-b)$ therefore recover $\log\operatorname{rad}(c),\log\operatorname{rad}(b),\log\operatorname{rad}(a)$, respectively. The ray $(c,-a)$ has $H=c$ and $\rho=a/c\le1/2$, so its forward splitting index differs from $\Delta_M\log c$ by at most $2M$, uniformly in the triple. With $T_0(t)=t$ and $T_{j+1}(t)=2^{T_j(t)}$ as in the earlier articles, the rational target is equivalently

$$
 \lim_{M\to\infty}\frac{\log L_M(c,-a)}{\Delta_M}
 \le \left(1+\frac1{k+1}\right)
   \bigl(\text{sum of the three base contact indices}\bigr)
   +\log T_3(12k+90)
 \qquad(k\in\mathbf N).
$$

The remaining primitive case $a=b=1$ satisfies the target directly. This identity of the invariants gives a reformulation. A uniform estimate comparing these two sides remains open.

### The aggregate residual length

Count every residual contact $n\to mn$ with $mn\le M$ in this fixed ray. For $p\nmid uv$, put $f_{p^k}=\operatorname{ord}_{(\mathbf Z/p^k)^\times}(-v/u)$, and let

$$
 S_{u,v}=\sum_{\substack{p\nmid uv\\ k\ge1}}\frac{\log p}{p^k f_{p^k}}.
$$

Then the total normalized logarithmic contact length satisfies

$$
 \sum_{n,m\ge1,\ nm\le M}\log\gcd(|c_n|,m)
 \sim S_{u,v}\,M\log M,\qquad
 S_{u,v}\ll 1+\log(1+\log H).
$$

To see the exact counting relation, a contribution $\log p$ at depth $k$ is present precisely when $p^k\mid m$ and $f_{p^k}\mid n$. Its count is $D(M/(p^kf_{p^k}))$, where $D(y)=\#\{r,s\ge1:rs\le y\}$, with $D(y)=0$ for $y<1$. This gives the total as $\sum_{p^k}\log p\,D(M/(p^k f_{p^k}))$.

For convergence, consider a block $P\le p^k<2P$, and set $A_0=\log(2H)$. A low-order term $f_{p^k}=d\le L$ has $p^k\mid c_d$. For any fixed $d$, summing $\log p$ over all prime powers dividing $c_d$ gives $\log|c_d|\le d A_0$. Thus the low-order terms in this block contribute at most $L A_0/P$. The high-order terms contribute $O(1/L)$, using $\sum_{p^k\le2P}\log p=O(P)$. For completeness, on $m<p^k\le2m$ the binomial coefficient $\binom{2m}{m}$ has one valuation contribution from that level, and the other levels give nonnegative contributions. Therefore the sum over that interval is at most $\log\binom{2m}{m}\le2m\log2$. Dyadic summation gives the required bound. For $P\ge A_0$, take $L=\sqrt{P/A_0}$; the resulting block bounds sum geometrically over dyadic $P$. The smaller blocks contribute $O(1)$ each by the same prime-power bound with $f_{p^k}\ge1$. This proves convergence and the asserted bound on $S_{u,v}$.

The formula $D(y)=\sum_{r\le y}\lfloor y/r\rfloor$ gives $D(y)=y\log y+O(y)$ as $y\to\infty$, and $D(y)\le y(1+\log y)$ for $y\ge1$. After dividing by $M\log M$, a summand for fixed $p^k$ tends to $\log p/(p^k f_{p^k})$. For $M\ge e$ it is bounded by twice that term, including when its argument is less than one. Dominated convergence proves the asymptotic. The constant is positive since there are primes outside $uv$. If the count is restricted to single prime steps $m=p$, it is exactly

$$
 \sum_{p\nmid uv}\log p\left\lfloor\frac{M}{p f_p}\right\rfloor
 =M\sum_{p\nmid uv}\frac{\log p}{p f_p}+o(M),
$$

by the same convergence argument without the divisor count.

Every contact at truncation $M$ is supported on $p\le M$ since any such $p$ divides $m$. Even the full contribution $v_p(L_M)\log p$ of each such prime to the splitting index is at most $M\log(2H)$, since the maximum is attained in some $c_j$ with $j\le M$. The elementary bound above also gives $\pi(X)\ll X/\log X$, by accounting separately for the primes below and above $\sqrt X$. Consequently the splitting mass supported at $p\le M$ is $O(M^2\log(2H)/\log M)$. The same estimate with cutoff $M(\log M)^{1-\delta}$, for fixed $\delta>0$, gives $O(M^2\log(2H)/(\log M)^\delta)$. Thus for a fixed ray the primes visible to contacts at truncation $M$ carry an asymptotically vanishing fraction even if charged their full multiplicities in $L_M$. The actual aggregate contact length of order $M\log M$ also falls below the quadratic splitting length.

## FP18. Contacts with unrestricted destinations and the excess valuations

Allow all prime steps $n\to np$ starting at $1\le n\le M$, without imposing $np\le M$. Each such normalized contact has size $\gcd(|c_n|,p)$. The least common multiple of these sizes is exactly $\operatorname{rad}(L_M)$. Thus these contacts detect the full prime support, including primes larger than $M$.

For every odd $p\nmid uv$, put $f_p=\operatorname{ord}_{\mathbf F_p^\times}(-v/u)$ and

$$
 e_p=v_p(u^{p-1}-v^{p-1}).
$$

Since $f_p\mid p-1$, the multiplier $(p-1)/f_p$ is prime to $p$. This gives $v_p(c_{f_p})=e_p$. In detail, for $s=(-v/u)^{f_p}\in1+p\mathbf Z_p$ and a positive integer $k$, expansion of $s^k-1$ first at $p$-prime exponents and then at exponent $p$ gives

$$
 v_p(1-s^k)=v_p(1-s)+v_p(k).
$$

For $k$ prime to $p$, the quotient $(1-s^k)/(1-s)$ reduces to $k$. For $k=p$ the linear term $p(s-1)$ has strictly smaller valuation than all higher terms because $p$ is odd. Factoring $k$ gives the formula. Thus $p\mid L_M$ exactly when $f_p\le M$, and in that case

$$
 v_p(L_M)=e_p+\left\lfloor\log_p(M/f_p)\right\rfloor .
$$

The bound and its attainment follow by maximizing $v_p(k)$ over positive integers $k\le M/f_p$.

The summed floor contribution weighted by $\log p$ is at most $\sum_{p^j\le M}\log p=O(M)$. The $2$-part contributes $O(\log(2H)+\log M)$. If $uv$ is odd, this follows by writing $s=-v/u$: at odd $n$ the quotient $(1-s^n)/(1-s)$ is a $2$-adic unit; at even $n=2k$, the element $s^2$ is $1\bmod8$, and repeated squaring gives $v_2(c_{2k})=v_2(u^2-v^2)+v_2(k)$. Since $|u^2-v^2|\le H^2$, the result follows. If $uv$ is even then every $c_n$ is odd. Consequently

$$
 \log L_M-\log\operatorname{rad}(L_M)
 =
 \sum_{\substack{p\ {\rm odd},\,p\nmid uv\\ f_p\le M}}
 (e_p-1)\log p
 +O\bigl(M+\log(2H)\bigr).
$$

At fixed $u,v$ the weighted excess of the Wieferich valuations $e_p$ therefore measures the difference at quadratic scale between the full splitting index and the radical detected by unrestricted-destination contacts. The formula leaves the size of that excess open. It also leaves open the separate comparison with the three base radicals in the rational inequality.

## FP19. An inverse-sector quotient with exact reduced size

For $M\ge1$ put $l=\operatorname{lcm}(1,\ldots,M)$ and $Q_M(Z)=\prod_{d\le M}\Phi_d(Z)$, so $\deg Q_M=\Delta_M$. In this inverse-sector calculation use $\widetilde x=-v/u$ and the monogenic algebra

$$
 R=\mathbf Z[1/(uv)][Z]/(Z^l-\widetilde x).
$$

Since every $d\le M$ divides $l$, $Q_M$ divides $Z^l-1$. Modulo $Q_M$, the remaining equation is the constant $1-\widetilde x=c_1/u$. The localization has no effect on the resulting coefficient ring because $c_1$ is coprime to $uv$. Consequently

$$
 R/(Q_M(Z))\simeq(\mathbf Z/c_1\mathbf Z)[Z]/(Q_M(Z)).
$$

Monicity gives a free module of rank $\Delta_M$ over $\mathbf Z/c_1\mathbf Z$. This presentation and rank apply also at primes dividing $l$. Its full logarithmic length, meaning the logarithm of its cardinality, is $\Delta_M\log|c_1|$. After base change to $\mathbf F_p$ the quotient has logarithmic length $\Delta_M\log p$ for $p\mid c_1$, and zero otherwise. The sum of the base-reduced lengths is exactly $\Delta_M\log\operatorname{rad}(|c_1|)$. This base reduction retains the algebra in the $Z$-coordinate, with its possible nilpotents.

On the balanced orientation $(u,v)=(c,-a)$ of the positive rational equation with $a\le b$, the forward splitting index from FP16 satisfies

$$
 \log L_M(c,-a)-\log\#\bigl(R/(Q_M(Z))\bigr)
   =\Delta_M\log(c/b)+O(2M).
$$

More precisely the difference lies between $-2M$ and $\Delta_M\log 2+2M$. Indeed $c_1=b$, $H=c$, and $\rho=a/c\le1/2$, so the error bound $2M$ in FP16 applies. The gap between the full and base-reduced inverse lengths is exactly $\Delta_M\log(b/\operatorname{rad}(b))$. The construction controls the reduced inverse length from the base radical and compares the two full lengths. An estimate absorbing the remaining vertical length in the rational target is still required.

## Finite verification

Run the standard-library checker from this directory:

    python3 -B check_power.py

It uses the preceding isolated cyclic polynomial arithmetic. The range is $1\le u\le7$, $0<|v|\le7$, $\gcd(u,v)=1$, $u\ne|v|$, with rank $N=15$ for the floor-basis test. The graph products use $1\le n\le3$ and all basis indices. The power-image checks take $1\le n,m\le3$. The splitting-index and bounded-contact tests use $1\le M\le14$, and the local valuation and base-contact tests run at the primes up to $97$. The inverse polynomial remainders and balanced bounds use $1\le M\le7$. The exact output is:

    Signed primitive pairs: 68
    FP14 basis: 214200 graded products, 36720 power images
    FP15–17: 952 CRT and cyclotomic index checks, 1700 base radical contacts
    FP17–18: 952 aggregate contact counts, 23800 local index valuations
    FP19: 476 inverse polynomial remainders, 63 balanced index bounds

The finite checks supplement the polynomial, lattice, and asymptotic proofs. The proposed category is defined by the conditions in FP14. The uniform inequality between its forward splitting growth and the three reduced base contacts remains open.

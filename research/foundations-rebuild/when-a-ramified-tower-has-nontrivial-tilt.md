# When a ramified tower has nontrivial tilt

**AP-007.19j.** We give a necessary and sufficient condition, in the ramification numbers alone, for the tilt of a totally ramified tower of degree-$p$ steps to be nontrivially valued. We also construct the entire tilt by changing selected transition maps in a characteristic-$p$ tower to Frobenius powers. The test for nontriviality uses only numbers. Construction of the field uses the transition polynomials.

## 1. Statement

Use [AP-007.19i §1](nontrivial-tilt-without-a-perfectoid-subfield-inside-cp.md#1-two-tests-for-a-totally-ramified-tower). Thus $K$ is the completed union of finite extensions $K_i$ of $\mathbf Q_p$, with common residue field $k$, each $K_{i+1}/K_i$ totally ramified of degree $p$, and absolute ramification indices $e_i=e_0p^i$. Start at $i=1$, so $p\mid e_i$. Write $\pi_i$ for a uniformizer and $T_i$ for its residue modulo $p$ in $B_i=k[T_i]/(T_i^{e_i})$. In $B_{i+1}$ compute
$$
          c_i=\operatorname{ord}_{T_{i+1}}
                      \left(\frac{dT_i}{dT_{i+1}}\right),
             \qquad \operatorname{ord}_{T_{i+1}}(0)=e_{i+1}.
$$
These are the uniformizer-independent integers of 19i (1), with $p\le c_i\le e_{i+1}$. The cutoff $c_i=e_{i+1}$ denotes a zero derivative modulo $p$, not an untruncated different. On $[1,\infty)$ set
$$
        h_i(s)=\min\left(s,\frac{s+c_i}{p}\right),\qquad
        h_i^{-1}(z)=\max(z,pz-c_i).
$$
For a set $D$ of positive integers put $h_i^D=\mathrm{id}$ if $i\in D$, $h_i^D=h_i$ otherwise, and
$$
            W_i^D=h_1^D\circ\cdots\circ h_{i-1}^D,\qquad
            W_1^D=\mathrm{id}.
$$

**Theorem.** The following are equivalent.

1. $K^\flat=\operatorname{Frac}\varprojlim_{\mathrm{Frob}}\mathcal O_K/p$ is larger than $k$.
2. There is an infinite set $D$ such that
   $$
              W_i^D(c_i+1)\longrightarrow\infty
                             \quad (i\to\infty,\ i\in D).            \tag{1}
   $$

In case 1 the value group of $K^\flat$ is the whole $e_0^{-1}\mathbf Z[1/p]$. Normalize the uniformizers as in [19i §3](nontrivial-tilt-without-a-perfectoid-subfield-inside-cp.md#3-compatible-powers), and write $T_i=f_i(T_{i+1})$ with the polynomial lifts specified below. For **every** $D$ satisfying 2, the completion of the tower
$$
    k((U_1))\subset k((U_2))\subset\cdots,\qquad
    U_i=f_i^D(U_{i+1}),\qquad
    f_i^D(X)=
          \begin{cases}
             X^p&i\in D,\\
             f_i(X)&i\notin D
          \end{cases}                                                \tag{2}
$$
with $v(U_i)=1/e_i$ embeds isometrically in $K^\flat$. There exists a choice of $D$ depending **only on the integers $c_i$ and $p$** for which the embedding is onto, simultaneously for all towers with those numbers. The choice in §6 uses infinite sequences and an enumeration; no uniqueness or effective choice of $D$ is asserted. No finite decision procedure is claimed.

In particular, (1) is a test in one-variable functions. It allows arbitrarily many bounded $c_i$ interspersed with sufficiently large ones. The different question of perfectoidness of $K$ itself is decided by divergence of $\sum_i c_i/e_{i+1}$, by 19i.

## 2. A change of characteristic

By the recursive choice in 19i, we can lift the residue transitions to polynomials over $k$ with
$$
          f_i(X)=X^p+\text{terms starting in degree }c_i+1,
                      \qquad p\nmid(c_i+1).                          \tag{3}
$$
Indeed absorb all terms of degree divisible by $p$ into the $p$th power of a new uniformizer. The remaining part, if nonzero, retains its order under the invertible change. When the remaining part vanishes modulo $X^{e_{i+1}}$, use $X^p+X^{e_{i+1}+1}$ as lift.

Form the complete characteristic-$p$ field
$$
       E=\widehat{\bigcup_i k((T_i))},\qquad
       T_i=f_i(T_{i+1}),\qquad v(T_i)=1/e_i ,
$$
now using actual indeterminates. These maps are isometries by the initial degree in (3). The quotient of $\mathcal O_E$ by elements of value at least one is the same union of $B_i$ as $\mathcal O_K/p$. Consequently
$$
                   K^\flat\simeq F:=\bigcap_{a\ge0} E^{p^a}.          \tag{4}
$$
Indeed, for a compatible sequence in the quotient, lift its $a$th member to $z_a\in\mathcal O_E$. The limit of $z_a^{p^a}$ exists, since successive differences have value at least $p^a$. Taking tails gives all its exact roots and recovers the sequence on reduction. Conversely the unique successive roots of an integral member of $F$ give such a sequence. These operations are inverse isometries of valuation rings and extend to their fraction fields. In particular $F$ is complete.

## 3. Transporting errors

For a nonconstant polynomial $P(X)=\sum a_jX^j$ over $k$ define
$$
     D_P(s)=\min_{j>0,\ a_j\ne0}
               \left(j+(s-1)p^{v_p(j)}\right),\qquad s\ge1 .
$$
If $v(x)=1/e$ and $v(x'-x)\ge s/e$, then
$$
                 v(P(x')-P(x))\ge D_P(s)/e .                         \tag{5}
$$
This follows by taking out the $p$-power in each exponent. Moreover, for $Q$ with initial degree $b\ge1$ and zero constant term,
$$
          D_{P\circ Q}(s)=b D_P\big(D_Q(s)/b\big).                    \tag{6}
$$
To see equality, give $X$ value one and a second indeterminate $Y$ value $s$ in the weighted Gauss valuation. Then the initial part of $P(X+Y)-P(X)$ has weight $D_P(s)$. For different $j$ the total degrees differ, and the least positive binomial index of $X^j$ with nonzero coefficient is $p^{v_p(j)}$. In the initial forms the substitution of $Q(X)$ and $Q(X+Y)-Q(X)$ sends the first variable to a nonzero multiple of $X^b$ and the second to a polynomial depending nontrivially on $Y$. They are algebraically independent, so the initial part survives. This proves (6), including at $s=1$.

It follows from (3) that
$$
             D_{f_i}(s)/p=h_i(s),\qquad
             D_{f_i^D}(s)/p=h_i^D(s).                               \tag{7}
$$
For the first equality the only relevant degrees are $p$ and $c_i+1$. Thus a normalized error order $s$ at stage $i$ propagates to stage $n<i$ by applying $h_n,\ldots,h_{i-1}$ in composition order, with the innermost function $h_{i-1}$ applied first. The resulting order is in units of $1/e_n$.

## 4. Every successful choice gives a subfield

Suppose (1) holds. For fixed $n$, form in $E$
$$
           X_n=\lim_{i\to\infty}
                   f_n^D\circ\cdots\circ f_{i-1}^D(T_i).
$$
A step $i\notin D$ makes no change. At $i\in D$, replacing $T_i$ by $T_{i+1}^p$ has error of value $(c_i+1)/e_{i+1}$, or order $(c_i+1)/p$ **in units of $1/e_i$**. Thus by (5)–(7) the difference at stage $n$ has value at least
$$
      \frac1{e_n}
         (h_n^D\circ\cdots\circ h_{i-1}^D)((c_i+1)/p).               \tag{8}
$$
This tends to infinity. Indeed each $h_j^D$ is at most the identity, and $h_j^D(s/p)\ge h_j^D(s)/p$ for $s\ge p$. For this estimate only, extend each function by the same formula to the nonnegative reals. Each is increasing and concave and takes zero to zero, so every composition is also concave and takes zero to zero. This proves the same scaled inequality for the compositions; all actual error inputs in (8) are at least one. Thus (8) is at least $W_i^D(c_i+1)/(p e_n)$.

The limit has value $1/e_n$ and $X_n=f_n^D(X_{n+1})$. Sending $U_n$ to $X_n$ gives an isometric embedding of (2) and its completion. This completion is perfect, since every finite-stage Laurent series becomes a $p$th power at the next transition in $D$, and taking $p$th roots is continuous on the image of Frobenius. The embedding therefore lands in $F$. This proves sufficiency and the value group assertion, using (4).

## 5. Precision required by an element of the perfect core

Fix $y\in F$ with $0<v(y)<\infty$. For any real $t>v(y)$ and all sufficiently large $i$, take a polynomial $P_i(T_i)$ approximating $y$ with error of value greater than $t$. It has no constant term. Define $A_i^y(t)$ by
$$
                       D_{P_i}(A_i^y(t))=e_i t .
$$
This is well defined and greater than one. The function on the left is continuous strictly increasing and unbounded, and at one it equals $e_i v(y)$. The solution is independent of the approximating polynomial because terms above degree $e_i t$ cannot affect it.

For fixed thresholds, the following properties hold from some stage onwards.
$$
 \begin{split}
       A_{i+1}^y(t)&=h_i^{-1}(A_i^y(t)),\\
       A_i^y(u)&\ge (u/t) A_i^y(t) \qquad(u\ge t>v(y)),\\
       A_i^y(t)/e_i&\longrightarrow 0 .
 \end{split}                                                         \tag{9}
$$
The first follows by substituting $f_i$ into $P_i$ and applying (6)–(7). For the second, use one approximation through threshold $u$ and the nonnegative intercepts of the affine functions in $D_{P_i}$. For the last, choose $a$ and approximate $y^{1/p^a}$ with error of value greater than $t/p^a$. At every later stage we can use the $p^a$th power of such a polynomial to approximate $y$. Its positive exponents are divisible by $p^a$, so $D_{P_i}(s)\ge s p^a$ and $A_i^y(t)/e_i\le t/p^a$. Now let $a$ increase.

For rational $t$ all the $A_i^y(t)$ are rational because the functions $D_{P_i}$ are piecewise affine with integer coefficients.

## 6. A choice independent of the transition polynomials

Consider all rational sequences $a_i\ge1$ starting at any finite index with
$$
          a_{i+1}=h_i^{-1}(a_i),\qquad a_i/p^i\to0 .
$$
There are only countably many, since the initial index and initial value determine the rest. Retain a sequence if it starts an infinite chain of such sequences
$$
             a=a^{(0)},a^{(1)},a^{(2)},\ldots,\qquad
                  a_i^{(r+1)}\ge 2 a_i^{(r)}
                           \quad\text{for all sufficiently large }i
                           \text{ for each }r.                       \tag{10}
$$
This definition uses only $p$ and the $c_i$. The retained sequences are closed under finite maxima on common tails, by taking maxima along their chains. Each retained sequence has another retained sequence eventually dominating any prescribed constant multiple of it.

If $F\ne k$, there is a nonzero $y\in F$ with $v(y)>0$ since the residue field is $k$. For rational $t>v(y)$, $A_i^y(t)$ on a sufficiently late tail is retained, by (9) with thresholds $2^r t$. In particular the list is nonempty. We now show that a nonempty list suffices for (1) and yields a choice with the surjectivity property.

Enumerate the retained sequences. Choose $D$ in successive finite blocks. Write $W_i=W_i^D$ for the composition already determined by choices before stage $i$. At the beginning $n$ of block $m$ have a retained sequence $a$ dominating the first $m$ on the entire tail $i\ge n$, and satisfying
$$
                                 W_n(a_n)\ge m .                     \tag{11}
$$
This is available for $m=1$ after a finite prefix. In the block use the rule
$$
                     i\in D\quad\Longleftrightarrow\quad
                                  c_i\ge(p-1)a_i .                   \tag{12}
$$
When (12) selects $i$, we have $a_{i+1}=a_i$. At an unselected step $h_i(a_{i+1})=a_i$. Consequently $W_i(a_i)$ stays constant throughout the block. Each selected index has $W_i(c_i+1)\ge m$.

We verify that the rule can be continued for a finite nonempty block containing a selected step and ending with (11) ready for $m+1$. Temporarily continue the rule forever. Put $s_i=\#\{j<i:j\notin D\}$. Every affine piece of $W_i$ has slope at least $p^{-s_i}$, hence $W_i(u)\ge p^{-s_i} u$ for $u\ge1$. Choose a retained sequence $b$ with $b_i\ge 2 a_i$ eventually. At an unselected index both $a_i$ and $b_i$ transform by $z\mapsto pz-c_i$. At a selected index their difference cannot decrease since $h_i^{-1}$ has slopes at least one. Hence for some fixed $\eta>0$,
$$
                        b_i-a_i\ge \eta p^{s_i}
$$
at every sufficiently late stage, after absorbing the finitely many earlier omitted steps into $\eta$. There must be infinitely many selected indices in this provisional continuation. Otherwise the bound contradicts $b_i/p^i\to0$.

Choose a retained sequence $a'$ eventually dominating $(m+1)b/\eta$ and the first $m+1$ entries of the list. At every sufficiently late stage $i$ we have
$$
              W_i(a'_i)\ge p^{-s_i}(m+1)b_i/\eta\ge m+1 .
$$
End the current block just before such an $i$, having included at least one selected step, and use $a'$ at the next block. This proves the induction. In particular $D$ is infinite and satisfies (1). We have also proved that existence of a chain (10) is an equivalent numerical test.

## 7. Surjectivity for this choice

Fix any nonzero $y\in F$ of positive value and rational $t>v(y)$. By (9), (12) and the eventual inclusion of $A_i^y(2t)$ in the sequences dominated by each block's choice, every sufficiently late selected step satisfies
$$
                  (c_i+1)/p\ge ((p-1)/p) A_i^y(2t)
                                  \ge A_i^y(t).                      \tag{13}
$$

Take $n$ after this point and choose $P_n(T_n)$ approximating $y$ with error of value greater than $t$. In the limit defining $X_n$, apply $P_n$ to every term. At each selected step (13) supplies order at least $A_i^y(t)$ at level $i$. Propagation to stage $n$ by the modified functions $h_j^D$ gives order at least $A_n^y(t)$, because $h_j^D\ge h_j$ and (9) holds. Applying $P_n$ then gives error of value at least $t$. Unselected steps cost nothing. Thus
$$
                            v(P_n(X_n)-y)\ge t .
$$
Let the rational threshold $t$ tend to infinity. The embedded complete field from §4 contains $y$ by closedness. It therefore contains the maximal ideal of $\mathcal O_F$ as well as $k$, so it equals $F$. This finishes the proof.

## 8. Alternating ramification

For a concrete threshold, use the Eisenstein tower of [19i (5)](nontrivial-tilt-without-a-perfectoid-subfield-inside-cp.md#4-explicit-equations) with
$$
          a_{2j}=1,\qquad a_{2j+1}=\lceil p^{\beta j}\rceil,
                              \qquad 0\le\beta<2.
$$
Its completion has no perfectoid subfield since $\sum c_i/e_{i+1}<\infty$. Its tilt is nontrivially valued **exactly for $\beta>1$**.

Indeed $c_{2j}=p$ and $c_{2j+1}=p\lceil p^{\beta j}\rceil$. For $\beta>1$ take all odd indices for $D$. Then
$$
                W_{2j+1}^D(c_{2j+1}+1)\ge p^{-j}(c_{2j+1}+1)
                       \longrightarrow\infty .
$$
For $\beta\le1$ any successful $D$ must omit all but finitely many even indices since $W_i^D$ is at most the identity. Each omitted even index contributes a function bounded above by $s\mapsto 1+s/p$. All other functions are at most the identity. Thus for some fixed $C$ and every sufficiently large $j$,
$$
               W_{2j+1}^D(c_{2j+1}+1)
                   \le p/(p-1)+p^{C-j}(c_{2j+1}+1),
$$
which is bounded. This rules out (1). In particular arbitrarily large individual ramification numbers are insufficient, and convergence of the normalized sum permits both behaviors. The criterion concerns the compatible powers visible in a first graph window as in [19d](witt-operations-and-the-tilt-of-the-coefficient-field.md). It does not manufacture an untilt relation from those powers.

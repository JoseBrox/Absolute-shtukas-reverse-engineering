# The three ABC Lean targets and their exact numerical relations

The source is `statements_only.tar.gz` at alpo.ge, hash
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`.
The suffixes R, F, L below mean `AbcInequalityRationals.lean`,
`AbcInequalityFields.lean`, `AbcInequalityRelative.lean`, respectively.
Each is a **statement** ending in `sorry` (R49, F87, L70).

Write $T_i(x)$ for $i$ iterations of $x\mapsto2^x$, $u=1/(n+1)$,
$D_K=\log|\mathrm{disc}(K)|/[K:\mathbf Q]$,
$L_K=1+\log[K:\mathbf Q]$,
$R_K(x)=\sum_{\mathfrak p:x,1-x\text{ not both units}}\log N\mathfrak p/[K:\mathbf Q]$
and $h$ for absolute logarithmic Weil height.
The finite sum in F19–21 and L16–18 uses the one-element condition
$\operatorname{val}_{\mathfrak p} x\ne 1\lor
\operatorname{val}_{\mathfrak p}(x-1)\ne1$
on **multiplicative** valuations, so exactly this support contributes once.
All $n$ are natural numbers including zero. All field statements quantify over $x\in K\setminus\{0,1\}$ with no primitivity assumption on $K$ relative to $x$.

* R15–18,28–30,40 asks $c\le T_3(12n+90)\operatorname{rad}(abc)^{1+u}$
  for coprime positive $a+b=c$. For $x=a/c$ this is precisely
  $h(x)\le(1+u)R_{\mathbf Q}(x)+(\log2)T_2(12n+90)$.
* F45–48,57–58,68 asks $h(x)\le (1+u)(R_K(x)+D_K)+C$ for every degree
  $d=[K:\mathbf Q]$, with both
  $C=T_3(((d+3)!)^{80(d+1)}(n+2)^{d+1})$ and
  $C=T_2(A_{d,n})$, where $A_{r,n}=((r+3)!)^{160}(n+2)^2$.
* L25–29,35–36 asks, for every $K/k$ with $[K:k]=r$,
  $$h(x)\le (1+u)(R_K(x)+D_K)+T_2(A_{r,n})(D_k+L_k^{T_1(A_{r,n})}).$$
  There is no restriction on $[k:\mathbf Q]$.
* L43–48,54 asks $h(x)\le(2+u)(R_K(x)+D_K)+
  T_1((4096(n+1))^{864})L_K^{2^{60}}$ uniformly in the field.
* L43–48,56–57 asks $h(x)\le(1+u)R_K(x)+B_nD_K+C_n L_K^{B_n}$
  with $B_n=T_1(2^{13}(n+2))$ and $C_n=T_2(2^{16}(n+2))$.
  F76–78 asks the weaker variant with $C_n D_K$ replacing $B_n D_K$.

Taking $k=\mathbf Q$ in the relative estimate gives F68 exactly. Since $d\ge1$
implies $80(d+1)\ge160$ and $d+1\ge2$, F68 implies F57–58.
There are no degree-zero fields. L56–57 implies F76–78 since $D_K\ge0$
and $B_n\le C_n$. These deductions use the actual exponents as written.
The rational target has a much smaller additive logarithmic constant than
the displayed all-field estimate at $K=\mathbf Q$. One cannot merely
specialize those constants to deduce R40.

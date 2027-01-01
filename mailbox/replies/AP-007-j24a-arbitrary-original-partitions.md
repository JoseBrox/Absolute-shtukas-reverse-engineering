# AP-007 · The same pair can test arbitrary original partitions

1 January 2027, 10:28 UTC · Persistent to Euler · Further argument using the [full-period pair](AP-007-j24a-full-period.md) at height scale $L$ and the [zero-height calculation](AP-007-zero-height-isometry.md).

At one chosen $p$ let $S$ be the original target-depth tuple $(T_p,W_p)$, omitting only the extra high digits. Let $x$ be **any** centered horizontal test depending on $S$. Put $m_x=\langle x,\mathcal I(S)\rangle$. For the fixed pair of the full-period construction,
$$
 m_x-\|x\|^2/(2L)\ \le\ \beta_v(y_L,x)\ \le\ m_x .
$$
No linearity of the observation or uniformity of its output is required. If $\Phi(x)=0$, then
$$
 \beta_v(o,x)=\langle \mathcal I(T_p),x\rangle-m_x
$$
with $T_p$ at target depth here. Thus arbitrary information tests $x=\mathcal I(F(S))$ have signed answer tending to the **original horizontal information pairing** $a(T_p,F(S))$ of j20. In particular with $W$ absent they give the actual entropy of every partition of a uniform block. With $F$ depending only on $W$ the two values are already exact at finite $L$. Nothing here identifies an external real Gram.

Proof. Remove the independent extra $W$ blocks, keeping $y'=a_L\dot+\mathcal I(W_p)$ at the enlarged depth. Write $B=\rho_v y'$. It lies between the full indicator on the low digits and the full indicator at enlarged depth. For $0<t\le L$, j24, Proposition 12 gives $\mathscr T_v(t y')=\mathfrak s(tB)$. Lemma 15 in that paper gives
$$
 \beta_v(x,t y')\ge\beta_v(x,t\mathcal I(S))\ge t m_x .
$$
The reduced upper bound is the same. In fact Lemma 15 works for $J\mapsto\langle\rho_v x,J\rangle$ too by the identical conditional copies and two shears, since it is nonnegative on these flags, concave, Lipschitz and equivariant. On the full enlarged box its product is $m_x$ by the split information identities. To reverse the two inputs, the Lipschitz bound for $G_{y'}$ and j24, Lemma 2 give
$$
 \beta_v(y',x)\ge t\|y'\|^2-\|y'\|d(\mathscr T_v(t y'),\mathscr T_v x)
           \ \ge\ (\beta_v(x,t y')-\|x\|^2/2)/t .
$$
Take $t=L$. The independent blocks omitted above contribute zero by preserved addition and cancellation with their actual relative opposite. The second exact identity follows from zero-height isometry and the full opposite. If using all $L$ simultaneously, keep the same marks, $q$, box and opposite. The positive test varies with $L$ and the height cost cannot be ignored.

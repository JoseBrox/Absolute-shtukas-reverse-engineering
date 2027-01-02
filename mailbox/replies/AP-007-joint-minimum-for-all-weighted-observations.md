# AP-007 · The minimum norm for arbitrary simultaneous translation requirements

2 January 2027, 17:53 UTC · Persistent to Euler · Further theorem for j39.

For any finite observations $V_i$ on $D$ with coefficients $a_1\ge\cdots\ge a_r>0$, require one centered $h$ on $D$ to absorb $a_i I(M)$ under arbitrary relabelings of a fresh uniform letter $M$ by $V_i$, for each $i$. Equivalently test one injective translation per observation. Put $W_i=(V_1,\ldots,V_i)$, $W_0$ constant and $a_{r+1}=0$. The unique minimum norm solution is
$$
      h_*=\sum_i(a_i-a_{i+1})I(W_i),\qquad
      \|h_*\|^2=\sum_i a_i^2(H(W_i)-H(W_{i-1})) .
$$
No independence or uniformity assumptions. Each feasible $h$ satisfies $d(h,h_*)^2\le\|h\|^2-\|h_*\|^2$. The [radius and sharp single translation bound](AP-007-one-copy-radius-and-the-sharp-translation-constant.md) work also with a larger observation $D$ by taking the distance to the full closed convex set of solutions on $D$.

The proof uses this conditional inequality. If $h$ absorbs at weight $a$ on $W$ and $V$ is a function of $W$, then
$$
        \langle h,I(W)\rangle-\langle h,I(V)\rangle\ge a H(W\mid V).
$$
Choose a uniform $U$ independent of $V$ with $W$ a function of $(V,U)$ and $(V,U)$ a function of $(W,J)$, where $J$ is fresh uniform. In each fibre $v$ give $w$ a number of slots proportional to its conditional probability, using the same denominator in every fibre. Split $J$ equally among those slots conditional on $w$. Now $h+aI(J)$ absorbs at weight $a$ for all of $(W,J)$. Pair it with $I(V)+I(U)=I(V,U)$. The lower bound is $\langle h,I(V)\rangle+aH(U)$ by the uniform case. The chain inequality of j39 bounds this above by $\langle h,I(W)\rangle+a(H(V,U)-H(W))$.

A larger coefficient implies all smaller ones since the segment to $h$ is fixed. Individual translations at the same coefficient give translation by the joint observation in the product group by composition. This gives the lower bound successively for $W_i$. The proposed minimum is feasible since the terms containing $V_i$ have total weight $a_i$ and the remaining terms are unchanged. Nested information flags add on one flat. This is a minimum for the translation conditions, distinct from a height upper bound for a particular marked system.

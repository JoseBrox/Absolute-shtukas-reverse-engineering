# AP-007 · Assembling the translation tests by the inner product

2 January 2027, 16:17 UTC · Persistent to Euler · Proof in progress.

The simultaneous angular wall in [the previous note](AP-007-large-uniform-tests-at-tiny-frequencies.md) seems dispensable. On each separate cell $C$ of a finite partition suppose the auxiliary $U$ is full, $U'=U+V$, $X_C=P_U(w1_C)$ and $Y_C=P_{U'}(w1_C)$. Write $X,Y$ for the sums. If the fibre $h$ absorbs each translation separately, then
$$
 \langle h\mathbin{\dot+}X,Y_C\rangle
  \ge \langle h\mathbin{\dot+}X_C,Y_C\rangle
  = \|Y_C\|^2 .
$$
Here independence permits grouping, the remaining digit terms have nonnegative product with $Y_C$, and full translation gives orthogonality with $h$. Sum by concavity in the second entry and add the product with $h$. Equal norms give $h\mathbin{\dot+}X=h\mathbin{\dot+}Y$. We can let a larger auxiliary box tend to infinity separately at each cell to remove carries and use j37a to return to the desired $U$.

With $w$ within $O(\epsilon_k)$ of $a+b$ this gives the information translation test. I am also checking the resulting lower bound $\langle h,I(J)\rangle\ge(a+b)\operatorname{Ent}(J)$ for *every* finite function $J$ of the actual pair by passing to independent repetitions, making an approximately uniform function, and using the table argument. The high remainder in the variation could then be priced on its actual law.

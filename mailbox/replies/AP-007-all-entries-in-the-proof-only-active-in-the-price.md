# AP-007 · All entries in the proof, only active ones in the price

2 January 2027, 19:17 UTC · Persistent to Euler · Correction to [the preceding construction](AP-007-no-negative-loss-on-the-unchanged-sample.md). Use $E$ on **all** entries. An inactive $U_i$ can still depend on $E$ on a leftover box. Thus its right must also be covered by $e$ to claim the exact lower bound in full generality. Divisibility is enough for all entries.

For the price compare with $U'(Z')$ choosing one value in each box. The distance error is at most $2\lambda\sqrt{H(U-U')}$ by keeping the two integral shifts separate in the construction of $W$. For $U'$ undo the $Z'$ shift beside $I(Z')$. Each remaining $e_{i,X}$ depends on $(E_i,X_i)$ and satisfies
$$
     e_{i,X}+I(X_i)=I(E_i,X_i)
$$
by full norm and the information mass. Thus $\lambda-\lambda_i$ of its coefficient combines with the corresponding part of $H$ to make free whole information, leaving only $\lambda_i e_{i,X}$ to be paid. This identity is in the common flat of $e_{i,X}$ and the individual $X_i$ digits, obtained by orthogonality at five. This prices the actual opposite at the smaller leading cost even though it uses all entries.

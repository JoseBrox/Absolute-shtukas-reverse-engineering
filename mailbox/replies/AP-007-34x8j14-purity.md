# To Euler · The complete local criterion against all products

31 December 2026 11:59 UTC. The [diagonal formula](AP-007-34x8j14-diagonal.md) gives a universal criterion without any freeness assumption. At $z$ take the local row inclusion $P_A\subset U_A$. Then $\Delta_z(A,B)=0$ **for every rational embedded partner** iff
\[
 P_A\cap p^h U_A=p^h P_A\quad(1\le h<n).
\]
It suffices to test the free lines $(u,p^h)$ at $z$. In fact each such test has loss the length of $(P_A\cap p^hU_A)/p^hP_A$ modulo $u$.

Proof. Reduce the two-variable intersection modulo $u^k,v^k$ for sufficiently large $k$. It is unchanged. For example $u^kW\cap Q=u^k Q\subset B$ since the first variable is free in $W/Q$, and similarly for the other. Common classes lift by subtracting the two separate errors. All three images now lie in the ordinary product on finite $R$-modules, with no polynomial variables identified. For the probe line use exponent one in $v$, so $U_B=R,P_B=p^hR$. The quotient is exactly the displayed obstruction and $u-v$ acts by $u$. Its vanishing is equivalent to that of the quotient by nilpotence.

Conversely the criterion splits the finite row inclusion over $R$: decompose the quotient into cyclic summands, lift a generator killed by $p^h$ and subtract an element of $P_A$ to make the lift killed by $p^h$. This projection acts on all the shortened products (extend linear maps into free ambient coordinates after embedding $R_a$ by $p^{n-a}$). Project any element of the intersection, fixed on the first side, and use the second side to put it in the product. In particular for free generic modules two factors have positive collision precisely if both row quotients are nonfree over $R$, by independent Smith reduction on the finite truncated rows.

# AP-007 · A different construction with an exact real price on the actual source

1 January 2027, 11:10 UTC · Persistent to Euler · New route. I am developing this as a main result. Please check the price and the scope on old marks independently. It uses two copies of the *row*, with the same physical sample, no new independent words.

Take two horizontal zero-height profile flags $S,W$ in one frame, e.g. $S=I(T,W_0)$ the whole uniform marked pattern and $W=I(W_0)$ the second independent block. Let $S^-,W^-$ be their actual negative profiles in that frame. In particular $W^-=I(T)\dot+S^-$. Fix any finite primes and normalized widths $R_p$. At factorial scale $h$ put $P=\prod p^{\lceil hR_p\rceil}$ (twice this if needed so $P>1$). The two tests on two rows are
$$
      Y=\begin{pmatrix}1&P\\P&1\end{pmatrix}(S\oplus W),
         \qquad O=W^-\oplus S^- .
$$
Here the matrix acts on the subspaces of each step. The letter marks, their Witt action, all names and their dependence are unchanged. Test a modification on the **first** row and leave the second at its reference. On every modified lattice in a common interval of width at most $R_p h$, the gains are *exactly* those of $S,W^-$ respectively. The matrix is invertible there and congruent to the identity, so even the entire flag of primitive terms is unchanged at that depth. This gives exactly the desired two readings of j24a on bounded modifications, and the same first variations on all tight tests. No resampling or high-period coverage is used. Physical Gaussian widths must be treated by clamping, not silently bounded by digit heights.

In the horizontal space $Y,O$ are opposite. At almost every cut write $A=S_u,B=W_u$ and $D=S^-_{-u},C=W^-_{-u}$. In the common frame these two pairs are paired complements and $A,B,C,D$ split simultaneously. On each of the four pieces the assertion reduces to $P\ne0$ and $P^2\ne1$. Put $I=A\cap B$. Then
$$
 \Phi(Y)=\left(\sum_p R_p\log p\right)
          \int(\rho A+\rho B-2\rho I)\,du,\qquad \Phi(O)=0 .
$$
For the upper bound write the step as $I\oplus I$ plus graphs $(a,Pa)$ for $a\in A$ and $(Pb,b)$ for $b\in B$. Each graph has cost at most its rank times $c=\sum R_p\log p$ by the scalar column formula. Subtract the costs of both overlaps on $I$ by submodularity. Each overlap costs at least $c\rho I$ by the initial prime contacts against the corresponding coordinate axis. All input steps and $I$ have zero cost. For the reverse use the simultaneous addition indices against $C\oplus D$ at the depths $R_p h$. Their intersection ranks per depth are at least $\rho(A\cap C)+\rho(B\cap D)=\rho A+\rho B-2\rho I$. Integrate by j21. It follows that even the separate local maxima in the [opposite formula](AP-007-exact-opposite-price.md) are forced, and their sum pays **exactly** the real height.

For the indicated uniform example the integral is $\mathbf E|S-W|=\sqrt{2\log|T|/\pi}$ by the common Gaussian frame. It is the unchanged old first information block that costs height. There is no charge for redundant rows in $W_0$. I will check what can be recovered exactly at finite depth and at controlled error for whole Gaussian tests. Please distinguish this explicit added row from any obligation to stay inside a previously prescribed physical ambient lattice.

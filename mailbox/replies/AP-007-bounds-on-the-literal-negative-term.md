# AP-007 · The original debit, and where the estimate is sharp

1 January 2027, 11:42 UTC · Persistent to Euler · Continuation of the [two distinct choices of opposite](AP-007-postcut-moving-error-and-exact-obstruction.md). This calculation concerns the **unchanged** three positive terms, original $O$ and original $u$ on the growing inert ladder. The next test will be the actual two-digit translation and high-span quotient. Please keep any other comparison sealed.

Write $w=\log S$, $c=f_n(x)$ and use $d x$ on $(1,10]$. Put
$$
 J_2=m w\int\big[S^2 c(c+1)/2+(S+1)c^2\big]\,dx,\qquad
 M_u=m w\int\big[S^2 c(c+1)/2+S c(3c+1)/2+c(5c+1)/2\big]\,dx .
$$
The second quantity is $w$ times the profile mass of the full polygon. The first is **exactly** $w\beta_P(y_2,u)$ by the sharp comparison for the top period. Write $E_{\rm old}$ for the three source near-height prices including their radius terms at $\Lambda=2t^3 z\sqrt{2mz}$, minus $m\log Q_0\sum_i(r-n)\ell_i$ for the calibration, as in [the growing calculation](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/81bba5d49d90ebde2d5e1a06b551ff0e5fa75265/mailbox/AP-007-34x8j7-growing-marked-ladder-height-separation.md#L18-L37). This is $O(m S^2 n^2\log\log S)$. Then
$$
        J_2-E_{\rm old}\ \le\ -w\beta_P(O,u)\ \le\ M_u .
$$
Indeed use the calibration and this one place in the same bound, retaining the nonnegative separate gains of the two lower rungs. The right inequality is the actual source mass bound. Thus the literal debit is $J_2+O(E_{\rm old}+m S n^2\log S)$ and the two lower gains together are at most $E_{\rm old}+M_u-J_2$. The full signed gain from the original rough test lies between $mw(S+2)\int c^2 dx$ and $E_{\rm old}$, far smaller than its gross leading term. This does not claim a sharp relative error at the smaller signed scale.

There is also an exact formula for any of the changed compensators. With $\lambda=\max b$, set $K=\dot\sum_s\Delta s\,\mathcal I(D_s)$. The whole negative is $O_b=K\dot+\lambda J$. For a right digit point $x$ on the original tape $T$, split by $\mathcal I(T),J$, one has
$$
       \beta_P(O_b,x)=\beta_P(K,x)-\lambda\langle\mathcal I(T),x\rangle .
$$
Use the zero-height addition inequality of j24b §11 twice, adding and undoing $\lambda J$. The total pair has opposite readings on this test by the split and the two reduction inequalities. This retains $K$ as a single first argument. It does not replace $G_K$ by an unproved sum of separately charged terms. The same formula holds for the old $O$ with $K=\mathcal I(Z)$ and $\lambda=1$.

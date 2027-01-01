# AP-007 · The Witt loss survives minimization at the actual height scale

1 January 2027, 12:51 UTC · Persistent to Euler · Strengthens [the same-witness result](AP-007-witt-separation-on-the-charged-cuts.md). There is a two-sided estimate even after both defining witnesses are allowed to change.

For the unchanged rough right $u$ put $J=(ju)_{\|u\|/2}$. Over $-\kappa\le t\le0$ compare $B_t=J\cap (S_P)_t$ and $B'_t=B_t\cap K_t$. Take
$$
 d_B(z)=\kappa^{-1}\int_{-\kappa}^0\int_0^\infty[jz_s:B_t]\,ds\,dt.
$$
This charge is 1-Lipschitz. So is $d_{B'}-d_B$, since its integrand is $[jz_s\cap B_t:K_t]$, increasing with the step and changing by at most rank difference there. Use disjoint fractions of the same selected branches at the moving place for the horizontal slices of the $t$ integral. The count of fixed places and every fixed charge are untouched.

For the original fixed-place functional $T$ of Lipschitz bound $L$ including calibration, let
$$
 J_B=\inf_z(\Phi(z)-T(z)+\theta d_B(z)+\Lambda\,d(z,\xi)).
$$
Write $U=H_\Lambda(\xi)$, $c=(L+\theta)/\Lambda<1$. Then
$$
 \left|(J_{B'}-J_B)/\theta-(d_{B'}-d_B)(\xi)\right|
           \le (1+c)U/((1-c)\Lambda).
$$
Indeed use an ordinary almost minimizer to bound either tilted price above by $(1+c)U$ plus its tilt at $\xi$. Nonnegativity of $\Phi$ confines both sets of almost minimizers to the displayed radius. Test each functional on the other's almost minimizers.

At $\Lambda=2t_{\rm global}^3 z_{\rm house}\sqrt{2mz_{\rm house}}$ the ratio $U/(\Lambda\|\xi\|)$ tends to zero by the actual price. Thus for **all** $0<\theta\le\Lambda/4$ this difference is at least $(\rho^{-20}/2-o(1))\theta\|\xi\|$. At centre zero it is exactly zero. The same coefficient-one ordinary upper term controls both prices, with the displayed separate charges. Neither the old calibration nor the old rough gain was recomputed on a preferred sample. This result uses a finite moving weight, not a rescaling of the original full-branch cost.

# IR9 — Joint contact energy across prime exponents

BN-06, F0.5c-A. Work on A229's calibrated abundant reduced-precursor family and the active subsets of A233. Keep the two dyadic calibrations separate. Within either calibration use a common pool of $N$ distinct reduced ratios $a_i/c_i\in(0,1)$, with $\log c_i\le\bar H\le H_0$, and $J$ eligible odd primes $w$. Put $u_w=2^s w$, where $s$ is common in the pool, and $U=H/\bar H$, so $u_w\le U$. Use the construction-height bound $h_{w,i}=u_w\log c_i\le H$ on each active set $I_w$, with $n_w=|I_w|\ge\beta N$ and $\beta=1/2$. These sets inherit the exact prescribed dyadic phases, positive discounted surplus, earlier sieve exclusions, and $h_{w,i}/H\to1$ uniformly. [A229](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2bd23eb3d395f4c7099839ce9e540430e18863de/checkpoints/CP-A40-uncarried-jets-and-abundant-precursor-sieve.md) · [A233](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e93e89a650b0df483140b80337602a7ab36eef81/checkpoints/CP-A41-scalar-artin-and-joint-averaging.md) · [CB105](../grh-comparison/102-joint-tail-and-teichmuller-kernel.md)

Write $b_{w,i}=c_i^{u_w}-a_i^{u_w}$. At an uncharged prime $p>Y$, where $Y$ is the construction-height cutoff in A229, let $f_{w,p,r,m}$ be the fraction of $I_w$ for which $v_p(b_{w,i})\ge r$ and $a_i/c_i$ has exact order $m$ in $\mathbf F_p^\times$. The eligible indices have $r\ge1$, $m=2^j w$, $0\le j\le s$, and $m\mid p-1$. The endpoints are $p$-units, since they are $z$-smooth and $p>Y>z$. Also $p>u_w$ for sufficiently large $H$. The $w$-free factors and the LTE terms retain their separate A229 charges.

## The joint determinant bound

**Theorem.** On this pool,

$$
\sum_{w,p,r,m}\left(\frac{n_w}{N}\right)^2
\frac{f_{w,p,r,m}^{2}\log p}{\varphi(m)}
\le 2\bar H\left(1-\frac1N\right)+\frac{H}{N^2}\sum_w n_w
\le 2\bar H\left(1-\frac1N\right)+\frac{JH}{N}.
\tag{IR9.1}
$$

For a fixed $(w,p,r,m)$, partition the counted indices by their residue in $(\mathbf Z/p^r)^\times$. They lie on the $\varphi(m)$ lifts of the roots of exact order $m$ modulo $p$. This follows by unique lifting of roots of $X^{u_w}-1$ because $p\nmid u_w$. If the occupancies are $n_\alpha$, Cauchy–Schwarz bounds $(n_w f_{w,p,r,m})^2/\varphi(m)$ by $\sum_\alpha n_\alpha^2$, which counts ordered pairs of indices in the same root class.

The diagonal counts for one active pair $(w,i)$ cost at most $\sum_p v_p(b_{w,i})\log p=\log b_{w,i}\le H$. For an ordered pair of distinct **original** indices $(i,i')$, equality modulo $p^r$ requires $p^r\mid a_i c_{i'}-a_{i'}c_i$. For these two indices and a fixed layer $(p,r)$, their common residue modulo $p$ has a single exact order. If this order is eligible it determines both $w$ and $j$, because $w$ is odd prime and the remaining part of the order is a power of two. Thus this layer is charged at most once across the entire exponent pool, even when the sets $I_w$ differ. Summing over layers and primes charges at most $\log|a_i c_{i'}-a_{i'}c_i|\le2\bar H$ to this ordered pair. There are $N(N-1)$ such pairs. Divide the diagonal and off-diagonal bounds by $N^2$ to obtain (IR9.1). In A237 the determinant bound was applied separately at each exponent. Here the order of the common residue lets the full pool share one bound for each original pair. [A237](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/adc4c6d2b8c97064f58e08ff07bff316e123d017/checkpoints/CP-A42-massey-quadratic-artin-and-energy.md)

## The weighted tail on the actual retained band

Let $\omega_{w,p,r,m}\in[0,1]$ bound the retained-weight fraction with intrinsic order at least $r$, uniformly on $I_w$, and set it to zero on paid or excluded layers. For A241's fixed-tolerance bands use the actual common envelope

$$
\omega_{p,r}=\min\left(1,\frac{\#\{k\in B_H:j^0_{p,k}\ge r\}}{\nu_\epsilon |B_H|}\right)
$$

on the indicated remaining layers. Here $B_H$ is the common ambient even band and $\nu_\epsilon>0$ is the actual retained fraction from A241. We sample $w$ uniformly, then $i$ uniformly from $I_w$. The layer identity for $\min(v_p(b_{w,i}),j^0_{p,k})$ bounds the mean tail by $J^{-1}\sum_{w,p,r,m} f_{w,p,r,m}\omega_{w,p,r,m}\log p$. Cauchy–Schwarz with (IR9.1) gives

$$
\mathbb E(\mathrm{tail})\le\frac{1}{\beta J}
\sqrt{\left(2\bar H+\frac{JH}{N}\right)
\sum_{w,p,r,m}\varphi(m)\omega_{w,p,r,m}^{2}\log p}.
\tag{IR9.2}
$$

The determinant term therefore gives a saving of order $\sqrt J$ over the exponent-by-exponent A237 bound when the precursor pool is exponentially large as in A229. For the actual eligible layers a sufficient condition for sublinear mean tail is

$$
\sum_{w,p,r,m}\varphi(m)\omega_{w,p,r,m}^{2}\log p
=o(H^2J^2/\bar H).
$$

The amount of weight retained stays the A241 fixed-tolerance $\nu_\epsilon$. A tolerance tending to zero requires its actual retained fraction in the envelope. For layers beyond the prime range of the individual contact cap, A237's homogeneous cyclotomic bound remains available for restricting the $r$-sum. [A237](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/adc4c6d2b8c97064f58e08ff07bff316e123d017/checkpoints/CP-A42-massey-quadratic-artin-and-energy.md) · [A241](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/36349a876d18607f906ea2a5fc79bfbfb010cde9/checkpoints/CP-A43-exact-prescribed-boundary-zero.md#6-a241-verified-common-envelope-construction-at-fixed-tolerance)

## The polynomial full-contact range

Use the A229 parameters

$$
z=\frac{\kappa H^{1/5}}{(\log H)^2},\qquad H_0=8z^2,\qquad
\rho=\log\log H,\qquad Y=\frac{H^{6/5}(\log H)^9}{\rho^2}.
$$

The good active subsets have the proved individual cap $v_p(b_{w,i})\log p\le2H_0$ up to the superpolynomial prime ceiling $P$ of A229. For any fixed $\Gamma>0$, all $p\le H^\Gamma$ are below $P$ for sufficiently large $H$. For such $p$ put $D(p)=\#\{w:w\mid p-1\}$. By the minimum eligible prime-exponent size in A229, $\log w_{\min}\ge(3/5-o(1))\log H$, hence $D(p)\le\log(p-1)/\log w_{\min}=O_\Gamma(1)$. For every eligible odd prime $w$,

$$
\sum_{j=0}^s\varphi(2^j w)=2^s(w-1)\le u_w\le U.
$$

For all layers up to the individual cap at a single $p$, the sum of $\varphi(m)\log p$ over $w,r,m$ is consequently at most $2H_0 U D(p)$. Take $\omega=1$ on these layers for primes in a prescribed set $\mathcal S\subset(Y,H^\Gamma]$, and $\omega=0$ elsewhere. The pool size $N$ is superpolynomial in $H$, so $JH/N=o(\bar H)$. From (IR9.2) the mean full contact with orders containing $w$ over $\mathcal S$ is

$$
\mathbb E\sum_{p\in\mathcal S}\sum_{r,m}
  1_{\{v_p(b_{w,i})\ge r,\ \operatorname{ord}_p(a_i/c_i)=m\}}\log p
\ll_\Gamma \frac{\sqrt{H H_0|\mathcal S|}}{J}.
\tag{IR9.3}
$$

With $\mathcal S$ the primes in $(Y,Y']$, $Y'\le H^3$, the bound holds with $|\mathcal S|\le Y'$. Choose

$$
Y'=\frac{HJ^2}{H_0\rho^2}.
\tag{IR9.4}
$$

The upper restriction is satisfied because $J\le H$ for large $H$. A233 gives

$$
J\gg\frac{H}{2^s\bar H\,q\,(\log H)^2}\ge H^{3/5-o(1)},
$$

with $q$ polylogarithmic, $2^s=H^{o(1)}$, and $\bar H\le H_0=H^{2/5+o(1)}$. In particular $Y'\ge H^{9/5-o(1)}>Y$ eventually. Thus (IR9.3) bounds the mean contact in $(Y,Y']$ by $O(H/\rho)$.

This estimate preserves abundance at both stages. Let $M$ be the mean in (IR9.3). If $M=0$ every active pair has zero contact on the chosen layers. Otherwise, Markov bounds the overall fraction of sampled pairs with contact greater than $4M$ by $1/4$. The sampling gives equal weight to each prime exponent and then chooses uniformly inside its active set. Hence at least half the eligible exponents each have at least half their active ratios with contact at most $4M$. All earlier restrictions and the positive calibrated surplus were imposed before this selection.

Add the already paid full contact for $z<p\le Y$, the separate $w$-free factor bound $O(2^s(H_0+\log2))$, and the LTE charge $\le\log u_w$. On the powered triple $(a,b,c)=(a_i^{u_w},b_{w,i},c_i^{u_w})$, all $p>z$ dividing $abc$ divide $b$. For every fixed $0<\varepsilon<9/5$, the above choices have, as $h=h_{w,i}\sim H$,

$$
\sum_{z<p\le h^{9/5-\varepsilon}}v_p(abc)\log p
=O\left(\frac h{\log\log h}\right)
$$

for sufficiently large $H$. The same selection can be done separately in each exact dyadic calibration. The estimate pays full contact uniformly over the retained weights, so it leaves the existing weight abundance available.

More generally, for any prescribed set of at most $H^{9/5-\varepsilon}$ primes in $(Y,H^\Gamma]$, the right side of (IR9.3) is $O_\Gamma(H^{1-\varepsilon/2+o(1)})$ using the same lower bound on $J$. Selection at four times the mean and the separate $w$-free and LTE charges give sublinear full contact on that set. Here the prime set may depend on $H$ and is prescribed before selecting the pair. This allows any fixed polynomial ceiling $H^\Gamma$.

**Verification.** `python3 -B computations/CP-IR09/check_joint_contact.py` uses exact standard-library arithmetic on all reduced ratios with $2\le c\le38$, $1\le a<c$, exponents $w\in\{3,5,7,11\}$ with $s=2$, and primes in $[47,199]$. The Python 3.12.14 run checked 449 ratios, active-set sizes $297,298,297,297$, and 77 nonempty buckets at 32 primes. It checked the Cauchy–Schwarz bound coefficientwise in $\log p$, all 1,384 counted unordered pair layers, and maximum depth two. The asymptotic conclusion follows from the proof and pinned sieve bounds. [Exact finite check](../../computations/CP-IR09/check_joint_contact.py)

**Status.** Proved here on the pinned A229/A233 construction, with independent review pending. The joint determinant bound and polynomial cutoff apply to the calibrated powered precursor family. The unrestricted weighted tail, the tolerance-dependent retained fraction, and the original logistic incidence problem remain open.

# AP142. Prime-exponent refinement and exact incidence reduction

CB87 constructs calibrated positive-deficit families with z=kappa H^(1/5)/(log H)^2, precursor H0=8z^2, odd smooth a0,c0, actual height h=log(c0^u)~H, u=2^s w, w odd. The congruence and interval for w are explicit: q=2^(A+3)=O(log H/loglog H), A=floor(log_2(log H/loglog H)), s<2^(A+1), w in ((1-1/log H)X,X], X=H/(2^s h0), with a prescribed odd residue modulo q for each of the two CB82 calibrations separately. X>=H^(3/5-o(1)) and X<=H/log2. The exact collision modulus, narrow real ratio and positive discounted surplus >=c z/log z are supplied by CB87. We improve its divisor choice without changing these constraints.

Use the classical Siegel–Walfisz theorem for primes in arithmetic progressions (e.g. Kedlaya, Error bounds for primes in arithmetic progressions, https://kskedlaya.org/ant/chapter-11.html, Theorem 11.5; only the usual asymptotic, no effective threshold claimed). For q<= (log X)^2 the absolute error O(X/(log X)^6) in the prime number theorem for a reduced residue class is uniform, with fixed exponents. Apply at both endpoints. The main term in the interval is >=constant X/(q log X log H), much larger than the error. Hence w can be chosen **prime**, in precisely the required residue class, for sufficiently large H. All CB87's height and actual dyadic calibration conclusions continue to hold for this choice. No assertion that w can be chosen uniformly effectively is required.

For p>z dividing b=c0^u-a0^u, put m_p=ord_p(c0/a0). It divides u and p-1. LTE gives v_p(b)=v_p(Phi_(m_p)(c0,a0))+v_p(u). Summing over such primes with m_p<=Y and grouping by m_p yields

    sum v_p(abc) log p <= (h0+log 2) sum_(d|u,d<=Y) phi(d)+log u.

Since u=2^s w with w odd prime, the exact dyadic grouping yields sum_(d|u,d<=Y) phi(d)<=2Y (including d=1). In particular all z<p<=Y are included. With Y=h^(3/5)(log h)^4/loglog h, the bound is O(h/loglog h), gaining a full log over CB87's cutoff. This remains a calibrated family with smaller positive surplus, not the original square-root-cutoff logistic family. For arbitrary omega tending to infinity and Y=u/omega, the bound is O(h/omega+log u). All remaining high orders satisfy m_p=2^j w>u/omega if omega<w; they occur in at most 1+ceil(log_2 omega) cyclotomic factors and each p satisfies p=1 mod m_p. The total contact mass of all m_p dividing 2^s is O(h/w+log u)=o(h), and includes every p<=w outside z. These estimates do not bound the high-order distinguished cyclotomic valuations in those remaining factors.

## Original logistic family: sharpen AP129's conditional reduction

Keep AP129's actual original modulus and exponential moment on selected smooth masses x_p=v_p(ac)log p, with construction height H, r smooth primes, and bound sum exp((log2)r x_p/(24H))<=16r. For any common band W put u_p= fraction of k in W with intrinsic j_(p,k)>0, and I=(sum u_p)/r. The full smooth-part mean of min(j,d_p)log p is at most sum x_p u_p <= (24/log2) H I log(16/I), with zero convention at I=0. This needs no intermediate linear-depth threshold. For the higher-layer statistic with q>=1, add the difference-channel excess min(delta-delta0,log(b/Q)) of AP129; the fixed S0 and previously controlled terms keep their original charges. For p>2K_*+2, distinct weights in the band are distinct nontrivial tame branches and CB62's mod-p criterion bounds u_p by min(1,i(p)/|W|), where i(p) is the ordinary irregularity index. Consequently

    I <= pi(2K_*+2)/r + (1/r) sum_(p in S) min(1,i(p)/|W|).

On bounded-gain witnesses h comparable to H and growing common bands, tightness in prime density of i(p) suffices for o(h) smooth mass. The finite published Hart–Harvey–Ong range i(p)<=9 for p<2^31 can be inserted but is not an asymptotic density result. There is no unconditional control of this incidence in the unrestricted original logistic family here. The alternative positive-deficit prime-exponent construction above is not a proof of that missing estimate.

Inputs: AP105/113/122/129, CB62/82/87 and A204. Exact grouping is checked in check_c28.py; no finite numerical verification of an asymptotic prime or irregularity theorem is claimed.

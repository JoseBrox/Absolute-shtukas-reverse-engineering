# CP121-H. A rank estimate uniform in the other tensor factors

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-121-interacting-packets-and-completion.md) · [One-packet construction](shift-flags.md) · [Products](product-universality.md)

## 1. Statement

In [CP120-S §3](shift-flags.md) take a fixed number $q$ of colors on a shift packet $E$ of dimension $b$. We allow the scalar space $V$, of dimension $r>0$, its flags and even the field to vary without any growth restriction. As before the local parameters tend to infinity and the normalized weights are infinitesimal. Use primitive steps in their adapted bases before base change. For each color use a scalar flag on $V$ with weights in $[0,1]$ in decreasing order, denoting upper steps by $V_i(t)$. A basis vector of weight $u$ supplies the packet cut of upper normal mass $u$ in that color. Write $A$ for the sum of these spaces in $V\otimes E$ and $d(W)=\sum_i\int_0^1\dim(W\cap V_i(t))\,dt$.

**Theorem.** Uniformly in the scalar data,
$$
  \frac{\dim A}{rb}=
     \frac1r\min_{W\subseteq V}\{\dim W+d(V)-d(W)\}+o(1).                 \tag{1}
$$
In particular the error in packet units may grow with $r$, but the error per output coordinate tends to zero. This last assertion is essential for interacting packets. The fixed-dimensional maximum argument alone would not give it.

The upper bound follows by quotienting by $W$ and the uniform marginal normal limit. Scalar masses can first be rounded monotonically to a fixed finite grid. This costs at most $q$ times the mesh on either side plus a vanishing error by nesting. The grid is refined **last**.

## 2. Slope pieces

Use $d(W)/\dim W$ as slope for $W\ne0$. Semistability means all such slopes are at most that of $V$. Split off the largest subspace of maximal slope, and repeat on the quotient with image flags. Such a largest subspace exists by supermodularity and the finite set of dimension patterns. Slopes strictly decrease by lifting a subspace from the quotient. Each piece is semistable. For this filtration the maximum of $d(W)-\dim W$ is the sum of the positive excesses of the pieces. Indeed graded intersections inject into intersections of graded subspaces, and an initial segment attains this bound. This is the elementary Harder–Narasimhan argument.

Grading on the scalar side bounds the image rank **below** by the sum of the ranks for the induced pieces. Split each color flag with the grading separately. The associated graded of the map of addition may lose rank. Dimension ratios give the probabilities of the pieces in a normalized lower bound.

It suffices to prove asymptotic full normalized rank for semistable pieces of slope one. If the slope $\lambda>1$, divide all masses by $\lambda$ and use monotonicity. If $\lambda<1$, add one color of constant scalar weight $1-\lambda$ on the whole space, then subtract its input dimension. This last flag can be made on the same box. If needed, assign to tuple $d$ the extra phase index
$$
      d_*=\left\lfloor m(d_1\bmod a)/a\right\rfloor,\qquad
                    a=\lfloor\sqrt m\rfloor .
$$
Use (1) of CP120-S for the extra basis with these shifts. In a block of $a$ consecutive values of $d_1$ near any desired direction, all extra indices on this mesh are available. Thus the enlarged direction lists are still asymptotically dense, and the same leading unit proof works. For the optional dual version use its paired basis as well. If there are no original colors the assertion is trivial. The extra scalar level and rescalings may vary between pieces but the number of levels stays bounded. Hence it remains to prove the balanced assertion uniformly for a bounded number of levels, with arbitrary real masses.

## 3. One small packet step

First suppose the given colors have the full directional property (2)–(3) of CP120-S, and the initial state is semistable of slope one. Retain the original scalar grid labels through all subsequent operations, including zero multiplicities. Write $\alpha$ for the vector of their multiplicities divided by the current scalar dimension, listed separately by color. In each color these sum to one. Write $u$ for the current masses on the labels, so $\lambda=\alpha\cdot u$. Denote the normal upper tail by $F$ and $I(u)=\phi(F^{-1}(u))$ with zero endpoints.

Use a portion of variance fraction $\delta$ of the remaining packet, $0<\delta<1/2$. Order its factors by the quotient flags of CP120-S §2 with planar directions $v_i$ to be chosen. On a random quotient of this portion the limiting new masses, before scalar splitting, are
$$
 u'_{ij}=F\left(\frac{F^{-1}(u_{ij})-\sqrt\delta\,v_i\cdot G}
                          {\sqrt{1-\delta}}\right),\qquad G\sim N(0,I_2). \tag{2}
$$
Endpoints are fixed. The same shift applies to the whole color. These masses have means $u_{ij}$ and uniformly
$$
 u'_{ij}-u_{ij}=\sqrt\delta\, I(u_{ij})v_i\cdot G+O_{L^2}(\delta).
$$
For the latter bound differentiate twice in $\sqrt\delta$ with the shifted argument as variable, using boundedness of every polynomial times the normal density. The remainder is bounded by $C\delta(1+|G|^2)$ even for unbounded initial quantiles.

Here and below the limiting step is valid with an additional uniform $o(1)$ in bounded continuous moment estimates at fixed $\delta$. To see this, cut the tensor list into a fixed number of portions of prescribed positive variance, up to a vanishing error, ahead of the calculation. Standardize the remaining variance at each step. The centered, bounded quotient scores have covariance approaching the chosen Gram matrix by CP120-S (2). The scalar central limit theorem on linear combinations applies along any subsequence of converging directions, including singular limits. Compactness of the directions and the extended quantile intervals gives uniformity. This applies conditionally to every past state. The associated graded bound is the finite bound of CP120-S (5) **before** taking a limit. There is no need to couple a discontinuous choice of subspace to the Gaussian variable.

Choose the directions minimizing the norm of the sum with lengths $l_i=\sum_j\alpha_{ij} I(u_{ij})$. At slope one they close by the polygon argument of CP120-S. More generally, for $D=\lambda-1$,
$$
                 \left|\sum_i l_i v_i\right|^2\le C_q\,\omega(D^2),
  \qquad \omega(x)=x\log(eK/x),\quad K=(q+2)^2,\quad \omega(0)=0.          \tag{3}
$$
For $\lambda<1$ add a formal length $I(1-\lambda)$ in the polygon proof only. For $\lambda>1$ use the corrected masses $u/\lambda$. The change of $I$ over an interval of length $t$ is at most $I(t)$ by concavity and symmetry, and $I(t)\le C t\sqrt{\log(e/t)}$ for small $t$. For example bound the first normal moment on an event of probability $t$ by splitting at $\sqrt{2\log(1/t)}$. For $|D|$ away from zero use boundedness. The formal length needs no associated packet.

## 4. Scalar splitting costs a summable amount of variance

After the random shift take the slope filtration of §2 for $u'$ and follow a piece with probability its relative dimension. Denote by $\alpha'$ its proportions and by $\lambda'=\alpha'\cdot u'$ its slope. Conditionally on the shift, $\mathbf E\alpha'=\alpha$. Let $\bar\lambda'=\alpha\cdot u'$. Use $\mathbf E_*$ for this conditional expectation. We have
$$
 \mathbf E_*(\lambda'-\bar\lambda')^2
       \le \mathbf E_*|\alpha'-\alpha|^2\,|u'-u|^2.                        \tag{4}
$$
Indeed, the covariance of $\lambda'$ with $\alpha'\cdot u$ is nonpositive. In decreasing new slope order, every initial segment has average old slope at most $\lambda$ by old semistability, since the total old degree of those pieces is the old degree on the corresponding subspace. Summation by parts proves the sign. Subtract that covariance from the variance and apply Cauchy–Schwarz. This is where the proof controls an arbitrarily large number of new pieces.

Write $m_j=\mathbf E(\lambda_j-1)^2$. Equations (2)–(4) and concavity give, with constants allowed to depend on the fixed grid,
$$
 m_{j+1}\le m_j+C\delta\omega(m_j)+C\delta^2+
       C\sqrt\delta\,\mathbf E|\alpha_{j+1}-\alpha_j|^2+o(1).               \tag{5}
$$
For (4) split at $|u'-u|^2=\sqrt\delta$. The exceptional contribution is $O(\delta^2)$ by the uniform fourth moment of $|u'-u|^2$ or Gaussian tails in (2), and uniform weak convergence with a continuous majorant. The mean-square term for $\bar\lambda'-1$ uses the zero mean increment and (3). All errors are at fixed step count before passage to the packet limit.

The proportions are a bounded martingale, so the sum of the expectations of their squared increments is at most $q$. For $N=\lceil T/\delta\rceil$ steps starting at $m_0=0$ the cumulative additive error thus tends to zero after the packet limit and then $\delta\downarrow0$, for fixed $T$. To see that $m_N$ also tends to zero, move the entire additive error to time zero, use monotonicity of $\omega$ on $[0,K]$ and dominate the Euler recursion by $y'=C\omega(y)$. Starting with $y(0)=a>0$, this solution is $eK(a/(eK))^{\exp(-Ct)}$. It stays below $K$ on the required interval for small $a$, and tends to zero there.

The expected remaining uncertainty $\mathbf E\sum\alpha_{ij}u_{ij}(1-u_{ij})$ at step $N$ tends to zero as $T\to\infty$. Scalar splitting preserves it in conditional mean. Each marginal follows (2) independently of the direction choices in the sense of its transition law. Iterating with the proportion weights gives the one-dimensional Gaussian update of total revealed variance $1-(1-\delta)^N$. Its expectation of $u'(1-u')$ tends to zero uniformly in the initial mass, by compactness or by bounding the crossing probability of two normals sharing that revealed part. For actual quotient arrays this assertion follows by iterating the fixed finite number of continuous marginal tests before the limits.

At the end round all masses to zero or one, at average cost at most twice that uncertainty. In each final piece the span of the rounded full inputs has dimension at least their total dimension minus the largest excess. Before rounding that excess was $(\lambda-1)_+$ by semistability, and rounding changes it by at most the sum of the mass changes times multiplicity. The terminal normal approximation is uniform since its variance fraction is fixed and positive in the packet limit. Thus the loss in normalized rank is bounded by $\sqrt{m_N}$ plus a constant times the uncertainty and a vanishing error. Taking the limits in the indicated order proves the balanced assertion.

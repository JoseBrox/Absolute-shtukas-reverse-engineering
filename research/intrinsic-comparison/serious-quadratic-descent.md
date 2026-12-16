# CP-S18-X. Two crossed-wire copies suffice for quadratic descent

16 December 2026 · Support · F0.7a / F0.7b · [Original note](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/34ca5f277db074f30787729f53ee217f60adce68/research/intrinsic-comparison/serious-quadratic-descent.md) · [Main audit and scope](../../checkpoints/CP-118-small-primes-and-crossings.md)

At [the external audit pin](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-24/crossed_wires/audit.md) the seven-class map is over $\mathbb Q(i)$. Its quadratic descent builds the four-leg separability idempotent via a diagonal of size four at a cost of four crossed copies. The following construction cuts that overhead in half, controls the integral scalar, and works even for quadratic algebras with noninvertible discriminant. The comparison with [CP-117](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b7a8103a0985a4290571d5ad05059b3da0ba1f63/checkpoints/CP-117-harmonic-projection.md) concerns tests on candidate prices. No all-modulus assertion is needed.

## 1. A direct restriction

Use leg order $a,b,c,d'$ and group matrices by $ac\mid bd'$. Let $R$ be any commutative ring, $d\in R$, $E=R[t]/(t^2-d)$ with basis $1,t$. Put
$$
 Z=\begin{pmatrix}d&0\\0&1\end{pmatrix},
 \qquad X=\begin{pmatrix}0&1\\1&0\end{pmatrix},
 \qquad P=Z\otimes Z+dX\otimes X \in E^{\otimes_R 4}.
$$
Thus the coefficient on a word of weight $0,2,4$ is $d^2,d,1$ respectively and odd words vanish. In this basis multiplication by $t$ on any one leg gives the same odd tensor, with coefficients $d^2$ in weight one and $d$ in weight three. In particular $c_jP=c_kP$ for multiplication by any $c\in E$ on any two sites $j,k$. The coordinate $1111$ extracts $1$. When $2d$ is a unit the product of the four factors sends $P$ to $8d^2$, so $P/(8d^2)$ is the separability idempotent for multiplication $E^{\otimes 4}\to E$. Indeed multiplication by any pure element on that tensor factors through its product, and the same follows by linearity.

**Proposition.** Write $C=\sum_{x,y\in\{0,1\}}(-1)^{xy}e_xe_ye_xe_y$. Then $C^{\otimes 2}$ restricts exactly to $2P$ by four integral maps with entries in $\{0,\pm1,\pm d\}$.

For $x\in\mathbb F_2^2$ put $s_j(x)=(-1)^{x_j}$ and $a(x)=(-1)^{x_1x_2}$. Define the following rank-at-most-one matrix for $v\in\{1,d\}$ by its four values in order $x=00,01,10,11$ as follows.
$$
 M_v(x)=
 \begin{pmatrix}d&v\\0&0\end{pmatrix},\quad
 \begin{pmatrix}d&0\\-v&0\end{pmatrix},\quad
 \begin{pmatrix}0&v\\0&-1\end{pmatrix},\quad
 \begin{pmatrix}0&0\\-v&-1\end{pmatrix}.
$$
Each has a single possibly nonzero row or column, giving literal integral outer factors over $R$. Take the factors of $a(x)M_1(x)$ on $ac$ and of $a(y)s_1(y)s_2(y)M_d(y)$ on $bd'$. These are the columns of the four maps, putting each indicated scalar on just one of its two factors.

To check the contraction, first work over $\mathbb Q[d]$. We have
$$
 2M_v=\begin{pmatrix}d&v\\-v&-1\end{pmatrix}+s_1 Z+v s_2 X.
$$
The Walsh matrix $H_{xy}=(-1)^{x\cdot y}$ sends $a,as_1,as_2,as_1s_2$ to $2a,2as_2,2as_1,-2as_1s_2$ respectively by direct summation. The four input functions are pairwise orthogonal of squared length four. Only the two matching $Z$ and $X$ terms survive, giving $8P/4=2P$. The equality for the displayed integral maps is over $\mathbb Z[d]$ and hence holds after any specialization.

**Sharpness for this catalyst.** Over a field of characteristic different from two with $d$ nonsquare, one copy cannot even degenerate to $P$. The column space of its $ac\mid bd'$ matrix would have to contain a nonzero rank-one matrix. Indeed the source is a sum of two terms in this flattening with rank-one $ac$ factors. The target has flattening rank two, so the two factors span the image over the Laurent field. Pick two image columns independent on reduction, using a minor of the target. They form a basis whose coordinates on every integral vector in the column space are integral by the unit minor. Scale either rank-one factor by a Laurent monomial to make it integral with nonzero reduction. That reduction lies in the target column space. But $\det(uZ+vX)=du^2-v^2$ never vanishes for nonzero $(u,v)$ in this field. This proves minimality for producing the specified tensor, with no minimality claim for descent by other methods.

For odd integral $d$, every integral restriction of **any positive number** of crossed copies to $mP$ over $\mathbb Z$ has $2\mid m$. Modulo two the source flattening has rank one, whereas $P$ has rank two because $Z,X$ are independent. The same proof works for Laurent polynomial maps with integral coefficients and integral tensor image at zero, using vanishing of the two-row minors modulo two and then specialization. Thus the scalar two is optimal for the unscaled $P$ in particular at $d=-1$.

## 2. Descent, including the arithmetic charge

Take two four-site tensors $T,S$ on finite free labels over $R$, and a Laurent polynomial degeneration of $T$ to $S$ over $E$. Use the regular multiplication matrix
$$
 a+bt\ \longmapsto\ \begin{pmatrix}a&bd\\ b&a\end{pmatrix}
$$
on the extra label at each site, entry by entry in the local maps. First insert $2P$ using the two copies above. All four scalar actions multiply on one copy of $E$ by the identities of §1. Consequently a vanished coefficient over $E$ still vanishes over $R$, and the constant coefficient becomes $S\otimes 2P$. Extract coordinate $1111$ locally. This gives
$$
                  T\otimes C^{\otimes 2}\ \rightsquigarrow\ 2S
$$
over $R$ with unchanged Laurent exponents. The same proof treats exact restrictions. If two is invertible, divide on one leg. Tensor the given degeneration $k$ times over $E$ **before** applying the construction to pay the two extra copies and the scalar just once. The statement concerns the extra charge only. Existing denominators of the maps over $E$ still have to be included, as do the entry sizes of the regular matrices and their products. No inverse power of $d$ occurs.

In particular, at $d=-1$, taking the seven-class map of the cited audit gives
$$
 C^{\otimes (4k+2)}\ \rightsquigarrow\ I_{10^k}^{ac}\otimes I_{7^k}^{bd'}
$$
over every number field. This uses six copies at $k=1$ and first exceeds the $3/4$ area benchmark in this family at $k=24$, i.e. 98 copies, since $70^{23}<2^{141}$ and $70^{24}>2^{147}$. Over a field containing $i$ the original $4k$ copies still suffice. The asymptotic single-block lower bound from this family remains $\log_2(70)/8$. This result leaves the four-copy rational question open.

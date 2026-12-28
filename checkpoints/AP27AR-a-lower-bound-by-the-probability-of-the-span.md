# Image length and the probability spanned by two ordered bands

**AP27AR, AP27AT, AP27AV. Independent checkpoint.** Base `3b7701fe1c4c8b64a429713c5a6d95289355ea72`.

How small can the original projection between two ordered score bands be? Give each band its Gaussian probability and include the intervening gap when measuring the probability of the span. The product of the two band probabilities divided by the probability of the span is a lower bound up to an absolute factor. In particular the bound is linear in the smaller mass for touching bands. The same factor works arbitrarily far out in either tail.

The proof has two steps. We first place pieces of an invertible projection between opposite tails inside two symmetric windows. A heat comparison then moves their midpoint. Both steps use only the lower transport of AP27AR.

## 1. Statement and physical inputs

Keep the original [pair splittings](../research/foundations-rebuild/original-triangular-grid-power-for-the-moving-projection.md) and [synchronized copies of AP27AR](../research/foundations-rebuild/spectator-transport-and-obstructions-for-original-curvature.md). The three paths on the four letters are $x,y,x+y$ over $\mathbf F_2$. A threshold $b$ in standard units is a threshold $b\sqrt{2\log 2}$ on the original $(1,-1)$ contrast. This is a change of threshold units using the [one-frame law and completion](../research/intrinsic-comparison/balanced-tests-and-all-physical-flags.md). Real thresholds follow by continuity.

Let $R(I,J)$ be the size of the image of the primitive $S_1$ band $I$ in the $(S_1,S_2)$ frame projected onto the $S_1$ band $J$ in the $(S_1,S_3)$ frame. Use generic rank, or the length of the raw image at a supported prime modulo $p^n$ divided by $n$, with the whole row of size one. Write $\Phi,\phi$ for the standard normal distribution and density, and $\gamma$ for Gaussian probability.

**Theorem.** Take intervals $I,J$ of positive probability with $\sup I\le\inf J$. Endpoints have zero mass and the outside endpoints may be infinite. Write

$$
 \alpha=\gamma(I),\qquad\beta=\gamma(J),\qquad
 H=\gamma(\operatorname{hull}(I\cup J)).
$$

Then for every one of the stated image sizes,

$$
                   R(I,J)\ \ge\ 10^{-6}\frac{\alpha\beta}{H}.       \tag{1}
$$

We choose the constant for simplicity. In particular if the two bands touch, $H=\alpha+\beta$.

We use three facts.

1. For $u>0$ the projection from $(-\infty,-u]$ onto $[u,\infty)$ is an isomorphism. The source is the upper $S_2$ cut at $u$. The kernel of projection is the upper $S_3$ cut at $-u$. They are primitive complements in the $(S_2,S_3)$ frame.
2. Removing source or target pieces costs at most their masses. The sum of the image sizes on a finite rectangular partition is at least the image size on the whole rectangle, by subadditivity for a block matrix. All input and output partitions remain in their own frames.
3. For $0<\lambda<1$ and $\mu=\sqrt{1-\lambda^2}$ the spectator inequality of AP27AR §2, in translation coordinates, gives

$$
 R(I,J)\ge\int_{\mathbb R}
      R\left(\frac{I-c}{\lambda},\frac{J-c}{\lambda}\right)
                                   \frac{\phi(c/\mu)}{\mu}\,dc .      \tag{2}
$$

For finite caps filter by the spectator output tails. The diagonal block has the raw active image times a primitive spectator bin, so its length is the corresponding product by [AP-007.5c (1)–(2)](../research/foundations-rebuild/primitive-products-at-every-depth.md). This proves the same inequality after division by $n$ and bin refinement. The passage from rational squared splits to (2) uses continuity at each fixed split. Image sizes are continuous in finite interval endpoints by fact 2. No product of two raw projection lengths occurs.

## 2. Two windows symmetric in position

For $z\in\mathbb R$ and $s>0$ write $W(z,s)=[z-s/2,z+s/2]$. Fix $D>0$ and set $V=\sqrt{1+D^2}$. For $0<s,x\le D/(2V^2)$ we claim

$$
 R(W(-D,s),W(D,x))\ \ge\ \frac1{500}\phi(D)(1/D+D)\,sx.             \tag{3}
$$

The widths need not be equal. Start with the two bands

$$
              E=[-V-2/V,-V],\qquad F=[V,V+2/V].
$$

Write $Q=1-\Phi$. By facts 1 and 2,

$$
        R(E,F)\ge Q(V)-2Q(V+2/V)>\frac{\phi(V)}{3V}.                 \tag{4}
$$

Indeed $Q(V+2/V)\le e^{-2}Q(V)$ by translating the integral. Integration by parts gives $Q(V)\ge V\phi(V)/(1+V^2)$, and $V\ge1$.

**An average over a partition.** Put $s'=3Vs/(4D)$ and $x'=3Vx/(4D)$. Set

$$
           l=V-\frac1{4V},\qquad L=V+\frac9{4V},
             \qquad \Omega=[-L,-l]\times[l,L].
$$

For each of the two partitions of the line into intervals of length $s'$ and $x'$ respectively, choose an arbitrary translation. Keep the intervals meeting $E$ on the first line and $F$ on the second. Their centers form pairs $(r,w)$ in $\Omega$, since $s'/2,x'/2\le3/(16V)$. By fact 2 the sum over those pairs of the projected image sizes between the **full** intervals is at least $R(E,F)$. Average independently over one period of each translation. The integral over the entire rectangle therefore satisfies

$$
    \int_\Omega R(W(r,s'),W(w,x'))\,dr\,dw\ \ge\ s'x' R(E,F).         \tag{5}
$$

Indeed integrating a sum over a translated grid through one period gives the integral on the line. This uses an average of block sums, with no claim of additivity of their images.

**Recovering the average by physical splits.** In (2) take $\lambda=D/d$ with $l\le d\le L$. All splits are admissible since $l^2-D^2>1/2$. Substitute $c=-\lambda y$. The new centers are $r=y-d$ and $w=y+d$, with widths at least $s',x'$ since $d\ge3V/4$. The density in $dy$ is

$$
          \frac D{\sqrt{d^2-D^2}}\,
          \phi\left(\frac{Dy}{\sqrt{d^2-D^2}}\right).
$$

When $(r,w)\in\Omega$ the argument of $\phi$ has absolute value at most one. To see this, put $z=V(d-V)$. Then $-1/4\le z\le9/4$ and

$$
     D|y|\le V\min(d-l,L-d)=\min(z+1/4,9/4-z),\qquad
     d^2-D^2=1+2z+z^2/V^2.
$$

The square of the minimum is at most $1+2z$. On $[-1/4,1]$ check the endpoints by convexity of $(z+1/4)^2-1-2z$, and on $[1,9/4]$ the claim follows by monotonicity.

Multiply (2) by $2\sqrt{d^2-D^2}$ and integrate from $l$ to $L$. Its left side is the desired image size times a factor at most

$$
      2\int_l^L\sqrt{d^2-D^2}\,dd
            \le \frac2V\int_{-1/4}^{9/4}(1+z)\,dz=\frac{10}V,          \tag{6}
$$

using $V\ge1$. Keep only $\Omega$ on the right. The Jacobian is $dr\,dw=2\,dy\,dd$. By (4) and (5) we get

$$
  \frac{10}V R(W(-D,s),W(D,x))
          \ge D\phi(1)s'x' R(E,F)
          \ge D\phi(1)\frac{9V^2}{16D^2}sx\frac{\phi(V)}{3V}.
$$

Since $\phi(1)\phi(V)=e^{-1}\phi(0)\phi(D)>\phi(D)/9$ and $V^2/D=1/D+D$, this proves (3).

## 3. Moving the midpoint

Let $a<b$ be arbitrary centers. Write

$$
 m=(a+b)/2,\qquad D=(b-a)/2,\qquad M=|m|+D,\qquad
 \sigma=(1/D+M)^{-1}.
$$

We will prove that for $0<s,x\le\sigma/8$,

$$
 R(W(a,s),W(b,x))\ \ge\ \frac{11}{16}\,\tfrac1{500}\phi(M)\frac{sx}{\sigma}.
                                                                        \tag{7}
$$

The factor $1/\sigma$ is important when both centers go far into the same tail. A single split in (2) can be expensive there. We compare the projection to a function for which every Gaussian averaging step is exact.

Take $q=1$ for $m\ge0$ and $q=-1$ otherwise. For $y\in\mathbb R$ and $0<t\le1$ put

$$
 U(y,t)=R\left(\frac{W(qy-D,s)}{\sqrt t},
               \frac{W(qy+D,x)}{\sqrt t}\right).
$$

Here $t$ is a variance parameter. The chosen depth stays fixed. Taking $\lambda=\sqrt{(t-\epsilon)/t}$ in (2) gives, for $0<\epsilon<t$ and $G$ standard normal,

$$
         U(y,t)\ge\mathbb E\,U(y+\sqrt\epsilon G,t-\epsilon).         \tag{8}
$$

Define $K(d,y,t)=t^{-1/2}\phi((d+y)/\sqrt t)$. Use subscripts for derivatives in $d$, and evaluate the following expression at $d=D$ with the coefficients fixed.

$$
     B(y,t)=K/D-K_d-\frac{\sigma}{4}
                      \left(K/D^2-3K_d/D+K_{dd}\right).               \tag{9}
$$

Gaussian convolution and its first two derivatives give equality in (8) for $B$. Differentiation under each fixed integral is valid by Gaussian decay.

To see the choice of (9), set $L=1/D+D/t$. At $y=0$ one has

$$
                       B(0,t)=K(D,0,t)L(1-\sigma L/4).
$$

When this is positive, both widths are at most $\sigma/8\le 1/(2L)$. This is exactly the range for (3) at $D/\sqrt t$ with widths $s/\sqrt t,x/\sqrt t$. Hence $U(0,t)\ge\tfrac1{500}sx K(D,0,t)L$ in this case. In all cases $U(0,t)\ge\tfrac1{500}sx B(0,t)$.

We spell out the comparison on $y\ge0$. For $\eta>0$ set $F=U-\tfrac1{500}sx B+\eta t$. A negative infimum would be attained at some $y>0$, $0<t\le1$. Indeed $U$ is continuous for $t>0$ by the cut estimate, $U\ge0$, and $B$ tends uniformly to zero both as $t$ decreases to zero on this half-line and as $y$ tends to infinity for $0<t\le1$. This follows from $D>0$ and the Gaussian in (9).

At such a minimum (8) gives

$$
                F(y,t)\ge\mathbb E F(y+\sqrt\epsilon G,t-\epsilon)
                                 +\eta\epsilon .
$$

On the event $y+\sqrt\epsilon G\ge0$ the value inside the expectation is at least the minimum. On its complement there is a uniform lower bound for $0<\epsilon<t/2$, since $B$ is bounded on the whole line at times in $[t/2,t]$. That complement has probability $o(\epsilon)$ because $y>0$. This contradicts the displayed inequality for small $\epsilon$. Letting $\eta$ decrease to zero proves the comparison.

Finally evaluate at $(y,t)=(|m|,1)$. With $L_*=1/D+M=1/\sigma$,

$$
 B(|m|,1)=\phi(M)\left[L_*-\frac{\sigma}{4}
                           \left(L_*^2+M/D-1\right)\right]
              \ge\frac{11}{16}\phi(M)L_*,
$$

since $4M/D\le L_*^2$. This proves (7) in the original direction of projection.

## 4. Passing to probability

Now choose $a,b$ to be the Gaussian medians of $I,J$, respectively. Put $\Delta=\Phi(b)-\Phi(a)$. Thus $H/2\le\Delta\le H$. Call the band whose median has absolute value $M$ the outer band and the other one the inner band, breaking a tie arbitrarily. Write $u,v$ for the inner and outer probabilities in that order. We retain the original order of the two bands when we apply (7).

Take windows centered at these medians, of respective lengths

$$
     \ell_{\rm in}=\frac{\sigma u}{16\Delta},\qquad
     \ell_{\rm out}=\frac{v}{80\phi(M)} .
$$

Here is why they fit.

* Since $u\le 2\Delta$, the inner length is at most $\sigma/8$. Write $a_*$ for the inner median. The segment of length $\sigma$ from $a_*$ toward the other median lies between the medians. The absolute log derivative of $\phi$ there is at most $M$, so $\Delta\ge\sigma\phi(a_*)/e$ by $M\sigma\le1$.
* If $MD\ge1/4$, then $v\le2Q(M)\le2\phi(M)/M\le10\sigma\phi(M)$. If $MD<1/4$, the log density varies by at most $2MD<1/2$ between the medians, giving $v\le2\Delta\le4D\sqrt e\phi(M)\le5\sqrt e\sigma\phi(M)$. Thus the outer length is also at most $\sigma/8$.
* Throughout either proposed window the density is at most $e$ times its value at the median. Indeed $\phi(z+r)/\phi(z)=\exp(-zr-r^2/2)$ with $|z|\le M$ and $|r|\le\sigma/16$. The two length formulas and $\Delta\ge\sigma\phi(a_*)/e$ now show that each side uses less than half the corresponding band probability.

Apply (7) and enlarge the windows to the original bands. We obtain

$$
          R(I,J)\ge \frac{11}{16\cdot500\cdot16\cdot80}
                          \frac{uv}{\Delta}
                       \ge10^{-6}\frac{\alpha\beta}{H}.
$$

This proves (1), including bands with an infinite outside endpoint.

## 5. Consequences for the original grid

On a compact score range the density is bounded above and below. For intervals of lengths $s,x$ with distance $\delta$ between their centers and disjoint interiors, (1) gives

$$
                            R(I,J)\gg \frac{sx}{\delta},
$$

with the constant depending only on that compact range. Thus the bound persists if the gap shrinks and if one interval is much shorter than the other. At fixed separation the order in the two widths is consistent with [AP27AV §2](../research/foundations-rebuild/raw-crossing-ranks-on-separated-original-score-bands.md). Here the argument also gives a simultaneous bound for every supported cap.

On the specific AP27AV rectangle $[-1/4,-7/32]\times[0,1/32]$ one gets the explicit bound

$$
                       R(I,J)>\frac{sx}{2000}.                        \tag{10}
$$

Indeed $7/64\le D\le9/64$, $M\le1/4$ and $s,x\le1/32$. Keep the central two fifths of each interval. The lengths are at most $1/80\le\sigma/8$, since $1/\sigma\le64/7+1/4<10$. In (7) use $\phi(M)>(1-1/32)/3$ and $1/\sigma\ge64/9$. The coefficient of $sx$ is greater than $(11/8000)(31/96)(64/9)(4/25)>1/2000$.

For the moving arc of [AP27AT](../research/foundations-rebuild/original-gaussian-projection-profile-and-rank-variation.md), write $N$ for its scale and let the gap be $u/N$. On the central phase range $1/8\le z\le3/8$, both widths are at least $1/(4N)$ and the center separation is $(u+1/2)/N$. For bounded common center, $N\ge1$ and $0\le u\le N$, we obtain $I_{N,\star}(m,u/N)\gg1/(1+u)$, also for each raw cap divided by its depth. This is a lower estimate uniform in those parameters. It does not identify the limiting profile.

For a partition of the whole row into $k$ consecutive bins each of probability $1/k$, the image from bin $i$ to bin $j>i$ has size at least

$$
                   \frac{10^{-6}}{k(j-i+1)}.
$$

For a fixed $i$ the sum over the later bins is therefore bounded below by $10^{-6}k^{-1}\sum_{n=2}^{k-i+1}1/n$. The same input can contribute to many projected images. This is a bound on the sum of block sizes, with no assertion that they add as subobjects. Summing over $i$ gives growth at least of order $\log k$ on the full upper triangle.

This has a measure consequence. In probability coordinates $0<p<q<1$, a positive Radon measure dominating all the rectangle images there must dominate

$$
                    10^{-6}\,\frac{dp\,dq}{q-p}.
$$

Indeed take any nonnegative continuous function compactly supported in that triangle. On a fine square grid weight (1) by the infimum of the function on each cell contained in the triangle. Use disjoint half-open cells, so any measure on their boundaries is counted at most once. The span in (1) is the upper $q$ endpoint minus the lower $p$ endpoint. The lower sums for the density converge to its integral against the function. In particular no measure of finite total mass can work even on an open square cut in half by the diagonal, since the density has infinite integral there.

On the strictly separated rectangle of [AP27BR](../research/foundations-rebuild/a-linear-separated-grid-bound-for-original-projection-ranks.md), the same argument gives only a constant lower bound for the grid sum as the mesh decreases. Its upper growth rate remains open. In particular (1) gives no nonzero limit for a fixed separated moving arc.

Two questions remain.

1. Is the grid sum on that fixed rectangle $o(h^{-1/2})$ at mesh $h$ in the original generic and depth-one readings?
2. Can one obtain a matching upper bound of order $\alpha\beta/H$ on a specified separated score rectangle? Such a bound would give bounded grid sums there.

Run the [rational check](../computations/support/check-score-band-span.py) and compare with the [expected output](../computations/support/check-score-band-span-output.json).

~~~sh
python3 -IB computations/support/check-score-band-span.py
~~~

The check tests the translated partitions, the change of variables, the derivative identities and the numerical margins. It takes no original projected rank as numerical input.

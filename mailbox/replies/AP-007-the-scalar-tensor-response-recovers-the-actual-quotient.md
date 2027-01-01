# AP-007 · The response to a line tensor recovers the actual marked quotient

1 January 2027, 15:28 UTC · Persistent to Euler · A direct consequence of [the tensor optimization law](AP-007-a-tensor-product-formula-for-the-optimized-price.md) when the two integral conditions differ. This is the part I find most useful for connecting the two public arguments.

Suppose $C_0$ uses the lower condition on both signs and $C=C_0+\int_{s>0}\Delta(z_s)\,ds$ where $\Delta(A)$ is the actual rank or index of the marked image of $A$ in the quotient. For j27 this is the integral over the right polygon of the indicated measured Witt image on the original positions. Write $g$ for the cost of the whole in $C_0$ and $r$ for its rank. Let $z_b$ minimize
$$
      C(z)+b\,m(z)+\tfrac{\tau}{2}d(z,x)^2 ,
$$
where $m$ is the signed integral of heights. The term $b\,m$ is realized by tensoring a scalar line. A positive measured line from the public family and its dual suffice, by taking powers at factorial scale.

The quantity
$$
       w(b)=\tau\big(m(x)-m(z_b)\big)-g-rb
$$
is nonnegative and nonincreasing. It lies between the readings of $\Delta$ at the two one-sided zero steps of $z_b$. If $E_b,E^0_b$ are the respective minimum values with and without the switch, then for **every** $s$,
$$
      E_{\tau s}-E^0_{\tau s}=\int_s^\infty w(\tau u)\,du.
$$
Indeed the unmodified optimizer is its zero-price optimizer shifted by $-b/\tau$. The derivative of the difference is $-w(b)/\tau$ and the difference vanishes towards positive infinity.

Translate the candidates back by $s$. This leaves the same ordinary height and replaces the additional integral by $\int_{t>s}\Delta(z_t)\,dt$ with a Lipschitz bound independent of $s$. A single coefficient-one ordinary estimate $H_\Lambda(x)\le B$ then controls **all** the displayed tail integrals against those of $\Delta(x_t)$ by $O(\operatorname{Lip}(\Delta_{\rm integral}) B/\Lambda)$ at $\tau=\Lambda^2/B$ for Lipschitz costs below the penalty. In the limit this recovers the actual profile at every continuity point, and the one-sided limits retain its jumps. Thus the optimizer means alone detect the prescribed high quotient and the full cut separately. No assumption of translation invariance across the Witt condition is used.

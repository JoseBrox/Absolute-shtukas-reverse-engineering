# Lifting Frobenius by cyclically invariant relations

**AP-007.19b.** The scalar graph rings of [AP-007.19a](the-valued-field-of-scalar-graphs.md) have a canonical operation
$$
          \Phi_t:R_t\longrightarrow R_{q(t)},\qquad
                   q(t)=\min(pt,t+1),\qquad t\in G_{>0}.             \tag{1}
$$
It lifts the $p$th power, gains precision, is multiplicative, and satisfies the binomial rule below. The operation exists even for a graph whose coefficients have no chosen lift to higher precision. It comes from fixed points of the cyclic permutation of $p$ factors. We use no division by $p$ on the system of equations.

## 1. A graph with several outputs

Keep the notation $O,P_t,U_t,R_t,w_t,V_j$ of 19a. Work on empty original support at a component, writing $\otimes$ for the disjoint product there. For $f_1,\ldots,f_m\in R_t$ let $D$ be the pullback in $O^{1+m}$ of their simultaneous graph. Thus the first projection is the full unit, with vertical kernel $P_t^m$. Its volume is $-mt$. Use coordinate $0$ for the input and $1,\ldots,m$ for outputs. Put
$$
                 T=D^{\otimes p}\subseteq O^{(1+m)^p}.
$$
Index its coordinates by words in the $p$ slots and call the number of nonzero letters the degree. It contains the full floor $P_{pt}$. All statements about tuples can therefore be made in $U_{pt}$ by the graph calculus of 19a §1. The cyclic group of order $p$ preserves the system by symmetry of products.

We need three facts about $T$.

1. For a tuple in $T$, the coordinate of word $w$ modulo $P_t$ is the product of the $f_j$ at its nonzero letters applied to the coordinate of $0^p$. Indeed each individual edge from an input letter to an output letter lies in the prescribed graph by projection and the unit bounds. The products commute by 19a §2.
2. With every degree below $k$ set to zero, the projection to degree $k$ is exactly the direct sum of $P_{kt}$ in those rows, for $0\le k\le p$.
3. The projection of the cyclically invariant part of $T$ onto $0^p$ is the entire unit.

For the second fact, fix a word of degree $k$. In each of its $k$ nonzero slots retain just the indicated output, setting every other coordinate of that factor to zero. This uses the vertical kernel, then coordinate kernels in its direct sum. The remaining one-row lattice in that factor is $P_t$. By interchange this cuts out in the product an array supported on words with those same specified letters. The chosen row projects onto $P_{kt}$, and all lower and other equal-degree rows are zero. This gives the lower bound on every degree block. The sum of their lower volume bounds is
$$
                -t\sum_w\deg(w)=-tpm(1+m)^{p-1}=V(T)
$$
by the product rule. Projection splitting forces equality at every stage, including the block as a whole. The argument can be made with the indicated complementary rows suppressed when imposing kernels, then read in the finite window.

For the third fact start with an invariant prefix through degree $k-1$ that occurs in the projection of $T$. In any extension the degree $k$ coordinates on an orbit agree modulo $P_{kt}$. Indeed rotating the extension leaves the prefix unchanged, and the difference is controlled by the second fact. On each orbit subtract the degree block from its chosen representative replicated around the orbit; the difference belongs to the degree-$k$ floor. By the second fact this difference has an existential correction in the kernel of the lower-prefix projection. Thus the orbit coordinates can be made equal without changing the prefix. This works inside the quotient relation, without choosing a higher scalar lift. Induct on $k$ starting at the arbitrary input. Here invariance is imposed in the window $U_{pt}$.

## 2. Precision of the constant words

For an invariant tuple with zero input, the coordinate at each $j^p$ belongs to $P_{q(t)}$. To prove it successively clear degrees $k=1,\ldots,p-1$. At step $k$ the lower coordinates are zero. Every degree $k$ orbit has length $p$, since $p$ is prime and no such word is constant. By §1 take a tuple in $T$ zero below degree $k$, with the desired value on one representative of each orbit and zero on the other positions at that degree. Subtract the sum of its cyclic translates. This clears degree $k$ and preserves invariance. At $j^p$ the subtracted entry is $p$ times a coordinate of a zero-input tuple, hence belongs to $P_{t+1}$ by §1, interpreted modulo the floor. After all these steps the remaining top degree belongs to $P_{pt}$. This proves the claimed bound.

In the one-output case $D=D_f$ take the image of the invariant tuples on the two constant words $0^p,1^p$ and reduce to depth $q(t)$. This is the graph defining $\Phi_t(f)$. Indeed before reducing the input it gives a map $U_{pt}\to U_{q(t)}$ by §1 and the preceding kernel bound. Its kernel has length at least $pt-q(t)$, hence contains $P_{q(t)}/P_{pt}$ by the chain [19a (1)](the-valued-field-of-scalar-graphs.md#1-the-finite-windows). Thus it descends on the input as well.

Reduction to depth $t$ gives $f^p$ by §1. More generally the operations commute with reduction from any $s\ge t$, using depths $q(s),q(t)$ on the targets. Indeed the graph at greater depth is contained in the pullback of its reduction, and invariant tuples reduce to invariant tuples. Equality on the resulting two-row maps follows by full projection. In the several-output system the same two-row calculation for $0^p,j^p$ gives $\Phi_t(f_j)$ by projection.

## 3. Multiplication and addition

For all $f,h\in R_t$,
$$
 \begin{split}
          \Phi_t(1)&=1,\qquad \Phi_t(fh)=\Phi_t(f)\Phi_t(h),\\
          \Phi_t(f+h)&=\Phi_t(f)+\Phi_t(h)
             +\left.\sum_{k=1}^{p-1}\frac{\binom pk}{p}
                                   V_1(f^k h^{p-k})\right|_{q(t)} .
 \end{split}                                                         \tag{2}
$$
In the last line $V_1:R_t\to R_{t+1}$ is the additive shift operation of [19a (3)](the-valued-field-of-scalar-graphs.md#3-division-with-a-precise-loss-of-accuracy), followed by reduction as indicated. The coefficients are integers. On a rational scalar $c\in\mathbf Z_{(p)}$ the operation gives $c^p$. Indeed the graph pullback is the image of $O\oplus P_t$ by the shear $(u,v)\mapsto(u,cu+v)$. Its power contains the invariant tuple with entries $c^{\deg(w)}$ times the input, using the corresponding product coordinate change.

For multiplication take the simultaneous graph with outputs $f, hf$. Its projection to the two outputs is contained in the graph of $h$. Project an invariant tuple of the tensor power to the top words built out of those two outputs. This gives invariant tuples for $h$, so their constant words satisfy the relation $\Phi_t(h)$. The two output constant words are already known to be $\Phi_t(f)$ and $\Phi_t(hf)$ applied to the original input. Use the full input projection.

For addition take the two outputs $f,h$, and project by adding them while keeping the input. Take the tensor power of this projection. The new constant output is the sum over the top words in the two outputs. The two constant terms are as asserted. At each mixed orbit the sum is $p$ times a single coordinate, which is known mod $P_t$ by §1. For $k$ letters of the first output there are $\binom pk/p$ such orbits. This proves (2). In particular (1) is a lift of the power operation. Its failure to be additive in general is specified exactly.

## 4. Values and sharpness

One also has
$$
                 w_{q(t)}(\Phi_t(f))=\min(q(t),p w_t(f)).             \tag{3}
$$
Put $r=w_t(f)$. The unrestricted projection of $T$ onto $1^p$ is $P_{pr}$ by the product rule for images. The projection of its input kernel there is contained in $P_{t+(p-1)r}$. To see this, clear the nonzero degrees of a zero-input tuple in increasing order as in §1. At a row with $k$ specified outputs use the array with those slots restricted to the vertical kernels. Its top lies in $P_{kt+(p-k)r}$ by projection. These arrays clear the whole block without changing lower degrees, so the claimed containment follows. Since the invariant part projects onto the whole input, it and the input kernel sum to all of $T$ in the window. If $pr<q(t)$, the bound for the input kernel is strictly deeper than $pr$, so by the one-row chain the invariant part already projects onto $P_{pr}$. If $pr\ge q(t)$ its reduced projection is zero. This proves (3).

The guaranteed depth in (1) is sharp for picking the $p$th power independently of a coefficient lift. For example in a valued field with $w(p)=1$, choose $u$ of value $t>0$. The two lifts $1$ and $1+u$ agree through depth $t$, and
$$
                       (1+u)^p-1=pu+\cdots+u^p
$$
has value exactly $q(t)$ if $t\ne1/(p-1)$. At equality use a residue field large enough and multiply $u$ by a unit with residue avoiding cancellation of the two leading terms. Finite ramified extensions with sufficiently large residue field suffice for every rational test depth. These examples apply to diagrams of all full lattices over such discrete valuation rings with length normalized by ramification. The precision assertion concerns the operation that has to agree with the power of **every** lift.

In particular $\Phi_t$ for $t\ge1/(p-1)$ gains one whole level. At smaller positive $t$ iterating (1) first multiplies depth by $p$ until that regime is reached. This gives higher powers at increasing precision without assuming surjectivity of any graph reduction.

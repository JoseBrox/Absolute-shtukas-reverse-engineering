# A line-element construction of the parameter and both markings

A candidate with a special \(\lambda\)-ring structure has a route to the literal parameter that does not start from a chosen weight-one frame. In the big Witt model the parameters are the invertible line elements. The two maps can then be built by exterior-power operations and multiplication rather than imposed as formulas in the parameter. This is a criterion for the proposed condensed object, not a proof that it carries the required structure.

## Recovering the parameter

For a commutative ring \(S\), let \(W(S)\) be the big Witt ring in the series convention, so its additive zero is \(1\), its multiplicative unit is \(H_*=(1-t)^{-1}\), and its first-component homomorphism \(\epsilon:W(S)\to S\) is the coefficient of \(t\). Use the canonical **special** \(\lambda\)-operations of this cofree \(\lambda\)-ring. In the symmetric-function description \(W(S)=\operatorname{Hom}_{\mathrm{rings}}(\Lambda,S)\), one has
\[
 \epsilon(\lambda^i(w))=w(e_i),\qquad H_w(t)^{-1}=\sum_{i\ge0}(-1)^i w(e_i)t^i.
\]
Indeed \(\lambda^i\) is plethysm by \(e_i\), and evaluation in \(e_1\) gives \(e_i\). See [Borger–Wieland, *Plethystic algebra*, §3](https://maths-people.anu.edu.au/borger/papers/_all/PlethysticAlgebra.pdf#page=15).

An invertible line element is a unit \(\ell\) with \(\lambda^i(\ell)=0\) for \(i>1\). The displayed identities imply that its series is \((1-qt)^{-1}\), with \(q=\epsilon(\ell)\in S^\times\). Conversely the element with this series is a line element: the polynomial ring \(\mathbb Z[X]\) with \(X\) a line element has a cofree comparison from evaluation \(X\mapsto q\); the image of \(X\) is this one-letter series and hence is a line element. The inverse is the element for \(q^{-1}\). This works on every coefficient ring, including rings of positive characteristic. In particular the line-element functor is the Laurent torus, with \(\ell^m\) giving its actual power pullbacks. Choosing an element of this representing functor fixes the orientation relative to \(\epsilon\); it does not declare the two points \(q\) and \(q^{-1}\) equal.

## The two operations are generated from the line element

Use Witt addition and multiplication on \(W(S)\), and put \(s_n=\sigma^{n-1}(1+\ell)\), where \(\sigma_t(x)=\lambda_{-t}(x)^{-1}\) in the \(\lambda\)-ring. Since \(1\) and \(\ell\) are line elements,
\[
 \sigma_t(1+\ell)=(1-t)^{-1}(1-\ell t)^{-1}.
\]
Consequently \(s_n\) is the Witt sum of \(\ell^i\) for \(0\le i<n\), and its series has reciprocal \(\prod_{i<n}(1-q^it)\). Define the forward map to be multiplication by \(s_n\). It is a graded homomorphism on the series group: multiplication by a Teichmüller element \([a]\) scales the series argument by \(a\), as one verifies first on products of one-letter series and then by [integral probe detection](integral-probe-detection.md). Hence multiplication by \(s_n\) gives the original forward mark. Define dilation to be multiplication by the unique line element of first component \(\epsilon(s_n)\), allowing the Teichmüller element even when this scalar is not a unit. This gives the actual dilation, including singular specializations.

The identity \(s_{mn}(\ell)=s_m(\ell)s_n(\ell^m)\) is multiplication of finite sums in the Witt ring, and \(\epsilon\) carries it to the identical scalar relation. This proves both semilinear cocycles. Taking the reciprocal series on the unit gives the [initial finite free algebra](marked-probe-algebra.md) including all multiplicities, so the previous split and nonsplit controls apply. The formulas commute with restriction and arbitrary base change.

## What an independently defined object still has to provide

For any special \(\lambda\)-ring \(A\) and ring homomorphism \(a:A\to S\), the cofree comparison \(A\to W(S)\) is \(x\mapsto (e_i\mapsto a(\lambda^i(x)))\). These are named comparison coordinates without prescribing the Laurent lattice or progression. The candidate must still show that the relevant curves and line elements of this comparison occur on its actual overlap with the required integral fullness. A \(\lambda\)-structure and a map to \(S\) alone do not do that: take the binomial \(\lambda\)-ring \(\mathbb Z\) and \(a=\mathrm{id}\). Its invertible line-element set is only \(\{1\}\), whereas \(W(\mathbb Z)\) has the line for \(-1\) too. Specialization data, not just the abstract existence of \(\lambda\)-operations, therefore remain essential.

The [exact replay](check-line-element-marks.js) checks both cocycles by series expansion over several rings with zero divisors and includes the nonunit-trace examples. The projective \(K\)-theory interpretation supplies a model for these operations; no occurrence in the absolute-shtuka overlap has yet been proved.

The [companion test](companion-jets.md) gives a finite-cutoff criterion for fullness by retained automorphisms, without requiring the full special lambda-structure.

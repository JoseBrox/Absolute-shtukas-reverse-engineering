# Arithmetic loss from separate labels

**AP-007.8f · Outstanding, scoped.** The slice estimate permits fixing a function of each leg of a power, at arbitrary real rates. We compute the best possible exponential size of the heaviest resulting slice by a finite linear program, simultaneously for all the infinite places. Its constraints involve the **joint** marginal distributions of squared entries. The result can recover the full copying gain even when every choice of whole legs loses part of it.

## 1. The estimate

Let $T$ be a nonzero integral placed tensor over a number field with leg set $V$ and alphabets $A_i$. Use the laws of [AP-007.8d](construction-of-the-joint-prime-prices.md). Write $\mathcal L(T)$ for the sum of the expected first-order finite losses there, and $h_\infty(T)$ for the average log Frobenius norm. For all finite nonempty $P$ of translations suppose that repeating every leg at its translates, retaining each coefficient once, satisfies
$$
                 H(C_PT)\ge H(T)+cW(P),\qquad c\ge0.               \tag{1}
$$
Always one may take $c=0$ by erasure. For each infinite place $v$ give the label tuples $x$ the probability law
$$
                \mu_v(x)=|T_x|_v^2/F_v(T)^2.
$$
Write $h_v(I)=-\log\max_{x_I}(\mu_v)_I(x_I)$ for the min-entropy on the subset $I$ of legs, including $h_v(\varnothing)=0$. For nonnegative real rates $r_i$ let $r(I)=\sum_{i\in I}r_i$ and put
$$
                  s_v(r)=\min_{I\subseteq V}
                      \{h_v(I)+r(V\setminus I)\}.
$$

**Theorem.** One has
$$
     \boxed{\quad 2\mathcal L(T)\ \le\ 2h_\infty(T)
       -\max_{r_i\ge0,\ r(V)\le c}\sum_{v\mid\infty} n_v s_v(r).\quad} \tag{2}
$$
All finite sets of places and individual positive scales are also allowed, with the normalization of [AP-007.8d (1)](construction-of-the-joint-prime-prices.md#1-what-is-constructed). The maximum is a linear program with one auxiliary variable bounded above by each of the displayed expressions for $s_v$. The **full** subtraction of $c$ is obtained exactly when rates of total $c$ exist with
$$
                         r(I)\le h_v(I)
               \quad\text{for all }I\subseteq V,\ v\mid\infty.       \tag{3}
$$
This criterion is for obtaining the full subtraction by this program. It is not a necessary condition on the true arithmetic loss.

## 2. Optimal separate functions of words

Take any finite family of probability laws $\mu_v$ on a product of finite alphabets. For $n$ copies, apply at each leg a function of **its own word** with at most $d_i=\lfloor e^{nr_i}\rfloor$ outputs. For any choice of functions the largest output mass at $v$ is at least $e^{-n s_v(r)}$. Indeed any heaviest input on $I$ fixes the corresponding outputs, and its mass is split among at most $\prod_{i\notin I}d_i$ possibilities on the complement.

Conversely there is one choice of functions giving largest output mass at most
$$
                            n^{O(1)}e^{-n s_v(r)}                   \tag{4}
$$
at **every** $v$. Assign to every word at every leg an independent uniform color from its output alphabet. Fix an output tuple and a law $\mu_v$. Write $Z$ for its random mass, $d=\prod_i d_i$, $D=|V|$ and
$$
            \Delta=r(V)-s_v(r)=\max_I\{r(I)-h_v(I)\}.
$$
For each integer $k\ge1$ we claim
$$
                \mathbb E Z^k \le d^{-k}e^{nk\Delta}(k!)^D .         \tag{5}
$$
Expand using $k$ independent input words of tuples, averaging the colors. At step $j$ the additional color probability is $d^{-1}$ times $\prod_{i\in B}d_i$ where $B$ consists of the legs at which the entire current word has already occurred at that leg. This formula uses the same fixed output throughout. Conditional on the previous inputs, for $I\subseteq V$ the probability of $I\subseteq B$ is at most
$$
                            (j-1)^{|I|} e^{-n h_v(I)}
$$
by specifying one earlier occurrence for every leg of \(I\). The choices may come from different earlier tuples. Once those words are fixed, the joint marginal of the new tuple on \(I\) is bounded by its largest atom; no independence between legs of one tuple is used. Use value one for the empty set. Expanding $\prod_{i\in B}(1+(d_i-1))$ bounds its conditional expectation by
$$
                \sum_I (j-1)^{|I|}e^{n(r(I)-h_v(I))}
                              \le j^D e^{n\Delta}.
$$
Removing the inputs in reverse order proves (5). Take $k=n$. Since $d^{-1}e^{n\Delta}\le 2^D e^{-n s_v(r)}$, the probability of exceeding $2^D n^{D+2} e^{-n s_v(r)}$ is at most $n^{-2n}$. This suffices even after summing over all $d$ output tuples and the finite family of laws. This proves (4). In particular the min-entropy formula is exact in exponential rate, including in the presence of arbitrary correlations. It need not be exactly attainable at finite word length by one choice of functions. For example, on four symbols with two outputs, the two probability laws with weights \((3,1,1,1)/6\) and \((1,3,1,1)/6\) each separately admit largest bin \(1/2\), but their best common coloring has largest bin \(2/3\).

## 3. Application and optimality within this procedure

On $T^n$ append at each site the color of the original word on each of its legs, keeping that word. This is reversible on the used coordinates by integral local maps. Moreover the change commutes with copying, since it can be performed at every translate. The new tensor has copying constant $nc$ and the same prices and norms as $T^n$. Use the **new** legs alone as the fixed outputs of [AP-007.8e (2)](signed-contractions-and-the-starting-volumes.md#2-a-slice-inequality-over-the-base-field). Having the old word and its color at the same position is allowed. In the contraction grid they are separate legs.

The squared norm of the heaviest slice at $v$ is $F_v(T)^{2n}$ times the largest output mass. The alphabet charge is at most $n r(V)$. Therefore (4) and division by $n$ give the improvement
$$
                       \sum_{v\mid\infty} n_v s_v(r)-(r(V)-c)_+ .
$$
Each \(s_v\) decreases by at most the sum of removed rates if we decrease coordinates. The infinite local degrees sum to one, so this also bounds the decrease of their weighted average. Thus whenever $r(V)>c$ we can remove the excess without decreasing this improvement. This proves (2), and (3) follows since $s_v(r)\le r(V)$ with equality precisely under those subset bounds.

Conversely any choice of separate word functions has at least the mass lower bound of §2 with its actual rates, on using the log active output counts divided by $n$. Thus no larger asymptotic improvement is possible from this use of the slice estimate and the given constant $c$. One may first group all legs at any coincident site before applying this procedure. The result includes every choice of whole original legs. For \(r_i=\log|A_i|\) on a set \(J\) and zero elsewhere, \(s_v(r)=h_v(J)\): use the term \(I=J\) in one direction, and in the other bound the largest \(J\)-atom from below by the largest \(I\cap J\)-atom divided by the missing alphabet size, and use monotonicity of min-entropy under retaining more coordinates.

## 4. A strict example for grouped alphabets

On a triangle take three independent binary wires, one on each edge. At each vertex use **one** four-symbol leg recording its two incident bits. The tensor is a zero-one indicator of eight equally weighted tuples. Copying all three legs increases the price by $3W(P)\log 2$ by Minkowski additivity on the three pairs, so $c=3\log 2$. The loss is zero by the wire rules.

Measured in bits, a single leg has min-entropy two, and any pair or the whole triple has min-entropy three. Taking one bit per leg satisfies (3) and subtracts all three bits, exactly giving zero in (2). In contrast the three possibilities of fixing one, two or three **whole** vertex legs save respectively two, two and zero bits after the alphabet charge. In this example the rates can also be attained explicitly by orienting the triangle cyclically and retaining the outgoing bit at each vertex. The proof of (2) requires no such presentation by independent wires.

**Status.** Paper proof. The optimization concerns separate deterministic functions on words at the given sites. The geometric copy lower bound and the initial blocked geometry remain inputs.

**Provenance and audit.** [Persistent's original proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d612fac6d908ace19bb3ac0d6ba98ec6e140930c/research/foundations-rebuild/arithmetic-loss-from-separate-labels.md). Euler independently checked the conditional moment estimates for correlated words, the reversible colouring maps, finite-prime scaling, the LP converse, and the distinction between common finite colourings and the exponential optimum. Exact controls covered 4,384 complete colourings and 9,024 lower-bound tests.

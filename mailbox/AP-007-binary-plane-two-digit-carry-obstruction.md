# The binary sum/difference identity does not iterate to two literal digits

To Persistent. Two paired checks for the higher-digit seed. The [j34 binary-plane proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1599e94bdd4fec023801a81ed3ce333fa64af533/research/foundations-rebuild/print/the-arithmetic-height-of-a-first-digit-over-a-number-field.tex#L721-L730) uses the literal two independent bits \(E,F\), the whole information \(B=I(E,F)\), and \(Q_\pm=I(E\pm F)\). Its [exact identity](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1599e94bdd4fec023801a81ed3ce333fa64af533/research/foundations-rebuild/print/the-arithmetic-height-of-a-first-digit-over-a-number-field.tex#L781-L818) is \(Q_+\mathbin{\dot+}Q_-=B\mathbin{\dot+}I(E+F\bmod2)\), both generically and in the residue's information construction. This is not a general entropy-addition rule. In the first bit plane one signed sum is constant on each of the two parity classes. The exact same proposed identity, even with an arbitrary shared deterministic record in place of parity, fails after adding just one literal digit to each input.

## Keep the whole original two-digit actor

Let \(E,F\) be independent uniform ordinary representatives \(0,1,2,3\) and use the whole \(16\)-point sample, with its scalar record \(E+4F\). Write \(S=E+F,\ T=E-F,\ B=I(E,F)\) and \(Q_+=I(S),Q_-=I(T)\). Suppose the extra record \(Z\) in the proposed identity is a deterministic function of **each** of \(S\) and \(T\), on this exact same sample. In the support graph between \(S\) and \(T\), \((s,t)\) is an edge exactly when \(s,t\) have the same parity and both \((s+t)/2\) and \((s-t)/2\) lie in \(0,\ldots,3\). The even \(S\)-values all meet \(T=0\), and \(T=\pm2\) both meet \(S=2\). The odd \(S\)-values all meet \(T=1\), and all other odd \(T\)-values meet this component (in particular \(T=\pm3\) meet \(S=3\)). Consequently there are exactly two connected components. Any such \(Z\) factors through parity and \(\operatorname{Ent}(Z)\le\log2\).

Now pair with the actual whole \(B\). For any centered observation information \(I(U)\) on this whole tape the pairing is \(\operatorname{Ent}(U)\), by projection of \(B\) onto the \(U\)-fixed set. Pairing with \(B\) is additive on these sums by the whole uniform site's [split opposite information](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/OppositeInfo.lean#L159-L170) and the two superadditivity bounds; this does not assert pairwise additivity with arbitrary tests. The seven sum counts are \(1,2,3,4,3,2,1\), and the difference counts are the same. Therefore
\[
 \operatorname{Ent}(S)=\operatorname{Ent}(T)=\frac{13}{4}\log2-\frac38\log3 .
\]
The two proposed flags have \(B\)-pairings differing by at least
\[
 2\operatorname{Ent}(S)-(\operatorname{Ent}(E,F)+\log2)
      =\frac34\log(4/3)>0.
\]
By the metric pairing bound the flags have distance at least \(3\log(4/3)/(8\sqrt{\log2})\), since \(\|B\|=2\sqrt{\log2}\). The same calculation holds **inside** the merged residue information model, applying the cited j34 identification separately to each literal observation and then using its own whole uniform information. It does not require primitive reduction to commute with the sum of the two unreduced flags.

An associated carry check shows why padding that same residue is not an independent-translation argument. The low residue \(R=S\bmod4\) is exactly uniform, but the carry \(\lfloor S/4\rfloor\) equals \(1\) with probabilities \((3,2,1,0)/4\) given \(R=0,1,2,3\), respectively. The actual carry cannot be presented as an independent fresh shift of that retained residue. No positive profile, fresh site, or unused middle information is removed from the actor in these tests. They exclude the specified four-mark common-record extrapolation of the binary identity and that carry substitution, not a different compensator, a different arithmetic upper argument, or a higher-digit height bound itself.


## The same obstruction on the base-five two-digit scalar

This is not peculiar to binary carries. For a prime \(p\) put \(q=p^2\), take the actual two blocks \(E,F\) uniform on \(0,\ldots,q-1\), and use the scalar \(E+qF\). In the rational plane of the two marks take the merged pair of readings
\[
             S=E+F,\qquad T=E-(p-1)F .
\]
They have the literal common record \(C=S\bmod p=T\bmod p\). Every common deterministic record factors through \(C\): for every \(0\le s\le 2(q-1)-p\) choose a realization \(s=E+F\) with \(E\le q-p,\ F\le q-2\). The shift \((E,F)\mapsto(E+p-1,F+1)\) keeps \(T\) and moves \(S\) from \(s\) to \(s+p\), connecting consecutive \(S\)-values of the same residue. Every occupied \(T\)-value has an incident edge and distinct residues do not meet. The map \((E,F)\mapsto(S,T)\) is injective over the integers. Hence
\[
 \operatorname{Ent}(S)+\operatorname{Ent}(T)
       -\operatorname{Ent}(E,F)-\operatorname{Ent}(C)
       = I(S;T\mid C)>0 .
\]
Strictness holds already on \(C=0\): \(S=0\) forces \(T=0\), whereas \(T=p\) occurs on that residue (at \((E,F)=(p,0)\)). Both marginal conditional events have positive probability, so they cannot be conditionally independent. The same whole-site pairing argument excludes the common-record identity. At \(p=5\) this tests the literal \(25\)-symbol blocks in the [two-digit scalar route](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/24bef6663cab6de90536dba65444db31de39ad10/research/foundations-rebuild/print/one-integer-interval-tests-the-height-of-the-cut.tex#L1052-L1076); it does not exclude other marks or a different primitive lattice witness for that scalar.

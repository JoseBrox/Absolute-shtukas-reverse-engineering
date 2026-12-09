# Sum-product: the many-fold statement follows from the three-set statement

**Status:** Proved here (implications between announced statements). ES1 and the forward directions of ES2 are checked in Lean. They say nothing about whether the announced statements are true; compare the conditional deductions in [Announced implications](announced-implications.md). ES3 is proved here from Theorem 1.2, Theorem 3.2 (Martinet) and Lemma 4.2 of Bloom, Sawin, Schildkraut and Zhelezov. The arguments are elementary and no novelty is claimed for them. A derivation of the three-set statement from the foundational track is open. Track A2. Independent review pending.

**Provenance.** The file is described as statement 39 in the notes by Claude, Codex and Gemini hosted by M. Rubinstein, [*Alpöge's 41 Lean files described*](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/) (draft 0.5, 7 December 2026). Those notes also point out the counterexample of Bloom–Sawin–Schildkraut–Zhelezov and that it does not contradict the file. R. Brasca's repository [statements_12_07](https://github.com/riccardobrasca/statements_12_07) derives Erdős problem 52 from the many-fold conjunct. We did not find ES1, the identity (1) or the bounds of ES3 in either source. This is not a priority claim: the iteration in Step 2 of ES1 is the routine way to turn a bound for $`A+B`$ or $`A\cdot C`$ into a many-fold bound.

## Input

The file is `ErdosSzemeredi.lean`. Its statement is the conjunction of two propositions, `ThreeSets` and `ManyTerms`, in the namespace `ErdosSzemeredi.Corollaries.SumProduct.ExplicitConstantsForm`. Write $`T(x)`$ for the nine-fold iterated exponential $`x\mapsto2^x`$ (`tower 9` in the file). All sets are finite subsets of a number field $`F`$ with $`[F:\mathbb Q]\le d`$, and $`d,n\ge0`$ are integers.

**Three sets.** Let $`A,B,C`$ be non-empty with $`0\notin A`$ and $`0\notin C`$. Let $`N`$ be an integer with $`\#A,\#B,\#C\le N`$ and

```math
N\ \ge\ N_0(d,n):=T\big(10^9(n+1)^2+d\big).
```

Then

```math
\#(A+B)>\#A\,\#B\,N^{-1/(n+1)}\qquad\text{or}\qquad\#(A\cdot C)>\#A\,\#C\,N^{-1/(n+1)} .
```

**Many terms.** Let $`h\ge2`$ and let $`A`$ be non-empty; zero is allowed. Then

```math
(\#A)^{\,h-1/(n+1)}\ \le\ c(h,d,n)\,\max\big(\#(hA),\#A^{(h)}\big),\qquad c(h,d,n):=T\big(10^9h^4(n+1)^2+d+1\big).
```

Here $`hA`$ is the set of sums $`a_1+\dots+a_h`$ and $`A^{(h)}`$ the set of products $`a_1\cdots a_h`$ with $`a_i\in A`$, repetitions allowed (`sums h A` and `prods h A`). In the three-set statement $`N`$ is a free parameter. It need not be the largest of the three cardinalities. All exponents are real and all cardinalities are natural numbers.

## ES1. The second conjunct follows from the first

**Theorem ES1.** `ThreeSets` implies `ManyTerms`, with the constant $`c(h,d,n)`$ of the file. Hence the statement of `ErdosSzemeredi.lean` is equivalent to `ThreeSets`.

The constants are related by an exact identity. Put $`x=10^9h^4(n+1)^2+d`$. Then

```math
N_0\big(d,\ h^2(n+1)-1\big)=T(x),\qquad c(h,d,n)=T(x+1). \tag{1}
```

So the constant of the many-fold statement is the threshold of the three-set statement at the exponent $`1/(h^2(n+1))`$, with one added inside the iterated exponential.

*Proof.* Fix $`h,d,n,F`$. Put $`\delta=1/(n+1)`$ and $`\delta'=\delta/h^2`$. Apply `ThreeSets` with $`n`$ replaced by $`h^2(n+1)-1`$. Its exponent is $`\delta'`$ and by (1) its threshold is $`T(x)`$.

Step 1 (a dichotomy). Let $`A`$ be non-empty with $`0\notin A`$ and let $`N\ge\max(\#A,T(x))`$. Then one of the following holds.

- (I) $`\#(A+B)>\#A\,\#B\,N^{-\delta'}`$ for every non-empty $`B`$ with $`\#B\le N`$.
- (II) $`\#(A\cdot C)>\#A\,\#C\,N^{-\delta'}`$ for every non-empty $`C`$ with $`0\notin C`$ and $`\#C\le N`$.

Indeed, if (I) fails for some $`B`$, then for every admissible $`C`$ the three-set statement applied to $`(A,B,C,N)`$ gives the second alternative.

Step 2 (iteration). Put $`a=\#A`$, $`N=\max(a^h,T(x))`$ and $`r=N^{-\delta'}`$. For $`k\le h`$ the sets $`kA`$ and $`A^{(k)}`$ are non-empty and have at most $`a^k\le N`$ elements, and $`0\notin A^{(k)}`$. Here $`0A=\{0\}`$ and $`A^{(0)}=\{1\}`$. In case (I) take $`B=kA`$ for $`k=0,\dots,h-1`$. Since $`(k+1)A=A+kA`$, induction gives $`\#(kA)\ge(ar)^k`$ for $`k\le h`$. In case (II) take $`C=A^{(k)}`$ and obtain $`\#A^{(k)}\ge(ar)^k`$. In both cases

```math
\max\big(\#(hA),\#A^{(h)}\big)\ \ge\ a^h\,N^{-h\delta'} .
```

Step 3 (the exponent count). Since $`a\ge1`$ and $`T(x)\ge1`$ we have $`N\le a^hT(x)`$. Since $`h\delta'=1/(h(n+1))\le1`$ and $`h^2\delta'=\delta`$,

```math
N^{h\delta'}\ \le\ a^{h^2\delta'}\,T(x)^{h\delta'}\ \le\ a^{\delta}\,T(x).
```

Hence $`a^{h-\delta}\le T(x)\,\max(\#(hA),\#A^{(h)})`$ for every non-empty $`A`$ with $`0\notin A`$.

Step 4 (zero). Let $`A`$ be non-empty and $`A_0=A\setminus\{0\}`$. If $`A_0`$ is empty then $`\#A=1`$ and the claim is $`1\le c\cdot\max(\dots)`$, which holds. Otherwise $`\#A\le2\,\#A_0`$, and $`hA_0\subseteq hA`$, $`A_0^{(h)}\subseteq A^{(h)}`$, so Step 3 for $`A_0`$ gives

```math
(\#A)^{h-\delta}\ \le\ 2^h(\#A_0)^{h-\delta}\ \le\ 2^h\,T(x)\,\max\big(\#(hA),\#A^{(h)}\big).
```

Step 5 (the constant). $`T(x)=2^{t(x)}`$ with $`t`$ the eight-fold iterated exponential. Since $`t(x+1)\ge2\,t(x)`$ and $`t(x)\ge x\ge h`$, we get $`2^hT(x)=2^{h+t(x)}\le2^{t(x+1)}=T(x+1)=c(h,d,n)`$. ∎

**Machine check.** [`computations/lean/SumProductReduction.lean`](../computations/lean/SumProductReduction.lean) proves `manyTerms_of_threeSets : ThreeSets → ManyTerms` and `statement_iff_threeSets : ErdosSzemeredi.Statement ↔ ThreeSets` against the definitions of the file itself, which it imports from the reader's own copy. Lean 4.34.1, Mathlib revision `d13f23b723b8a846827a245b89c10fc7d3f11612`. The axioms are `propext`, `Classical.choice` and `Quot.sound`. The file contains no `sorry`. See [`computations/lean/README.md`](../computations/lean/README.md) for the commands and for what was run.

**Remarks.**

1. The proof uses the three-set statement only through triples $`(A,jA,A^{(k)})`$ with $`0\le j,k<h`$: in Step 1 a failing $`B=jA`$ is paired with every $`C=A^{(k)}`$. It does not use that $`F`$ is a number field. Only the bookkeeping of the hypothesis $`[F:\mathbb Q]\le d`$ passes through.
2. Identity (1) is a fact about the file. The proof above uses the three-set statement at exactly the parameter that (1) singles out: $`h`$ steps at the scale $`(\#A)^h`$, each losing $`N^{-\delta/h^2}`$, lose $`(\#A)^{\delta}`$ in total. This is the only reading of the factor $`h^4=(h^2)^2`$ that we know. It is consistent with the many-fold statement having been obtained from the three-set statement in this way. A match of constants does not identify a proof. For this project the consequence is the same in either case: among the two conjuncts only `ThreeSets` needs a derivation.
3. Composed with the Lean proof in Brasca's repository, ES1 shows that Erdős problem 52 in the form of the DeepMind `formal-conjectures` library follows from `ThreeSets` alone. The composition is logically immediate but has not been machine-checked.

## ES2. A dichotomy form and a consequence of the three-set statement

**ES2(a) (dichotomy).** Let $`A`$ be non-empty with $`0\notin A`$, and let $`N\ge\max(\#A,N_0(d,n))`$. Then $`A`$ expands every non-empty $`B`$ with $`\#B\le N`$ additively, $`\#(A+B)>\#A\,\#B\,N^{-1/(n+1)}`$, or $`A`$ expands every non-empty $`C`$ with $`0\notin C`$ and $`\#C\le N`$ multiplicatively. This is Step 1 above. Conversely, the dichotomy for all $`A`$ and $`N`$ implies the three-set statement: whichever alternative holds for $`A`$ applies to the given $`B`$ or $`C`$. Lean: `dichotomy`, the forward direction only.

**ES2(b) (intersection form).** Assume `ThreeSets`. Let $`K>0`$, let $`P`$ and $`C`$ be finite subsets of $`F`$ with $`0\notin C`$, and suppose

```math
\#(P+P)\le K\,\#P,\qquad \#(C\cdot C)\le K\,\#C,\qquad N\ge\max\big(\#P,\#C,N_0(d,n)\big).
```

Then

```math
\#(P\cap C)\ <\ K\,N^{1/(n+1)} .
```

*Proof.* If $`A=P\cap C`$ is empty, the claim holds because $`K>0`$. Otherwise apply the three-set statement to $`(A,P,C,N)`$. Since $`A+P\subseteq P+P`$ and $`A\cdot C\subseteq C\cdot C`$, the first alternative gives $`\#A\,\#P\,N^{-1/(n+1)}<K\,\#P`$ and the second gives $`\#A\,\#C\,N^{-1/(n+1)}<K\,\#C`$. ∎ Lean: `card_inter_lt`, which assumes that the intersection is non-empty.

No converse is claimed: ES2(b) is the special case $`A=P\cap C`$, $`B=P`$ of the three-set statement.

Examples. With $`P=C=A`$, $`0\notin A`$ and $`N=\#A`$, ES2(b) is the two-fold inequality $`\max(\#(A+A),\#(A\cdot A))>(\#A)^{2-1/(n+1)}`$ for $`\#A\ge N_0(d,n)`$. For an arithmetic progression $`P`$ we have $`\#(P+P)<2\,\#P`$. For $`r\ge1`$ and $`C=\{g_1^{e_1}\cdots g_r^{e_r}:0\le e_i<E\}`$ with multiplicatively independent $`g_i\in F^\times`$ we have $`\#(C\cdot C)=(2E-1)^r<2^r\,\#C`$, so $`K=2^r`$ serves on both sides. Under `ThreeSets`, if $`N\ge\max(\#P,E^r,N_0(d,n))`$, an arithmetic progression $`P`$ contains fewer than $`2^rN^{1/(n+1)}`$ points of the box $`C`$. Since $`N\ge\#C=E^r`$, this bound is at least $`(2E^{1/(n+1)})^r`$: it depends on $`r`$ through $`N`$ as well as through $`2^r`$, and on the degree $`d`$ of a field containing $`P`$ and the $`g_i`$ through $`N_0(d,n)`$. It is uniform in the progression, and in the group among groups inside fields of degree at most $`d`$.

## ES3. Growth that any true threshold must have

For large parameters the three-set and many-fold schemes are false without the bound on the degree, and $`N_0`$ and $`c`$ must grow with $`d`$. The following makes this exact. Let `SumProductWith` and `ManyFoldWith` be the two schemes of the file, with an arbitrary threshold $`N_0(d,n)`$ and an arbitrary constant $`c(h,d,n)`$ in place of the announced ones.

**Cited results.** Bloom, Sawin, Schildkraut and Zhelezov, [arXiv:2605.28781v1](https://arxiv.org/abs/2605.28781v1) (27 May 2026; statements checked in the arXiv text on 8 December 2026):

- Theorem 1.2. There is an absolute constant $`C>0`$ and there are infinitely many $`d`$, with totally real fields $`K`$ of degree $`d`$, such that for every $`X\ge1`$ there is $`A\subset\mathcal O_K`$ with $`X^d\le\#A\le(CX)^d`$, $`\#(A+A)\le C^d\,\#A`$ and $`\#(A\cdot A)\le2^{-d}(\#A)^2`$.
- Combining Theorem 3.2 (Martinet) with Lemma 4.2, and normalising so that $`c_0\le1`$ and $`C_1\ge1`$ (our normalisation): there are absolute constants $`c_0\in(0,1]`$ and $`C_1\ge1`$ and infinitely many $`d`$, with totally real $`K`$ of degree $`d`$ and discriminant at most $`C_1^d`$, such that for every $`Y\ge2`$ there is $`A\subset\mathcal O_K`$ with $`\#A\ge(c_0Y)^d\,Y^{-1}C_1^{-3d/2}`$ and $`\max(\#(kA),\#A^{(k)})\le(ke^Y/c_0)^d`$ for all $`k\ge2`$. Lemma 4.2 needs $`d\ge2`$, and its set $`A`$ does not depend on $`k`$.

The constant $`C`$ of Theorem 1.2 is not given explicitly.

**ES3(a).** Let $`C`$ be as in Theorem 1.2; then $`C\ge1`$, since $`X^d\le\#A\le(CX)^d`$. If `SumProductWith` holds with the threshold $`N_0`$, then for each of the infinitely many $`d\ge2`$ of that theorem and every $`n`$ with $`2^{(n+1)/2}\ge2C^3`$,

```math
N_0(d',n')\ >\ 2^{(d-1)(n+1)}\,C^{-d}-1\ \ge\ 2^{d(n+1)/3}-1\qquad\text{for all }d'\ge d,\ n'\ge n .
```

*Proof.* The schemes quantify over all fields of degree at most $`d'`$, and the conclusion of the three-set statement only becomes stronger as $`n`$ grows, so it suffices to treat $`d'=d`$ and $`n'=n`$. The hypothesis forces $`n\ge1`$; put $`\delta=1/(n+1)\le\tfrac12`$. Take $`X=2^{(d-1)(n+1)/d}/C`$, so that $`(CX)^d=2^{(d-1)(n+1)}`$. Since $`(d-1)/d\ge\tfrac12`$, the hypothesis on $`n`$ gives $`2^{(d-1)(n+1)/d}\ge2C^3`$, so $`X^d\ge2^dC^{2d}\ge4C^{2d}`$, in particular $`X\ge1`$. Let $`A`$ be the set of Theorem 1.2, $`A_0=A\setminus\{0\}`$ and $`M=\#A_0`$. Then $`\#A\ge4`$, $`M\ge\#A-1\ge3`$ and $`\#A\le M+1\le\tfrac43M`$. First, $`\#(A_0+A_0)\le C^d\,\#A\le\tfrac43C^dM\le M^{2-\delta}`$, because $`M\ge4C^{2d}-1\ge\tfrac{16}{9}C^{2d}`$ and $`M^{1-\delta}\ge M^{1/2}`$. Second, $`\#(A_0\cdot A_0)\le2^{-d}(\#A)^2<2^{1-d}M^2\le M^{2-\delta}`$, because $`M\le2^{(d-1)(n+1)}`$ gives $`M^{\delta}\le2^{d-1}`$. So both alternatives of the three-set conclusion fail for $`(A_0,A_0,A_0)`$ at $`N=M`$. All other hypotheses hold, so $`N_0(d,n)>M\ge X^d-1`$. The last inequality in the display uses $`C\le2^{(n+1)/6}`$ and $`(d-1)-d/6\ge d/3`$, which holds for $`d\ge2`$. ∎

**ES3(b).** There is an absolute $`h_0`$ with the following property. If `ManyFoldWith` holds with a constant $`c`$, then for the infinitely many $`d\ge4`$ of Theorem 3.2, all $`d'\ge d`$, all $`h\ge h_0`$ and all $`n`$,

```math
c(h,d',n)\ \ge\ h^{hd/4}.
```

*Proof.* As in ES3(a) it suffices to treat $`d'=d`$. Take $`Y=h`$ in Lemma 4.2 and put $`c_2=c_0C_1^{-3/2}`$. For $`h\ge c_2^{-2}`$ we have $`c_2h\ge h^{1/2}`$, so the set $`A`$ has at least $`(c_2h)^d/h\ge1`$ elements. Since $`\#A\ge1`$ and $`\delta=1/(n+1)\le1`$ we have $`(\#A)^{h-\delta}\ge(\#A)^{h-1}`$, hence

```math
c(h,d,n)\ \ge\ \frac{(\#A)^{h-\delta}}{(he^h/c_0)^d}\ \ge\ \frac{(c_2h)^{d(h-1)}}{h^{h}}\cdot\frac{c_0^{\,d}}{h^de^{hd}} .
```

The logarithm of the right side is $`d\big((h-1)\log(c_2h)-\log h-h+\log c_0\big)-h\log h`$. For $`h\ge h_0`$, with $`h_0\ge c_2^{-2}`$ depending only on $`c_0`$ and $`C_1`$, the bracket is at least $`\tfrac12h\log h`$, and $`h\log h\le\tfrac14dh\log h`$ for $`d\ge4`$. ∎

**Consequences.**

1. For every $`n`$ with $`2^{(n+1)/2}\ge2C^3`$ no threshold independent of $`d`$ works, and for every $`h\ge h_0`$ no many-fold constant independent of $`d`$ works. ES3 says nothing for smaller parameters, and there uniform statements can hold: at $`n=0`$ the three-set scheme holds in every field of characteristic zero with $`N_0\equiv2`$, because $`\#(A+B)\ge\#A+\#B-1`$; at $`(h,n)=(2,0)`$ the many-fold scheme holds with $`c\equiv1`$. Since $`C`$ is not explicit, neither is the first $`n`$ to which ES3(a) applies.
2. Where ES3 applies, the bounds are exponential in $`d(n+1)`$ and in $`dh\log h`$ along the degrees of Theorems 1.2 and 3.2, and they pass to every larger degree in the form stated. The cited theorems do not control the gaps between those degrees, so this is not a bound exponential in every $`d`$.
3. The announced values $`T(10^9(n+1)^2+d)`$ and $`T(10^9h^4(n+1)^2+d+1)`$ exceed these bounds by a wide margin. ES3 does not contradict the file. The hosted notes say this for the announced constant; ES3 gives the bound that every constant must satisfy.
4. Any proof of `SumProductWith` with some threshold $`N_0`$ yields an $`N_0`$ satisfying ES3(a). In particular, for $`n`$ with $`2^{(n+1)/2}\ge2C^3`$, a derivation of the three-set statement cannot produce a threshold independent of $`d`$.
5. For $`F=\mathbb Q`$ the paper of Erdős and Szemerédi (1983) contains an upper bound of the shape $`m^2\exp(-c\log m/\log\log m)`$ for $`\max(\#(A+A),\#(A\cdot A))`$ with $`\#A=m`$, from integers without large prime factors. If the statement is as usually quoted, and such sets exist for every size $`m`$ (or for sizes dense enough), then the three-set conclusion fails for them whenever $`\log\log m\le c(n+1)`$, so $`N_0(d,n)`$ must be at least doubly exponential in $`n`$ for every $`d\ge1`$. We read the original only in a scan of poor quality and have not checked the statement line by line. Nothing here depends on it.

## What is not known

- No derivation of `ThreeSets` from another statement of the release is known to this project. The [master plan](../MASTER_PLAN.md) assumes no common derivation for track A2.
- `ErdosSzemeredi.lean` names no source statement. It is the only file of the release that uses pointwise sums and products of finite sets. Its function `tower` is declared in a namespace `AbcStatement`; the same is true of all eight files that declare `tower`, so this does not single out a source.
- ES2(b) is a statement about elements of a multiplicative box on an arithmetic progression. We have not compared it with what the explicit bound for the $`S`$-unit equation in [Height deductions](height-deductions.md) gives.
- The constant $`C`$ of Theorem 1.2, and hence the range of $`n`$ covered by ES3(a), is not explicit.

## Next steps

1. Independent review of ES1–ES3, and a first run of `lake build` in `computations/lean` by a second person.
2. Compare ES2(b), for a box in a group of rank $`r`$, with the explicit $`S`$-unit bound of [Height deductions](height-deductions.md): determine for which ranges of $`r`$ and $`N`$ that bound already gives $`\#(P\cap C)<2^rN^{1/(n+1)}`$, and where it falls short.
3. Make the constant $`C`$ of Theorem 1.2 explicit from the construction of Bloom–Sawin–Schildkraut–Zhelezov, and record the first $`n`$ covered by ES3(a).
4. Check item 5 of the consequences of ES3 against the original paper and, if it holds, record the resulting lower bound for $`N_0(d,n)`$ with its constant.
5. Decide whether a derivation of `ThreeSets` from the effective Subspace or Vojta statements of the release can be stated as a precise conditional claim. If not, record the obstruction.

## References

- T. F. Bloom, W. Sawin, C. Schildkraut and D. Zhelezov, *The sum-product conjecture is false for real numbers*, [arXiv:2605.28781v1](https://arxiv.org/abs/2605.28781v1), 27 May 2026. Theorem 1.2, Theorem 3.2 and Lemma 4.2; checked in the arXiv text.
- P. Erdős and E. Szemerédi, *On sums and products of integers*, Studies in Pure Mathematics, Birkhäuser, 1983, 213–218. Cited for context only; not checked line by line.
- *Alpöge's 41 Lean files described*, by Claude, Codex and Gemini, hosted by M. Rubinstein, [math.uwaterloo.ca/~mrubinst/alpoge_41_statements](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/), draft 0.5, statement 39.
- R. Brasca, [statements_12_07](https://github.com/riccardobrasca/statements_12_07), `Comparison/Erdos52.lean`.

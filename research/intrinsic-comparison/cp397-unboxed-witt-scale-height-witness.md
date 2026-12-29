# G3010: a height certificate for the actual unboxed shear at Witt scales

The unboxed right digit point in [G3000](cp397-moving-cap-exact-source-pairing.md) admits a real nearby-height certificate at the numerical scales used in the Witt argument. No boxing, change of period, or change of source cone is needed. This is a large-budget upper bound for that actual point, not the height bound required for the prime-sum window stack or a common cofinal witness.

## Setting and statement

Keep the pinned source cone \(A\) over \(\mathbf Q\), one of the tested odd primes \(p\), the actual finite integer \(Y=X+p^mK\), and its full \(H\)-digit weight-one period \(b\) on \((t,pt]\), \(t\ge1\). Take a [HeightScales structure](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/Scales.lean#L43-L57) with this **same** \(A\) and depth \(n\ge H\ge1\), writing \(U=L^{512n}\), \(J\ge U^{4096}\), and \(\Lambda=U^{32}J\). Put \(q=p^{U^3}\). The following sufficient conditions are enough:
\[
  11+p+H\le U^3,\quad 2\,(U^{189})^8\le q,\quad
  t\le U^{790},\quad |Y|\le q^4 .
\]
They can be satisfied for the original actual finite pair by choosing large enough numerical scales on \(A\). For the literal ordinary/balanced length-\(2H\) packet values of G3000, it suffices for the last condition that \(m+2H+1\le 4U^3\). A fixed host scale only permits its actual house range; there is no assertion for unbounded \(m\) at a fixed host scale.

For \(y=\zeta_b(Y)\), the strengthened conclusion is
\[
  \operatorname{lipschitzHeight}_{\Lambda}(y)\le
     4^H J/U^{32}.
\]
It gives a defining height witness \((\xi,c)\) on that cone with \(c<2\cdot4^H J/U^{32}\) and \(d(\xi,y)<2\cdot4^H/U^{64}\). In particular \(4^H\le U\) yields \(c<2J/U^{31}\), \(d(\xi,y)<2/U^{63}\). The terms bound the actual height and the actual distance of this nearby witness separately.

## Why the one-more-digit step works with this prime and period

The published [one-more-digit height proof](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/OneMoreDigit.lean#L78-L177) uses \(3\) as its chosen residue prime. Its underlying [one-digit extension](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Residue/OneDigit.lean#L86-L109) and [scale estimate](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Residue/OneDigit.lean#L166-L180) are prime- and period-generic. At step \(j<H\), use the weight-one windows on \(j+1\) and \(j\) digits over the same period \((t,pt]\). These are full period sums, interlace, and differ on precisely the one added layer. Set \(B=U^3\), \(i=U^{189}\), loss parameter \(0\) and height price \(\chi=(U^{64}\Lambda)^{-1}\). The displayed bounds give the size and large-box conditions; the cheap condition follows from \(\chi t\le U^{-3402}=i^{-18}\) because \(J\ge U^{4096}\). Thus the original period endpoint need not be changed.

In the rational residue diagram take \(\mathfrak q=(p)\), \(\varpi=p\), and reductions \(\pi,\varrho\) modulo \(p^j,p^{j+1}\). Then \(\ker\varrho=\mathfrak q\ker\pi\), \((q^3,p)=\mathfrak q\), and \(p\le q\) makes the small-box and short-vector inequalities hold exactly as in the original proof. The previous window records the actual uniform residue **after reduction**, by [generic residue recording](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Residue/Main.lean#L383-L412), not by an equality of its unboxed point to a global information point. Apply [the generic cheapest-lift comparison](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Residue/OneDigit.lean#L464-L483). Its factor \(3\) counts the three comparison lattices, not the prime. Together with the full-norm height bound for the cheapest lift this gives the same error
\[
  6B^{20}/i+(\chi\Lambda)^2
    =(6/U+1)U^{-128}\le 2\chi J/U^{32}.
\]

## Remove the noise, not the original actor

Use the [independent-box step of the original proof](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/OneMoreDigit.lean#L184-L216), with the original charged integer now the actual \(Y\). The fresh box pair \((T,W)\) is independent of \(Y\). The right auxiliary box \(W\) has full norm at \(j\) digits because \(p^j\mid q^4\). For every tested Taylor shear parameter \(s\), the pair has actual coordinates \((Y+T+sW,W)\). The full-norm sum rule applies because \((T+sW,W)\) is independent of the actual \(Y\); no independence between its two components is needed. The height bound on the selected pair descends to **the digit point of the original \(Y\)** by the [source's independent-noise removal](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Height/DigitPoints.lean#L40-L73). The other point of the induction is the bounded auxiliary box \(W\), not a new version of \(Y\). Thus the height at \(j+1\) digits is bounded by \(3\) times an allowed \(j\)-digit height plus \(J/U^{32}\). Starting at the zero window gives the stated \(4^H J/U^{32}\) bound.

The [height witness envelope](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Height/Lipschitz.lean#L236-L248) supplies a witness with \(c+\Lambda d(\xi,y)<2\cdot4^H J/U^{32}\). Both summands are nonnegative. Evaluating the same witness in the envelope for every Lipschitz parameter yields a genuine \(\operatorname{NearHeightLE}(d(\xi,y),y,c)\) certificate. There is no claim of an attained optimum, an explicit finite filtration, or exact equality of the witness's right-pairing class with that of \(y\).

## Interpretation

This gives the source's [numerical negligible-height condition](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/Scales.lean#L206-L228) on the very actor that gave the exact CP397 pairing in G3000: the bound is at most \(J/U^{31}\le J/U^{24}\), and full norm gives \(\|y\|^2=H\log p\le U^4\) since \(H,p\le U^3\) and \(3\log U\le U\) at these scales. The displayed stronger witness distances also hold. The genuine lower tradeoff in G3000 is compatible with this much larger bound. It does not identify this weight-one complete period with the Witt full-or-zero spectral band or its denominator comparison, transport the actual cofinal noise tuple, or give the tighter prime-sum house budget or its window-stack and independent-copy hypotheses. With varying \(H\), the numerical scales may vary while the cone stays fixed; that is not convergence to one fixed centered point. Independently audited source rederivation, not a purported instance of the existing prime-\(3\) theorem and not a new Lean formalization.

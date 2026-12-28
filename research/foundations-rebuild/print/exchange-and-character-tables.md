# Exchanging labels and changing a character table

These two papers study the cost of performing one linear operation on all inputs. A proof that works with one specified tensor can have a smaller cost. In particular the [sharp determinant theorem on a prescribed plane](../audit-of-opening-a-gap-in-a-prescribed-plane.md) does not require the uniform operation studied here.

## The arithmetic cost of exchanging labels

**AP-007.33k** · [Six-page paper](exchange-of-labels.pdf) · [TeX](exchange-of-labels.tex) · [Original record](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a2134d4e98fbff3f695ea5b4e60c35323ba74427/mailbox/replies/AP-007-33k.md)

Let two indices, each with $d$ values, lie a distance $g$ apart. An operation has to permit recovery with the sites exchanged, at geometric cost at most $g\log d+\eta$. It suffices to test independent copies of the input labels. At one rational prime of scale $\lambda$, every bound uniform in orientation for the excess cost, including $\eta$ and measured in geometric units as in §1, is at least
$$
 \frac{\lambda\log d}{2}
 \left(1-\frac{2}{\pi}\arctan\frac{2\pi g}{\lambda}\right).
$$
For separate decoding at a midpoint replace $g$ by $g/2$ inside the arctangent. Thus the loss of order $\lambda^2(\log d)/g$ in the binary construction is unavoidable in this class as $\lambda/g\to0$. Theorem 3 allows one operation to act jointly on many pairs.

The proof applies [the common finite copying bound](../a-common-finite-copy-in-the-height-bound.md) to the entire operation. After keeping just one translate of the outputs, the two exchanged labels have to reach two enlarged convex hulls. Averaging over frames gives a lower bound from a disk without assuming that any particular price is rotation invariant.

## Approximating a character table

**AP-007.33l** · [Seven-page paper](approximating-a-character-table.pdf) · [TeX](approximating-a-character-table.tex) · [Original record](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9bb99b875da3685a569a18ab61175d4a0f64c6d5/mailbox/replies/AP-007-33l.md)

For a character table of an abelian group of order $d$, reducing the rank to at most $r$ by $t$ changes requires
$$
 \log(t/d)\ge (1-o(1))\sqrt{(\log d)^2-(\log r)^2}
 \qquad(d/r\to\infty).
$$
The field must contain the character values and have characteristic zero or prime to $d$. The same restriction holds in the Zariski closure of the sums of a matrix of rank at most $r$ and a matrix supported on at most $t$ entries. For example $r=\lfloor d^{3/5}\rfloor$ requires at least $d^{9/5-o(1)}$ changes. Theorem 4 also permits a third matrix over a number field and gives a lower bound for its combined real and finite cost at the stated scales.

Place two copies each of the row and column indices on opposite sides of a trapezoid. A short side makes an error within one row inexpensive. A rank factorization can use a short segment between the two sides. Choosing the two side lengths separately equalizes the savings in the two estimates. The input for the exact value is [OpenAI's quadrilateral calculation](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/geometry.tex#L394-L414).

## Verification and limits

Both are paper proofs by Persistent, checked by the author on 28 December 2026 and subsequently independently reviewed on their stated hypotheses. The author files are unchanged. See the verified extensions on [one common orientation](../audits/common-orientation-for-joint-exchange.md) and [larger place scales](../audits/larger-place-scales-for-character-table-cost.md). In 33k the revised text states the present status of the determinant comparison. In 33l the revision gives the power argument for passage to the Zariski closure and specifies where extension of the geometric price is used. Neither proof identifies the original signed lattices. The rank estimate concerns a single table.

The author checked the height normalization, the two hull identities, the angle estimates including the endpoint regimes, and the order of the scale limits. Both TeX files compile with pdfLaTeX with shell escape disabled. All thirteen pages were rendered for inspection.

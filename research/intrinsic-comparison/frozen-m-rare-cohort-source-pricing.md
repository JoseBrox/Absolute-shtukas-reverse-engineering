# Rare low-amplitude arms are not a free source repair

The uniform amplitude floor in the [nonconstant-gap path/star exclusion](frozen-m-modulated-path-star-boundary.md) can be replaced by a two-tier phase histogram. This matters for actual fixed-\(M\) half-rich retimings: a rare quarter of the rich arm can fall below amplitude \(.1\), without making all ordinary spectral counterfeits as cheap as that quarter.

## Cohortwise source price

Keep the previous overlap, literal-mark and sparse ordinary support hypotheses; the original numerical 207 comparisons and all source/target roles remain required. Suppose every noncounterfeitable source has magnitude at least \(\alpha>0\); among those, all except packet mass at most \(m_i\) at each mover \(i\) have magnitude at least \(\beta>\alpha\). For path source routing use weights \(w_e=(1,2,1)\) on the successive edges; for star use \(w_e=1\). If \(B_{\rm ord}\) is the already weighted ordinary source debt and \(B_{\rm low}\) its portion matching a low source, the energy charge is at least
\[
  \mathcal E_{\rm source}\ \ge\ 4\beta^2 B_{\rm ord}
                           -4(\beta^2-\alpha^2)B_{\rm low}.
\]
The important count is \(B_{\rm low}\le\sum_i m_i\sum_{e\ni i}w_e\), not the full ordinary support mass. Every actual low phase from a retained-source count or a deleted-source role has a true low source witness. At that parity edge the retained and deleted true source rows are disjoint, and the support perfect matching of the associated grade-block map uses each witness row at most once. Raw even \(H_i+H_j\) on its ordinary counterpart has the same signed value as the true source, because the mixed literal bit grade has fixed common centering and the true low source is a real grade, not a histogram estimate. The same row can contribute at multiple different parity edges; the displayed weighted incidence sum deliberately permits every such use.

Consequently, if \(h\) is the endpoint per-site **average** modulated payload bound, the preceding weighted energy limit \(\mathcal E_{\rm source}\le 12h\) gives
\[
    B_{\rm ord} \ \le\ \frac{3h}{\beta^2}
       +\left(1-\frac{\alpha^2}{\beta^2}\right)
              \sum_i m_i\!\sum_{e\ni i} w_e .
\]
This replaces just the ordinary term in the previous source-role count. The formula requires only a rate and incidence histogram, not a particular scalar model, and does not assume \(H\) is diagonal in the site Gram.

## Two exact regimes with nonvacuous sub-.1 resonant palettes

For \(m_i\le t_i/4\) and \(s_i\ge s_\ell\), the weighted low-source charge count is at most \(2(\mu-s_\ell)\) on the path or \(3(\mu-s_\ell)/2\) on the star. The earlier uniform tangent continues to control the average payload at the smallest mass. The checker gives:
\[
\begin{array}{c|c|c|c|c}
\text{shape} &s_\ell & (\alpha,\beta) & \text{upper }h &
 \text{proved positive mass gap}\\\hline
\text{path}&.018850&(.0971,.1140)&.00005738&>.00025630\\
\text{star}&.018820&(.09165,.1143)&.00006123&>.00022676 .
\end{array}
\]
These estimates allow the stated low source fractions and otherwise any allowed selectors, ordinary off-packet payload, active varying borrowed profiles, and spectral placements. They retain the same genuine role/capacity assumptions and say nothing about a higher-fraction low-amplitude population.

The hypotheses about the rare cohort occur in actual exact fixed-\(M\) half-rich moment palettes at the indicated masses. Use \((a;2a,b-h,b+h)\) with rich weights \(1/2,1/4,1/4\) from the earlier [fixed numerical \(M\) recipe](resonant-frozen-m-retiming.md). At the path endpoint, \(b-h\in(.09720219,.09722921)\), while \(a\in(.11414874,.11414907)\); at the star endpoint \(b-h\in(.09175536,.09178160)\), while \(a\in(.11444863,.11444896)\). Both weight choices are rational. The checker tests strict grade lanes and that \(2a\) is the sole doubling pair; thus at least \(s_i+t_i/2\) packet mass is genuinely noncounterfeitable. These unmodulated exact spectra witness amplitude feasibility, not parity closure; the no-go also holds after the stated compatible modulations and ordinary repairs if the cohort rate/floors are maintained.

Run `python scattering-check/check_rare_cohort_source_pricing.py` next to the previous modulated pricing checkers for the intervals, old-covariance moment values and strict arithmetic margins.

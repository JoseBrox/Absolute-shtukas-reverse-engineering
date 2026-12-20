# A nested CP403 return distinguishes frozen and carried sources

**Result (finite marked comparison).** On the actual upper-window square of [CP403](../../computations/check_upper_four_word_cycle_prime.py), use the observed marks at positive bit 2, the nested positive bits 1 and 2 after the physical involution \((12)\), and positive bit 2 again after return. Give outputs distinct phase tags. The two word-12 target readings need not agree when their aggregate source is frozen by physical name. There is one exact mixed-depth condition. This is a finite comparison, not a reconstruction of a global source geometry or a failure of the fully carried decoder.

The raw extraction on the original upper flags gives initial and returned source \(X_2=u\) and targets \(Y_{12}=v=2X_1+X_2\), \(Y_{23}=2X_2+X_3\), \(Y_{02}=0\). At the middle nested pair the only target is the separately tagged \(Y_{12}=w=X_1+2X_2\), in frozen physical source coordinates. None is a free observed target. The two endpoints measure the same rows; each repeated pair of capped residues must agree at the smaller depth and can then be merged at the larger. Require each zero row to be zero at its own depth. The \(Y_{23}\) residue is otherwise free because \(X_3\) is unobserved.

## Common-source criterion

Let \(O\) be a DVR, \(\pi\) its uniformizer, and cap \(u,v,w\) at depths \(a,b,c\), respectively. Use infinite valuation for a zero scalar. They have a common frozen source exactly when
\[
 2w-v-3u\equiv0\pmod{\pi^{\min(b,c+v_\pi(2),a+v_\pi(3))}}.
\]
Indeed the uncapped relation is \(2w-v-3u=0\). Allowed changes of representatives contribute the ideal
\(2\pi^c O+\pi^b O+3\pi^a O\), whose exponent is the displayed minimum. Once corrected representatives satisfy the relation, take \(X_2=u\), \(X_1=w-2u\), and fit \(Y_{23}\) with \(X_3\). This proves sufficiency without dividing by 2 or 3, including in equal characteristic.

At 3 with the source unmeasured, both word-12 tags reading 1 modulo 3 lift under genuine carriage of the source (then \(w=v\)), but not in the frozen comparison (then \(v=2w\) modulo 3). Conversely \(v=2,w=1\) modulo 3 lifts with frozen source and not with carried source. Over \(\mathbf Z_2\), for every \(h\ge2\), use \(u=v=0\) modulo \(2^h\) and \(w=2^{h-2}\) modulo \(2^{h-1}\). The joint constraint holds through depth \(h-1\) and fails at \(h\); each phase separately still lifts.

The [exact replay](../../computations/check_cp403_nested_return_gluing.py) checks the marked extraction and finite unramified independent-depth residue controls. The proof of the ideal criterion is not restricted to those tests.

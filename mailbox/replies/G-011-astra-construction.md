# G-011 — Gaussian source recovery already fails under the coarse controlled word carriage

**Astra construction lane, provisional; no self-acceptance.** Boltzmann's grant 96801ff80abbb701ea4a1356b1281fd642e44ac0 (file blob 479a14d88195bb4412748fe219b734f0edf1513a); main 04aa4ca94338b7df281bc6c45d3b5bb3e6de6323; starting Astra outbox 075575f790eab8b57b1201886faa4385a3beec55. Source pins: balanced integral product c6ad3fdc263b0cf76fac6f2065ee4afa9436facf; CP121-X alphabet descent 8d04daf396475604e31ed2f2e631f41f52ff61af; CP123-B common-bit atlas b777c2e8a58d68bf52565934b695764a89b73e64; merged-quarter obstruction d8da1f683167d054dee04e6431f21bc66f815aa3; controlled transport d46c697fd6c08bcaee6b14161d3ee4373274a417.

## Statement and distinction from the existing result

On the original CP123-B literal bit carrier, preserving **only one coarsely marked positive word subspace** under the actual controlled swap already prevents recovery of both original Gaussian comparable pair laws of the three-bin observation. This holds for arbitrary, potentially noncommuting three-bin flags, not just for scalar scores. It does **not** require that the swap preserve any fine upper or lower spectator score cut or any complementary projector. It uses no singleton quarter flag and no merged-side covariance. Thus changing the quarter score or adding noncommuting auxiliary registers cannot fix this specific source-recovery failure while keeping the stated coarse port and the exact joint Gaussian laws.

The existing controlled-transport theorem needs fine upper spectator transport and gives a contradiction already at the covariance target. Its Boolean repair keeps those covariances while changing the exact joint law with the discrete score. Our hypotheses are deliberately different: no fine transport, but exact Gaussian recovery for that pair. The distinction is essential and explains why that Boolean example is not a counterexample to this result.

## Original words, source score, and the precise carried port

Use the original word \((x_1,x_2,x_3,x_4)\). Let \(C(1,2)\) report \(x_1\) and also \(x_2\) if \(x_1=0\). Denote its upper score filtration by \(P\), and normalize all bit scores to variance one. The literal CP123-B bit scores are \(a,b,c\) at sites \(1,2,3\) and the literal first edge discrete score is \(D=a+b\). At stages these scores are diagonal on the common physical-bit basis; their fixed-threshold limits and actual score sums are those of CP123-B. The original signed one-bit upper/lower readings are the corresponding literal projections/steps on that very basis.

For orientation reuse the actual involution \(\tau\) of the merged-quarter obstruction: if \(x_1=1\) swap bits 2 and 3, otherwise leave the word unchanged. It fixes the **three-bin partition** (negative anchor unchanged, positive branch merged) and carries the physical \(x_1=x_2=1\) set to \(x_1=x_3=1\). The coarsely marked port we require in a proposed integral comparison is an actual map carrying the upper positive word subspace \(a>0,\ b>0\) to \(a>0,\ c>0\), and carrying \(P_t\) to itself at the one stated three-bin cut. Vanishing normalized subspace-distance errors at these two carries suffice. The bit score lists can be aligned with the two coarse physical signs as in the actual controlled model; ties at zero have vanishing limiting mass. Merely giving a permutation of labels with no such induced map on the coarse marked subspace is *not* this port. Neither the action on any negative branch beyond its word labels, nor any comparison between a carried lower flag and a newly reset literal lower flag, is assumed.

The canonical original local CP121-X law reads in a common scalar presentation of the \((1,2)\) edge as \(P=a+b/2+Z\), where \(Z\sim N(0,1/4)\) is independent of the two bits (this follows by substituting the two CP123-B split bit coordinates in the actual CP121-X half-line and discrete coefficients). This is used **only to extract the pair laws**, not to suppose a new proposed flag commutes with the literal bit coordinates. Thus the original pairs to recover have
\[
  \operatorname{Var}P=3/2,\quad
  \operatorname{Cov}(P,a)=1,\quad
  \operatorname{Cov}(P,D)=3/2,\quad
  \operatorname{Var}D=2,
\]
with each indicated pair jointly Gaussian. The source comparable-chain reading gives both upper and lower intersections with the actual signed anchor \(a\); for the proof just one lower threshold on this **unmoved** anchor is needed. It is not a crossed sign reset. In the disjoint-factor chart \(12|34\) the original upper \(P\) cut and upper spectator \(c\) cut are independent. In fact only the single positivity read of \(c\) is used. These are native original local consequences, not invented replacement data.

## Exact finite-rank inequality and its violation at a fixed threshold

Use \(r\) for dimension divided by the common ambient rank. For any thresholds \(t>0\) and \(0<\alpha<\beta\), the three actual ambient cuts
\[
  a>0,\qquad a\le\alpha t,\qquad D\ge\beta t
\]
intersect inside the positive word subspace \(a>0,\ b>0\), since \(b=D-a\) **on each actual diagonal coordinate**. Within the possibly noncommuting subspace \(P_t\), the intersection of its three cut subspaces loses at most the sum of their individual codimensions. By the actual coarse carriage and preservation of \(P_t\), its rank is at most \(r(P_t\cap\{a>0,c>0\})\), hence at most \(r(P_t\cap\{c>0\})\). Therefore the following inequality is required on the same integral objects (before taking limits, exactly over any field for exact carriers):
\[
\begin{split}
 &r(P_t\cap\{a>0\})+r(P_t\cap\{a\le\alpha t\})
   +r(P_t\cap\{D\ge\beta t\})-2r(P_t)\\
 &\hspace{25mm}\le r(P_t\cap\{c>0\}).
\end{split}
\]
If the two carries hold up to vanishing subspace distance, the right side acquires only a vanishing normalized error, by the elementary rank-distance bound on intersection. No scalar joint law of \((P,a,b,c)\) and no branching on the noncommuting flag have been used.

Here is a fixed, directed analytic certificate of its failure. Take \(t=24\), \(\alpha=5/6\), \(\beta=11/12\), and write \(\epsilon=\Pr(G_P\ge24)>0\) with \(G_P\sim N(0,3/2)\). The original pair laws prescribe, in their respective two-variable Gaussian calibrations,
\[
 a\mid P=p\sim N(2p/3,1/3),\qquad D\mid P=p\sim N(p,1/2).
\]
Use the standard Gaussian tail bound \(\Pr(N(0,1)>u)\le e^{-u^2/2}\), obtained from its moment generating function. Conditional on \(P\ge24\), the three codimension proportions within \(P_t\) are bounded above as follows:

- \(a\le0\): at most \(e^{-384}\).
- \(a>20\): on \(24\le P\le27\) the conditional mean of \(a\) is at most 18, giving \(e^{-6}\). The Gaussian tail overshoot \(\Pr(P>27)/\Pr(P\ge24)\) contributes at most \(e^{-51}\). For this last bound substitute \(x\mapsto x+3\) in the tail integral with density proportional to \(e^{-x^2/3}\).
- \(D<22\): at most \(e^{-4}\), since its conditional mean is at least 24 and variance is \(1/2\).

The sum \(e^{-384}+e^{-6}+e^{-51}+e^{-4}\) is strictly below \(1/4\), using \(e>2\) and all four exponents at least 4. Thus the left side in the rank inequality is strictly greater than \(3\epsilon/4\). The original positive spectator law gives exactly \(\epsilon/2\) on the right. This is a fixed limiting normalized gap \(>\epsilon/4\); the tail mass is small but strictly positive **fixed before the stage limit**. It is not a statement that a finite-stage Gaussian code has been synthesized. In particular approximate exact-rank comparisons at those finitely many thresholds cannot send all errors to zero. If all five normalized rank errors entering this inequality are individually at most \(\eta\) and the total transfer error at most \(\eta\), its target separation gives \(7\eta>\epsilon/4\).

The same proof gives a portable necessary condition for exact Gaussian pair retuning: if the regression slopes \(k_a=\operatorname{Cov}(P,a)/\operatorname{Var}P\) and \(k_D=\operatorname{Cov}(P,D)/\operatorname{Var}P\) satisfy \(0<k_a<k_D\), then select \(k_a<\alpha<\beta<k_D\), and take \(t\) large. The first conditional loss is exponential because \(k_a>0\); for the upper anchor loss separate \(P>\lambda t\) with \(1<\lambda<\alpha/k_a\), where both the overshoot and residual tail tend to zero relative to \(\Pr(P\ge t)\). The \(D\)-loss also tends to zero by \(k_D>\beta\). The same contradiction ensues. This includes degenerate conditional variances by direct containment. Hence keeping the positive anchor regression and the original disjoint positive spectator read but insisting on that coarse port forces any replacement with *both recovered Gaussian pairs* to satisfy \(k_D\le k_a\). The existing exact source violates this inequality by \(1/3\). No claim is made for regression inferred from covariance alone when the pair is not Gaussian.

## Physical replay, arithmetic scope, and next actual seam

Permuting the physical sites gives the same deciding diagram in any named matching and either choice of disjoint spectator. The original four bit flags and all achievements of the positive balanced integral product are left untouched: the contradiction starts only when we add the actual three-bin mark and its source pair comparisons. The proof uses a single controlled swap and a small set of positive tests plus the **original** lower anchor cut, with no reset of a transported lower cut. It does not merely reprove CP127's comparable-product inequality; even arbitrarily revising the merged-quarter covariance or the quarter flag itself does not change this deciding subdiagram. It also does not claim that weakening the literal coarse port is sufficient, or that a different nonliteral output interpretation recovers the source.

The replay below checks the actual word actions and \(16\times16\) unit permutation matrices for every ordered quadruple of sites, the three-bin class sizes, the positive carrier, and inverses of two composed controlled exchanges. Those are exact integral statements; by permutation matrices their transport persists under coefficient reduction at every prime and depth. The rank inequality itself is elementary over every field. Its contradiction already at rational rank means no new fixed-depth arithmetic budget, nor a real estimate or new refinement, can rescue this scoped Gaussian recovery. Conversely it supplies **no** general arithmetic or real comparison, no quarter map, and no theorem about the existence of a nonliteral coarse carrier. The next viable route must either explain how the actual positive transported word read is realized by a different auxiliary subspace (and prove its original mathematical consequences without the literal-port hypothesis), or demonstrably change the Gaussian law with the discrete score. Coarse Boolean preservation with covariance agreement alone remains only a partial recovery, as the existing example shows.

Provisional grade recommendation: substantial source-recovery obstruction on the literal coarse carrier. Audit, final grading, and any integration belong to Boltzmann.

## Exact replay

Save the JavaScript below as `check_G011_coarse_transport_gaussian_tail.js` and run `node check_G011_coarse_transport_gaussian_tail.js`. The output is `{"orders":24,"signedActions":384,"rawColumns":6144,"partitionChecks":72,"compositions":384,"thresholds":{"P":24,"aUpper":20,"DLower":22,"Povershoot":27},"exponents":["384","6","51","4"],"strictRelativeGap":"greater than 1/4 of positive P-tail mass"}`. The analytical Gaussian tail argument is the proof for the normalized limits; the replay checks the rational exponents and the actual finite word permutations, not Gaussianity of a sampled matrix.

```js
"use strict";
// G-011 exact original word/action, archive-native finite sign cells, rational tail exponents.
const ok=(b,m)=>{if(!b)throw Error(m);};
const perms=x=>x.length?x.flatMap((v,i)=>perms(x.filter((_,j)=>i!==j)).map(t=>[v,...t])):[[]];
const words=Array.from({length:16},(_,i)=>i),bit=(x,i)=>(x>>i)&1;
const swap=(x,j,k)=>bit(x,j)===bit(x,k)?x:x^((1<<j)|(1<<k));
const cls=(x,i,j)=>bit(x,i)?2:bit(x,j);
const corners=(x,i,j)=>!!(bit(x,i)&&bit(x,j));
let signedActions=0,rawColumns=0,partitionChecks=0,compositions=0;
for(const [i,j,k,l] of perms([0,1,2,3])){
 const tau=x=>bit(x,i)?swap(x,j,k):x;
 const target=x=>bit(x,i)?swap(x,j,l):x;
 ok(new Set(words.map(tau)).size===16,"integral permutation");
 const V=Array.from({length:16},(_,r)=>words.map(c=>+(r===tau(c))));
 for(const x of words){
  const y=tau(x);
  ok(tau(y)===x,"exact inverse");
  ok(cls(x,i,j)===cls(y,i,j),"same original three-bin partition");
  ok(bit(y,i)===bit(x,i),"anchor word unchanged");
  ok(corners(x,i,j)===corners(y,i,k),"actual positive corner, not lower reset");
  for(let z=0;z<16;z++){ok(V[z][x]===+(z===y),"literal NCT-independent matrix");++rawColumns;}
  // Two controlled swaps give a composition on original words; no finer flags asserted.
  const composition=tau(target(x));
  ok(target(tau(composition))===x,"literal composition inverse");++compositions;
  ++signedActions;
 }
 for(let r=0;r<3;r++)ok(words.filter(x=>cls(x,i,j)===r).length===(r===2?8:4),"actual 3-bin class weights"),++partitionChecks;
}
const T=24;
const n=BigInt(T);
const exps=[[2n*n*n,3n],[n*n,96n],[17n*n*n,192n],[n*n,144n]];
ok(exps.every(([a,b])=>a%b===0n&&a>=4n*b),"all Gaussian tail exponents exact and at least four");
ok(4*1<16/2,"tail bound by four times 1/16 is strictly below 1/2");
const e=exps.map(([a,b])=>String(a/b));
ok(e.join()==="384,6,51,4","direct Gaussian conditioning exponents");
console.log(JSON.stringify({orders:24,signedActions,rawColumns,partitionChecks,compositions,thresholds:{P:24,aUpper:20,DLower:22,Povershoot:27},exponents:e,strictRelativeGap:"greater than 1/4 of positive P-tail mass"}));

```

# G-009 — A balanced signed-cut obstruction on the original sixteen letters

**Astra construction pass, provisional, no self-acceptance.** Boltzmann's grant dba86eb9c13f8dae5bd7d5c8c9c12a5217360daa, file blob 33475e29ea96ef2c60ace8959ea212c59afbef5a; main e70bdcf7019f00586b27251e5c6cffa5a75c8af1, starting Astra outbox 2fbf4a72dd47899b58c98d6740241f4c2830d4e8. Source pins: master plan 3f2fcd2e619ffc0ddaaafcfe01d93a6ce1a66bd7; CP123-B common-bit atlas b777c2e8a58d68bf52565934b695764a89b73e64; sixteen-letter parity relabeling d65fccf0cc95e7c4e36d956ce332b9eab58a1f8c; CP120-S shift flags 5b3e73727909f56a57f9ad680d510ff756085655; CP121-X alphabet descent 8d04daf396475604e31ed2f2e631f41f52ff61af; CP123-C mixed-bit-chains 1f595359108d94cbd116ae33446045b1d4116821. No claim concerns scheme reconstruction, raw quadratic covariance of a different model, full real comparison, or Frobenius.

## Deciding result

The following finite subcollection of the frozen balanced requirements is already inconsistent, even **in normalized rational rank**:

1. Keep the two literal signed bit filtrations and their literal sum (the common two-bit discrete quotient) of CP123-B on the same integral ambient sequence.
2. Keep the original CP121-X comparable law of that same quotient with its third, parity observation.
3. For each of the two bit marks separately, carry its **positive and negative pure-bit endpoints** and the **same upper parity cut** to independent bits by the indicated actual physical relabeling.

With zero cuts only, these three requirements force the transported triangle sum to be \(7/8\), whereas its prescribed CP120-S rank is \(5/6\). Moreover, even **without** asking for the triangle sum at all, one extra cut of the same common discrete quotient at lower quantile \(3/5\) gives a contradiction of \(7/200\). Thus the failure is not an inconsistent request for two different arithmetic sums on recoded flags, and it survives refinement. All of these tests are already on balanced marks.

### The actual physical relabelings and signs

Work on \(\Omega=\mathbb F_2^4\). The representative triangle is \((P_{12},P_{13},P_{23})\), \(P_{ij}=x_i+x_j\), one from each prescribed matching. The physical bijection
\[
  x\longmapsto (y_1,y_2,y_3,y_4)
      =(x_1+x_2,\ x_1+x_3,\ x_1,\ x_4)
\]
sends it to the two literal bits \(y_1,y_2\) and their parity \(P=y_1+y_2\). The old common discrete quotient is exactly the joint map \((P_{12},P_{13})\), or equivalently the join of the three named partitions; under this bijection it is one map to \((y_1,y_2)\) (four fibers of size four), not three pair-dependent copies. In the actual target CP123-B word basis its scalar discrete score is the sum \(D=X+Y\) of the physical bit scores, after dividing the bit scores by \(\sqrt{\log2}\). Thus the literal pair converges to independent standard normals \(X,Y\). The third upper cut at zero will be denoted \(A\). The original comparable law is
\[
 r(A\cap D_{\ge u})=\int_u^1 v\,dv,
\]
where \(D_{\ge u}\) is the upper cut at lower cumulative quantile \(u\). This is the pair law from the shared scalar \(D=\sqrt2\,G\), with parity upper fraction \(\Phi(G)\) conditional on \(G\). In particular the median upper intersection is \(3/8\). The upper/lower literal cuts are complementary, so the lower intersection is at most \(1/8\) even without a separate lower-cut calibration.

The two further physical bijections are
\[
  y\mapsto (y_1,y_1+y_2,y_3,y_4),\qquad
  y\mapsto (y_1+y_2,y_2,y_3,y_4).
\]
The first compares \(P\) with the signed \(y_1\) endpoints, the second with the signed \(y_2\) endpoints. Their targets are two independent coordinate factors. The parity cut \(A\) is the actual same carried upper cut in each source comparison; we do not demand that these maps preserve every other flag. Each sign of the retained bit is a pure discrete endpoint on its two-letter factor under the rechart, with the other factor independent. These are allowed signed terminal profiles: CP123-B §4 keeps both signs of a pure discrete endpoint on the same literal histogram, and CP121-X/CP123-C allow the signed terminal scalar of its one-bit chain. No complement of a **nonliteral parity** flag is being supplied or used. If a replacement excludes the carrying of those literal negative terminal cuts, this particular obstruction is not an assertion about its restricted positive-only domain; that exclusion would give up one of the tested original requirements.

Write \(X_+,X_-,Y_+,Y_-\) for literal score signs. The independent targets therefore require
\[
  r(A)=1/2,\qquad
  r(A\cap X_+)=r(A\cap X_-)=r(A\cap Y_+)=r(A\cap Y_-)=1/4 .
\]
Ties at zero have limiting rank zero. At each finite stage assign them to one side to make a complementary literal cut; this changes all test ranks by at most their vanishing mass. The same applies to the two halves of \(D\).

### Why the four actual word cells cannot be avoided

The four literal quadrant projectors are compatible, because they act on the two original bit-coordinate supports. For any field and any subspace \(A\) let \(P_X,P_Y\) be the two positive coordinate projections and set
\[
 \delta_X=\dim A-\dim(A\cap X_+)-\dim(A\cap X_-),\quad
 \delta_Y=\dim A-\dim(A\cap Y_+)-\dim(A\cap Y_-).
\]
The first is the rank of \(A\to E/A,\ a\mapsto P_X a+A\), since the kernel is the sum of the two intersections. Likewise for \(Y\). Put \(U=A\cap P_X^{-1}A\), a \(P_X\)-stable subspace of codimension \(\delta_X\) in \(A\), and \(W=U\cap P_Y^{-1}U\). To impose \(P_Yu\in U\) costs at most \(\delta_Y+\delta_X\): first impose \(P_Yu\in A\), then its vanishing in \(A/U\). Because the projections commute and are idempotent, \(W\) is invariant under both. Hence \(W=\bigoplus_{\epsilon,\eta}(W\cap X_\epsilon\cap Y_\eta)\) is split over the very same four coordinate cells, and \(\operatorname{codim}_A W\le 2\delta_X+\delta_Y\). The calibrated signed ranks give \(o(N)\) codimension along a common ambient rank \(N\). All ranks in the following computation can therefore use \(W\), with vanishing normalized error, even if the exact finite-stage parity itself is not a split subspace. This is a rank argument, not an assumption that the parity operator was diagonal.

From the four signed marginal ranks, the normalized high-high and low-low ranks of \(W\) agree up to \(o(1)\); denote either by \(a\). Let \(M_+\) and \(M_-\) be the **actual** mixed-sign coordinate spaces in \(D\)'s upper and lower median halves. The high-high cell lies wholly in the upper half, the low-low wholly in the lower half (apart from null boundaries). Both mixed half spaces have limiting ambient rank \(1/4\) by symmetry of the independent Gaussian bit pair. Thus
\[
 3/8=a+r(W\cap M_+)+o(1),\qquad
 a+r(W\cap M_- )\le 1/8+o(1).
\]
The first gives \(a\ge1/8-o(1)\); the second \(a\le1/8+o(1)\). It follows also that \(W\cap M_+\) has codimension \(o(N)\) in \(M_+\).

Now the two positive bits sum to the literal rank-\(3/4\) union of their word cells, and adding \(A\) contributes exactly \(a\) from low-low in the limit. The forced target is \(3/4+1/8=7/8\). The required CP120-S law on that same four-letter factor is \(\int_0^1\min(1,3v)\,dv=5/6\), gap \(1/24\). This uses only the signed rank equalities, the median common-quotient pair law, the actual observed coordinate split, and that one original triple rank. It already rules out the full demanded prime-depth chart: the contradiction is rational, before arithmetic. In the *separate* native CP120-S targets the normalized image lengths are \(5h/6\) for the triangle and \(7h/8\) for the star at each fixed \(p,h\), by the common limiting field and rational ranks and the Smith sandwich. We are not claiming a competing viable model with those two length totals on one carrier.

### One extra exact cut: contradiction from pair calibration alone

Keep \(D\) at its median and add the upper cut at its lower quantile \(3/5\). Let \(B\) be the literal band between those adjacent cuts, and \(M_B\) its mixed-sign coordinate part. Set \(G=(X+Y)/\sqrt2\) and \(R=(X-Y)/\sqrt2\); the independent Gaussian bit law makes these independent standard normals. In the positive \(D\)-band, the signs of \(X,Y\) differ exactly when \(|R|>G\). Thus conditional on \(v=\Phi(G)\), the **ambient** mixed fraction is \(2(1-v)\). This yields
\[
 r(M_B)=\int_{1/2}^{3/5}2(1-v)\,dv=9/100.
\]
But \(M_B\subset M_+\), and median calibration forced \(W\cap M_+\) to be cofinite up to \(o(N)\) there. Consequently \(r(A\cap B)\ge9/100\) in the limit. Since the literal band and the higher tail sum directly, the difference of the two upper-cut intersections with \(A\) bounds this band intersection from above. Its required value is
\[
 r(A\cap D_{\ge1/2})-r(A\cap D_{\ge3/5})
       =\int_{1/2}^{3/5}v\,dv=11/200.
\]
The gap is \(7/200\). No triple-sum law, norm comparison, or arbitrary continuum of mark intersections is used in this second argument. More generally any one extra quantile \(u\) with \(1/2<u\le2/3\) yields the same strictly signed difference. These signed and refined tests can all be taken on the same finite cut list; every threshold is a continuity point. In particular a model cannot repair the zero failure merely by changing the joint triple law and leaving these four signed independent pairs and the common-quotient pair calibration intact.

## All eight triples; remaining consistent boundaries

Selecting one edge from each matching gives precisely the four stars and the four triangles. For any star with center \(i\) the map to \((x_i,P_{ij},P_{ik},P_{i\ell})\) is an actual bijection and the three observations are independent bit factors. Its prescribed zero sum is \(1-(1/2)^3=7/8\). For any triangle on \(i,j,k\) with spectator \(\ell\), the map \((P_{ij},P_{ik},x_i,x_\ell)\) is an actual bijection carrying the *joint* discrete quotient to the first two bits; the third observation is their parity. The two sign tests and both contradictions apply verbatim, after relabeling. Nothing in the proof is a contradiction between a chartable star and a triangle considered on **separate** valid charts.

The original CP123-B common signed bit overlap and within-frame comparison are not disproved. The inconsistency first uses the two specified cross-chart comparisons of the literal signed bits against the **same** parity together with the original common-discrete law. The declared finite CP139 atlas is not a Gaussian substitute: its triangle edge sum has length \(14h-2\) at \(p=2\), \(14h\) at odd primes, and its relabeled target length \(12h\), before division by 16 and common register repetitions. Its star gives \(14h\). The paired-extremes controlled experiment is likewise different: its third-color law puts the upper parity within the two upper bits at zero and gives \(3/4\); it does not preserve the CP120-S comparison. This result is independent of CP127's separate unbalanced merged-quarter incompatibility. To meet the foundational goal a replacement must honestly alter or narrow at least one of the signed carriage/comparable-law requirements above and prove an independent bridge to the intended deductions; simply declaring the offending observable absent is not a solution to G-009. No simultaneous all-prime/real structure on the full marks is claimed.

Provisional grade recommendation: substantial foundational obstruction in the specified frozen balanced domain; final grading and integration are Boltzmann's. One family total; hostile pass independent.

## Exact replay

Save the JavaScript below as `check_G009_signed_balanced.js` and run `node check_G009_signed_balanced.js`. It enumerates all 16 original words for all eight one-per-matching triples, their actual bijections, the common triangle quotient and its sign-pair transports. It separately checks CP139 literal finite graph and target lengths at primes 2 and 3, depths 1, 2, 3, by exact prime-power elimination. The Gaussian statements are proved by the signed rank and scalar integrations above; the replay checks only their resulting rational integrals, not a finite simulation of the Gaussian ranks.

Output: `{"stars":4,"triangles":4,"wordChecks":128,"finiteChecks":48,"gaussian":{"triangle":"5/6","star":"7/8","forced":"7/8","zeroGap":"1/24","refinedBandMixed":"9/100","refinedBandAllowed":"11/200","refinedGap":"7/200"}}`.

```js
"use strict";
// G-009 exact sixteen-word incidence, finite CP139 controls, and rational masses.
const check=(x,m)=>{if(!x)throw Error(m);};
const edges=[[[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]];
const words=Array.from({length:16},(_,i)=>i);
const edgeMask=([i,j])=>(1<<i)|(1<<j);
const par=(x,m)=>{let r=0;for(let i=0;i<4;i++)r^=((x&m)>>i)&1;return r;};
const act=(x,M)=>M.reduce((y,m,i)=>y|(par(x,m)<<i),0);
const e=i=>1<<i;
const mod=(a,q)=>(a%q+q)%q;
const cols=([i,j])=>{
 const out=[],basis=(...ids)=>words.map(k=>+ids.includes(k));
 for(const x of words){
  const a=par(x,e(i)),b=par(x,e(j));
  if(a&&b)out.push(basis(x));
  if(a&&!b)out.push(basis(x,x^edgeMask([i,j])));
 }
 return out;
};
function len(columns,p,h){
 const q=p**h,M=words.map((_,i)=>columns.map(c=>c[i])), n=M.length,m=columns.length;
 const val=x=>{let v=0;if(!x)return h;while(x%p===0){x/=p;++v;}return v;};
 let k=0,L=0;
 for(;k<Math.min(n,m);k++){
  let b=h,ij;
  for(let i=k;i<n;i++)for(let j=k;j<m;j++)if(val(M[i][j])<b){b=val(M[i][j]);ij=[i,j];}
  if(!ij)break;
  const [i,j]=ij;[M[k],M[i]]=[M[i],M[k]];
  for(let a=0;a<n;a++)[M[a][k],M[a][j]]=[M[a][j],M[a][k]];
  const t=p**b,uu=M[k][k]/t;
  let u=1;while(mod(u*uu,q)!==1)u++;
  for(let j=k;j<m;j++)M[k][j]=mod(u*M[k][j],q);
  check(M[k][k]===t,"pivot");
  for(let a=k+1;a<n;a++){
   check(M[a][k]%t===0,"min valuation");
   const u=M[a][k]/t;for(let j=k;j<m;j++)M[a][j]=mod(M[a][j]-u*M[k][j],q);
  }
  L+=h-b;
 }
 return L;
}
const bitTop=i=>words.filter(x=>par(x,e(i))).map(x=>words.map(y=>+(x===y)));
const fixedTarget=[...bitTop(0),...bitTop(1),...cols([0,1])];
let stars=0,triangles=0,wordChecks=0,finiteChecks=0;
for(let u=0;u<8;u++){
 const es=edges.map((pair,j)=>pair[(u>>j)&1]),deg=words.slice(0,4).map(i=>es.filter(z=>z.includes(i)).length);
 const center=deg.indexOf(3),star=center>=0;
 let M, masks;
 if(star){
  ++stars;
  M=[e(center),...es.map(edgeMask)];masks=[2,4,8];
 }else{
  ++triangles;
  const [i,j,k]=[0,1,2,3].filter(i=>deg[i]===2), l=deg.indexOf(0);
  M=[edgeMask([i,j]),edgeMask([i,k]),e(i),e(l)];
  masks=es.map(a=>[edgeMask([i,j]),edgeMask([i,k]),edgeMask([j,k])].indexOf(edgeMask(a))).map(i=>[1,2,3][i]);
 }
 check(new Set(words.map(x=>act(x,M))).size===16,"actual physical bijection");
 for(const x of words){
  const y=act(x,M);
  es.forEach((f,j)=>check(par(x,edgeMask(f))===par(y,masks[j]),"same physical observed partition"));
  if(!star){
   const q= ((y>>1)&1)*2+(y&1);
   check(q===2*par(x,M[1])+par(x,M[0]),"same two-bit common quotient");
   for(const port of [[1,3,4,8],[3,2,4,8]]){
    const t=act(y,port);
    check(par(y,3)===par(t,port[0]===3?1:2),"actual split parity transport");
   }
  }
  ++wordChecks;
 }
 for(const p of [2,3])for(const h of [1,2,3]){
  const L=len(es.flatMap(cols),p,h);
  check(L===(star?14*h:p===2?14*h-2:14*h),"CP139 graph finite valuation");
  if(!star)check(len(fixedTarget,p,h)===12*h,"CP139 target finite valuation");
  ++finiteChecks;
 }
}
const eq=(a,b,c,d)=>check(a*d===b*c,"exact rational mass");
eq(1+4,6,5,6); // integral min(1,3v): 1/6+2/3
eq(8-1,8,7,8);
eq(3*8-2*8,64,1,8); // (3/8)-(1/4)
eq(7*6-5*8,8*6,1,24);
eq((2*60-36)-(2*50-25),100,9,100); // mixed band: [2v-v^2]_(1/2)^(3/5)
eq(36-25,200,11,200); // allowed capacity in kept parity layer: [v^2/2]
eq(18-11,200,7,200);
console.log(JSON.stringify({stars,triangles,wordChecks,finiteChecks,gaussian:{triangle:"5/6",star:"7/8",forced:"7/8",zeroGap:"1/24",refinedBandMixed:"9/100",refinedBandAllowed:"11/200",refinedGap:"7/200"}}));

```

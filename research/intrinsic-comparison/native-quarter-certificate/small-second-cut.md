# Full native Q conditional-rank criterion: uniform small D cut d≤.01

This is a continuation of the [conditional comparison](../sixteen-letter-full-native-quarter-conditional-comparison.md). It applies to the **full original accepted Q table**, not either damped center. It proves all t∈R for 0≤d≤.01. The remaining cuts are handled by the accompanying compact and boundary proofs.

Notation: F(y)=[2Φ(y)−1]^2 is the Q Y CDF, b=F(d)≤(.8d)^2≤.000064, q_Q(y)=2Φ(y)−1 and q_M=2barΦ(y). Write g_t(y)=P_native(U>t|Y=y,Q). The centralized target inequality is
   L:=∫_{y≤d}(g_t(y)−b)_+,dF(y) ≤ R:=∫_{y>d} min(g_t(y),b),dF(y).
It suffices if g_t(y)≥b everywhere on y>d. For any t with t−ρd>0, the unconditional native Gaussian conditional column bounds g_t(y)≤min(1,A/√F(y)) on y≤d, with A=barΦ((t−ρd)/τ), since the conditional Q selection is ≤1. Using v=F(y) gives L≤2A√b (drop −b and integrate v^-1/2 on [0,b]). These exact inequalities will be used with the same actual full native table.

## 1. Uniform exterior and simple fixed-band estimates

Both t exteriors have full actual Q PQD by the previous analytic proof. Improve its global positive-seam lower g_5 to >2.4·10^-10. For y≤1/25, the native right patch at u≥5 has Q selection at least .35 min(1,u² y)≥.35·25y. Thus g_5 ≥ .35·25/.8 ·barΦ(5/.770), and barΦ(5/.770)>4·10^-11 by lower Mills. For 1/25≤y≤1/4, the right patch has α=1, and its conditional native tail N(y)=barΦ((5−ρy)/τ) satisfies (log N)'=(ρ/τ)h((5−ρy)/τ)>5.15. Indeed h(z)>z for z>0 and .823(5−.638/4)/.772>5.15. Therefore g_5(y)≥.35 N(0) e^{5.15y}/(.8y) >2.4·10^-10, using min_{y>0} e^{5.15y}/y=5.15e. For y≥1/4 propagate by proved g_5 monotonicity. Thus **saturation holds for all t≤5 whenever b≤2.4·10^-10**.

Use the fixed Y band [2,3], with F(3)−F(2)>.078. Crude Mills gives it directly:
    F(3)−F(2)=4[T(2)−T(3)]·[1−T(2)−T(3)]
    ≥4[φ(2)/2.5−φ(3)/3]·[1−φ(2)/2−φ(3)/3]>.078.
Here T is standard normal survival. On this band g_5≥.35 T((5−2·.636)/.770)>.0000002. Also for all t≤3.8 on that band one has g_t>.000064: the central accepted Q is (n_y−r(y)G)_+ with n_y(u)=φ_τ(u−ρy) and G(u)=min(a_0 φ_τ(u),(16/5)B(u)φ(u)). On u≥3.8 up to 5 and 2≤y≤3, n_y/(q_M G)>20 by the ratio bound in §3 below; exact r/q_M≤2 on that y band, so central Q≥.9 n_y. Its mass above 3.8 and up to 5 is ≥T((3.8−2·.636)/.770)−T((5−3·.638)/.772)>.00046, once α tails are omitted. Division by q_Q≤1 only increases it.

## 2. High central thresholds 3.8≤t≤5

The tail A≤T((3.8−.00638)/.772)<4.8·10^-7 (upper Mills). For b≤2.4·10^-10 use saturation above. For 2.4·10^-10<b≤2·10^-7, R≥.078 b and L≤9.6·10^-7√b ≤.078 b, since (9.6·10^-7/.078)^2<2.4·10^-10. For 2·10^-7≤b≤.000064, R≥.078·2·10^-7 while L≤9.6·10^-7·.008; the former is more than twice the latter. This closes the whole high strip.

## 3. Capacity alternative for middle thresholds

Let R_y(u)=n_y(u)/G(u), monotone increasing in u for all y>0 by the accepted template. For u≥3.1 only the capped branch G=(16/5)Bφ applies (switch below .161), and
   ∂_u log R_y(u)=κ[h(κu)−κu]+ρ y/τ²,
   R_0(u)=(√(2π)/((16/5)τ))h(κu).
The elementary strengthened Mills lower hazard bound h(z)≥z+z/(z²+2) follows by bounding the second residual in the Gaussian integration-by-parts/continued-fraction formula. For a direct proof, integrate e^{-zv-v²/2} derivatives: with I_k=∫₀∞ v^k e^{-zv-v²/2}dv, I₁=1−zI₀, I₂=I₀−zI₁, I₃=2I₁−zI₂≥0. Hence (z³+3z)I₀≤z²+2, and h=1/I₀. On u∈[3.1,4.15], .823<κ<.829 gives κ[h(κu)−κu]>.20 (z∈[2.55,3.45], direct rational endpoints). In fact >.204, but use .20.

For t∈[3.1,3.8], if r(y)≥R_y(t), the entire central Q lies above t and g_t=1−h_-5>.99999 (previous pointwise low-tail moment bound). Otherwise, for u∈[t+.15,t+.35], clipping gives Q density ≥n_y(u)[1−R_y(t)/R_y(u)]>.0295 n_y(u), because 1−e^−.03>.0295. For y∈(0,3],
   n_y(u)/q_Q(y) ≥ [φ((t+.35)/.770)/.772]·e^{2.44y}/(.8y).
This uses n_y=n_0 exp[(ρuy−ρ²y²/2)/τ²] and (.636·3.25−.638²·3/2)/.772²>2.44. For 3≤y≤6 the same algebra gives exponent ≥1.41y, yielding a factor >e^4.23>8.28 after division by q_Q≤1. For y≤3 the minimum e^{2.44y}/(.8y)>8.28 also. Thus on y≤6 the cutoff g_t≥.063 φ((t+.35)/.770) by a width .20 interval (or the saturation alternative). For y≥6 one has g_t≥g_5(6)≥.35T((5−6·.636)/.770)>.019, more than this small bound. Hence universally
   g_t(y) ≥ M(t):=.063 φ((t+.35)/.770).
On the small cut d≤.01 we have A≤φ(z)/z for z=(t−.00638)/.772. Write v=(t+.35)/.770. The ratio M(t)/(φ(z)/z)^2=.063√(2π) z² exp(z²−v²/2) is increasing on [3.1,3.8]: derivative of exponent ≥2·4/.772−(4.15/.770)/.770>0, and z increases. At t=3.1 it exceeds 1000, greater than (2/.078)^2<658. Thus if b≤M(t) use saturation; otherwise b>(2A/.078)^2, and the band [2,3] has R≥.078b whereas L≤2A√b≤.078 b. This closes 3.1≤t≤3.8.

## 4. Low central thresholds t≤3.1

By t monotonicity it suffices to prove g_3.1(y)>.000064 for all y. On y≤.001 apply the capacity alternative of §3 without the exponent gain: divide by q_Q≤.0008, use width .20, clipping gain >.0295 and φ(3.45/.770)>1.7·10^-5. This gives >.00016 when not saturated; otherwise nearly 1.

On y∈[.001,3], the accepted directed r/q_M data have uniform upper <2. This is a straightforward maximum of the stored exact 2,580 rational interval endpoints restricted to bins below Y=3; the maximum is 1.97087939 in the first .001 cell (exact integer 197087939 at scale 10^8). Source: [ratio envelopes](ratio-data.md); no use of sampled values. On [3,6] use existing r/q_M≤4.51 (tight/fallback data up to 4, accepted bound ≤3 above 4). For u≥3.1, R_0(u)>2.87 by the hazard formula, τ<.772 and κu≥.823·3.1. Thus over y∈[.001,.1], n_y−rG≥.30 n_y. For y∈[.1,.25] use the exponential factor e^{2.96y} (valid y≤1) to obtain ≥.48 n_y. For y∈[.25,1] the same factor gives ≥.65 n_y. For y∈[1,3] exponent ≥2.28y yields ≥.9 n_y. For y∈[3,6] exponent ≥1.25y with r/q≤4.51 yields ≥.95 n_y. All are valid on u∈[3.1,5], dividing by q_M≤1 if useful.

The following elementary lower bounds for ∫_{3.1}^5 n_y(u)du on whole y ranges follow by subtracting the largest possible tail at u=5 from smallest possible tail at u=3.1 (if mean≥3.1, the latter is at least 1/2). Each bound follows from Mills, with Taylor near 0 available but not necessary:
  y in [.001,.1]: >.000028; q_Q≤.08.
  [.1,.25]: >.000038; q_Q≤.20.
  [.25,.5]: >.000065; q_Q≤.40.
  [.5,1]: >.00014; q_Q≤.80.
  [1,3]: >.00063; q_Q≤1.
  [3,4]: >.05; q_Q≤1.
  [4,5]: >.13; q_Q≤1.
  [5,6]: >.41; q_Q≤1.
Multiplying with the respective clipping factors and dividing by the indicated q_Q upper gives >.000064 in each case. For y≥6 the positive exterior as above is >.019. Hence exact saturation holds for t≤3.1 for all d≤.01.

**Verification status:** the analytic reductions and formulae are proved. The displayed decimal Mills inequalities are deliberately slack and can be verified by elementary rational exponential bounds; an independent directed receipt still requested for the full compact-related annex. No assertion beyond this D-cut strip.

## Directed scalar replay (37 checks)

Standalone BigInt interval verifier. It uses exact scaled endpoints, Machin's arctangent formula for π, alternating Taylor with next-term remainder after range reduction for exp, and the two elementary Mills inequalities. True exact r/q bin upper receipt remains read from the separate producer named above. Runs all 37 assertions; lowest absolute scalar margins include 1.88917·10⁻¹² for T(5/.770)>4·10⁻¹¹ and 1.65556·10⁻¹¹ for the improved global g5 seam lower. Values printed at end are only force-readable summaries after exact assertions. Run as code-mode JavaScript with `text` available or replace terminal text with console.log.

```js
const S=10n**45n, bad=x=>{throw Error(x)};
function fl(a,b){if(b<=0n)bad("bad divisor");return a>=0n?a/b:-((-a+b-1n)/b)}
function ce(a,b){return -fl(-a,b)}
function rat(a,b=1n){return [fl(a*S,b),ce(a*S,b)]}
function q(s){s=String(s);let n=1n;if(s[0]=="-"){n=-1n;s=s.slice(1)}let [a,b=""]=s.split(".");return rat(n*BigInt((a||"0")+b),10n**BigInt(b.length))}
function add(a,b){return[a[0]+b[0],a[1]+b[1]]}
function neg(a){return[-a[1],-a[0]]}
function sub(a,b){return add(a,neg(b))}
function mul(a,b){let r=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]].sort((a,b)=>a<b?-1:a>b?1:0);return[fl(r[0],S),ce(r[3],S)]}
function div(a,b){if(b[0]<=0n)bad("divide");let f=[],c=[];for(let x of a)for(let y of b){f.push(fl(x*S,y));c.push(ce(x*S,y))}return[f.reduce((a,b)=>a<b?a:b),c.reduce((a,b)=>a>b?a:b)]}
const sq=a=>mul(a,a);
function isqrt(x){if(x<0n)bad("sqrt");if(x<2n)return x;let r=1n<<BigInt((x.toString(2).length+1)>>1);for(;;){let u=(r+x/r)>>1n;if(u>=r)return r;r=u}}
function sqrt(a){return[isqrt(a[0]*S),1n+isqrt(a[1]*S)]}
function atant(n){let out=q(0);for(let k=0;k<70;k++){let a=rat(1n,(BigInt(2*k+1))*BigInt(n)**BigInt(2*k+1));out=k%2?sub(out,a):add(out,a)}let r=rat(1n,141n*BigInt(n)**141n);return[out[0],out[1]+r[1]]}
let pi=sub(mul(q(16),atant(5)),mul(q(4),atant(239))),C=div(q(1),sqrt(mul(q(2),pi)));
function expneg(x){const z=div(x,q(64));if(z[0]<0n||z[1]>S)bad("exp range");let term=q(1),sum=term;for(let j=1;j<=48;j++){term=div(mul(term,z),q(j));sum=j%2?sub(sum,term):add(sum,term)}term=div(mul(term,z),q(49));sum=[sum[0]-term[1],sum[1]];for(let j=0;j<6;j++)sum=sq(sum);return sum;}
const e=div(q(1),expneg(q(1))),ph=x=>mul(C,expneg(div(sq(x),q(2))));
const Mlo=x=>div(ph(x),add(x,div(q(1),x))),Mhi=x=>div(ph(x),x);
const al=q(".636"),ah=q(".638"),tl=q(".770"),th=q(".772");
function assertGT(a,b,label){if(a[0]<=b[1])bad(label+" "+Number(a[0])/Number(S)+" <= "+Number(b[1])/Number(S)); checks.push([label,Number(a[0]-b[1])/Number(S)]);}
function z(t,y,r,v){return div(sub(q(t),mul(q(y),r)),v);}
let checks=[];
assertGT(Mlo(div(q(5),tl)),q(".00000000004"),"Mills g5 initial");
assertGT(mul(mul(div(q(".35"),q(".8")),mul(q("5.15"),e)),Mlo(div(q(5),tl))),q(".00000000024"),"g5 minimum");
assertGT(mul(q(".823"),z(5,".25",ah,th)),q("5.15"),"positive seam log");
assertGT(mul(q(".35"),Mlo(z(5,2,al,tl))),q(".0000002"),"g5 fixed band");
assertGT(mul(q(".35"),Mlo(z(5,6,al,tl))),q(".019"),"g5 y>=6");
const T2=Mlo(q(2)),T2H=Mhi(q(2)),T3H=Mhi(q(3));
assertGT(mul(q(4),mul(sub(T2,T3H),sub(q(1),add(T2H,T3H)))),q(".078"),"band mass");
assertGT(q(".00000048"),Mhi(z("3.8",".01",ah,th)),"high A");
assertGT(q(".00000000024"),sq(div(q(".00000096"),q(".078"))),"high overlap");
assertGT(mul(q(".078"),q(".0000002")),mul(q(".00000096"),q(".008")),"high large b");
assertGT(sub(q(1),expneg(q(".03"))),q(".0295"),"clipping gain");
assertGT(div(mul(q("2.44"),e),q(".8")),q("8.28"),"exponential saddle");
assertGT(div(q(1),expneg(q("4.23"))),q("8.28"),"large positiveY gain");
assertGT(div(mul(q(".20"),mul(q(".0295"),q("8.28"))),th),q(".063"),"M(t) multiplier");
const z0=z("3.1",".01",ah,th),v0=div(q("3.45"),tl);
assertGT(div(mul(q(".063"),ph(v0)),sq(Mhi(z0))),q(1000),"middle overlap");
assertGT(ph(v0),q(".000017"),"small y at 3.1");
const p0=mul(q(".823"),q("3.1"));
assertGT(div(mul(sqrt(mul(q(2),pi)),add(p0,div(p0,add(sq(p0),q(2))))),mul(q("3.2"),th)),q("2.87"),"capped hazard ratio lower");
assertGT(mul(q(".823"),div(q("3.45"),add(sq(q("3.45")),q(2)))),q(".20"),"derivative");
for(let [y,k] of [[1,"2.96"],[3,"2.28"],[6,"1.25"]])assertGT(div(sub(mul(al,q("3.1")),div(mul(sq(ah),q(y)),q(2))),sq(th)),q(k),"exponent y<="+y);
assertGT(div(sub(mul(al,q("3.25")),div(mul(sq(ah),q(3)),q(2))),sq(th)),q("2.44"),"middle exponent I");
assertGT(div(sub(mul(al,q("3.25")),div(mul(sq(ah),q(6)),q(2))),sq(th)),q("1.41"),"middle exponent II");
for(let [coef,y,k,up] of [[".30",0,0,2],[".48",".1","2.96",2],[".65",".25","2.96",2],[".9",1,"2.28",2],[".95",3,"1.25","4.51"]]){assertGT(sub(q(1),div(mul(q(up),expneg(mul(q(y),q(k)))),q("2.87"))),q(coef),"clip factor "+coef)}
assertGT(div(q("2.87"),expneg(q("4.56"))),q(20),"ratio fixed band");
for(let [a,b,t,r] of [[".001",".1","3.1",".000028"],[".1",".25","3.1",".000038"],[".25",".5","3.1",".000065"],[".5","1","3.1",".00014"],["1","3","3.1",".00063"],["3","4","3.1",".05"],["4","5","3.1",".13"],["5","6","3.1",".41"],["2","3","3.8",".00046"]]){
const x=z(t,a,al,tl), y=z(5,b,ah,th),v=sub(x[1]<0n?q(".5"):Mlo(x),Mhi(y));assertGT(v,q(r),"native band "+a+".."+b+" lower "+r);
}
text({n:checks.length, min: checks.slice().sort((a,b)=>a[1]-b[1]).slice(0,7)});

```

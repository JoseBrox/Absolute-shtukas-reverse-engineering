# Full native Q conditional-rank criterion: uniform large D cut d≥5

This continues the complete literal D-panel criterion and uses the full accepted original Q table. The prior uniform bound d≥9 is lowered to d≥5 for all U thresholds. The compact range .01≤d≤5 remains open.

Use F(y)=[2Φ(y)−1]^2, s=1−F(d), q_Q(y)=2Φ(y)−1, q_M=2barΦ. For y>0 let h_t(y)=P_native(U≤t|Y=y,Q). The complementary criterion is
   L:=∫_{y≤d} min(h_t(y),s)dF(y) ≥ R:=∫_{y>d}(h_t(y)−s)_+ dF(y).
For d≥5 we have s≤4barΦ(5)<1.2·10^-6, q_Q(y)>.999 on y>d, and any h_t(y) on y>d is bounded by the native unconditional-on-Q conditional Gaussian CDF Φ((t−ρy)/τ)/q_Q(y). Both exterior t ranges already have exact PQD. The following four t bands prove all central cuts.

## 1. t≤−.5

The audited low Q patch gives h_t(y)≥h_-5(y)≥h_-5(.1)>barΦ(6.58)/.08>2.5·10^-10 on 0<y≤.1 (monotonic; α=1 for all u≤−5 at y=.1). Also F(.1)>.006. Hence L> .006 min(s,2.5·10^-10)≥1.25·10^-6 s. On y>d, h_t≤barΦ((.5+5·.636)/.772)/.999<1.02·10^-6 by upper Mills. Thus R<1.02·10^-6 s.

## 2. −.5≤t≤0

Use y∈[2.2,3], u∈[-.55,-.5], in the Gaussian branch of G=a_0φ_τ(u), with a_0<1.114 (exact branch switch above .160). Thus
   n_y(u)/(q_M(y)G(u)) = exp[(ρuy−ρ² y²/2)/τ²]/(a_0 q_M(y)).
For fixed u in the strip this ratio increases in y≥2.2: its derivative logarithm is ρu/τ²−ρ² y/τ²+h(y)≥−.638·.55/.770²+(1−.638²/.770²)y>0. At y=2.2, upper Mills on q_M and the exponent with ρ≤.638, τ≥.770 bound the ratio from below by >1.42. Use the already-directed r/q_M≤1.32 over [2.2,3] (check exact maximum over the same bin table; endpoints included). Thus Q central clipping n_y−rG retains >.07 n_y in this box. The density n_y(u)>.003 on the box, since the absolute standardized distance is ≤(.638·3+.55)/.770=3.2. Consequently h_t(y)>.07·.003·.05=.0000105>s throughout the band. Its Q mass F(3)−F(2.2)>.045. Thus L>.045s. Conversely h_t(y) on y>d ≤barΦ(5·.636/.772)/.999<.000021, hence R<.000021s.

## 3. 0≤t≤3

Use y∈[1.1,3], u∈[-.05,0]. In this Gaussian branch the same n/(q_M G) ratio increases in y≥1.1, since −.638·.05/.770²+(1−.638²/.770²)y>0. At y=1.1 its lower bound using Mills above is >1.40; directed r/q_M≤1.32 on [1.1,3]. The Q residual therefore retains >.055 n_y in the box. On this box n_y>.019 (absolute standard distance ≤(1.914+.05)/.770<2.551, exact density factor). Thus h_t(y)≥h_0(y) >.055·.019·.05>.00005>s along the band. Its Q mass F(3)−F(1.1)>.45, whereas h_t(y) on y>d ≤barΦ((5·.636−3)/.772)/.999<.42. Hence L>.45s>.42s>R. The displayed Q mass and near-zero survival use finite Taylor evaluations of Φ at 1.1 (e.g. alternating integrated Taylor), not the coarse two-term Mills estimate when it does not suffice.

## 4. 3≤t≤5

Use y∈[.001,3] and u∈[2.8,3]. On this u box capped G applies, R_0=n_0/G>2.6 by R_0=(√(2π)/((16/5)τ))h(κu), stronger Mills h(z)≥z+z/(z²+2), κ>.823. For y≤3, n_y≥n_0 since 0≤ρy≤2u. The exact accepted r/q_M≤2 on [.001,3], so clipping retains >.23 n_y. Its h_t mass inside this lower-U box is thus ≥.20·.23·φ(3/.770)/.772>.00001>s. Consequently L≥[F(3)−F(.001)]s>.994s. For y>d, h_t(y) ≤Φ((5−5·.636)/.770)/.999 <.993. The latter follows by Mills lower at (5−3.18)/.770 and q_Q(y)>.999 (or use its sharper q_Q(5)>.9999994). Hence R<.993s. This completes the strip.

**Verification status:** analytic framework and inequalities above, elementary scalar interval verifier in preparation. The numerical decimals are conservative unevaluated bounds, not statements derived from a sample grid.

## Directed scalar replay (22 checks)

Standalone BigInt interval verifier. Exact fixed-scale endpoints; Machin's formula, alternating exp and finite signed Φ Taylor, and elementary Mills. Exact r/q bin upper receipts read from the separate producer. The smallest displayed positive margins are 4.3753·10^-11 for the low native h(-5,.1) bound and 1.0624·10^-8 for the high physical Y-tail bound s. Run with code-mode `text` or replace it with `console.log`.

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
const q975=q(".999");
function QPhi(z){if(z[0]<0n||z[1]>2n*S)bad("finite CDF Taylor range");let term=z,a=term;for(let k=1;k<=32;k++){term=div(mul(term,mul(sq(z),q(2*k-1))),q((2*k)*(2*k+1)));a=k%2?sub(a,term):add(a,term)}term=div(mul(term,mul(sq(z),q(65))),q(66*67));a=[a[0]-term[1],a[1]];return add(q(".5"),mul(C,a));}
const mass=(a,b)=>{let x=Mlo(q(a)),xH=Mhi(q(a)),yH=Mhi(q(b));return mul(q(4),mul(sub(x,yH),sub(q(1),add(xH,yH))))};
const clipRatio=(u,y)=>{const a=q("1.114"),z=q(y);let e=expneg(div(add(mul(mul(ah,q(u)),z),div(mul(sq(ah),sq(z)),q(2))),sq(tl)));return div(e,mul(a,mul(q(2),Mhi(q(y)))));};
assertGT(q(".0000012"),mul(q(4),Mhi(q(5))),"s max");
assertGT(sub(q(1),mul(q(2),Mhi(q(5)))),q975,"qQ min");
assertGT(div(Mlo(q("6.58")),q(".08")),q(".00000000025"),"low h floor");
assertGT(sq(mul(q(".2"),ph(q(".1")))),q(".006"),"low F(.1)");
assertGT(q(".00000102"),div(Mhi(div(q("3.68"),th)),q975),"band I upper h");
for(let [u,y,v,der] of [[".55","2.2","1.42",".07"],[".05","1.1","1.40",".055"]]){
 assertGT(clipRatio(u,y),q(v),"Gaussian branch ratio at y "+y);
 assertGT(sub(q(1),div(q("1.32"),q(v))),q(der),"density fraction at y "+y);
 assertGT(sub(mul(sub(q(1),div(sq(ah),sq(tl))),q(y)),div(mul(ah,q(u)),sq(tl))),q(0),"Gaussian branch slope "+y);
}
assertGT(div(ph(div(add(mul(ah,q(3)),q(".55")),tl)),th),q(".003"),"min native n band II");
assertGT(div(ph(div(add(mul(ah,q(3)),q(".05")),tl)),th),q(".019"),"min native n band III");
assertGT(mass("2.2",3),q(".045"),"mass band II");
assertGT(q(".000021"),div(Mhi(div(mul(al,q(5)),th)),q975),"band II upper h");
const q11=sub(mul(q(2),QPhi(q("1.1"))),q(1)),F3lo=sq(sub(q(1),mul(q(2),Mhi(q(3)))));
assertGT(sub(F3lo,sq(q11)),q(".45"),"mass band III");
assertGT(q(".42"),div(sub(q(1),QPhi(div(q(".18"),th))),q975),"band III upper h");
const p0=mul(q(".823"),q("2.8"));
assertGT(div(mul(sqrt(mul(q(2),pi)),add(p0,div(p0,add(sq(p0),q(2))))),mul(q("3.2"),th)),q("2.60"),"capped hazard ratio lower IV");
assertGT(sub(q(1),div(q(2),q("2.60"))),q(".23"),"density fraction IV");
assertGT(mul(mul(q(".20"),q(".23")),div(ph(div(q(3),tl)),th)),q(".00001"),"native mass clipping IV");
assertGT(sub(F3lo,sq(q(".0008"))),q(".994"),"mass band IV");
assertGT(q(".993"),div(sub(q(1),Mlo(div(q("1.82"),tl))),q975),"band IV upper h");
text({n:checks.length,min:checks.slice().sort((a,b)=>a[1]-b[1]).slice(0,8)});

```

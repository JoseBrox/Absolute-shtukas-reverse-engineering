# Full native Q conditional-rank criterion: t≤−.5 on the central D box

With the previously established y-cut tails and t-exterior theorem, the residual box was t∈[-5,5], d∈[.01,5]. This closes the whole t≤−.5 portion for all d. It is an exact analytic strip with 25 directed scalar checks.

Use accepted native positive column n_y(u)=φ_τ(u−ρy), G(u)=min(a_0 φ_τ(u),(16/5)B(u)φ(u)), accepted Q residual (n_y−r(y)G)_+, and q_M(y)=2barΦ(y). For t≤−.5 it suffices to show h_t(y)=P_native(U≤t|Y=y,Q)≤s(d)=1−F_Q(d) for every y>d, because the complementary upper-offending positive part then vanishes.

**Small y structural zero in the central Q column.** At u=−.5 the Gaussian branch is active and n_y/G ≤ .899 exp(−.533y−.339y²), using .636<ρ<.638, .770<τ<.772 and a_0>1.113. The whole accepted r(y)≥.999996 q_M(y)≥.999996(1−.8y). On [0,.35] the difference of this exponential upper and the affine lower increases (its derivative is ≥.999996·.8−.899(.533+.678·.35)>0). At .35 it is strictly negative. By the increasing native ratio n_y/G in u, the central accepted Q column below −.5 is consequently zero whenever y≤.35. There h_t≤h_-5(0+) <10^-5 from the earlier exact low-patch moment. For y≥.35 use the genuine entire conditional Gaussian cap
   h_t(y) ≤ H(y):=barΦ((.5+.636 y)/.772)/(1−2barΦ(y)),
which decreases in y. Since H(.35)<.65 and s(.35)>.92, all 0<d≤.35 are settled.

**Larger d via a monotone interval receipt.** When d∈[d0,d1] and y>d, the conditional ceiling is ≤H(d0), whereas s(d)≥s(d1). The exact table below verifies H(d0)<s(d1) on 21 consecutive rational intervals,
   .35, .50, 1, 1.5, 2, 2.5, 3, 3.35, 3.6, 3.8, 4, 4.2, 4.35, 4.48, 4.6, 4.7, 4.78, 4.85, 4.9, 4.94, 4.97, 5.
The tightest scalar interval gap remains >8.9161·10^-8. Together with the exact d≥5 proof, this closes every D threshold for t≤−.5. No grid-only assertion: monotonicity on each whole interval is the certificate.

## Exact outward check

The BigInt enclosure uses the same fixed-scale directed arithmetic and Machin/exp primitives as the prior strips. For a standard normal Mills ratio T(z)/φ(z)=I₀, I_k=∫₀∞x^k e^{-zx−x²/2}dx, ratios r_k=I_k/I_{k−1} satisfy r_k=k/(z+r_{k+1}) for k≥1 by integration by parts; also I₀=1/(z+r₁). Starting r_90∈[0,90/z] and reversing propagates directed enclosures. For z≤2 use alternating signed integration Taylor instead. The last output is an approximate summary after exact decisions.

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
function QT(z){if(z[0]<0n)bad("tail negative");if(z[1]<=2n*S){let term=z,a=term;for(let k=1;k<=32;k++){term=div(mul(term,mul(sq(z),q(2*k-1))),q((2*k)*(2*k+1)));a=k%2?sub(a,term):add(a,term)}term=div(mul(term,mul(sq(z),q(65))),q(66*67));a=[a[0]-term[1],a[1]];return sub(q(".5"),mul(C,a));}let r=[0n,div(q(90),z)[1]];for(let k=89;k>=1;k--)r=div(q(k),add(z,r));return div(ph(z),add(z,r));}
const s=d=>{const t=QT(q(d));return mul(q(4),mul(t,sub(q(1),t)));};
const H=d=>div(QT(div(add(q(".5"),mul(al,q(d))),th)),sub(q(1),mul(q(2),QT(q(d)))));
assertGT(mul(q(".999996"),q(".72")),mul(q(".899"),expneg(add(mul(q(".533"),q(".35")),mul(q(".339"),sq(q(".35")))))),"central Q support at y<=.35");
assertGT(mul(q(".999996"),q(".8")),mul(q(".899"),add(q(".533"),mul(q(".678"),q(".35")))),"support difference derivative");
assertGT(q(".65"),H(".35"),"smallest y gaussian ceiling");
assertGT(s(".35"),q(".92"),"s(.35)");
const es=[".35",".5","1","1.5","2","2.5","3","3.35","3.6","3.8","4","4.2","4.35","4.48","4.6","4.7","4.78","4.85","4.90","4.94","4.97","5"];
for(let j=0;j+1<es.length;j++)assertGT(s(es[j+1]),H(es[j]),"interval "+es[j]+".."+es[j+1]);
text({n:checks.length,min:checks.slice().sort((a,b)=>a[1]-b[1]).slice(0,8)});

```

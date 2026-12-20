
const gcd=(a,b)=>{if(a<0n)a=-a;while(b)[a,b]=[b,a%b];return a};
const q=(a,b=1)=>{a=BigInt(a);b=BigInt(b);const g=gcd(a,b);return[a/g,b/g]};
const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const neg=a=>q(-a[0],a[1]);
const sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]);
const div=(a,b)=>q(a[0]*b[1],a[1]*b[0]);
const sq=a=>mul(a,a);
const expTr=(x,N)=>{let r=q(1),a=q(1);for(let n=1;n<=N;n++){a=div(mul(a,x),q(n));r=add(r,a)}return r};
let n=0;
function lt(a,b,label){if(a[0]*b[1]>=b[0]*a[1])throw Error(label);n++}
const phi0Lo=q(398,1000),phi0Hi=q(2,5); // rational Archimedean bounds 25/8<pi<22/7
lt(sq(phi0Lo),q(7,44),'phi0 lower');
// phi0 < 2/5 follows directly from π > 25/8.

const E=(x,N=25)=>expTr(q(x),N);
lt(q(1000,136),E(2),'exp(-2) upper');
lt(q(1000,19),E(4),'exp(-4) upper');
lt(q(1000,368),E(1),'exp(-1) upper');
lt(q(2000),E(8),'exp(-8) upper');
lt(q(606,1000),expTr(q(-1,2),5),'exp(-.5) lower');
const T2=div(mul(phi0Hi,q(136,1000)),q(2));
const T4=div(mul(phi0Hi,q(1,2000)),q(4));
const w=q(28,1000);
lt(div(T2,sub(q(1),mul(q(2),T4))),w,'truncated W negative tail');
const rt=q(707,500);
lt(sq(rt),q(2),'sqrt 2 lower');
const ht1=div(mul(q(2),mul(phi0Hi,q(368,1000))),rt);
const ht2=div(mul(q(2),mul(phi0Hi,q(19,1000))),mul(q(2),rt));
lt(add(ht2,mul(w,ht1)),q(12,1000),'conditional negative Z');
lt(q(76,100),mul(sub(q(1),w),sub(q(1),ht1)),'conditional positive Z');
lt(q(29,1000),mul(q(2),sq(div(mul(phi0Lo,q(606,1000)),q(2)))),'p minus');
lt(div(q(12,1000),q(29,1000)),div(q(76,100),q(1,2)),'r(4) excess');
lt(mul(q(3),sub(q(1),sq(q(9,10)))),q(1),'allocator');
lt(q(1,40),q(1,20),'positive active high and low masses');
lt(q(13),div(mul(q(5,2),mul(q(823,1000),q(5))),q(772,1000)),'native positive mixed tail ratio');
lt(div(q(8),q(936,1000)),q(855,100),'native high residue ratio');
lt(q(8001),div(sq(add(q(68),mul(q(823,1000),q(75)))),q(2)),'old inclusion fails, h bound exponent');
lt(div(add(q(72),q(1,72)),mul(q(2),phi0Lo)),E(8),'old inclusion fails, Q tail');
lt(q(28,2000),sq(mul(q(1,4),q(7,10))),'high Q small-column ceiling compared to F(.25)'); // 2phi(.25)>.7, by exp(-1/32)>31/32
lt(q(7,10),mul(q(2),mul(phi0Lo,q(31,32))),'Q density near .25');

lt(q(6000000),expTr(q(392,25),45),'mixed score −5.6 tail exponential');
lt(div(mul(q(4,3),phi0Hi),mul(q(28,5),q(6000000))),q(159,10000000000),'score tail budget −5.6');
lt(q(64000000),expTr(q(18),50),'mixed score −6 tail exponential');
lt(q(2900),E(8),'mixed second −4 tail exponential');
const leftScore=div(mul(q(4,3),phi0Hi),mul(q(6),q(64000000)));
const leftSecond=mul(q(2),sq(div(phi0Hi,mul(q(4),q(2900)))));
lt(add(leftScore,leftSecond),q(4,1000000000),'joint extra-cut budget');
lt(q(159,100000000000),q(165,10000000000),'mixed cutoff versus strict Q compact margin'); // numbers adjusted below

const P=[100n,95n,81n,62n,43n,26n,14n,7n];
for(let i=1;i+1<P.length;i++)lt(q(P[i-1]*P[i+1]),q(P[i]*P[i]),'discrete strict log concavity');
const p=k=>P[k-1]??0n;
let gridChecks=0;
for(const eps of [+1,-1]){
 let prev=null;
 const lo=eps===1?2:-(P.length-1), hi=eps===1?2*P.length:P.length-1;
 for(let s=lo;s<=hi;s++){
  const w=P.map((a,j)=>a*p(eps*(s-j-1)));const mass=w.reduce((x,y)=>x+y,0n);
  if(prev)for(let k=0;k<w.length;k++){const a=w.slice(k).reduce((x,y)=>x+y,0n);const b=prev.w.slice(k).reduce((x,y)=>x+y,0n);if(a*prev.mass<b*mass)throw Error('finite conditional stochastic order');gridChecks++}
  prev={w,mass};
 }
}
text({n,gridChecks,accepted:true});
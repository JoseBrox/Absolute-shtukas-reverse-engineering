// CP091: independent triangular interval replay using H12's printed certified metric intervals.
function audit(){
const S=10n**70n;
const floor=(a,b)=>{if(b<0n){a=-a;b=-b}return a>=0n?a/b:-((-a+b-1n)/b)};
const ceil=(a,b)=>-floor(-a,b);
const min=a=>a.reduce((x,y)=>x<y?x:y),max=a=>a.reduce((x,y)=>x>y?x:y);
const I=(x)=>[BigInt(x)*S,BigInt(x)*S];
function dec(s){let neg=s.startsWith("-");if(neg)s=s.slice(1);let [a,b=""]=s.split(".");let x=BigInt(a+b)*(10n**BigInt(70-b.length));return neg?-x:x}
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],mul=(a,b)=>{let x=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [floor(min(x),S),ceil(max(x),S)]};
const scale=(a,n)=>mul(a,I(n)),div=(a,b)=>{if(b[0]<=0n)throw Error("positive denominator");let lo=[floor(a[0]*S,b[0]),floor(a[0]*S,b[1]),floor(a[1]*S,b[0]),floor(a[1]*S,b[1])],hi=[ceil(a[0]*S,b[0]),ceil(a[0]*S,b[1]),ceil(a[1]*S,b[0]),ceil(a[1]*S,b[1])];return [min(lo),max(hi)]};
const sq=a=>{let lo=a[0]<=0n&&a[1]>=0n?0n:min([a[0]*a[0],a[1]*a[1]]);return [floor(lo,S),ceil(max([a[0]*a[0],a[1]*a[1]]),S)]};
const pow=(a,n)=>{let r=I(1);for(let i=0;i<n;i++)r=mul(r,a);return r};
function isqrt(n){if(n<0n)throw Error("sqrt");if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){let y=(x+n/x)/2n;if(y>=x)return x;x=y}}
const C=(n,k)=>{let r=1n;for(let i=1;i<=k;i++)r=r*BigInt(n+1-i)/BigInt(i);return r};
const N=53130n;
let y=["-0.004606597446391591993686163895959629198944905","-0.004606597446391591993686163895959629198944904"].map(dec);
let step=["0.069034591018987204038563557410211936333914479","0.069034591018987204038563557410211936333914480"].map(dec);
let tau=div(step,I(N));
let candidates=[[3,1,5,[0,-710,-1678439]],[3,1,2,[0,-710,-32]],[3,4,5,[0,0,0]],[4,1,5,[0,-1419,-6706665,-8915041392]],[4,1,2,[0,-1419,-126,-166977]],[4,4,5,[0,0,0,0]]],out=[];
for(let [k,u,v,target] of candidates){
 let weights=Array.from({length:k+1},(_,i)=>scale(pow(tau,i),N**BigInt(Math.ceil(i*u/v))));
 let off=(i,vs)=>{let z=I(0);for(let j=0;j<i;j++)z=add(z,scale(mul(pow(y,i-j),weights[j]),C(k-j,i-j)*BigInt(vs[j])));return z};
 let cost=I(0),T=[1,...target];for(let i=1;i<=k;i++)cost=add(cost,div(sq(add(off(i,T),scale(weights[i],BigInt(T[i])))),I(C(k,i))));
 const cap=cost[1];let leaves=[],nodes=0;
 function walk(vs,costLo){nodes++;let i=vs.length;if(i>k){leaves.push(vs.slice(1));return}
   if(costLo>cap)return;
   let budget=isqrt((cap-costLo)*C(k,i)*S)+1n;
   let a=off(i,vs);
   let interval=div(add(neg(a),[-budget,budget]),weights[i]);
   let low=ceil(interval[0],S),high=floor(interval[1],S);
   if(high-low>100000n)throw Error("range unexpectedly large");
   for(let z=low;z<=high;z++){
     let ci=div(sq(add(a,scale(weights[i],z))),I(C(k,i)))[0];
     if(costLo+ci<=cap)walk([...vs,Number(z)],costLo+ci);
   }
 }
 walk([1],0n);if(leaves.length!==1||leaves[0].join(",")!==target.join(","))throw Error("not unique");
 out.push({k,jump:u+"/"+v,uniqueGrid:leaves[0],nodes,leaves:leaves.length})
}
return {scope:"independent exact rational interval search using H12's outward y and step bounds (not an independent AGM recomputation)",cases:out};
}
console.log(JSON.stringify(audit(),null,2));

// CP092: exact rational route costs, low-cost type graph connectivity, bounded Bezout and common-scalar capacity constructions.
// Tests Q examples; number-field ideal-lattice and actual metric theorem proved symbolically.
function check(){
const ok=(b,m)=>{if(!b)throw Error(m)};
const abs=a=>a<0n?-a:a,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a},lcm=(a,b)=>a/gcd(a,b)*b;
const mod=(a,b)=>((a%b)+b)%b;
function eg(a,b){if(!b)return [a,1n,0n];let [d,x,y]=eg(b,a%b);return[d,y,x-(a/b)*y]}
function isqrt(n){if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){let y=(x+n/x)/2n;if(y>=x)return x;x=y}}
const f=[1n];for(let i=1;i<=64;i++)f.push(f[i-1]*BigInt(i));
const C=(n,k)=>f[n]/(f[k]*f[n-k]);
const Q=(a,b=1n)=>{let g=gcd(a,b);return[a/g,b/g]},mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
const pow=(a,m)=>Q(a[0]**BigInt(m),a[1]**BigInt(m));
const str=a=>a[0]+"/"+a[1];
function setup(deg,jumps,prod){
 let k=deg.reduce((a,b)=>a+b),routes=[],groups=Array.from({length:k+1},()=>[]);
 function rec(t){if(t.length<deg.length){for(let i=0;i<=deg[t.length];i++)rec([...t,i]);return}
   let i=t.reduce((a,b)=>a+b),c=jumps.map(([p,q])=>t.reduce((s,j)=>s+Math.ceil(j*p/q),0)-Math.ceil(i*p/q)),N=c.reduce((a,b,j)=>a*prod[j]**BigInt(b),1n),r=Q(C(k,i),t.reduce((a,b,j)=>a*C(deg[j],b),1n));let rt={id:routes.length,t,i,c,N,r,cost:mul([N*N,1n],r)};routes.push(rt);groups[i].push(rt);
 }
 rec([]);let critical=[];
 for(let i=0;i<=k;i++)for(let v=-1;v<prod.length;v++){
  let arr=groups[i].filter(t=>v<0||t.c[v]===0);ok(arr.length,"local surj");arr.sort((a,b)=>cmp(a.cost,b.cost));critical.push({i,v,route:arr[0].t,cost:arr[0].cost});
 }
 critical.sort((a,b)=>cmp(b.cost,a.cost));return{k,routes,groups,critical,critical2:critical[0].cost};
}
function targets(k,m){let out=[];function go(a){if(a.length===m){out.push(a);return}for(let i=a.length?a[a.length-1]:0;i<=k;i++)go([...a,i])}go([]);return out}
function types(data,word){
 let hist=Array(data.k+1).fill(0);word.forEach(i=>hist[i]++);
 let a=Array(data.routes.length).fill(0),out=[];
 function go(i,N,r,M){
   if(i>data.k){let counts=a.slice(),key=counts.join(",");out.push({counts,key,N,r,M,cost:mul([N*N,1n],r)});return}
   let gg=data.groups[i],h=hist[i];
   if(!h){go(i+1,N,r,M);return}
   function split(j,left,n,rr,den){
     if(j===gg.length-1){let t=gg[j];a[t.id]=left;go(i+1,n*t.N**BigInt(left),mul(rr,pow(t.r,left)),M*f[h]/(den*f[left]));a[t.id]=0;return}
     let t=gg[j];for(let x=0;x<=left;x++){a[t.id]=x;split(j+1,left-x,n*t.N**BigInt(x),mul(rr,pow(t.r,x)),den*f[x])}a[t.id]=0;
   }
   split(0,h,N,r,1n)
 }
 go(0,1n,[1n,1n],1n);return out
}
let stats={routeProfiles:0,integralColumns:0,integralTypeNodes:0,bezoutSteps:0,connectivityEdges:0,capacityColumns:0,capacityDistributedTypes:0,examples:[]};
function correction(data,allowed,eps,X2){
 let root=allowed.reduce((a,b)=>cmp(a.r,b.r)<=0?a:b),by=new Map(allowed.map(t=>[t.key,t])),visit=new Set([root.key]),order=[root],parent=new Map;
 for(let j=0;j<order.length;j++){
  let u=order[j];
  for(let t of data.routes){if(!u.counts[t.id])continue;for(let v of data.groups[t.i]){if(t.id===v.id)continue;let a=u.counts.slice();a[t.id]--;a[v.id]++;let key=a.join(",");if(by.has(key)&&!visit.has(key)){visit.add(key);order.push(by.get(key));parent.set(key,u);stats.connectivityEdges++}}}
 }
 ok(order.length===allowed.length,"allowed graph connected");
 let gs=[order[0].N];for(let j=1;j<order.length;j++)gs.push(gcd(gs[j-1],order[j].N));
 ok(eps%gs.at(-1)===0n,"residue lies in sum ideal");
 let co=new Map(),res=eps;
 for(let j=order.length-1;j>=1;j--){
  let t=order[j],g=gs[j],q=gs[j-1]/g;
  ok(res%g===0n,"backward divisibility");
  let c=0n;if(q>1n){let [d,inv]=eg(t.N/g,q);ok(d===1n,"inverse");c=mod((res/g)*inv,q);if(2n*c>q)c-=q}
  let bound=parent.get(t.key).N/gcd(parent.get(t.key).N,t.N);ok(q<=bound&&bound%q===0n,"bounded edge gcd ratio");
  ok(2n*abs(c)<=q,"centered digit");res-=c*t.N;ok(res%gs[j-1]===0n,"prefix sum ideal");co.set(t.key,c);stats.bezoutSteps++;
 }
 ok(res%order[0].N===0n,"root ideal");co.set(root.key,res/root.N);ok([...co].reduce((z,[key,c])=>z+by.get(key).N*c,0n)===eps,"Bezout sum");
 return co
}
function cap(t,X){let q=X*X*t.r[1],a=isqrt(q*t.M/t.r[0]),b=q/(t.N*t.r[0]);return a<b?a:b}
function constructed(data,allowed,alpha,X2,bulk){
 let beta=0n,bulkType=null;
 if(bulk){bulkType=allowed.reduce((a,b)=>cap(a,bulk)>=cap(b,bulk)?a:b);let q=(2n*alpha+bulkType.N)/(2n*bulkType.N);beta=q*bulkType.N;stats.capacityDistributedTypes++}
 let co=correction(data,allowed,alpha-beta,X2),sum=0n,norm=[0n,1n];
 for(let t of allowed){
  let c=co.get(t.key)||0n,z=bulkType&&t.key===bulkType.key?beta/t.N:0n;
  let div=z/t.M,rem=z%t.M,first=div+(rem>0n?1n:0n);
  let squares=t.M*div*div+2n*div*rem+rem+2n*first*c+c*c;
  ok(squares>=0n,"norm");
  sum+=t.N*(z+c);norm=add(norm,mul([t.N*t.N*squares,1n],t.r));
 }
 ok(sum===alpha,"scalar map");
 // The symbolic bound has a fixed edge-ratio constant and polynomial type overhead.
 // For this finite diagnostic use a deliberately conservative factor.
 let maxN=data.routes.reduce((a,b)=>a>b.N?a:b.N,1n),factor=20n*maxN*BigInt(allowed.length+1);
 ok(cmp(norm,mul([factor*factor,1n],X2))<=0,"polynomial construction bound");
 return norm;
}
const configs=[
 {name:"T16 (2,3), A=7,B=11",deg:[2,3],j:[[1,2],[2,3]],p:[7n,11n],m:3},
 {name:"H57 actual N=53130, P=210,Q=253",deg:[1,4,6],j:[[2,3],[3,4]],p:[210n,253n],m:3},
 {name:"H57 small coprime groups",deg:[1,4,6],j:[[2,3],[3,4]],p:[2n,3n],m:3}
];
for(let cfg of configs){
 let data=setup(cfg.deg,cfg.j,cfg.p),ex={name:cfg.name,routeCount:data.routes.length,integralRateSquared:str(data.critical2),forcing:data.critical[0],rationalBudgets:[]};ex.forcing={...ex.forcing,cost:str(ex.forcing.cost)};
 stats.routeProfiles+=data.routes.length;
 for(let m=1;m<=cfg.m;m++){
  let X2=pow(data.critical2,m);
  let ws=targets(data.k,m);
  // All column types to m=3, plus repeated and mixed larger examples.
  if(m===cfg.m)ws=ws.concat([Array(6).fill(data.critical[0].i),[0,1,data.critical[0].i,data.critical[0].i,data.k]]);
  for(let w of ws){let xx=pow(data.critical2,w.length),a=types(data,w).filter(t=>cmp(t.cost,xx)<=0);ok(a.length&&a.reduce((g,t)=>gcd(g,t.N),0n)===1n,"exact integral threshold");constructed(data,a,1n,xx,0n);stats.integralColumns++;stats.integralTypeNodes+=a.length}
 }
 // Compute an integer feasible capacity budget with floored capacities (stronger test)
 // over all column types at m=1,2. Construct the same scalar across all columns.
 for(let m=1;m<=2;m++){
  let all=targets(data.k,m).map(w=>types(data,w));
  function feasible(X){let common=1n,B=null,sets=[];for(let list of all){let a=list.filter(t=>cmp(t.cost,[X*X,1n])<=0);if(!a.length)return null;let g=a.reduce((s,t)=>gcd(s,t.N),0n);common=lcm(common,g);let capsum=a.reduce((s,t)=>s+cap(t,X),0n);B=B===null||capsum<B?capsum:B;sets.push(a)}return common<=B?{common,sets}:null}
  let lo=1n,hi=isqrt(pow(data.critical2,m)[0]/pow(data.critical2,m)[1])+2n;ok(feasible(hi),"high budget");
  while(lo<hi){let mid=(lo+hi)/2n;if(feasible(mid))hi=mid;else lo=mid+1n}
  let v=feasible(lo);ok(v,"feasible");
  for(let a of v.sets){constructed(data,a,v.common,[lo*lo,1n],lo);stats.capacityColumns++}
  ex.rationalBudgets.push({m,budget:lo.toString(),scalar:v.common.toString(),columns:v.sets.length});
 }
 stats.examples.push(ex);
}
return stats;
}
console.log(JSON.stringify(check(),null,2));

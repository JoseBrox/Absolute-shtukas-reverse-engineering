// CP-080 explicit binary cup primitives on the A234 candidate inputs.
function verifySteinberg(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const P=[-1n,2n,3n,5n,7n,17n,43n],mod=(x,m)=>(x%m+m)%m;
 const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
 const rat=(a,b=1n)=>{let g=gcd(a,b);if(b<0n)g=-g;return[a/g,b/g]};
 const parse=s=>{let [a,b="1"]=s.split("/");return rat(BigInt(a),BigInt(b))};
 const minus=([a,b])=>rat(b-a,b);
 function sc([a,b]){let t=a<0n?1:0;if(a<0n)a=-a;ok(a!==0n&&b>0n,"nonzero rational");for(let i=1;i<7;i++){let p=P[i],v=0;while(a%p===0n){a/=p;v^=1}while(b%p===0n){b/=p;v^=1}t|=v<<i}ok(a===1n&&b===1n,"S-unit");return t}
 const cup=(a,b)=>{let v=0n;for(let i=0;i<7;i++)for(let j=0;j<7;j++)if((a>>i&1)&&(b>>j&1))v^=1n<<BigInt(7*i+j);return v};
 const swap=(i,j)=>cup(1<<i,1<<j)^cup(1<<j,1<<i);
 function rank(vs){let piv={};for(let v of vs)for(;v;){let i=v.toString(2).length-1;if(piv[i]!==undefined)v^=piv[i];else{piv[i]=v;break}}return Object.keys(piv).length}
 function vp(a,p){let n=0;while(a%p===0n){a/=p;n++}return n}
 function leg(a,p){let x=mod(a,p),n=(p-1n)/2n,z=1n;while(n){if(n&1n)z=mod(z*x,p);x=mod(x*x,p);n>>=1n}ok(z===1n||z===p-1n,"legendre");return z===p-1n?1:0}
 function hilb(a,b,p){
  if(p===0n)return +(a<0n&&b<0n);
  let u=vp(a,p),v=vp(b,p),x=a/p**BigInt(u),y=b/p**BigInt(v);
  if(p===2n)return Number(mod((x-1n)/2n*((y-1n)/2n)+BigInt(u)*((y*y-1n)/8n)+BigInt(v)*((x*x-1n)/8n),2n));
  return (u*v*Number((p-1n)/2n)+v*leg(x,p)+u*leg(y,p))%2;
 }
 const representative=t=>P.reduce((a,p,i)=>t>>i&1?a*p:a,1n);
 const places=[2n,3n,5n,7n,17n,43n,0n];
 const H=Array.from({length:49},(_,i)=>BigInt(places.reduce((v,p,j)=>v|(hilb(P[Math.floor(i/7)],P[i%7],p)<<j),0)));
 function hmask(v){let h=0n;for(let i=0;i<49;i++)if(v>>BigInt(i)&1n)h^=H[i];return h}
 const st=x=>cup(sc(parse(x)),sc(minus(parse(x))));
 const fixed=["1/2","2","1/3","3","2/5","5/2","1/5","3/7","7/3","2/7","1/7","8/17","17/8","7/17","5/17","3/17","18/43","43/18","16/43","15/43","9/43","7/43"];
 let relations=[];for(let i=0;i<7;i++)for(let j=i+1;j<7;j++)relations.push(swap(i,j));
 relations.push(...fixed.map(st));ok(relations.every(x=>hmask(x)===0n),"all zero Hilbert masks");ok(rank(relations)===43&&rank(H)===6,"complete kernel");
 const table=[
 [2,-51170,-17,1,["128/1505","42/17"]],
 [2,-51170,17,129,["1/10","1505/1377","17/42"]],
 [2,51170,-17,301,["21/17","306/5","301/256"]],
 [2,51170,17,21,["8/17","28/243","96/215"]],
 [2,-357,-42,129,["1/10","128/1505","42/17"]],
 [2,-357,42,1,["1505/1377","17/42"]],
 [2,357,-42,21,["8/17","28/243","215/96"]],
 [2,357,42,301,["4/21","5/306","45/301"]],
 [3,-51170,-42,129,["1/10","243/28","18/17"]],
 [3,-51170,42,1,["16807/14620","17/42"]],
 [3,51170,-42,21,["9/8","243/215","8/17"]],
 [3,51170,42,301,["1/10","28/243","8/17"]],
 [3,-357,-17,1,["243/28","18/17"]],
 [3,-357,17,129,["1/10","16807/14620","17/42"]],
 [3,357,-17,301,["18","243/215","36/85"]],
 [3,357,17,21,["28/243","8/17"]]
 ];
 const a=sc([1290n,1n]),b=sc([25585n,1n]);
 let out=[],normPairs=new Set();
 for(let [c,al,be,gamma,xs] of table){
  let al0=sc([BigInt(al),1n]),be0=sc([BigInt(be),1n]),g=sc([BigInt(gamma),1n]);
  let J=cup(b,al0)^cup(be0,a)^cup(g,g),R=J;ok(hmask(J)===0n,"candidate actual Hilbert");
  for(let x of xs){R^=st(x);normPairs.add(x)}
  let swaps=[];
  for(let i=0;i<7;i++)for(let j=i+1;j<7;j++)if(R>>BigInt(i*7+j)&1n){R^=swap(i,j);swaps.push([i,j])}
  ok(R===0n,"exact oriented tensor identity");
  out.push({case:c,alpha:al,beta:be,gamma,xs,swaps});
 }
 // Check the sign composition of the norm-pair primitive as symbolic roots.
 // r denotes sqrt(x), w denotes sqrt(1+sqrt(y)); g(w)=(-1)^s r^a w^((-1)^a), a=chi_y(g).
 let signChecks=0;
 for(let a of [0,1])for(let b of [0,1])for(let s of [0,1])for(let aa of [0,1])for(let bb of [0,1])for(let ss of [0,1]){
  const expR=aa+a*(1-2*aa),expW=(1-2*a)*(1-2*aa),sg=(ss+b*aa+s*(1-2*aa))%2;
  ok(expR===(a^aa)&&expW===1-2*(a^aa)&&((sg%2+2)%2)===(s^ss^(b*aa)),"norm-pair composition");signChecks++;
 }
 return {basis:P.map(String),hilbertRank:rank(H),primitiveKernelRank:rank(relations),relations:fixed,candidates:out,distinctSparsePairs:normPairs.size,signChecks};
}
console.log(JSON.stringify(verifySteinberg(),null,2));

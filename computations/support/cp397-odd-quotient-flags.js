"use strict";
const eq=(a,b)=>{if(String(a)!==String(b))throw Error(`${a} != ${b}`);};
const gcd=(a,b)=>b?gcd(b,a%b):(a<0n?-a:a);
function Q(a,b=1n){let g=gcd(a,b);return[a/g,b/g];}
const mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]);
const add=(a,b)=>Q(a[0]*b[1]+a[1]*b[0],a[1]*b[1]);
const str=a=>a.join("/");
const dot=(a,b)=>a.reduce((z,x,i)=>z+x*b[i],0n);
const U={"0231":1,"1320":-2,"2103":4,"3102":51,"3120":-59,f0:28,f1:-28};
const V={"1320":1,"2031":-2,"3021":-29172,"3210":29176,"0132":1428,"0321":-1428,f0:-17,f1:17};
const tags=[...new Set([...Object.keys(U),...Object.keys(V)])];
const raw=(A,B)=>tags.reduce((z,k)=>z+BigInt((A[k]||0)*(B[k]||0)*(k[0]==="f"?1:[4,4,4,3][Number(k[0])])),0n);
eq([raw(U,U),raw(U,V),raw(V,V)], [19898,-960,5123047750]);
const A=[1n,-2n,4n,-8n],B=[0n,1n,-2n,4n],w=[4n,4n,4n,3n];
const p=[-153n,-18n,21n,-36n];
// g=c+4d, where c=X1+2X0 and d=-7X0+4c on this held plane.
const g=x=>6n*x[0]+17n*x[1];
function least(X,Y){ return add(add(Q(dot(X.map((v,i)=>v*w[i]),Y),5n),Q(289n*g(X)*g(Y),46759n)),Q(dot(X,p)*dot(Y,p),86190n)); }
const GA=least(A,A),GB=least(A,B),GC=least(B,B);
eq([str(GA),str(GB),str(GC)],["4804584757/79022710","-1214797526/39511355","125401469/7902271"]);
const mod=(a,n)=>(a%n+n)%n;
const rat7=([a,b])=>{for(let v=0n;v<7n;v++)if(mod(b*v-a,7n)===0n)return v;throw Error("bad unit");};
eq(rat7(Q(raw(U,V),raw(V,V))),3);
eq(rat7(mul(GB,Q(GC[1],GC[0]))),5);
// Two actual kernel flags on (Z/49)^2. Check the additive cell box, not a split of groups.
const m=49, G=Array.from({length:m*m},(_,i)=>i);
const pt=i=>[Math.floor(i/m),i%m], plus=(i,j)=>{const a=pt(i),b=pt(j);return mod(a[0]+b[0],m)*m+mod(a[1]+b[1],m);};
const c=i=>pt(i)[1],d=i=>4*c(i)-7*pt(i)[0];
const H=[[0],G.filter(i=>c(i)===0),G.filter(i=>c(i)%7===0),G];
const K=[[0],G.filter(i=>d(i)%49===0),G.filter(i=>d(i)%7===0),G];
const P=H.map(a=>K.map(b=>{const t=new Set(b);return a.filter(x=>t.has(x));}));
function sumset(A,B){const sa=new Set(A),sb=new Set(B);
 if(A.every(x=>sb.has(x)))return B;if(B.every(x=>sa.has(x)))return A;
 return [...new Set(A.flatMap(a=>B.map(b=>plus(a,b))))];}
const reps=[];
for(let i=1;i<4;i++)for(let j=1;j<4;j++){
 const L=sumset(P[i-1][j],P[i][j-1]), seen=new Set(), S=[];
 for(const a of P[i][j])if(!seen.has(a)){S.push(a);for(const b of L)seen.add(plus(a,b));}
 eq(S.length*L.length,P[i][j].length); reps.push({i,j,S});}
let box=[{at:0,z:[]}];
for(const {S} of reps)box=box.flatMap(({at,z})=>S.map(x=>({at:plus(at,x),z:[...z,x]})));
eq(new Set(box.map(x=>x.at)).size,m*m);eq(box.length,m*m);
for(let cut=1;cut<3;cut++)for(const kind of ["i","j"]){
 const step=cut===1?49:7, read=kind==="i"?c:d;
 const x2z=new Map(),z2x=new Map();
 for(const x of box){const k=mod(read(x.at),step), tag=x.z.filter((_,t)=>reps[t][kind]>cut).join(",");
  if(x2z.has(k))eq(x2z.get(k),tag);else x2z.set(k,tag);
  if(z2x.has(tag))eq(z2x.get(tag),k);else z2x.set(tag,k);}
 eq(x2z.size,step);eq(z2x.size,step);
}
const joint=new Map();for(const x of G){const k=[c(x),mod(d(x),49)].join(",");joint.set(k,(joint.get(k)||0)+1);}
eq(joint.size,343);for(const q of joint.values())eq(q,7);
eq(str(Q(65n*(56n**2n-49n**2n),2n*49n**2n)),"975/98");
eq(str(Q(8n*(8n-7n),7n)),"8/7");
console.log(JSON.stringify({raw:["19898","-960","5123047750"],least:[str(GA),str(GB),str(GC)],box:box.length,jointClasses:joint.size,heldOutSource:"8/7 vs 0"}));

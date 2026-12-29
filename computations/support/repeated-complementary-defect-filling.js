"use strict";
const eq=(a,b)=>{if(a!==b) throw Error(`${a} != ${b}`);};
const pop=x=>{let k=0;for(;x;x&=x-1)k++;return k;};
const key=x=>x.join(",");
const len=k=>{let v=0;for(;k>1&&k%2===0;k/=2)v++;eq(k,1);return v;};
// Physical tensor in complementary branch coordinates; columns of 2^n O
// are 2^|S| times the Boolean monomials x_S. O' is the direct branch lattice.
function model(n){
 const N=1<<n, all=(1<<N)-1, m=1<<n;
 let xs=[Array(N).fill(0)],seen=new Set(xs.map(key));
 for(let S=0;S<N;S++){
  const g=Array.from({length:N},(_,x)=>(x&S)===S ? (1<<pop(S))%m : 0);
  for(let j=0;j<xs.length;j++){
    const y=g.map((v,k)=>(v+xs[j][k])%m),p=key(y);
    if(!seen.has(p)){seen.add(p);xs.push(y);}
  }
 }
 const t=[],c=[];
 for(let B=0;B<=all;B++){
  const support=xs.filter(x=>x.every((v,k)=>!v||((B>>k)&1)));
  const proj=new Set(xs.map(x=>key(x.filter((_,k)=>(B>>k)&1))));
  t[B]=len(support.length);c[B]=len(proj.size);

  if(t[B]*N>pop(B)*len(xs.length))throw Error("separation bound");
 }
 for(let B=0;B<=all;B++)eq(c[B],t[all]-t[all^B]);
 eq(t[all],n*N/2);
 for(let fixed=0;fixed<N;fixed++)for(let v=0;v<N;v++)if((v&fixed)===v){
  let B=0;for(let x=0;x<N;x++)if((x&fixed)===v)B|=1<<x;
  eq(t[B],pop(B)*(n-pop(fixed))/2);
 }
 let strict=0;
 for(let A=0;A<=all;A++)for(let B=0;B<=all;B++){
  const gap=c[A]+c[B]-c[A|B]-c[A&B];
  if(gap<0)throw Error("projected index not submodular");
  if(gap>0)strict++;
 }
 // All cells have both rows initially only when their physical supports overlap.
 // Add e1+e2, then e2: complete every cell. Each original row uses a
 // single pure branch (at distinct sites when n>=2).
 let A=0,B=0;for(let x=0;x<N;x++){if(x&1)A|=1<<x;if(x&(n===1?1:2))B|=1<<x;}
 const J1=all^(A&B),J2=all^(A|B),D=X=>pop(X)*t[all]/N-t[X];
 const viaProjections=c[all^A]+c[all^B]-c[J1]-c[J2];
 eq(viaProjections,D(A)+D(B)-D(all^J1)-D(all^J2));
 const separated=c[A]+c[all^A]-c[all];
 eq(separated,N/2);
 return {n,cells:N,finiteGroupSize:xs.length,fullLength:t[all],strict,projectionCorrection:viaProjections,separated};
}
const a=[1,2,3].map(model);
eq(a[1].fullLength,4);eq(a[1].finiteGroupSize,16);
// Total raw length four at two sites, but cap-one Smith contribution three.
eq([0,1,1,2].reduce((z,x)=>z+Math.min(x,1),0),3);
console.log(JSON.stringify(a));

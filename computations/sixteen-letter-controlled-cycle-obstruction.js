
"use strict";
const assert=(x,msg)=>{if(!x)throw Error(msg)};
const mod=(a,m)=>(a%m+m)%m;
const key=(r)=>r.join(',');
const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
const combinations=(n,k,j=0)=>k===0?[[]]:Array.from({length:n-j},(_,i)=>i+j).flatMap(i=>combinations(n,k-1,i+1).map(a=>[i,...a]));
const det=(M)=>M.length===0?1n:M[0].reduce((z,x,j)=>z+(j%2?-1n:1n)*x*det(M.slice(1).map(r=>r.filter((_,k)=>j!==k))),0n);
const D=(M,k)=>{let g=0n;for(const I of combinations(M.length,k))for(const J of combinations(M[0].length,k))g=gcd(g,det(I.map(i=>J.map(j=>M[i][j]))));return g};
const plus=[[1n,0n],[0n,1n],[1n,1n]],minus=[[1n,0n],[0n,1n],[-1n,-1n]];
const sum=plus.map((r,j)=>r.concat(minus[j]));
const gram=M=>[0,1].map(i=>[0,1].map(j=>M.reduce((n,r)=>n+r[i]*r[j],0n)));
const eq=(a,b)=>String(a)===String(b);
assert(eq(gram(plus),[[2n,1n],[1n,2n]])&&eq(gram(plus),gram(minus)),"Gram");
assert(eq([0,1,2].map(k=>D(plus,k)),[1n,1n,1n])&&eq([0,1,2].map(k=>D(minus,k)),[1n,1n,1n]),"individual compounds");
assert(eq([0,1,2,3].map(k=>D(sum,k)),[1n,1n,1n,2n]),"joint compounds");
let depths=0,pairs=0,residueWords=0;
for(const m of [2,3,4,5,8,9,16,25,27,32,49,81,125]){
 const P=new Set(),N=new Set(),S=new Set();
 const pairSets=[new Set(),new Set(),new Set(),new Set(),new Set(),new Set()];
 for(let x=0;x<m;x++)for(let y=0;y<m;y++){
   let p=[x,y,mod(x+y,m)],n=[x,y,mod(-x-y,m)];
   P.add(key(p));N.add(key(n));
   for(const [j,[a,b]] of [[0,1],[0,2],[1,2]].entries()){
     pairSets[j].add(key([p[a],p[b]]));pairSets[j+3].add(key([n[a],n[b]]));
   }
 }
 assert(P.size===m*m&&N.size===m*m,"individual size");
 for(let j=0;j<3;j++){assert(pairSets[j].size===m*m&&pairSets[j+3].size===m*m,"literal pair products");pairs++;}
 const g=m%2===0?2:1;
 const overlap=[...P].filter(x=>N.has(x));
 assert(overlap.length===m*g,"intersection");
 assert((overlap.length===P.size)===(m===2),"equal only mod 2");
 // Literal labelled sum range: fix (u,v), vary x'+y' over all residues.
 for(let u=0;u<m;u++)for(let v=0;v<m;v++)for(let t=0;t<m;t++)S.add(u*m*m+v*m+mod(u+v-2*t,m));
 assert(S.size===m*m*m/g,"literal sum");
 assert(P.size*N.size===S.size*overlap.length,"exactness cardinality");
 depths++;residueWords+=m*m;
}
console.log({baseCompoundDivisors:[1,1,1,2],depths,pairs,residueWords,gram:[[2,1],[1,2]]});

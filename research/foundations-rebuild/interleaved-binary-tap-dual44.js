"use strict";
// Standalone audit controls for the exact interleaved binary-tap certificate.
// All geometric comparisons are exact integer/square-root enclosures.
const need=(b,s)=>{if(!b)throw Error(s);};
const same=(a,b)=>String(a)===String(b);
function perms(a){
  if(!a.length)return [[]];
  return a.flatMap((v,k)=>perms(a.filter((_,i)=>i!==k)).map(t=>[v,...t]));
}
function parityControls(){
  const P=perms([0,1,2,3]), counts={};
  for(const a of P)for(const d of P)for(const h of P)
    if(a.every((x,j)=>d.every((y,k)=>(x^y)===h[j^k]))){
      const mask=+!same(a,[0,1,2,3])+2*+!same(d,[0,1,2,3])+4*+!same(h,[0,1,2,3]);
      counts[mask]=(counts[mask]||0)+1;
    }
  need(JSON.stringify(counts)===JSON.stringify({0:1,3:3,5:3,6:3,7:86}),'parity action classification');
  let coefficientTests=0;
  for(const B of [[[1,2],[-1,1]],[[1,1],[0,1]]]){
    const L=[[0,1],[1,0]];
    const W=L.map(r=>L.map(c=>B[r[0]][c[0]]*B[r[1]][c[1]]));
    const expected=B[0][1]===2?[[1,-2],[-2,1]]:[[1,0],[0,1]];
    need(same(W,expected),'actually projected coefficients');
    for(const a of [0,1,2,3])for(const d of [0,1,2,3])for(const h of [0,1,2,3])
    for(const r of [0,1])for(const c of [0,1])for(const i of [0,1,2,3])for(const j of [0,1,2,3]){
      const weight=(a,d,h)=>W[r][c]*+((a^d)===h);
      need(weight(a,d,h)===weight(a^i,d^j,h^i^j),'shared integral coefficient changed');
      coefficientTests++;
    }
  }
  return {counts,coefficientTests};
}
// Positive/negative integer linear combinations of distinct squarefree roots.
const zero=()=>new Map();
function combine(A,B,sgn=1n){
  const C=new Map(A);
  for(const [k,v] of B){const w=(C.get(k)||0n)+sgn*v;if(w)C.set(k,w);else C.delete(k);}
  return C;
}
const roots=new Map();
function addRoot(C,n){
  if(!n)return;
  if(!roots.has(n)){
    let m=n,t=1;
    for(let d=2;d*d<=m;d++)while(m%(d*d)===0){m/=d*d;t*=d;}
    roots.set(n,[m,BigInt(t)]);
  }
  const [m,t]=roots.get(n);C.set(m,(C.get(m)||0n)+t);
}
function isqrt(n){
  if(n<2n)return n;
  let a=1n<<BigInt((n.toString(2).length+1)>>1);
  while(true){const b=(a+n/a)>>1n;if(b>=a)return a;a=b;}
}
const scale=10n**28n, enclosures=new Map();
function cmp(A,B){
  const C=combine(A,B,-1n);if(!C.size)return 0;
  let lo=0n,hi=0n;
  for(const [k,c] of C){
    if(!enclosures.has(k)){
      const n=BigInt(k)*scale*scale,l=isqrt(n);enclosures.set(k,[l,l*l===n?l:l+1n]);
    }
    const [l,h]=enclosures.get(k);
    lo+=c*(c>0n?l:h);hi+=c*(c>0n?h:l);
  }
  need(lo>0n||hi<0n,'unresolved surd comparison');return lo>0n?1:-1;
}
const json=A=>[...A].sort((a,b)=>a[0]-b[0]).map(([k,v])=>[k,String(v)]);
function perimeter(P){
  P=[...new Map(P.map(p=>[String(p),p])).values()].sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
  if(P.length<2)return zero();
  const half=P=>{
    const H=[];
    for(const p of P){
      while(H.length>1){
        const a=H.at(-2),b=H.at(-1),cross=(b[0]-a[0])*(p[1]-b[1])-(b[1]-a[1])*(p[0]-b[0]);
        if(cross>0)break;H.pop();
      }
      H.push(p);
    }
    return H.slice(0,-1);
  };
  const H=[...half(P),...half(P.slice().reverse())], C=zero();
  for(let i=0;i<H.length;i++){
    const [a,b]=H[i],[c,d]=H[(i+1)%H.length];addRoot(C,(a-c)**2+(b-d)**2);
  }
  return C;
}
function replay(x,h,N,horizontal=false){
  const v=horizontal?[1,0]:[1,1],p=[[0,0],[x*N,0],[0,h*N]], cache=new Map();
  function width2(i,j,S){
    if(j<i)[i,j]=[j,i];
    const k=[i,j,S[i],S[j]].join(',');
    if(!cache.has(k)){
      const points=m=>[p[m],[p[m][0]+S[m]*v[0],p[m][1]+S[m]*v[1]]];
      cache.set(k,perimeter([...points(i),...points(j)]));
    }
    return cache.get(k);
  }
  const F=new Map([['0,0,0',zero()]]);
  let states=0,transitions=0;
  for(let a=0;a<=N;a++)for(let b=0;b<=N;b++)for(let c=0;c<=N;c++){
    const S=[a,b,c],f=F.get(String(S));need(f,'unreachable state');states++;
    for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j)
    for(let q=S[i]+1;q<=N;q++){
      const T=[...S];T[i]=q;const key=String(T);
      const g=combine(f,combine(width2(i,j,T),width2(i,j,S),-1n));
      if(!F.has(key)||cmp(g,F.get(key))>0)F.set(key,g);
      transitions++;
    }
  }
  const best=F.get([N,N,N].join(',')), target=zero();
  const m=Math.min(x,h);
  if(horizontal)target.set(1,4n*BigInt(N));
  else{
    addRoot(target,m*m+2*m+2);target.set(1,-BigInt(m));target.set(2,(target.get(2)||0n)+3n);
    for(const k of target.keys())target.set(k,target.get(k)*BigInt(N));
  }
  need(cmp(best,target)===0,'grid max differs from exact analytical optimum');
  // Explicit three-tap certificate. For the horizontal case, interleave
  // D then A and H; the latter always use their common pair.
  const path=horizontal?[[1,0],[0,2],[2,0]]:[[1,0],[2,0],[0,x<=h?2:1]];
  let S=[0,0,0], value=zero();
  for(const [i,j] of path){
    const T=[...S];T[i]=N;
    value=combine(value,combine(width2(i,j,T),width2(i,j,S),-1n));S=T;
  }
  need(cmp(value,target)===0,'direct physical hull certificate failed');
  return {x,h,N,horizontal,states,transitions,maxInUnitsOfOneOver2N:json(best)};
}
function main(){
  return {parity:parityControls(),grids:[
    replay(2,2,3),replay(2,7,5),replay(3,10,7),replay(9,2,7),
    replay(20,20,7),replay(2,7,7,true)
  ]};
}
if(typeof require!=='undefined'&&require.main===module)process.stdout.write(JSON.stringify(main(),null,2)+'\n');

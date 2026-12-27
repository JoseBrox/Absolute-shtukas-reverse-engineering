// Synthetic arithmetic for the native depth-rate proof. Run with Node.js.
// This is not a replay of the held EX geometry or a Lean certificate.
"use strict";
const counters = {
  donorBrackets:0, positiveFineGaps:0, projectedBrackets:0,
  strictProjectedBrackets:0, offsetCounts:0, exactProfileAverages:0,
  fixedHeadTailBounds:0, triadicRoundingBands:0, dyadicEdgeBands:0, parameterCases:0
};
function ok(b, s) { if (!b) throw Error(s); }
let seed=12345678;
const rng=n=>(seed=(1664525*seed+1013904223)>>>0)%n;
const mask=(a,b)=>((1<<b)-1)^((1<<a)-1);
const isSub=(u,v)=>[...u].every(x=>v.has(x));
function span(rows) {
  let s=new Set([0]);
  for (const v of rows) s=new Set([...s,...[...s].map(x=>x^v)]);
  return s;
}
function forced(n) { return new Set([0,4*n/9,5*n/9,n]); }
function sublist(n,q,r,S) {
  return Array.from({length:n+1},(_,i)=>i).filter(i=>S.has(i)||i%q===r);
}

for (const n of [9,27]) for (let rep=0;rep<150;rep++) {
  const D=6, S=forced(n), roster=Array.from({length:n+1},(_,i)=>i);
  const a=roster.map(i=>i===0?0:i===n?2:rng(3)).sort((x,y)=>x-y);
  const b=roster.map(i=>i===0?3:i===n?6:3+rng(4)).sort((x,y)=>x-y);
  const gens=Array.from({length:D},()=>rng(1<<D));
  const ts=roster.map(i=>i===0?6:i===n?1:1+rng(6))
    .sort((x,y)=>y-x).map(k=>span(gens.slice(0,k)));
  function source(u,v) {
    return new Set([...ts[u]].filter(x=>(x&mask(a[v],b[u]))===0));
  }
  const fine=roster.slice(0,-1).map(i=>source(i,i+1));
  function observe(s) {return new Set([...s].map(x=>x&mask(a[0],a[n])));}
  function sums(xs) {
    return [
      span(xs.slice(0,-1).flatMap((u,j)=>[...observe(source(u,xs[j+1]))])),
      span(xs.flatMap(u=>[...observe(source(u,u))]))
    ];
  }
  const [U,Z]=sums(roster);
  if(Z.size<U.size) counters.positiveFineGaps++;
  for(let m=1;m<=n;m*=3) {
    const q=n/m, visits=Array(n+1).fill(0);
    for(let r=0;r<q;r++) {
      const xs=sublist(n,q,r,S);
      ok([...S].every(i=>xs.includes(i)),"all four compulsory indices");
      const [u,z]=sums(xs);
      ok(isSub(z,Z)&&isSub(Z,U)&&isSub(U,u),"same-output bracket");
      if(z.size<Z.size||U.size<u.size)counters.strictProjectedBrackets++;
      for(let j=0;j+1<xs.length;j++) {
        const [l,h]=[xs[j],xs[j+1]];
        ok(h-l<=q,"maximum gap");
        const coarse=source(l,h);
        for(let i=l;i<h;i++) {
          ok(isSub(fine[i],coarse),"literal fine donor inside coarse donor before reading");
          counters.donorBrackets++;
        }
      }
      for(const i of xs) visits[i]++;
      counters.projectedBrackets++;
    }
    ok(visits.every((v,i)=>v===(S.has(i)?q:1)),"offset multiplicities");
    counters.offsetCounts++;
  }
}

// A different finite profile at every address; cap lengths are sums of min(k,e).
for(const n of [9,27,81])for(let s=0;s<9;s++) {
  const S=forced(n), exponents=Array.from({length:n+1},(_,i)=>
    Array.from({length:(3*i+s)%5},(_,j)=>BigInt(1+(11*i+5*j+7*s)%47)));
  function f(i,k) {return exponents[i].reduce((z,e)=>z+(e<k?e:k),0n);}
  for(const H of [4n,6n,8n,16n,32n,64n,98n])for(let h=1n;2n*h<=H;h*=2n) {
    const L=exponents.map((_,i)=>f(i,H)-f(i,H-h));
    let fixed=0n, moving=0n;
    for(let i=0;i<=n;i++) {
      ok(H*L[i]<=h*f(i,100n),"last h increments bounded by their full head charge");
      counters.fixedHeadTailBounds++;
      if(S.has(i))fixed+=L[i];else moving+=L[i];
    }
    for(let m=1;m<=n;m*=3) {
      const q=n/m;
      let total=0n;
      for(let r=0;r<q;r++)
        for(const i of sublist(n,q,r,S))total+=L[i];
      ok(total===BigInt(q)*fixed+moving,"same moving profile at every stride");
      counters.exactProfileAverages++;
    }
  }
}

for(const n of [9n,27n,81n,243n,729n,2187n,6561n,19683n,59049n,177147n])
for(const a of [1n,2n,7n]) for(const h of [1n,2n,3n,7n,17n,45n])
for(const P of [1n,3n,9n]) for(const d of [1n,2n,3n,5n,11n,23n]) {
  let previous=0n;
  for(let H=4n;H<=n*d;H*=2n) {
    if(H<2n*h||4n*a*H<d||H*d<16n*h*P||4n*a*H>n*d)continue;
    let m=1n;
    while(m*d<4n*a*H)m*=3n;
    ok(m<=n&&n%m===0n&&m*d>=4n*a*H&&m*d<12n*a*H,"least triadic divisor");
    ok(4n*a*H<=m*d&&16n*h*P<=H*d,"first two charges each at most d/4");
    const lo=H/4n+1n, hi=H/2n;
    ok(lo>previous&&hi<=H-h+1n&&hi-lo+1n===H/4n,"nonintersecting integer blocks");
    previous=hi;
    if(m===n||m===1n||H===2n*h||H*d===16n*h*P)counters.dyadicEdgeBands++;
    counters.triadicRoundingBands++;
  }
  counters.parameterCases++;
}
console.log(JSON.stringify(counters));

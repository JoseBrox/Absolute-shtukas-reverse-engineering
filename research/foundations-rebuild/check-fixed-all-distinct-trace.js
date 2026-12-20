#!/usr/bin/env node
"use strict";
// Exact finite controls for the fixed all-distinct AP-007.7h trace test.
// No dependencies; all congruences use BigInt. This is not a theorem prover.
function check(ok, where) { if (!ok) throw Error(where); }
const seq = n => Array.from({length:n}, (_,i) => i);
function words(n) {
  return seq(3**n).map(x => seq(n).map(i => Math.floor(x/3**(n-1-i))%3));
}
const key = a => a.reduce((s,x) => 3*s+x,0);
const ad = (x,y,z) => x!==y && y!==z && z!==x;
const tensor = (x,y,z) => x.every((a,i)=>ad(a,y[i],z[i]));
const mod = (x,m) => ((x%m)+m)%m;
const pow3 = e => 3n**BigInt(e);
function matmul(A,B,m=null) {
  return A.map(row => B[0].map((_,k) => {
    const x=row.reduce((s,a,j)=>s+a*B[j][k],0n);
    return m===null ? x : mod(x,m);
  }));
}
function kronEntry(mat,x,y) { return x.reduce((s,a,i)=>s*mat[a][y[i]],1n); }

function collisions() {
  let total=0, max=[];
  for(const n of [1,2,3]) {
    const w=words(n), M=w.length, allowed=[];
    for(const i of seq(M)) for(const j of seq(M)) for(const k of seq(M))
      if(tensor(w[i],w[j],w[k])) allowed.push([i,j,k]);
    check(allowed.length===6**n,"support size");
    const count=new Map(), fixed=new Map();
    for(let i=0;i<allowed.length;i++) for(let j=i+1;j<allowed.length;j++) {
      const x=allowed[i],y=allowed[j];
      for(const m of seq(3)) if(x[m]!==y[m]) {
        // Count both candidate charges and EVERY available mode.
        const f=[...x], g=[...y]; f[m]=y[m]; g[m]=x[m];
        for(const [z,u] of [[f,i],[g,j]]) {
          check(!tensor(...z.map(i=>w[i])),"mixed triple is forbidden");
          const k=z.join(","), km=k+"/"+m;
          if(fixed.has(km)) check(fixed.get(km)===u,"unique unchanged completion");
          else fixed.set(km,u);
          count.set(k,(count.get(k)||0)+1); total++;
        }
      }
    }
    const a=Math.max(...count.values());
    check(a<=3*2**n,"charge fiber cap");
    max.push(a);
  }
  return {candidateCharges:total,maxFiber:max};
}
function signedBoundaries() {
  let tests=0;
  for(const c of [2,3]) for(const n of [1,2,3]) {
    const q=pow3(c*n), m=q**3n, L=q*q-q;
    const one=1n, zero=0n, diag=(a,b)=>[[a,zero],[zero,b]];
    for(const target of [-m-q,-m+q,-q,0n,q,m-q,m+q])
      for(const t0 of [L,L-m]) {
        // Indices u=(0,1,2), v=(1,2,0), f=(1,1,2).
        // Both valid cells have one shared triangle; f gains a second.
        // This is a local signed-lift fixture, not a witness for all 27 cells.
        const t1=target-t0, A=[diag(t0,zero),diag(t0,t1)],
          B=[null,diag(one,one),diag(one,zero)], C=[diag(one,zero),null,diag(one,one)];
        const p=(a,b,c)=>{
          const T=matmul(matmul(A[a],B[b]),C[c]);
          return T[0][0]+T[1][1];
        };
        check(p(0,1,2)===t0&&p(1,2,0)===t0&&mod(t0-q*q,m)===m-q,"allowed endpoints");
        const f=p(1,1,2);
        check(f===target&&mod(f+q,m)<=2n*q,"signed tolerance endpoint");
        if(f>=-q&&f<=q)
          check(t1*t0<0n && (t1<0n?-t1:t1)>=(t0<0n?-t0:t0)-q,"cancellation");
        else check(f>=m-q||f<=-m+q,"wrap");
        tests++;
      }
  }
  return tests;
}
function nilpotent() {
  let single=0, full=0, firstBad=[];
  for(const c of [2,3]) {
    const Q=pow3(2*c), mats=[[[Q,0n],[0n,Q]],[[0n,1n],[0n,0n]],[[0n,0n],[1n,0n]]];
    const tab=seq(3).map(i=>seq(3).map(j=>seq(3).map(k=>{
      const A=matmul(matmul(mats[i],mats[j]),mats[k]);
      const z=A[0][0]+A[1][1];
      check(z===(ad(i,j,k)?Q:i===0&&j===0&&k===0?2n*Q**3n:0n),"one-layer trace");
      single++; return z;
    })));
    for(let n=1;n<=4;n++) {
      const w=words(n), q=pow3(c*n), ring=q**3n;
      for(const x of w) for(const y of w) for(const z of w) {
        const tr=x.reduce((s,a,i)=>s*tab[a][y[i]][z[i]],1n);
        check(mod(tr,ring)===(tensor(x,y,z)?q*q:0n),"full exact nilpotent witness");
        full++;
      }
    }
    const q=pow3(5*c), p=tab[0][0][0]*tab[0][1][2]**4n;
    const r=mod(p,q**3n);
    check(q<r && r<q**3n-q,"n=5, b=1 lies outside both forbidden bands");
    firstBad.push(String(r));
  }
  return {single,full,firstBad};
}
const BM=[[0n,1n,1n],[1n,0n,1n],[1n,1n,0n]];
const CM=[[0n,0n,0n],[0n,0n,1n],[0n,1n,0n]];
const R=[[0n,1n,0n],[1n,0n,1n],[-1n,0n,1n]];
const twoRinv=[[0n,1n,-1n],[2n,0n,0n],[0n,1n,1n]];
const JM=[[1n,0n,0n],[0n,0n,1n],[0n,0n,0n]];
function packing(n) {
  const w=words(n), M=w.length, D=3**(n/2)+1, r=2**n-1, k=Math.ceil(r/D);
  check(1+2*k<=D,"one block capacity");
  const J=seq(D).map(i=>i===0?0:(i<1+2*k&&i%2===0?i-1:-1));
  const pairs=w.flatMap((x,i)=>x.includes(1)||!x.includes(2)?[]:[[key(x.map(a=>a===2?1:a)),i]]);
  const out=[], used=new Set();
  const use=(a,b)=>{ check(out[a]===undefined&&!used.has(b),"injective packing"); out[a]=b; used.add(b); };
  use(0,0);
  const oldPairs=seq(D).flatMap(c=>seq(k).map(j=>[c*D+2*j+1,c*D+2*j+2]));
  check(pairs.length===r&&oldPairs.length>=r,"pair count");
  pairs.forEach(([a,b],i)=>{use(a,oldPairs[i][0]);use(b,oldPairs[i][1]);});
  const bad=new Set([...seq(D).slice(1).map(c=>c*D),...oldPairs.slice(r).map(([a])=>a)]);
  const free=seq(D*D).filter(x=>!used.has(x)&&!bad.has(x));
  for (const i of seq(M)) if(out[i]===undefined) {
    check(free.length>0,"zero capacity");use(i,free.pop());
  }
  check(M===used.size,"selected dimension");
  return {w,M,D,J,out};
}
function exactProbes() {
  let basis=0, cells=0;
  for(const n of [2,4,6,8]) {
    const {w,M,D,J,out}=packing(n);
    const back=new Map(out.map((x,i)=>[x,i]));
    for(const i of seq(M)) {
      const t=out[i], a=t%D, c=Math.floor(t/D), b=J[a];
      const got=b===-1?undefined:back.get(c*D+b);
      const x=w[i], expected=x.includes(1)?undefined:key(x.map(a=>a===2?1:a));
      check(got===expected,"all selected Jordan directions"); basis++;
    }
    if(n>4) continue;
    const BR=matmul(BM,R), I=seq(D), m=seq(M), S=seq(D*D);
    for(const c of [2,3]) {
      const q=pow3(c*n), ring=q**3n;
      const Rinv=twoRinv.map(row=>row.map(a=>mod(a*((ring+1n)/2n),ring)));
      const U=m.map(j=>{
        const row=S.map(()=>0n);
        m.forEach(l=>{row[out[l]]=mod(kronEntry(BR,w[j],w[l]),ring);});
        return row;
      });
      const V=m.map(h=>{
        const row=S.map(()=>0n);
        m.forEach(l=>{row[out[l]]=mod(kronEntry(Rinv,w[l],w[h]),ring);});
        return row;
      });
      // U_j[(l,b)] and V_h[(l,a)] are B_j[b,l] and C_h[l,a].
      // The A matrix transposes the operator from input a to output b.
      for(const [f,T] of [[I,BM],[J,CM]]) for(const j of m) for(const h of m) {
        let v=0n;
        for(const l of I) for(const a of I) if(f[a]>=0)
          v+=U[j][l*D+f[a]]*V[h][l*D+a];
        check(mod(q*q*(v-kronEntry(T,w[j],w[h])),ring)===0n,"raw two-probe congruence");
        cells++;
      }
    }
  }
  return {basis,cells};
}
const f3 = a => ((a%3)+3)%3;
const add = ([a,b],[c,d]) => [f3(a+c),f3(b+d)];
const minus = ([a,b]) => [f3(-a),f3(-b)];
const times = ([a,b],[c,d]) => [f3(a*c),f3(a*d+b*c)];
const inv = ([a,b]) => {check(a!==0,"dual number pivot"); return [a,f3(-b)];};
function detDual(A) {
  let s=[1,0];
  for(let i=0;i<A.length;i++){
    let j=i;
    while(j<A.length&&A[j][i][0]===0)j++;
    check(j<A.length,"B is invertible mod 3");
    if(j!==i){[A[j],A[i]]=[A[i],A[j]];s=minus(s);}
    const p=A[i][i]; s=times(s,p);
    for(let j=i+1;j<A.length;j++) {
      const f=times(A[j][i],inv(p));
      if(f[0]||f[1]) for(let k=i+1;k<A.length;k++) A[j][k]=add(A[j][k],minus(times(f,A[i][k])));
      A[j][i]=[0,0];
    }
  }
  return s;
}
function determinant() {
  const BRJ=matmul(matmul(BM,R),JM);
  check(matmul(CM,R).every((a,i)=>a.every((v,j)=>v===BRJ[i][j])),"B R J = C R");
  const out=[];
  for(const n of [1,2,3,4]){
    const w=words(n), A=w.map(x=>w.map(y=>[Number(kronEntry(BM,x,y)),Number(kronEntry(CM,x,y))]));
    const s=detDual(A), expected=n%2===0?1:2;
    check(s[0]===expected&&s[1]===expected,"nonzero primitive determinant derivative");
    out.push(s);
  }
  return out;
}
const results={collision:collisions(),boundary:signedBoundaries(),nilpotent:nilpotent(),
               twoProbe:exactProbes(),determinants:determinant()};
console.log(JSON.stringify(results,null,2));

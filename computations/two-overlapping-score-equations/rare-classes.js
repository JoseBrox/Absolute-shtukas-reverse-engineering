// Node.js, no dependencies. Rows: inherited c1,c2,u,x,y.
// Source order: (-,-), (0,0), (+,+) in their literal four-axis bases.
// The shared-class site on the smallest fixture is one fixed genuine C axis.
// Only integer coordinates are changed for elimination; no metric is changed.
"use strict";
const A=(ok,what)=>{if(!ok)throw Error(what);};
const e=(n,i)=>Array.from({length:n},(_,j)=>Number(j===i));
const sum=(n,i,j,a)=>e(n,i).map((x,k)=>x+a*Number(k===j));
const tensor=(u,v)=>u.flatMap(a=>v.map(b=>a*b));
const product=(U,V)=>U.flatMap(u=>V.map(v=>tensor(u,v)));

// Exact log_p |coker(C mod p^h)|, for C given by its integer columns.
// Odd (more generally p-unit) pivots split free target coordinates.
// The even/nonunit remainder is p times the next-depth matrix.
function cokerLength(C,n,p,h){
  if(h===0||n===0)return 0;
  const P=BigInt(p), q=P**BigInt(h), mod=x=>(x%q+q)%q;
  let M=Array.from({length:n},(_,i)=>C.map(w=>mod(BigInt(w[i]))));
  let r=0;
  while(r<n&&r<C.length){
    let i=r,j=-1;
    for(;i<n;i++){
      j=M[i].findIndex((a,k)=>k>=r&&a%P!==0n);
      if(j>=0)break;
    }
    if(j<0)break;
    [M[r],M[i]]=[M[i],M[r]];
    for(const row of M)[row[r],row[j]]=[row[j],row[r]];
    const v=M[r][r]; let inv=1n;
    while(v*inv%q!==1n)inv++;
    M[r]=M[r].map(a=>mod(a*inv));
    for(let k=r+1;k<n;k++){
      const a=M[k][r];
      M[k]=M[k].map((x,l)=>mod(x-a*M[r][l]));
    }
    r++;
  }
  const rest=n-r;
  const D=C.slice(r).map((_,j)=>M.slice(r).map(row=>{
    A(row[r+j]%P===0n,"residual divisible by p");return row[r+j]/P;
  }));
  return rest+cokerLength(D,rest,p,h-1);
}

for(const d of [2,14]){
  const U=[
    [e(5,0),e(5,1),e(5,2),e(5,3)],
    [e(5,0),e(5,1),e(5,2),e(5,4)],
    [e(5,0),e(5,1),sum(5,2,4,d),sum(5,3,4,1)]
  ];
  const raw=U.flatMap(W=>product(W,W)), P=[];
  // Actual local pair intersection bases: c1,c2 plus
  // u, u-d*x, u+d*y in pair order. Each is expressed in
  // BOTH original primitive arm bases, not in fresh solutions.
  const inter=[
    [0,1,e(4,2),e(4,2)],
    [0,2,sum(4,2,3,-d),sum(4,2,3,-d)],
    [1,2,sum(4,2,3,d),e(4,2)]
  ];
  for(const [a,b,u,v] of inter){
    const W=[e(4,0),e(4,1),u], Z=[e(4,0),e(4,1),v];
    for(let k=0;k<5;k++)A(U[a].reduce((s,w,j)=>s+u[j]*w[k],0)===
      U[b].reduce((s,w,j)=>s+v[j]*w[k],0),"literal local intersection");
    const XX=product(W,W), YY=product(Z,Z);
    for(let i=0;i<XX.length;i++){
      const c=Array(48).fill(0);
      c.splice(16*a,16,...XX[i]); c.splice(16*b,16,...YY[i].map(x=>-x));
      P.push(c);
    }
  }
  A(raw.length===48&&P.length===27,"literal column counts");
  for(const v of P)
    A(raw[0].every((_,i)=>raw.reduce((s,w,j)=>s+w[i]*v[j],0)===0),
      "signed true pair relation before reduction");
  A(cokerLength(raw,25,3,1)===0,"raw integral rank 25 via unit test");
  A(cokerLength(P,48,3,1)===25,"pair full true kernel rank via unit test");
  for(const p of [2,3,7]){
    const rawCaps=[],pairCaps=[];
    for(const h of [1,2,3]){
      const rawLoss=cokerLength(raw,25,p,h);
      const pairLoss=cokerLength(P,48,p,h)-25*h;
      const v=Number(d%p===0);
      A(rawLoss===v&&pairLoss===5*v,"ordinary finite-depth caps");
      rawCaps.push(rawLoss);pairCaps.push(pairLoss);
    }
    console.log("d="+d+" p="+p+" raw="+rawCaps.join(",")+
      " pair="+pairCaps.join(","));
  }
}

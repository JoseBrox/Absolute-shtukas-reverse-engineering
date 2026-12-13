// Exact low linearization and homotopy tests on CP087-O's monic overlap.
function cotangentChecks(){
 const assert=(x,s)=>{if(!x)throw Error(s||"assertion failed")};
 const add=(a,b)=>a.map((x,i)=>x+b[i]),sc=(a,n)=>a.map(x=>n*x),eq=(a,b)=>a.length===b.length&&a.every((x,i)=>x===b[i]);
 const e=(g,j)=>Array.from({length:g},(_,i)=>+(i===j)),eps=a=>a.reduce((s,x)=>s+x,0),diff=a=>a.map((x,j)=>x-a[(j+a.length-1)%a.length]),N=(g)=>Array(g).fill(1);
 const quotient=(a,g)=>{let o=Array(g).fill(0);a.forEach((v,j)=>o[j%g]+=v);return o};
 const der=a=>a.reduce((s,x,i)=>s+i*x,0);
 const dL=(g,Z,i,a)=>i===1?[g*a[0]+Z*a[1]]:i===2?[-(Z**g)*a[0],g*Z**(g-1)*a[0]]:[];
 function lin(g,Z,i,a){if(i===0)return[der(a)];if(i===1)return[Z*a[g-1],-eps(a)];if(i===2)return[-eps(a)];return[]}
 const stats={chain:0,transition:0,annihilator:0,ext:0};
 for(let g of [1,2,3,4,5,6,8,9,10,12,15,16])for(let Z of [1,2,3]){
  for(let i=1;i<=3;i++)for(let j=0;j<g;j++){
    let a=e(g,j),dk=i%2?sc(diff(a),Z):sc(N(g),Z**(g-1)*eps(a));
    let lhs=lin(g,Z,i-1,dk),rhs=i===3?[0]:dL(g,Z,i,lin(g,Z,i,a));assert(eq(lhs,rhs));stats.chain++;
  }
 }
 for(let [g1,g2] of [[1,2],[1,5],[2,4],[2,6],[3,6],[4,8],[5,10],[5,15]])for(let Z of [1,2]){
  let k=g2/g1,c=k*Z**(g2-g1);
  function lt(i,a){return i===0?a:i===1?[k*a[0],a[1]]:sc(a,c)}
  function s(a){return[-a.reduce((v,x,i)=>v+x*Math.floor(i/g1),0),0]}
  for(let i=0;i<3;i++)for(let j=0;j<g2;j++){
    let a=e(g2,j),q=quotient(a,g1);if(i===2)q=sc(q,c);
    let lhs=add(lin(g1,Z,i,q),sc(lt(i,lin(g2,Z,i,a)),-1));
    let rhs=i===0?dL(g1,Z,1,s(a)):i===1?s(sc(diff(a),Z)):[0];
    assert(eq(lhs,rhs));stats.transition++;
  }
  let f=lin(g1,Z,1,N(g1));assert(eq(f,[Z,-g1]));assert(eq(dL(g1,Z,1,f),[0]));stats.ext++;
 }
 // Use small finite DVR surrogate integers mod 2^R with r=2 to
 // verify general valuation formula including zero divisors.
 function vp2(x,R){if(!x)return R;let a=0;while(x%2===0){x/=2;a++}return Math.min(a,R)}
 for(let G=1;G<=4;G++)for(let Q=0;Q<=4;Q++)for(let v=1;v<=4;v++)for(let g of [2,3,4,5])for(let R=1;R<=Math.min(5,G+Q);R++){
  let M=2**(G+Q),gg=2**G,L=2**Q,Z=2**v,modulus=2**R;
  // M=0 in this quotient. Check all homotopy variables for the multiplication-k phase with source C_M.
  let possible=new Set();
  for(let t=0;t<modulus;t++)if((gg*Z**(g-1)*t)%modulus===0){
   for(let a=0;a<modulus;a++)for(let b=0;b<modulus;b++){
    let k=(gg*a+Z*b)%modulus;if((k*L+Z**g*t)%modulus===0)possible.add(k);
   }
  }
  let h=Math.max(Math.min(G,v,R),Math.max(0,Math.min(R,v*g+Math.max(0,R-G-v*(g-1)))-Q));
  assert(possible.size===2**(R-h)&&[...possible].every(k=>vp2(k,R)>=h));stats.annihilator++;
 }
 let actual=[];
 for(let n=1;n<=4;n++)for(let N=1;N<n;N++){let M=5**n,L=5**N,g=M/L,G=M*(n-N),Q=M*N;
  for(let d of [1,5,2])for(let l of [1,2*M-1]){let v=d*l,h=Math.min(G,v*g-Math.min(Q,v*(g-1))),R=Q,
   H=Math.max(Math.min(G,v,R),Math.max(0,Math.min(R,v*g+Math.max(0,R-G-v*(g-1)))-Q));
   assert(H<=h);actual.push({M,L,g,d,l,v,integralPhaseOrder:5**Math.ceil(h/M),reducedPhaseOrder:5**Math.ceil(H/M),fullPhaseOrder:g,linearizedExtSurvives:G<v});
  }
 }
 return{stats,actual};
}
console.log(JSON.stringify(cotangentChecks(),null,2));

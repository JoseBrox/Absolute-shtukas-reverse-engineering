// Run with Node and the pinned published exceptional-fourth-head-unit.js file.
// Exact raw F3 nondecoupling specimen on the primal E44 [3,5,9,14] block.
function verify(source) {
 const stop=source.indexOf("const R=degreeOneNaturalCompanionQuartets(),atlas=");
 if(stop<0)throw Error("wrong pinned E44 source");
 const code=source.slice(0,stop).replace(" return {frames:base.frames,masks:scalarDonors"," return {ambient:W,R:Q,frames:base.frames,masks:scalarDonors");
 const E=new Function(code+"\nconst R=degreeOneNaturalCompanionQuartets(); return complementaryCoordinatePacket(R,[3,5,9,14]);")();
 const n=44, mod=x=>(x%3+3)%3;
 const A=()=>Array.from({length:n},()=>Array(n).fill(0));
 const N=A();
 const entries=[[19,0,2],[19,2,1],[19,4,2],[19,6,1],[35,20,1],[35,21,2],[35,22,2],[35,23,2],
  [36,12,1],[36,14,2],[36,22,1],[37,0,2],[37,2,1],[37,22,1],[38,4,1],[38,6,2],[38,20,1],
  [38,21,2],[38,23,2],[39,0,2],[39,2,1],[39,22,1]];
 // The explicit list contains 22 nonzero entries.
 for(const [i,j,x] of entries) N[i][j]=x;
 const mm=(A,B)=>A.map(a=>Array.from({length:B[0].length},(_,j)=>mod(a.reduce((s,x,k)=>s+x*B[k][j],0))));
 const add=(A,B)=>A.map((a,i)=>a.map((x,j)=>mod(x+B[i][j])));
 const normalize=A=>A.map(a=>a.map(mod));
 const eq=(A,B)=>JSON.stringify(normalize(A))===JSON.stringify(normalize(B));
 const dot=(x,y)=>mod(x.reduce((s,a,i)=>s+a*y[i],0));
 const [q1,e2,q4]=E.R,Q=add(e2,N);
 if(!eq(mm(e2,N),A())||!eq(mm(N,e2),N)||!eq(mm(q1,N),mm(N,q1))||!eq(mm(q4,N),mm(N,q4))||!eq(mm(Q,Q),Q))
  throw Error("not a legal routed change with fixed companions");
 function rows(l,sign){
  const out=[];let off=0;
  for(const w of E.ambient){for(const x of w[sign][l]){const r=Array(n).fill(0);for(let j=0;j<w.d;j++)r[off+j]=x[j];out.push(r);}
  off+=w.d;}
  return out;
 }
 function failures(N){
  const bad=[];
  for(const l of [1,4,5,8,9,12,13])for(const [i,x] of mm(rows(l,'P'),N).entries())
    for(const [j,z] of rows(l,'Q').entries()){const e=dot(x,z);if(e)bad.push([l,i,j,e]);}
  return bad;
 }
 if(failures(N).length)throw Error("not a legal actual carry");
 const P0=q4.map((a,i)=>a.map((x,j)=>mod(+(i===j)-x)));
 const bad=failures(mm(mm(P0,N),P0));
 if(JSON.stringify(bad)!==JSON.stringify([[5,18,12,1]]))throw Error("wrong oblique-mark test");
 return {entries:entries.length,legal:true,sectorZeroFailures:bad};
}
if(typeof require!=="undefined"&&require.main===module) console.log(verify(require('fs').readFileSync(process.argv[2],'utf8')));
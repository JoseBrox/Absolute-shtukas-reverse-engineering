"use strict";
// Exact finite replay of the original CP397 raw stock and full terminal test.
function exactHeldReplay(){
 const ids=[0,1,2,3],perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,k)=>i!==k)).map(t=>[x,...t])):[[]];
 const tags=perm(ids).map(t=>t.join("")), shape=[[2,1],[2,1],[2,1],[1,1]], pin=new Map(), ax=(s,t,k)=>[s,t,k].join(",");
 for(let i=0;i<4;i++){const j=(i+1)%4; for(let k=0;k<2;k++){pin.set(ax(i,j,k),k<shape[i][0]);pin.set(ax(j,i,k),k<shape[i][1]);}}
 const rows=[], cycle=["01","12","23","03"];
 for(const tag of tags){const s=+tag[0],w=ids.map(t=>t===s?1+tags.filter(x=>+x[0]===s).indexOf(tag):0);
  rows.push({name:tag,source:tag,w,edge:-1});
  for(const t of ids)if(t!==s)for(let k=0;k<2;k++){
   const name=tag+"/"+t+"/"+k, p=pin.get(ax(s,t,k)), v=w.slice();v[t]=7+2*s+k;
   rows.push({name,source:p===undefined?name:p?tag:"",w:v,edge:p?cycle.indexOf([s,t].sort().join("")):-1});
  }
 }
 const assert=(p,s)=>{if(!p)throw Error(s);};
 assert(rows.length===168&&new Set(rows.map(r=>r.w.join(","))).size===168,"address");
 const names=[...tags,...rows.filter(r=>r.source===r.name&&r.name.includes("/")).map(r=>r.name)];
 const gram=names.map(n=>rows.filter(r=>r.source===n).length);
 assert(names.length===72&&gram.filter(x=>x===4).length===18&&gram.filter(x=>x===3).length===6&&gram.filter(x=>x===1).length===48,"Gram");
 assert(rows.filter(r=>!r.source).length===30&&rows.filter(r=>r.source&&r.source!==r.name).length===66,"ties");
 const pins=["0123","1023","2013","3012"], W=[93,110,111,117], z=["0123/2/0","0123/2/1","0132/2/0","0132/2/1"], qs=[-153,-18,21,-36], past=[0,0,0,0], cs=[[184,-184,204,-204,0],[220,-220,220,-220,0],[0,0,0,0,0],[9,-9,0,0,0]];
 const terminal=names.map(n=>{
  const Y=cycle.map((_,j)=>rows.filter(r=>r.source===n&&r.edge===j).length);
  const P=pins.map(d=>+(n===d)), H=[P[0],2*P[1]+P[2],5*P[1]+3*P[3],85*P[1]-Y[1]];
  const We=(W[z.indexOf(n)]||0)-17*(Y[0]+4*Y[3]), Wt=n.includes("/")?0:qs[+n[0]]+(pins.includes(n)?0:cs[+n[0]][past[+n[0]]++]);
  assert((4*Y[0]-2*Y[1]+Y[2]-Y[3])%7===0&&(H[3]+Y[1])%85===0&&(H[2]-2*(H[3]+Y[1]))%3===0,"named output congruences");
  return [...Y,...H,We,Wt];
 });
 const ref=["0321","1320","2130","3210"], coord=(name)=>terminal[names.indexOf(name)];
 const combination=spec=>Array.from({length:10},(_,i)=>spec.reduce((u,[c,n])=>u+BigInt(c)*BigInt(coord(n)[i]),0n));
 const witness=[...ref.map(n=>combination([[1,n]])),...pins.map((n,i)=>combination([[1,n],[-1,ref[i]]])), combination([[-13,z[0]],[11,z[1]]]), combination([[7,"0132"],[-7,"0321"],[-143,"3021"],[143,"3210"]])];
 const e=i=>Array.from({length:10},(_,j)=>BigInt(+(j===i)));
 assert(witness[8].every((x,j)=>x===e(8)[j])&&witness[9].every((x,j)=>x===e(9)[j]),"last holds");
 const det=M=>{const A=M.map(r=>r.slice());let sign=1n,old=1n;
  for(let i=0;i<A.length-1;i++){const k=A.findIndex((r,j)=>j>=i&&r[i]!==0n);if(k<0)return 0n;if(k!==i){[A[k],A[i]]=[A[i],A[k]];sign=-sign;}
   const b=A[i][i];for(let j=i+1;j<A.length;j++)for(let l=i+1;l<A.length;l++){const z=b*A[j][l]-A[j][i]*A[i][l];assert(z%old===0n,"Bareiss");A[j][l]=z/old;}old=b;
  } return sign*A.at(-1).at(-1);
 };
 const d=det(witness);assert(d===1785n||d===-1785n,"terminal index");
 return {addresses:rows.length,pivots:names.length,killed:30,tied:66,gramTrace:gram.reduce((a,b)=>a+b),terminalIndex:String(d<0n?-d:d),terminalSmith:[1,1,1,1,1,1,1,1,1,1785]};
}
console.log(JSON.stringify(exactHeldReplay(), null, 2));

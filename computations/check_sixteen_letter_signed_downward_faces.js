// Node.js exact F2 slice ranks and exhaustive downward-complex inequality.
function simplicialParityTable(){
 const e=i=>1n<<BigInt(i), low=x=>x&(-x), edges=[[0,1],[0,2],[1,2]];
 function sum(...R){const M=new Map();for(let x of R.flat()){while(x){const k=low(x);if(!M.has(k)){M.set(k,x);break;}x^=M.get(k);}}return [...M.values()];}
 function int(B,C){const M=new Map(),res=[];
 for(let b of B){while(b){const k=low(b);if(!M.has(k)){M.set(k,[b,0n]);break;}b^=M.get(k)[0];}}
 for(const v of C){let c=v,t=v;while(c){const k=low(c);if(!M.has(k)){M.set(k,[c,t]);break;}const [a,b]=M.get(k);c^=a;t^=b;}if(!c&&t)res.push(t);}return sum(res);}
 function rankData(A,B,C){
  const AB=int(A,B),AC=int(A,C),BC=int(B,C),abc=int(AB,C).length,ad=int(A,sum(B,C)).length-sum(AB,AC).length;
  return {r:[A.length,B.length,C.length], pair:[AB.length,AC.length,BC.length],tr:abc,su:sum(A,B,C).length,ad};
 }
 let data=[];
 for(let m=1;m<256;m++){
  const ae=Array.from({length:8},(_,i)=>i).filter(i=>m&(1<<i)),n=ae.length;
  if(ae.some(f=>Array.from({length:8},(_,g)=>g).some(g=>(g&f)===g&&!ae.includes(g))))continue;
  const N=(j,z)=>(ae[z]&(1<<j))?ae.indexOf(ae[z]^(1<<j)):-1;
  function P(i,j,k){
   const res=[];
   for(let a=0;a<8;a++)if(!(a&(1<<i))&&!(a&(1<<j))){
    const A=a|(1<<i),B=a|(1<<j),F=A|B;
    for(let z=0;z<n;z++){
     const nz=N(k,z);
     res.push(e(A*n+z)^e(B*n+z)^(nz<0?0n:e(a*n+nz)));
     res.push(e(F*n+z)^(nz<0?0n:e(B*n+nz)));
    }
   }return res;
  }
  data.push({m,n,...rankData(...edges.map(([i,j],k)=>P(i,j,k)))});
 }
 return data;
}
function simplicialPairTables(){
 const e=i=>1n<<BigInt(i), low=x=>x&(-x);
 function sum(...R){const M=new Map();for(let x of R.flat()){while(x){const k=low(x);if(!M.has(k)){M.set(k,x);break;}x^=M.get(k);}}return [...M.values()];}
 function int(B,C){const M=new Map(),res=[];
 for(let b of B){while(b){const k=low(b);if(!M.has(k)){M.set(k,[b,0n]);break;}b^=M.get(k)[0];}}
 for(const v of C){let c=v,t=v;while(c){const k=low(c);if(!M.has(k)){M.set(k,[c,t]);break;}const [a,b]=M.get(k);c^=a;t^=b;}if(!c&&t)res.push(t);}return sum(res);}
 function def(A,B,C){const num=int(A,sum(B,C)),den=sum(int(A,B),int(A,C));return[num,den];}
 function over(D){
   const H=new Map(D.map(v=>[low(v),v])),K=[...H.keys()].sort((a,b)=>a<b?-1:1);
   return x=>{for(const k of K)if(x&k)x^=H.get(k);return x;};
 }
 const tests={own:{E:[[0,1],[2,3]],T:[1,2,3],U:[4,8,12]},mix:{E:[[1,2],[0,1],[0,3],[1,3]],T:[2,4,6],U:[3,9,10]}},out={};
 for(const [key,{E,T,U}] of Object.entries(tests)){
  const lab=Array.from({length:1<<E.length},(_,i)=>i);
  const R={};
  for(let m=1;m<(1<<lab.length);m++){const ls=lab.filter(i=>m&(1<<i)),n=ls.length;
   if(ls.some(f=>lab.some(g=>(g&f)===g&&!ls.includes(g))))continue;
   const N=(k,z)=>ls[z]&(1<<k)?ls.indexOf(ls[z]^(1<<k)):-1;
   function P(i,j,k){
    const res=[];
    for(let a=0;a<16;a++)if(!(a&(1<<i))&&!(a&(1<<j))){
     const A=a|(1<<i),B=a|(1<<j),F=A|B;
     for(let z=0;z<n;z++){
      const nz=N(k,z);
      res.push(e(A*n+z)^e(B*n+z)^(nz<0?0n:e(a*n+nz)));
      res.push(e(F*n+z)^(nz<0?0n:e(B*n+nz)));
     }
    }return res;
   }
   const X=[1,2,4,8],C=new Map(X.concat(E.map(([a,b])=>(1<<a)^(1<<b))).map((a,i)=>[a,i<4?Array.from({length:16*n},(_,j)=>j).filter(j=>Math.floor(j/n)&a).map(e):P(...E[i-4],i-4)]));
   const tt=T.map(a=>C.get(a)),uu=U.map(a=>C.get(a));
   function it(T,U){
    const [num,den]=def(...T),im=over(den),W=U.map(Q=>sum(def(...T.map(L=>int(L,Q)))[0].map(im)));
    const [N,D]=def(...W);return [num.length-den.length,...W.map(w=>w.length),...[[0,1],[0,2],[1,2]].map(([i,j])=>int(W[i],W[j]).length),N.length-D.length];
   }
   R[m]=[ls,it(tt,uu),it(uu,tt)];
  }
  out[key]=R;
 }
 return out;
}
function proveDownsetLinear(){
 // Enumerate all ideals on five variables, then all six-variable ideals by containment of the two sections.
 let ds=[0,1];
 for(let k=0;k<5;k++){const power=1<<k;
  const prev=ds,next=[];for(const x of prev)for(const y of prev)if((y&x)===y)next.push((x|(y<<power))>>>0);ds=next;
 }
 // Need D(5)=7581, but loop as written advances from D(0) once for k=0, through k=4.
 if(ds.length!==7581)throw Error('ideals '+ds.length);
 const pop=x=>{x>>>=0;x=x-((x>>>1)&0x55555555);x=(x&0x33333333)+((x>>>2)&0x33333333);return ((((x+(x>>>4))&0x0F0F0F0F)*0x01010101)>>>24);};
 const supports=[[0,1,3],[0,2,4],[1,2,5],[3,4,5]],opp=[[0,5],[1,4],[2,3]];
 function tester(J){
  const axes=[0,1,2,3,4],other=axes.filter(x=>!J.includes(x));
  const encode=(L,n)=>L.reduce((s,j,k)=>s+(((n>>k)&1)<<j),0);
  const rows=Array.from({length:1<<other.length},(_,u)=>Array.from({length:1<<J.length},(_,v)=>encode(other,u)+encode(J,v)));
  const sg=Array.from({length:1<<J.length},(_,v)=>pop(v)%2?-1:1);
  return x=>rows.map(f=>f.reduce((s,i,j)=>s+sg[j]*((x>>>i)&1),0));
 }
 const TA=supports.filter(L=>!L.includes(5)).map(tester), TB=supports.filter(L=>L.includes(5)).map(L=>tester(L.filter(x=>x!==5)));
 const BA=opp.filter(L=>!L.includes(5)).map(tester), BB=tester([0]);
 const l1=v=>v.reduce((s,x)=>s+Math.abs(x),0);
 const D=ds.map(u=>{
  let r=0;for(let i=0;i<32;i++)if((u>>>i)&1)r+=pop(i);
  return {u,n:pop(u),r, a:TA.reduce((s,f)=>s+l1(f(u)),0),b:BA.reduce((s,f)=>s+l1(f(u)),0), at:TB.flatMap(f=>f(u)), bt:BB(u).reduce((s,z,i)=>s+(z<<i),0)};
 });
 let all=0,min=Infinity,eq=0,save=null,ratio=Infinity;
 for(const x of D)for(const y of D)if(((x.u&y.u)>>>0)===y.u){
  all++;const n=x.n+y.n;if(!n)continue;const r=x.r+y.r+y.n;let a=x.a+y.a;
  for(let i=0;i<16;i++)a+=Math.abs(x.at[i]-y.at[i]);
  const b=x.b+y.b+pop(x.bt^y.bt);
  // Derived candidate: d=6n−2r−3a+3b≥0. At target d=−n.
  const d=6*n-2*r-3*a+3*b;
  if(d<min){min=d;save={x:x.u,y:y.u,n,r,a,b,d};}
  if(d===0)eq++;
  if(d/n<ratio)ratio=d/n;
 }
 return {all,ideals:ds.length,min,eq,ratio,save};
}
const parity=simplicialParityTable();
if(parity.length!==19)throw Error('3-var slice count');
for(const row of parity){
 let chi=0;for(let f=0;f<8;f++)if(row.m&(1<<f))chi+=BoolParity(f)?-1:1;
 if(row.ad!==2*Math.abs(chi))throw Error('triangle parity formula');
}
function BoolParity(f){let s=0;for(;f;f&=f-1)s^=1;return s;}
const tables=simplicialPairTables();
const own=Object.fromEntries(Object.entries(tables.own).map(([m,q])=>[m,q[1].at(-1)]));
if(JSON.stringify(own)!==JSON.stringify({"1":1,"3":0,"5":0,"7":1,"15":0}))throw Error('own pair slice table');
const mixed={};for(const [_ls,a,b] of Object.values(tables.mix)){
 if(a.at(-1)!==b.at(-1))throw Error('mixed orientation');
 const k=a.at(-1);mixed[k]=(mixed[k]??0)+1;
}
const all=proveDownsetLinear();
if(all.all!==7828354||all.ideals!==7581||all.min!==0||all.eq!==13)throw Error('six-variable inequality');
console.log(JSON.stringify({triangleSlices:parity.length,own,mixed,all}));

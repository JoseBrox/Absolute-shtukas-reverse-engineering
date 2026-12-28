"use strict";
const W=[4,4,4,3], r=[[184,-184,204,-204,0],[220,-220,220,-220,0],[0,0,0,0,0],[9,-9,0,0,0]];
const assert=(x,s)=>{if(!x)throw Error(s);};
const mod=(a,m)=>(a%m+m)%m;
function phase(j,bound){
 const results=[];
 for(let k=-Math.floor(Math.sqrt(5*bound/4));k<=Math.floor(Math.sqrt(5*bound/4));k++)
 for(let l=-Math.floor(Math.sqrt(5*bound/68));l<=Math.floor(Math.sqrt(5*bound/68));l++){
  if(4*k*k+68*l*l>5*bound||mod(2*k+l,49)!==0||mod(k+4*l,49)!==7*j)continue;
  const sums=[k,l,-2*l,4*l], target=153*k+204*l;
  if(k!==-j||l!==2*j) assert((4*k*k+68*l*l)*17238+target*target>86190*bound,"depth aggregate certificate");
  function site(i){
   const table=new Map(), vec=Array(5);
   function f(j,s,d,v){
    if(v>bound)return;
    if(j===4){const x=sums[i]-s,w=v+W[i]*x*x;if(w>bound)return;vec[4]=x;
     const c=d+x*r[i][4],old=table.get(c);if(!old||w<old.v)table.set(c,{v:w,vec:vec.slice()});return;}
    const m=Math.floor(Math.sqrt((bound-v)/W[i]));
    for(let z=-m;z<=m;z++){vec[j]=z;f(j+1,s+z,d+z*r[i][j],v+W[i]*z*z);}
   }
   f(0,0,0,0);return table;
  }
  const ts=W.map((_,i)=>site(i));
  for(const [d0,z0] of ts[0])for(const [d1,z1] of ts[1])for(const [d2,z2] of ts[2]){
   const d3=target-d0-d1-d2,z3=ts[3].get(d3);if(!z3)continue;
   const v=z0.v+z1.v+z2.v+z3.v;
   if(v<=bound)results.push({k,l,v,contrast:[d0,d1,d2,d3],vectors:[z0.vec,z1.vec,z2.vec,z3.vec]});
  }
 }
 assert(results.length>0&&Math.min(...results.map(z=>z.v))===bound,`phase ${j} minimum`);
 assert(results.filter(z=>z.v===bound).every(z=>z.k===-j&&z.l===2*j),"winning aggregate phase");
 return {j,minimum:bound,minProfiles:results.filter(x=>x.v===bound)};
}
console.log(JSON.stringify([phase(1,118),phase(2,258),phase(3,528)]));

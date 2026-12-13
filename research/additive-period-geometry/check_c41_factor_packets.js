"use strict";
// AP197/198: exact finite order, cycle norm and contact cap checks, not gauge computation.
function checkPacket(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const mod=(a,m)=>(a%m+m)%m;
 let count=0,edgeChecks=0,normChecks=0,conductorChecks=0,wrapChecks=0,capChecks=0,extremes=[];
 function dijkstra(g,edges){const ds=Array(g).fill(Infinity),used=Array(g).fill(false);ds[0]=0;for(let j=0;j<g;j++){let i=-1;for(let t=0;t<g;t++)if(!used[t]&&(i<0||ds[t]<ds[i]))i=t;ok(i>=0&&Number.isFinite(ds[i]),"reach");used[i]=true;for(let [q,w]of edges){let a=mod(i+q,g);ds[a]=Math.min(ds[a],ds[i]+w)}}return ds}
 function bellman(g,edges){let ds=Array(g).fill(Infinity);ds[0]=0;for(let j=0;j<g-1;j++){let z=ds.slice();for(let i=0;i<g;i++)for(let[q,w]of edges){let k=mod(i+q,g);z[k]=Math.min(z[k],ds[i]+w)}ds=z}return ds}
 for(let n=1;n<=3;n++)for(let N=1;N<=n;N++){
  let M=5**n,L=5**N,g=M/L;
  for(let q of [1,-1,13,-13]){let seen=new Set(),i=0,wrap=0;for(let k=0;k<g;k++){seen.add(i);let z=i+q,t=mod(z,g);wrap+=(z-t)/g;i=t}ok(i===0&&seen.size===g&&wrap===q,"norm permutation");normChecks++}
  for(let d of [1,5,2]){
   let maxDepth=Math.floor(L*(4*N+1)/(4*d)),nc=0,ng=0;
   for(let l=1;l<2*M;l++){
    let h=Math.floor(13*l/(2*M)),a=13*l-2*M*h;
    ok(a>0&&a<2*M&&a%2===l%2,"smoothing parity");
    let edges=[[1,d*l],[-1,d*(2*M-l)],[13,d*a],[-13,d*(2*M-a)]];
    let x=dijkstra(g,edges),z=bellman(g,edges);ok(x.join()===z.join(),"shortest path");count++;
    for(let i=0;i<g;i++)for(let j=0;j<g;j++){ok(x[mod(i+j,g)]<=x[i]+x[j],"algebra");edgeChecks++}
    let max=Math.max(...x);for(let i=0;i<g;i++){ok(Math.max(...Array.from({length:g},(_,j)=>x[mod(i+j,g)]))===max,"conductor");conductorChecks++}
    for(let j=0;j<M;j++){ok(x[j%g]<=d*l*j,"raw inclusion");}
    let loss=L*x.reduce((s,t)=>s+t,0),raw=d*l*M*(M-1)/2;ok(loss<=raw,"colength");
    for(let P of [1,2,3]){let l1=0,l2=0;for(let j=0;j<M;j++){let t=x[j%g];l1+=Math.min(P*M,t);l2+=Math.min(P*M,d*l*j-t)}ok(l1===L*x.reduce((s,t)=>s+Math.min(P*M,t),0),"derived length");ok(l2>=0,"raw replacement length");}
    for(let m=0;m<=Math.floor(maxDepth/(2*M))+1;m++){if(2*M*m+l<=maxDepth)ng++;if(m>=1&&2*M*m-l<=maxDepth)ng++;if(2*M*m+a<=maxDepth)nc++;if(m>=1&&2*M*m-a<=maxDepth)nc++;}
    let l0=l%(2*L),J=(l-l0)/(2*L);
    ok(l===l0+2*L*J,"index");ok(2*(2*l-2*l0)/L===8*J,"section unit wrap");
    ok(g*edges[2][1]===g*d*(13*l-2*M*h),"root depth");
    let v=d*l, first=M*N+v*(M-g),second=M*v;
    ok((Math.min(first,second)>=M*N)===(v>=N),"conormal at precision");
    wrapChecks++;
    if(n===2&&N===1&&l===1)extremes.push({M,L,g,d,l,x,loss,raw});
   }
   ok(ng<=2*maxDepth&&nc<=2*maxDepth,"fixed precision output tail");capChecks++;
  }
 }
 return{count,edgeChecks,normChecks,conductorChecks,wrapChecks,capChecks,extremes};
}
console.log(JSON.stringify(checkPacket(),null,2));

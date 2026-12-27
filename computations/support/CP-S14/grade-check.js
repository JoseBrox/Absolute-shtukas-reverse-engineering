const fs=require('fs'); const path=require('path');
function checkGrade(ex){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const mod=(a,N)=>(a%N+N)%N;
 const gcd=(a,b)=>{while(b){let c=a%b;a=b;b=c}return a};
 const words=(N,m)=>{let W=[[]];for(let i=0;i<m;i++)W=W.flatMap(w=>Array.from({length:N},(_,x)=>[...w,x]));return W};
 const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),key=w=>w.join(",");
 const cnt={universalPairs:0,gradeLabels:0,retainedLabels:0,actualMixedEntries:0},result=[];
 for(let N=2;N<=40;N++)for(let D=0;D<2*N;D++){
  let image=[...new Set(Array.from({length:N},(_,u)=>mod(D*u,N)))];
  for(let d1 of image)for(let d2 of image){
   let u1=Array.from({length:N},(_,u)=>u).find(u=>mod(D*u+d1,N)===0);
   let u2=Array.from({length:N},(_,u)=>u).find(u=>mod(D*u+d2,N)===0);
   let j=(u1+u2)%N,d3=mod(-d1-d2,N);
   assert(u1!==undefined&&u2!==undefined&&mod(-D*j+d3,N)===0,"auxiliary grades");
   assert(u1+u2-j===0||u1+u2-j===N,"unit coefficient");cnt.universalPairs++;
  }
 }
 for(const {N,m,edges} of ex)for(let D of [0,2,4,10,1]){
  let groups=new Map();
  for(let top of words(N,m))for(const e of edges){
   let j=e[2].map(v=>N-1-v),a=mod(D*dot(top,e[0]),N),c=mod(D*dot(top,e[1]),N),d=mod(-D*dot(top,j),N);
   assert(mod(a+c+d,N)===0,"original unit edge grade");
   let k=key([a,c]);if(!groups.has(k))groups.set(k,[]);groups.get(k).push({top,x:e[0],y:e[1],z:j});cnt.gradeLabels++;
  }
  let [g,S]=[...groups].sort((a,b)=>b[1].length-a[1].length)[0], [d1,d2]=g.split(",").map(Number),d3=mod(-d1-d2,N);
  let u1=Array.from({length:N},(_,u)=>u).find(u=>mod(D*u+d1,N)===0),u2=Array.from({length:N},(_,u)=>u).find(u=>mod(D*u+d2,N)===0),u3=(u1+u2)%N;
  assert(S.length*N*N>=N**m*edges.length,"pigeonhole");
  assert(mod(-D*u3+d3,N)===0,"output grade cancellation");
  let all=[new Set(),new Set(),new Set()],perTop=new Map();
  for(let e of S){
   const t=key(e.top);
   assert(mod(D*(dot(e.top,e.x)+u1),N)===0&&mod(D*(dot(e.top,e.y)+u2),N)===0&&mod(-D*(dot(e.top,e.z)+u3),N)===0,"native grade zero");
   all[0].add(t+";"+key(e.x));all[1].add(t+";"+key(e.y));all[2].add(t+";"+key(e.z));
   if(!perTop.has(t))perTop.set(t,[]);perTop.get(t).push(e);cnt.retainedLabels++;
  }
  assert(all.every(a=>a.size===S.length),"diagonal site distinctness");
  for(let L of perTop.values())for(let i=0;i<L.length;i++)for(let j=0;j<L.length;j++)for(let k=0;k<L.length;k++){
   let ok=L[i].x.every((v,l)=>(v+L[j].y[l])%N===L[k].z[l]);
   assert(ok===(i===j&&j===k),"actual native mixed coefficient");
   if(ok)assert(L[i].x.every((v,l)=>v+L[j].y[l]===L[k].z[l]),"no wrap on original positions");
   cnt.actualMixedEntries++;
  }
  result.push({N,m,D,retained:S.length,auxiliary:[u1,u2,u3],scalar:"1 (divide by invariant unit if auxiliary wraps)",topComponents:perTop.size});
 }
 return {method:"exact cyclic grade and monomial coefficient identities; finite matchings from prior checker, no asymptotic inference",counts:cnt,total:Object.values(cnt).reduce((a,b)=>a+b,0),examples:result};
}
const ex=JSON.parse(fs.readFileSync(path.join(__dirname,'output.json'),'utf8')).examples; console.log(JSON.stringify(checkGrade(ex),null,2));

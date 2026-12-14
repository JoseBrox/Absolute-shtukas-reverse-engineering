// Exhaustive invariant-row residual obstruction at 43 for the actual marked G16.
function check43(){
 const mod=a=>a&15,mm=(g,h)=>[g[0]*h[0]+g[1]*h[2],g[0]*h[1]+g[1]*h[3],g[2]*h[0]+g[3]*h[2],g[2]*h[1]+g[3]*h[3]].map(mod);
 const assert=(x,s)=>{if(!x)throw Error(s||"assertion")};
 function mi(g){let det=mod(g[0]*g[3]-g[1]*g[2]),n=1;while(mod(n*det)!==1)n+=2;return[g[3],-g[1],-g[2],g[0]].map(x=>mod(x*n))}
 function rho(g){let [a,b,c,d]=g,D=a*d-b*c;return Array.from({length:5},(_,j)=>{let v=[1];for(let z=0;z<4;z++){let [x,y]=z<4-j?[a,c]:[b,d],w=Array(v.length+1).fill(0);v.forEach((v,k)=>{w[k]+=x*v;w[k+1]+=y*v});v=w.map(mod)}return v.map(x=>mod(D*x))})}
 function act(v,A){return A.map(r=>mod(r[0]*v[0]+r[1]*v[1]+r[2]*v[2]+r[3]*v[3]+r[4]*v[4]))}
 const key=v=>v.reduce((a,x,i)=>a|(x<<(4*i)),0),vec=x=>Array.from({length:5},(_,i)=>(x>>(4*i))&15),res=v=>v.reduce((a,x,i)=>a|((x&1)<<i),0);
 const G=[];for(let a=1;a<16;a+=2)for(let b=0;b<16;b+=2)for(let c=0;c<16;c+=2)for(let d=1;d<16;d+=4){let g=[a,b,c,d];G.push({g,A:rho(g)})}assert(G.length===2048);
 const Jrow=[0,0,0,1,4],JR=[...new Set(G.map(x=>key(act(Jrow,x.A))))].map(vec);
 assert(JR.length===16);let Jsize=G.filter(x=>key(act(Jrow,x.A))===key(Jrow)).length;assert(Jsize===128);
 // Exhaust all fixed vectors at F I^j, no restriction on residual.
 let R=[],e3=new Set(),rMasks=new Set(),checks=0;
 for(let s of [1,3]){
   let B=mm([0,1,1,-1],[1,0,0,s]);
   let [F,I]=[[43,0,0,1],[1,2,0,1]].map(g=>{g=mm(mm(mi(B),g),B);return g[3]%4===1?g:g.map(x=>mod(-x))});
   let pow=[1,0,0,1];
   for(let j=0;j<8;j++){
    let g=mm(F,pow),A=rho(g),fix=A.map((row,k)=>row.map((x,l)=>mod(x-+(k===l)))),counts={};
    for(let i=0;i<1<<20;i++){let v=vec(i);checks++;let ok=true;for(let t of fix){if((t[0]*v[0]+t[1]*v[1]+t[2]*v[2]+t[3]*v[3]+t[4]*v[4])&15){ok=false;break}}if(!ok)continue;let r=res(v);counts[r]=(counts[r]||0)+1;rMasks.add(r);if(r===8)e3.add(i);}
    R.push({s,j,g,counts});pow=mm(pow,I);
   }
   assert(key(pow)===key([1,0,0,1]),"I^8");
 }
 assert([...rMasks].sort((a,b)=>a-b).join(",")==="0,2,8");
 // For each relevant fixed vector of residual e3, find a single conjugate
 // of J containing its full stabilizer, not just pointwise compatible g.
 let Hhist={},nContained=0;
 for(let k of e3){
  let v=vec(k),H=G.filter(x=>key(act(v,x.A))===k);let w=JR.find(w=>H.every(x=>key(act(w,x.A))===key(w)));
  assert(w,"uncovered vector "+v);nContained++;Hhist[H.length]=(Hhist[H.length]||0)+1;
 }
 return {groupOrder:G.length,JorbitSize:JR.length,Jsize,enumerationChecks:checks,localFixedRows:R,residualMasks:[...rMasks].sort((a,b)=>a-b),distinctE3FixedRows:e3.size,contained:nContained,stabilizerOrders:Hhist};
}
console.log(JSON.stringify(check43(),null,2));

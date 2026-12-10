"use strict";
// Independent replay using the twelve literal witnesses from A210, pin 2a815ce5fe19f444e02ca284b6c149ba084ec9bb
const W=[[[0,0,16,0,8,0,16,8,16,4,4,0,8,0,0,0,0,8,0,8,8,0,8,0,0,0,0,0,0,0,0,0,0,0,0,0,8,0,0,8,0,0,0,8,8,1,0,0,0,0,0,0,0,0,1],[0,0,0,0,0,0,0,0,16,0,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,16,16,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]],[[24,0,0,0,8,0,16,8,16,4,4,0,8,0,0,12,0,0,0,8,8,0,8,0,0,4,0,8,0,0,0,0,0,0,0,12,8,8,0,8,12,0,8,8,8,5,0,0,0,0,4,0,0,0,1],[0,0,0,0,0,0,0,0,16,0,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,16,16,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]],[[0,0,16,0,24,0,16,8,16,4,4,0,8,0,0,0,0,0,0,0,8,0,0,0,8,0,0,0,0,0,0,0,0,0,0,0,8,0,0,0,0,0,0,8,0,1,0,0,0,0,0,0,0,0,1],[0,0,0,0,0,0,0,0,16,0,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,16,16,0,0,0,16,0,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,16,16,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0]],[[8,0,0,0,24,0,16,8,16,4,4,0,8,0,0,4,0,8,0,0,8,0,0,0,8,4,0,8,0,0,0,0,0,0,0,4,8,8,0,0,4,0,8,8,0,5,0,0,0,0,4,0,0,0,1],[0,0,0,0,0,0,0,0,16,0,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,16,16,0,0,0,16,0,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,16,16,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]];
function audit(W){
 const assert=(x,msg="assert")=>{if(!x)throw Error(msg)};
 const mod=(a,m)=>(a%m+m)%m;
 const mm=(g,h,m)=>[g[0]*h[0]+g[1]*h[2],g[0]*h[1]+g[1]*h[3],g[2]*h[0]+g[3]*h[2],g[2]*h[1]+g[3]*h[3]].map(v=>mod(v,m));
 const det=(g,m)=>mod(g[0]*g[3]-g[1]*g[2],m);
 const inv=(a,m)=>{a=mod(a,m);let x=1,y=0,b=m;while(b){let q=Math.floor(a/b);[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}assert(a===1);return mod(x,m)};
 const mi=(g,m)=>[g[3],-g[1],-g[2],g[0]].map(x=>mod(x*inv(det(g,m),m),m));
 const pow=(a,n,m)=>{if(n<0)return pow(inv(a,m),-n,m);let r=1;a=mod(a,m);while(n){if(n%2)r=r*a%m;a=a*a%m;n=Math.floor(n/2)}return r};
 const C=(n,k)=>k<0||k>n?0:[1,4,6,4,1][0]&&Array.from({length:k},(_,i)=>(n-i)/(i+1)).reduce((a,b)=>a*b,1);
 function sym(g,m,tw=true){
  const [a,b,c,d]=g;const s=tw?det(g,m):1;
  return Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>{
   let r=0;for(let t=0;t<=4-j;t++){const u=i-t;if(u<0||u>j)continue;r+=C(4-j,t)*C(j,u)*a**(4-j-t)*c**t*b**(j-u)*d**u}
   return mod(s*r,m)
  }));
 }
 const mv=(A,x,m)=>A.map(row=>mod(row.reduce((t,v,j)=>t+v*x[j],0),m));
 const eps=g=>{let [a,b,c,d]=g;return [Number([3,5].includes(det(g,8))),mod(c/2+(a-1)*(1-mod(c/2,2)),4),mod(b/2+(d-1)*(1-mod(b/2,2)),4),0,0,0]};
 const steps=[2,4,4,1,1,1],gens=[[31,0,0,1],[5,0,0,1],[1,0,0,5],[1,2,0,1],[1,0,2,1]],w=W.flat(),flat=(a)=>a.flat();
 const id=g=>g.join(","), all8=[];for(let a=1;a<8;a+=2)for(let b=0;b<8;b+=2)for(let c=0;c<8;c+=2)for(let d=1;d<8;d+=4)all8.push([a,b,c,d]);
 for(let g of all8)for(let h of all8){let a=eps(g),b=eps(h),c=eps(mm(g,h,8));assert(c.every((x,j)=>mod(x-a[j]-det(g,8)*b[j],steps[j])===0))}
 // Separate verification using point addition at the split good prime of AP140.
 const p0=2857, lam=625, A8=[231,2726],B8=[262,2508],i4=896;
 const add=(P,Q)=>{if(P===null)return Q;if(Q===null)return P;let [x,y]=P,[z,v]=Q;if(x===z&&mod(y+v,p0)===0)return null;let m=x===z?mod((3*x*x-2*(1+lam)*x+lam)*inv(2*y,p0),p0):mod((v-y)*inv(z-x,p0),p0);let X=mod(m*m+1+lam-x-z,p0);return [X,mod(m*(x-X)-y,p0)]};
 const sm=(P,n)=>{let Q=null;while(n-- >0)Q=add(Q,P);return Q};
 const f=(P,e)=>mod(((P[0]-e)**2-(e===0?lam:1-lam))*inv(2*P[1],p0),p0);
 assert(JSON.stringify(sm(A8,4))==="[0,0]"&&JSON.stringify(sm(B8,4))==="[1,0]");
 const sa=f(add(A8,sm(B8,2)),0)*inv(f(A8,0),p0)%p0===i4?1:-1;
 const sb=f(add(B8,sm(A8,2)),1)*inv(f(B8,1),p0)%p0===i4?1:-1;
 for(let g of all8){let [a,b,c,d]=g;let u=mod(f(add(sm(A8,a),sm(B8,c)),0)*inv(f(A8,0),p0),p0),v=mod(f(add(sm(A8,b),sm(B8,d)),1)*inv(f(B8,1),p0),p0);assert(pow(u,sa,p0)===pow(i4,eps(g)[1],p0));assert(pow(v,sb,p0)===pow(i4,eps(g)[2],p0))}
 const V=Array.from({length:6},(_,i)=>w.map(x=>x.slice(5*i,5*i+5))),G=Array.from({length:5},(_,i)=>w.map(x=>x.slice(30+5*i,35+5*i)));
 for(let j=0;j<6;j++)for(let v of V[j]){assert(v.every(x=>x*(32/steps[j])%32===0));for(let g of gens)assert(mv(sym(g,32,false),v,32).every((x,i)=>x===v[i]))}
 for(let k=0;k<12;k++)if(k%3)assert(w[k].every(x=>x%16===0));else{assert(V.every(z=>z[k].every(x=>x%2===0)));for(let j=0;j<5;j++)assert(G[j][k].every((v,i)=>v%2=== (i===0?eps(gens[j])[2]%2:i===4?eps(gens[j])[1]%2:0)))}
 function shift(x,k){assert(x.every((v,j)=>mod(v,steps[j])===0));return Array.from({length:5},(_,i)=>mod(x.reduce((a,v,j)=>a+v/steps[j]*V[j][k][i],0),32))}
 const zero=Array.from({length:12},()=>Array(5).fill(0));
 const B=new Map([[id([1,0,0,1]),zero]]),queue=[[1,0,0,1]];let edges=0;
 for(let g of queue){const e=eps(g),s=sym(g,32),old=B.get(id(g));for(let j=0;j<5;j++){let h=gens[j],gh=mm(g,h,32),a=eps(h),b=eps(gh),d=e.map((v,i)=>mod(v+det(g,32)*a[i]-b[i],32)),key=id(gh);let z=old.map((v,k)=>{let u=mv(s,G[j][k],32),t=shift(d,k);return v.map((x,i)=>mod(x+u[i]-t[i],32))});if(!B.has(key)){B.set(key,z);queue.push(gh)}else assert(B.get(key).every((v,k)=>v.every((x,i)=>x===z[k][i])));edges++}}
 assert(queue.length===32768&&edges===163840);
 // Prime-power modular solving independently by valuation-pivot elimination.
 const solve=(A,r,m)=>{let M=A.map((row,i)=>[...row.map(x=>mod(x,m)),mod(r[i],m)]),n=A[0].length,perm=Array.from({length:n},(_,i)=>i),k=0;
 for(;k<n&&k<M.length;k++){let d=m,ii=-1,jj=-1;for(let i=k;i<M.length;i++)for(let j=k;j<n;j++){let a=M[i][j];if(a&& (a&-a)<d){d=a&-a;ii=i;jj=j}}if(ii<0)break;[M[k],M[ii]]=[M[ii],M[k]];for(let row of M)[row[k],row[jj]]=[row[jj],row[k]];[perm[k],perm[jj]]=[perm[jj],perm[k]];let u=inv(M[k][k]/d,m/d);M[k]=M[k].map(a=>mod(a*u,m));for(let i=k+1;i<M.length;i++){let q=M[i][k]/d;assert(Number.isInteger(q));M[i]=M[i].map((v,j)=>mod(v-q*M[k][j],m))}}
 assert(M.slice(k).every(row=>row[n]===0),"nonzero row");let x=Array(n).fill(0);for(let i=k-1;i>=0;i--){let v=mod(M[i][n]-M[i].slice(0,n).reduce((a,b,j)=>a+b*x[j],0),m);assert(v%M[i][i]===0,"nondivisibility");x[i]=v/M[i][i]}let y=x.slice();perm.forEach((v,i)=>y[v]=x[i]);assert(mv(A,y,m).every((v,i)=>v===mod(r[i],m)));return y};
 const rat=[[2,1],[96,215],[119,215],[3,1],[5,1],[7,1]],places={3:[[96,3440],[0,1,1,0]],5:[[215,1536],[0,1,1,-1]],7:[[119,3440],[1,0,0,1]],17:[[119,3440],[1,0,0,1]],43:[[215,1536],[0,1,1,-1]]},rows=[[1,-1190],[-34,1],[1,-714],[-510,1],[25585,1],[-1,1],[1290,25585],[1,-1],[1,1290]];
 function unit([a,b],p){let v=0;while(a%p===0){a/=p;v++}while(b%p===0){b/=p;v--}return [v,a,b]}
 function odd(r,p){let [v,a,b]=unit(r,p),[_,c,d]=unit(places[p][0],p),u=mod(a*inv(b,p)*pow(mod(c*inv(d,p),p),-v,p),p);let g=2;while(new Set(Array.from({length:p-1},(_,i)=>pow(g,i,p))).size!==p-1)g++;return [Array.from({length:p-1},(_,i)=>i).find(i=>pow(g,i,p)===u),v]}
 function dyad(r,g){let [v,a,b]=unit(r,2),u=mod(a*inv(b,128),128),s=u%4===1?0:1,j=Array.from({length:32},(_,i)=>i).find(i=>pow(5,i,128)===mod((-1)**s*u,128));return mod(s*(g[0]-1)/2+v*g[1]+j*g[2],32)}
 function H2(a,b){let [v,x]=unit([a,1],2),[w,y]=unit([b,1],2);return mod((x-1)/2*((y-1)/2)+v*(y*y-1)/8+w*(x*x-1)/8,2)}
 const prod=(arr)=>arr.reduce((s,a)=>s.flatMap(b=>a.map(c=>[...b,c])),[[]]);
 let outputs=[];
 for(let cas=0;cas<4;cas++){
 let signs=cas<2?[1,-1]:[-1,1],sets=[],counts=[];
 for(let p of [2,3,5,7,17,43,0]){
 let B0,gs,ks;if(p===2){let gr=[[-1,0,0],[5,1,0],[1,2,0],[1,0,1]];B0=[0,1,1,0];gs=gr.map(([g,a,b])=>[g,2*(a+21*b),0,1]);ks=gr.map(g=>rat.map(x=>dyad(x,g)))}else if(p===0){B0=[1,0,0,1];gs=[[-1,0,0,1]];ks=[Array(6).fill(0)]}else{B0=places[p][1];gs=[[p,0,0,1],[1,2,0,1]];ks=[0,1].map(j=>rat.map(x=>odd(x,p)[j]))}
 let vals=new Set(),seen=new Set(),count=0;
 for(let f of [0,1]){
 let b=mm(B0,f?[1,0,0,3]:[1,0,0,1],64),gg=gs.map(g=>mm(mm(mi(b,64),g,64),b,64)).map(g=>g[3]%4===3?g.map(x=>mod(-x,64)):g);
 let e=gg.map(eps),chi=gg.map(g=>det(g,64)),A=gg.flatMap(g=>sym(g,64).map((row,i)=>row.map((x,j)=>x-Number(i===j))));
 for(let r=1;r<32;r+=2){
 let K=ks.map(row=>row.map((x,i)=>r*x*(i===1?signs[0]:i===2?signs[1]:1)));
 let opts=steps.map((s,i)=>Array.from({length:s},(_,j)=>j).filter(o=>K.every((row,k)=>mod(row[i]+(chi[k]-1)*o-e[k][i],s)===0)));
 for(let o of prod(opts)){
 let kk=K.map((row,k)=>row.map((x,i)=>mod(x+(chi[k]-1)*o[i],32))),key=JSON.stringify([gg,kk]);if(seen.has(key))continue;seen.add(key);
 if(p===5&&(o[1]%2||o[2]%2!==cas%2))continue;count++;
 let mask=0;for(let j=0;j<3;j++){
 let n=3*cas+j,z=gg.flatMap((g,k)=>{let g32=g.map(x=>x%32),t=shift(kk[k].map((x,i)=>mod(x-eps(g32)[i],32)),n);return B.get(id(g32))[n].map((x,i)=>2*mod(x+t[i],32))});
 let x=solve(A,z,32),def=mv(A,x,64).map((v,i)=>mod(z[i]-v,64));assert(def.every(a=>a%32===0));let q=def.map(a=>a/32);
 if(p===2)assert(q.slice(10,15).every(a=>a===0));
 if(j)assert(z.every(a=>a%32===0)&&x.every(a=>a===0));
 for(let k=0;k<9;k++){let val=0;for(let l=0;l<2;l++){let i=1+2*l,c=rows[k][l];if(p===0)val+=Number(c<0)*q[i];else if(p===2)val+=H2(c,-1)*q[i]+H2(c,2)*q[5+i]+H2(c,5)*q[15+i];else{let [F,I]=odd([c,1],p);val+=I*q[i]+(F+Number(p%4===3)*I)*q[5+i]}}mask|=(val%2)<<(9*j+k)}
 }
 vals.add(mask)
 }}}
 counts.push(count);sets.push(vals);
 }
 let S=new Set([0]);for(let v of sets.slice().sort((a,b)=>a.size-b.size)){S=new Set([...S].flatMap(a=>[...v].map(b=>a^b)))}
 let ans=[...S].filter(a=>a<16);assert(ans.length===1&&ans[0]===3,"wrong mask "+ans);outputs.push({cas,counts,sizes:sets.map(x=>x.size),mask:ans[0]})
 }
 return {quarticEdges:128*128,actualE8Frames:128,vertices:queue.length,edges,outputs};
}
console.log(JSON.stringify(audit(W),null,2));

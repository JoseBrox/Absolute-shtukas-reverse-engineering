"use strict";
// AP173: replay of A210 numeric witness arrays (pinned 1ef51766cc79dfb790588313a9d36aaabe83b3aa),
// scalar Brauer correction and low affine quotient. A210 actual cochain/field inputs retained.
const W=[[[0,0,16,0,8,0,16,8,16,4,4,0,8,0,0,0,0,8,0,8,8,0,8,0,0,0,0,0,0,0,0,0,0,0,0,0,8,0,0,8,0,0,0,8,8,1,0,0,0,0,0,0,0,0,1],[0,0,0,0,0,0,0,0,16,0,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,16,16,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]],[[24,0,0,0,8,0,16,8,16,4,4,0,8,0,0,12,0,0,0,8,8,0,8,0,0,4,0,8,0,0,0,0,0,0,0,12,8,8,0,8,12,0,8,8,8,5,0,0,0,0,4,0,0,0,1],[0,0,0,0,0,0,0,0,16,0,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,16,16,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]],[[0,0,16,0,24,0,16,8,16,4,4,0,8,0,0,0,0,0,0,0,8,0,0,0,8,0,0,0,0,0,0,0,0,0,0,0,8,0,0,0,0,0,0,8,0,1,0,0,0,0,0,0,0,0,1],[0,0,0,0,0,0,0,0,16,0,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,16,16,0,0,0,16,0,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,16,16,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0]],[[8,0,0,0,24,0,16,8,16,4,4,0,8,0,0,4,0,8,0,0,8,0,0,0,8,4,0,8,0,0,0,0,0,0,0,4,8,8,0,0,4,0,8,8,0,5,0,0,0,0,4,0,0,0,1],[0,0,0,0,0,0,0,0,16,0,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,16,16,0,0,0,16,0,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,16,16,0,0,0,16,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]];
function checkSmallScalar(W) {
 const mod=(a,m)=>(a%m+m)%m,ok=(a,m)=>{if(!a)throw Error(m||"check")};
 function inv(a,m){a=mod(a,m);for(let b=1;b<m;b++)if(a*b%m===1)return b;throw Error("inverse")}
 const mul=(g,h,m)=>[g[0]*h[0]+g[1]*h[2],g[0]*h[1]+g[1]*h[3],g[2]*h[0]+g[3]*h[2],g[2]*h[1]+g[3]*h[3]].map(x=>mod(x,m));
 const det=(g,m)=>mod(g[0]*g[3]-g[1]*g[2],m),iv=(g,m)=>[g[3],-g[1],-g[2],g[0]].map(x=>mod(x*inv(det(g,m),m),m));
 const bin=(a,b)=>{if(b<0||b>a)return 0;let r=1;for(let i=1;i<=b;i++)r=r*(a-i+1)/i;return r};
 function sym(g,m){let [a,b,c,d]=g;return Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>mod(det(g,m)*Array.from({length:5},(_,s)=>s).filter(s=>s>=Math.max(0,i-j)&&s<=Math.min(i,4-j)).reduce((z,s)=>z+bin(4-j,s)*bin(j,i-s)*a**(4-j-s)*c**s*b**(j-i+s)*d**(i-s),0),m)))}
 const eps=g=>{let [a,b,c,d]=g,q=det(g,8);return [+(q===3||q===5),mod(c/2+2*((a-1)/2)*(1-(c/2%2)),4),mod(b/2+2*((d-1)/2)*(1-(b/2%2)),4),0,0,0]};
 const STEP=[2,4,4,1,1,1],GS=[[31,0,0,1],[5,0,0,1],[1,0,0,5],[1,2,0,1],[1,0,2,1]];
 const V=Array.from({length:55},(_,i)=>W.flat().map(w=>w[i])),AV=Array.from({length:6},(_,i)=>V.slice(5*i,5*i+5)),BV=Array.from({length:5},(_,i)=>V.slice(30+5*i,35+5*i));
 const Z=()=>Array.from({length:5},()=>Array(12).fill(0));
 function trans(k){let K=k.map(x=>mod(x,32));ok(K.every((x,i)=>x%STEP[i]===0));return Z().map((row,i)=>row.map((_,j)=>mod(K.reduce((s,x,t)=>s+x/STEP[t]*AV[t][i][j],0),32)))}
 const key=g=>g.join(","), B=new Map([[key([1,0,0,1]),Z()]]), queue=[[1,0,0,1]];let edges=0;
 for(let q=0;q<queue.length;q++){let g=queue[q],v=B.get(key(g)),rho=sym(g,32),e=eps(g),d=det(g,32);for(let i=0;i<5;i++){
  let h=GS[i],gh=mul(g,h,32),c=trans(e.map((x,j)=>x+d*eps(h)[j]-eps(gh)[j])),w=v.map((r,j)=>r.map((x,k)=>mod(x+rho[j].reduce((z,y,t)=>z+y*BV[i][t][k],0)-c[j][k],32))),kk=key(gh);
  if(!B.has(kk)){B.set(kk,w);queue.push(gh)}else ok(w.every((r,j)=>r.every((x,k)=>x===B.get(kk)[j][k])),"non-tree edge");
  edges++;
 }}
 ok(B.size===32768&&edges===163840,"BFS");
 const P=[ [2,1],[96,215],[119,215],[3,1],[5,1],[7,1] ];
 const places={3:[[96,3440],[0,1,1,0]],5:[[215,1536],[0,1,1,-1]],7:[[119,3440],[1,0,0,1]],17:[[119,3440],[1,0,0,1]],43:[[215,1536],[0,1,1,-1]]};
 const NORM=[[1,-1190],[-34,1],[1,-714],[-510,1]],TORS=[[25585,1],[-1,1],[1290,25585],[1,-1],[1,1290]],CS=NORM.concat(TORS);
 function ratvp(x,p){let [a,b]=x,v=0;ok(a&&b);while(a%p===0){a/=p;v++}while(b%p===0){b/=p;v--}return[v,[a,b]]}
 const mr=(x,m)=>mod(x[0]*inv(x[1],m),m);
 function pow(a,n,m){if(n<0){a=inv(a,m);n=-n}let b=1;for(a=mod(a,m);n;n=Math.floor(n/2),a=a*a%m)if(n%2)b=b*a%m;return b}
 const logs={};for(let p of [3,5,7,17,43]){let a=2;while(new Set(Array.from({length:p-1},(_,i)=>pow(a,i,p))).size<p-1)a++;let map={};for(let i=0;i<p-1;i++)map[pow(a,i,p)]=i;logs[p]=map}
 function kodd(x,p){let [v,u]=ratvp(x,p),t=ratvp(places[p][0],p)[1];return[logs[p][mod(mr(u,p)*pow(mr(t,p),-v,p),p)],v]}
 function k2(x,g){let [v,u]=ratvp(x,2),a=mr(u,128),s=+(a%4===3),j=0;while(pow(5,j,128)!==mod((-1)**s*a,128)&&j<32)j++;ok(j<32);return mod(s*(g[0]-1)/2+v*g[1]+j*g[2],32)}
 function local(p){if(p===0)return[[1,0,0,1],[[-1,0,0,1]],[Array(6).fill(0)]];
 if(p===2){let g=[[-1,0,0],[5,1,0],[1,2,0],[1,0,1]];return[[0,1,1,0],g.map(([a,b,c])=>[a,2*(b+21*c),0,1]),g.map(x=>P.map(u=>k2(u,x)))]}
 const k=P.map(x=>kodd(x,p));return [places[p][1],[[p,0,0,1],[1,2,0,1]],[k.map(x=>x[0]),k.map(x=>x[1])]]}
 function variants(p,sg){let [B0,gs,ks]=local(p),seen=new Set(),out=[];
 for(let frame of [0,1]){let F=mul(B0,frame?[1,0,0,3]:[1,0,0,1],64),G=gs.map(g=>mul(mul(iv(F,64),g,64),F,64)).map(g=>g.map(x=>mod(g[3]%4===3?-x:x,64))),e=G.map(eps),ch=G.map(g=>det(g,64));
 for(let r=1;r<32;r+=2){let K=ks.map(row=>row.map((x,j)=>r*x*sg[j])),O=STEP.map((s,j)=>Array.from({length:s},(_,o)=>o).filter(o=>K.every((row,i)=>mod(row[j]+(ch[i]-1)*o-e[i][j],s)===0)));
 if(O.some(x=>!x.length))continue;
 function it(i,os){if(i<6){for(let o of O[i])it(i+1,os.concat(o));return}
 let k=K.map((row,i)=>row.map((x,j)=>mod(x+(ch[i]-1)*os[j],32))),id=JSON.stringify([G,k]);if(!seen.has(id)){seen.add(id);out.push({G,k,frame,r,os})}}
 it(0,[]);
 }}
 return out}
 function solve(A,b,m){let n=A[0].length,R=A.length,P=Array.from({length:n},(_,i)=>i);A=A.map(r=>r.map(x=>mod(x,m)));b=b.map(r=>r.map(x=>mod(x,m)));let cols=b[0].length,t=0;
 for(;t<Math.min(n,R);t++){let d=m,I=-1,J=-1;for(let i=t;i<R;i++)for(let j=t;j<n;j++){let v=A[i][j],z=v&-v;if(z&&z<d){d=z;I=i;J=j}}
 if(I<0)break;[A[t],A[I]]=[A[I],A[t]];[b[t],b[I]]=[b[I],b[t]];for(let r of A)[r[t],r[J]]=[r[J],r[t]];[P[t],P[J]]=[P[J],P[t]];
 let u=inv(A[t][t]/d,m/d);A[t]=A[t].map(x=>mod(x*u,m));b[t]=b[t].map(x=>mod(x*u,m));ok(A[t][t]===d);
 for(let i=t+1;i<R;i++){ok(A[i][t]%d===0);let q=A[i][t]/d;if(q){A[i]=A[i].map((x,j)=>mod(x-q*A[t][j],m));b[i]=b[i].map((x,j)=>mod(x-q*b[t][j],m))}}
 }
 ok(b.slice(t).every(r=>r.every(x=>x===0)),"zero row");
 let x=Array.from({length:n},()=>Array(cols).fill(0));
 for(let i=t-1;i>=0;i--)for(let j=0;j<cols;j++){let v=mod(b[i][j]-A[i].reduce((z,y,k)=>z+y*x[k][j],0),m);ok(v%A[i][i]===0,"primitive");x[i][j]=v/A[i][i]}
 let y=x.map(r=>r.slice());for(let i=0;i<n;i++)y[P[i]]=x[i];return y
 }
 function h2(a,b){let [v,x]=ratvp([a,1],2),[w,y]=ratvp([b,1],2);x=mr(x,8);y=mr(y,8);return mod((x-1)/2*(y-1)/2+v*(y*y-1)/8+w*(x*x-1)/8,2)}
 function cupmat(p){let n=p===2?4:p===0?1:2;return CS.map(c=>{let a=Array.from({length:n},()=>Array(5).fill(0));for(let i=0;i<2;i++){let j=1+2*i;
 if(p===2)for(let [t,b] of [[0,-1],[1,2],[3,5]])a[t][j]=h2(c[i],b);
 else if(p===0)a[0][j]=+(c[i]<0);
 else{let [f,v]=kodd([c[i],1],p);a[0][j]=mod(v,2);a[1][j]=mod(f+(p%4===3?1:0)*v,2)}}
 return a.flat()})}
 let rows=0;for(let a of [1,3])for(let b of [0,2])for(let c of [0,2])for(let d of [1,3]){
 let x=sym([a,b,c,d],4)[3];ok(x.join()==="0,0,0,1,0","odd coordinate action");rows++}
 function bits(p,v,cas){let {G,k}=v,sel=3*cas,A=G.flatMap(g=>sym(g,64).map((r,i)=>r.map((x,j)=>mod(x-+(i===j),64))));
 let z=G.flatMap((g,i)=>{g=g.map(x=>x%32);let b=B.get(key(g)),t=trans(k[i].map((x,j)=>x-eps(g)[j]));return b.map((r,j)=>r.slice(sel,sel+3).map((x,l)=>2*mod(x+t[j][sel+l],32)))});
 let x=solve(A,z,32),Q=z.map((r,i)=>r.map((v,j)=>{let q=mod(v-A[i].reduce((s,a,k)=>s+a*x[k][j],0),64);ok(q%32===0);return q/32}));
 ok(z.every(r=>r.slice(1).every(x=>x%32===0))&&x.every(r=>r.slice(1).every(x=>x===0)));
 if(p===2)ok(Q.slice(10,15).every(r=>r.every(x=>x===0)));
 let a=cupmat(p),mask=0;for(let j=0;j<3;j++)for(let i=0;i<a.length;i++)mask|=mod(a[i].reduce((s,v,t)=>s+v*Q[t][j],0),2)<<(9*j+i);
 let E3=p===2||p===0?Q[3][0]:p%4===3?Q[8][0]:0;
 return [mask,E3]
 }
 const ps=[2,3,5,7,17,43,0],localOut=[],corrections=[1,3,43,129,-7,-21,-301,-903];
 function hilMinus1(a,p){if(p===2)return h2(-1,a);if(!p)return +(a<0);return p%4===3?mod(ratvp([a,1],p)[0],2):0}
 const masks=corrections.map(a=>ps.reduce((s,p,i)=>s+(hilMinus1(a,p)<<i),0));
 for(let cas=0;cas<4;cas++){
 let sg=[1,...(cas<2?[1,-1]:[-1,1]),1,1,1],sets=[],counts=[];
 for(let [i,p] of ps.entries()){
 let a=variants(p,sg).filter(v=>p!==5||(!(v.os[1]%2)&&v.os[2]%2===cas%2));
 let s=new Set(a.map(v=>{let [b,e]=bits(p,v,cas);return BigInt(b)|(BigInt(e)<<BigInt(27+i))}));sets.push(s);counts.push(a.length);
 }
 let half=(ss)=>{let s=new Set([0n]);for(let t of ss){let n=new Set();for(let x of s)for(let y of t)n.add(x^y);s=n}return s};
 const left=half(sets.slice(0,3)),right=half(sets.slice(3)),by=new Map();
 for(let x of right){let k=x&((1n<<27n)-1n);if(!by.has(k))by.set(k,[]);by.get(k).push(x)}
 let ans=new Set(),n=0;
 for(let x of left){let k=(x&((1n<<27n)-1n))^3n;for(let y of by.get(k)||[]){let s=Number((x^y)>>27n);let par=s.toString(2).split("1").length-1;if(!(par%2))ans.add(s);n++}}
 ok(ans.size===masks.length&&masks.every(x=>ans.has(x)),"global E3 reciprocity");
 localOut.push({cas,counts,outcomeSizes:sets.map(x=>x.size),pairCount:n,allowed:[...ans].sort((a,b)=>a-b)});
 }
 // Small affine coefficient quotient. P is scaled by S, N absolute moduli R.
 const R=[2,16,16,64,8],S=[1,8,8,8,1],r=R.map((x,i)=>x/S[i]),q=r.slice();q[3]/=2;
 function act(g){return sym(g,64).map((row,i)=>row.map((x,j)=>{ok(x*S[j]%S[i]===0,"P stability");let v=x*S[j]/S[i];ok(v*r[j]%r[i]===0&&v*q[j]%q[i]===0,"N/N' stability");return mod(v,r[i])}))}
 const matkey=A=>A.flat().join(","),ms=new Set(),sections=queue.filter(g=>g.every(x=>x<16)),M=new Map();
 for(let g of sections){let A=act(g);M.set(key(g),A);ms.add(matkey(A))}
 ok(sections.length===2048);
 let nact=0;
 for(let a=1;a<64;a+=2)for(let b=0;b<64;b+=2)for(let c=0;c<64;c+=2)for(let d=1;d<64;d+=4){
 let g=[a,b,c,d],A=act(g);ok(matkey(A)===matkey(M.get(key(g.map(x=>x%16)))),"act mod16");
 ok(A[3][3]%2===1&&A.every((row,i)=>i===3||row[3]*4%r[i]===0),"central kernel");
 ok(A[2][4]%2===g[1]/2%2,"chi_mu readout");nact++}
 let cases=[];
 for(let cas=0;cas<4;cas++){
 let ix=cas*3,getB=g=>B.get(key(g)).map((row,i)=>{ok(row[ix]%S[i]===0);return mod(row[ix]/S[i],q[i])});
 for(let g of queue)ok(key(getB(g))===key(getB(g.map(x=>x%16))),"beta mod16");
 let kmods=AV.map((v,t)=>{for(let m=STEP[t];m<=32;m*=2)if(v.every((row,i)=>row[ix]*(m/STEP[t])% (S[i]*q[i])===0))return m;throw Error("kmods")});
 ok(kmods.every((m,i)=>m<=[2,8,8,2,2,2][i]),"translation precision");
 let counts=[];
 for(let corr of corrections){
  let im=new Set(),imWithChi=new Set(),corrMask={3:1,43:2,129:3,1:0};
  let ca=0,cc=Math.abs(corr);if(corr<0){ca|=4;cc/=7}ca|=corrMask[cc];
  for(let g of sections){let A=M.get(key(g)),mk=matkey(A),eb=eps(g),b=getB(g),chi=+(g[1]%4===2);
   for(let l=0;l<2;l++)for(let u=0;u<2;u++)for(let k3=0;k3<2;k3++)for(let k5=0;k5<2;k5++)for(let k7=0;k7<2;k7++){
    let t=[0,4*l,4*u,k3,k5,k7],v=trans(t).map((row,i)=>{ok(row[ix]%S[i]===0);return mod(row[ix]/S[i],q[i])});
    let x=b.map((y,i)=>mod(y+v[i],q[i]));
    let ch3=k3,ch43=mod(eb[1]+eb[0]+k3+k5,2),chm7=mod((det(g,4)-1)/2+k7,2);
    let z=mod((ca&1?ch3:0)+(ca&2?ch43:0)+(ca&4?chm7:0),2);
    x[3]=mod(x[3]+2*z,4);
    im.add(mk+";"+key(x));imWithChi.add(mk+";"+key(x)+";"+chi);
   }
  }
  ok(im.size===2048&&imWithChi.size===2048,"affine count");counts.push({corr,affine:im.size,withChi:imWithChi.size})
 }
 cases.push({cas,kmods,counts})
 }
 return{edges,rows,placeOrder:ps,corrections,masks,localOut,actionImage:ms.size,nact,cases};
}
console.log(JSON.stringify(checkSmallScalar(W),null,2));

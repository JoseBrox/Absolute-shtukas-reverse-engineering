"use strict";
// AP189: order-four projected action and ambient affine image. A210 case3 input.
function checkOrderFour(){
 const S=[1,8,8,8,1],r=[4,4,4,16,16],q=[4,4,4,4,16],STEP=[2,4,4,1,1,1];
 const W=[8,0,0,0,24,0,16,8,16,4,4,0,8,0,0,4,0,8,0,0,8,0,0,0,8,4,0,8,0,0,0,0,0,0,0,4,8,8,0,0,4,0,8,8,0,5,0,0,0,0,4,0,0,0,1];
 const mod=(a,m)=>(a%m+m)%m,ok=(x,s)=>{if(!x)throw Error(s||"check")},det=(g,m)=>mod(g[0]*g[3]-g[1]*g[2],m),key=x=>x.flat().join(",");
 function bin(a,b){if(b<0||b>a)return 0;let r=1;for(let i=1;i<=b;i++)r=r*(a-i+1)/i;return r}
 function sym(g,m){let [a,b,c,d]=g;return Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>mod((a*d-b*c)*Array.from({length:5},(_,s)=>s).filter(s=>s>=Math.max(0,i-j)&&s<=Math.min(i,4-j)).reduce((x,s)=>x+bin(4-j,s)*bin(j,i-s)*a**(4-j-s)*c**s*b**(j-i+s)*d**(i-s),0),m)))}
 function act(g){return sym(g,128).map((row,i)=>row.map((x,j)=>{ok(x*S[j]%S[i]===0,"P stability");let v=x*S[j]/S[i];ok(v*r[j]%r[i]===0&&v*q[j]%q[i]===0,"N stability");return mod(v,r[i])}))}
 let I=act([1,0,0,1]);for(let g of [[33,0,0,1],[1,32,0,1],[1,0,32,1],[1,0,0,33]])ok(key(act(g))===key(I),"factor mod32");
 let A=new Set(),ker=[],m=0;
 for(let a=1;a<32;a+=2)for(let b=0;b<32;b+=2)for(let c=0;c<32;c+=2)for(let d=1;d<32;d+=4){
  let g=[a,b,c,d],v=act(g);A.add(key(v));m++;if(key(v)===key(I))ker.push(g);
  ok(v[3][3]%4===1&&v.every((row,i)=>i===3||row[3]*4%r[i]===0),"central kernel");
  ok(sym(g,8)[3].join()===[0,4*(c/2%2),4*(c/2%2),1,0].join(),"row mod8");
 }
 ok(A.size===1024&&ker.length===32);
 const eps=g=>{let [a,b,c,d]=g,z=det(g,8);return [+(z===3||z===5),mod(c/2+2*((a-1)/2)*(1-(c/2%2)),4),mod(b/2+2*((d-1)/2)*(1-(b/2%2)),4),0,0,0]};
 const GS=[[31,0,0,1],[5,0,0,1],[1,0,0,5],[1,2,0,1],[1,0,2,1]];
 const AV=Array.from({length:6},(_,i)=>W.slice(5*i,5*i+5)),BV=Array.from({length:5},(_,i)=>W.slice(30+5*i,35+5*i));
 const Z=()=>Array(5).fill(0);
 function trans(k){let K=k.map(x=>mod(x,32));ok(K.every((x,i)=>x%STEP[i]===0));return Z().map((_,i)=>mod(K.reduce((s,x,t)=>s+x/STEP[t]*AV[t][i],0),32))}
 function mul(g,h){return[g[0]*h[0]+g[1]*h[2],g[0]*h[1]+g[1]*h[3],g[2]*h[0]+g[3]*h[2],g[2]*h[1]+g[3]*h[3]].map(x=>mod(x,32))}
 let B=new Map([[key([1,0,0,1]),Z()]]),queue=[[1,0,0,1]],edges=0;
 for(let j=0;j<queue.length;j++){let g=queue[j],v=B.get(key(g)),rho=sym(g,32),e=eps(g),d=det(g,32);
  for(let i=0;i<5;i++){let h=GS[i],gh=mul(g,h),c=trans(e.map((x,j)=>x+d*eps(h)[j]-eps(gh)[j])),w=v.map((x,j)=>mod(x+rho[j].reduce((z,y,t)=>z+y*BV[i][t],0)-c[j],32)),kk=key(gh);
  if(!B.has(kk)){B.set(kk,w);queue.push(gh)}else ok(key(w)===key(B.get(kk)),"section consistency");edges++;
 }}
 ok(B.size===32768&&edges===163840);
 const project=v=>v.map((x,i)=>{ok(x%S[i]===0);return mod(x/S[i],q[i])});
 for(const v of B.values())project(v);for(const v of AV)project(v);
 const add=(a,b)=>a.map((x,i)=>mod(x+b[i],q[i]));
 const chars=(g,k)=>[Math.floor((det(g,4)-1)/2)%2,k[3]%2,k[4]%2,k[5]%2,(k[0]+k[1]+k[3]+k[4])%2];
 const val=(g,k,v,mask)=>{let b=project(v),s=chars(g,k).reduce((a,c,i)=>a+(mask>>i&1)*c,0)%2;b[3]=mod(b[3]+2*s,4);return b};
 let stats=[];
 for(let mask=0;mask<32;mask++){
  let tgens=AV.map((v,i)=>{let k=Array(6).fill(0);k[i]=STEP[i];return val([1,0,0,1],k,v,mask)});
  let tr=new Map([[key(Z()),Z()]]),tq=[Z()];for(let j=0;j<tq.length;j++)for(let v of tgens){let x=add(tq[j],v),k=key(x);if(!tr.has(k)){tr.set(k,x);tq.push(x)}}
  let K=new Set();for(let g of ker){let x=val(g,eps(g),B.get(key(g)),mask);for(let t of tq)K.add(key(add(x,t)))}
  ok(K.size===([0,1,22,23].includes(mask)?32:64),"kernel count");
  stats.push({mask,translation:tq.length,kernel:K.size,affine:A.size*K.size,extension:4*A.size*K.size});
 }return {actionImage:A.size,kernel:ker.length,edges,stats};
}
console.log(JSON.stringify(checkOrderFour(),null,2));

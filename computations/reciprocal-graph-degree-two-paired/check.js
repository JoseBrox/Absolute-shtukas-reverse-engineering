
function k5ExactModels(bases,dual=false){
 const H=[1,2,4,8],L=Array.from({length:15},(_,j)=>j+1),Vs=[0,...H],p=(A)=>A.flatMap((x,j)=>A.slice(j+1).map(y=>[x,y]));
 const Edge=new Map(p(Vs).map(([a,b])=>[a^b,H.map(v=>+(v===b)-+(v===a))]));
 const I=H.map((_,j)=>H.map((_,i)=>+(i===j))),I6=p([0,1,2,3]).map((_,j)=>p([0,1,2,3]).map((_,i)=>+(i===j)));
 const ex=(x,y)=>p([0,1,2,3]).map(([a,b])=>x[a]*y[b]-x[b]*y[a]),dotZ=(x,y)=>x.reduce((s,v,j)=>s+v*y[j],0);
 const m=(g,l)=>g.reduce((z,x,j)=>z^((l&(1<<j))?x:0),0), f=l=>[13,14,15].includes(l);
 const dot=(x,y)=>{let r=0;for(let z=x&y;z;z&=z-1)r^=1;return r;};
 function unit(A,d){
  const B=A.map(a=>[...a]);let h=0;
  for(let j=0;j<d;j++){
   let k=h;while(k<B.length&&Math.abs(B[k][j])!==1)k++;
   if(k===B.length){if(B.slice(h).some(v=>v[j]))throw Error('nonunit basis pivot');continue;}
   [B[h],B[k]]=[B[k],B[h]];if(B[h][j]===-1)B[h]=B[h].map(x=>-x);
   for(let z=0;z<B.length;z++)if(z!==h&&B[z][j]){const n=B[z][j];B[z]=B[z].map((x,k)=>x-n*B[h][k]);}
   h++;
  }
  return B.slice(0,h);
 }
 function charts(g){
  const E=[];
  for(const i of [1,2]){
   const x=m(g,i),u=Edge.get(x);
   if(!u){E.push(f(x)?I:I.map(w=>w.map(()=>0)));continue;}
   const q=L.find(k=>L.every(l=>dot(k,m(g,l))===+(!!(l&i)))),v=H.map(x=>dot(q,x)),z=dotZ(v,u);
   if(Math.abs(z)!==1)throw Error('K normal not unit');
   E.push(v.map(x=>u.map(t=>t*z*x)));
  }
  const ap=(x,M)=>H.map((_,j)=>x.reduce((y,v,i)=>y+v*M[i][j],0));
  const A=[],WS=[];
  for(let w=0;w<4;w++){
   const C=I.map(u=>E.reduce((v,X,j)=>w&(1<<j)?ap(v,X):v.map((x,k)=>x-ap(v,X)[k]),u));
   for(const u of unit(C,4)){A.push(u);WS.push(w);}
  }
  const inv0=unit(I.map((row,j)=>A.map(v=>v[j]).concat(row)),4).map(v=>v.slice(4));
  const coords=u=>inv0.map(w=>dotZ(w,u)),anCoords=u=>A.map(w=>dotZ(w,u));
  const word=p(WS).map(([a,b])=>a|b),Ac={},An={};
  for(const l of L){
   const x=m(g,l),u=Edge.get(x);
   if(!u){Ac[l]=f(x)?I6:[];An[l]=f(x)?[]:I6;continue;}
   Ac[l]=unit(I.map(v=>ex(coords(u),v)),6);
   const k=u.findIndex(v=>Math.abs(v)===1);
   const dis=I.filter((_,j)=>j!==k).map(w=>w.map((x,j)=>j===k?-dotZ(u,w)/u[k]:x)).map(anCoords);
   An[l]=unit(p(dis).map(([a,b])=>ex(a,b)),6);
   if(Ac[l].length!==3||An[l].length!==3||Ac[l].some(v=>An[l].some(w=>dotZ(v,w))))throw Error('bad wedge annihilator');
  }
  return dual?{g,WS:word.map(w=>3^w),Ac:An,An:Ac}:{g,WS:word,Ac,An};
 }
 const heads=[1,2,3].flatMap(a=>[1,2,3].filter(b=>b!==a).map(b=>[a,b,4,8]));
 return bases.flatMap(g=>heads.map(h=>charts(h.map(l=>m(g,l)))));
}

function verifyK5Mixed(G,marks){
 const n=G.length*6, L=Array.from({length:15},(_,j)=>j+1),WS=G.flatMap(w=>w.WS),I=WS.map((_,j)=>WS.map((_,k)=>+(j===k)));
 const dual=marks.dual;
 let E=marks.corrections.map((c,r)=>{
  const h=r+1,M=I.map((v,j)=>v.map(x=>WS[j]&h?x:0));
  for(const [a,b,x]of c){const s=dual?b:a,t=dual?a:b,v=dual?-x:x;
   if(s===t||(!dual&&(!(WS[t]&h)||(WS[s]&h)||(WS[s]&WS[t])!==WS[s]))||
        (dual&&(!(WS[t]&h)||(WS[s]&h)||(WS[s]&WS[t])!==WS[s])))throw Error('not strict word raising');
   M[s][t]+=v;}
  return M;
 });
 const apply=(v,Q)=>WS.map((_,j)=>v.reduce((z,x,k)=>z+x*Q[k][j],0));
 const equal=(a,b)=>a.every((x,j)=>x===b[j]),zero=v=>v.every(x=>x===0),dot=(a,b)=>a.reduce((z,x,j)=>z+x*b[j],0);
 for(const a of I){
  const u=apply(a,E[0]),v=apply(a,E[1]);
  if(!equal(apply(u,E[0]),u)||!equal(apply(v,E[1]),v)||!equal(apply(u,E[1]),apply(v,E[0])))throw Error('not simultaneous retractions');
  for(const h of [1,2]){
   const w=h===1?u:v;
   if(w.some((x,j)=>x&&!(WS[j]&h))||a.some((x,j)=>x&&(WS[j]&h))&&!equal(a,w))throw Error('image not actual X');
  }
 }
 function det0(W){
  const A=W.map(x=>x.map(BigInt)),n=A.length;let s=1n,d=1n;
  for(let k=0;k<n-1;k++){
   let t=k;while(t<n&&!A[t][k])t++;if(t===n)return 0n;
   if(t!==k){[A[t],A[k]]=[A[k],A[t]];s=-s;}
   const q=A[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
    const B=q*A[i][j]-A[i][k]*A[k][j];if(B%d)throw Error('division inexact');A[i][j]=B/d;
   }
   for(let i=k+1;i<n;i++)A[i][k]=0n;d=q;
  }
  return s*A[n-1][n-1];
 }
 const results=[];
 for(const h of [1,2]){
  let count=0,checks=0;
  for(let l=1;l<16;l++)if(!(l&h))for(const [a,W] of G.entries())for(const w of W.Ac[l]){
   const a0=WS.map((_,j)=>w[j-6*a]??0),x=apply(a0,E[h-1]);count++;
   for(const [b,V]of G.entries())for(const v of V.An[l]){checks++;if(dot(x.slice(6*b,6*b+6),v))throw Error('actual carried mark '+[h,l,a,b]);}
  }
  const C=WS.flatMap((w,j)=>w&h?[j]:[]),P=G.flatMap((W,a)=>W.Ac[3].map(w=>WS.map((_,j)=>w[j-6*a]??0)));
  const M=P.map(v=>{const x=apply(v,E[h-1]);return C.map(j=>x[j]);});
  if(M.length!==36||C.length!==36)throw Error('wrong full partner dimension');
  const d=det0(M);if(d!==1n&&d!==-1n)throw Error('nonunit FULL partner '+d);
  results.push({head:h,carriedGenerators:count,annihilatorChecks:checks,partnerEntries:M.length,det:String(d)});
 }
 return {n,dual,results};
}
function tilePair(reps){
 const V=[1,2,4,8],L=Array.from({length:15},(_,j)=>j+1),vs=[0,...V], F=[13,14,15];
 const perm=A=>A.length?A.flatMap((x,i)=>perm(A.filter(y=>y!==x)).map(l=>[x,...l])):[[]];
 const m=(g,l)=>g.reduce((z,x,j)=>z^((l&(1<<j))?x:0),0),comp=(g,a)=>a.map(v=>m(g,v));
 const left=perm(vs).map(p=>p.slice(1).map(x=>x^p[0])).filter(h=>F.every(l=>F.includes(m(h,l))));
 const head=perm([1,2,3]).map(a=>[a[0],a[1],4,8]),tail=perm([4,8,12]).map(a=>[1,2,a[0],a[1]]);
 if(left.length!==12||head.length!==6||tail.length!==6)throw Error('wrong group sizes');
 const classes=g=>new Set(left.flatMap(s=>head.map(h=>comp(s,comp(g,h)).join(','))));
 const combine=reps.map(g=>tail.map(t=>classes(comp(g,t))));
 const tags=combine.map(C=>C.map(w=>[...w].sort()[0]));
 for(const [j,T] of tags.entries()){
  const counts=new Map();for(const t of T)counts.set(t,(counts.get(t)??0)+1);
  if(counts.size!==3||[...counts.values()].some(t=>t!==2)||combine[j].some(w=>w.size!==72)||new Set(combine[j].flatMap(w=>[...w])).size!==216)throw Error('wrong actual orbit size');
 }
 if(new Set(combine.flatMap(w=>w.flatMap(x=>[...x]))).size!==432)throw Error('overlapping positive slots');
 const tiles=tail.flatMap((a,i)=>tail.flatMap((b,j)=>tail.flatMap((c,k)=>i<j&&j<k&&tags.every(t=>new Set([t[i],t[j],t[k]]).size===3)?[[a,b,c]]:[])));
 if(!tiles.length)throw Error('no tail matching');
 return {left:left.length,head:head.length,tiles:tiles[0],possibleMatchings:tiles.length};
}

const cert={"geometry":[[4,11,3,9],[4,11,3,5]],"corrections":[[[0,30,1],[1,32,1],[3,34,1],[0,68,-1],[0,70,1],[1,68,-1],[1,71,1],[3,70,-1],[3,71,1],[12,25,1],[12,27,-1],[13,25,1],[15,27,1],[15,24,1],[12,67,1],[12,69,-1],[15,69,1],[13,66,1],[13,69,1],[36,24,1],[37,68,-1],[37,71,1],[39,70,-1],[39,71,1],[48,24,1],[49,24,1],[51,24,1],[48,60,-1],[48,61,1],[48,63,-1],[50,62,-1],[50,65,1],[52,64,-1],[52,65,1],[49,61,1],[51,60,-1],[51,61,1],[53,62,1],[49,66,1],[49,69,1],[51,69,1],[16,28,1],[12,26,-1],[12,28,1],[13,26,-1],[15,28,-1],[16,26,-1],[17,26,-1],[14,29,-1],[16,29,-1],[17,29,-1],[18,8,-1],[18,10,1],[19,8,-1],[19,11,1],[20,8,-1],[21,10,-1],[21,11,1],[22,10,-1],[23,11,-1],[50,26,-2],[52,28,-2],[49,26,1],[51,28,1],[53,26,1],[53,28,1],[53,29,1],[49,44,-1],[49,47,1],[51,46,-1],[51,47,1],[53,44,-1],[53,46,-1],[53,47,1],[54,8,1],[54,10,-1],[55,8,1],[56,8,1],[56,11,-1],[57,10,1],[58,10,1],[58,11,-1],[59,11,-1],[54,26,-2],[54,28,2],[55,26,-2],[56,26,-2],[57,28,-2],[58,28,-2],[54,44,1],[54,46,-1],[55,44,1],[55,47,-1],[56,44,1],[57,46,1],[57,47,-1],[58,46,1],[59,47,1]],[[0,7,1],[0,9,-1],[1,7,1],[3,9,1],[0,50,1],[0,52,-1],[1,50,1],[3,52,1],[0,55,1],[0,57,-1],[1,55,1],[0,56,-1],[0,58,1],[1,56,-1],[1,59,1],[3,58,-1],[3,59,1],[3,54,-1],[3,55,1],[12,6,1],[12,18,1],[13,20,1],[15,22,1],[37,6,1],[37,7,1],[39,9,1],[39,6,1],[36,42,-1],[36,43,1],[36,45,-1],[38,44,-1],[38,47,1],[40,46,-1],[40,47,1],[37,43,1],[39,45,1],[41,47,1],[36,54,1],[36,55,-1],[36,57,1],[37,55,1],[39,57,1],[37,56,-1],[37,59,1],[39,58,-1],[39,59,1],[48,6,1],[49,56,-1],[49,59,1],[51,58,-1],[51,59,1],[4,8,-1],[5,8,-1],[2,10,-1],[5,10,-1],[2,11,1],[4,11,1],[5,11,1],[30,8,-1],[30,10,1],[31,8,-1],[32,8,-1],[33,10,-1],[34,10,-1],[30,26,-1],[30,28,1],[31,26,-1],[31,29,1],[32,26,-1],[33,28,-1],[33,29,1],[34,28,-1],[35,29,-1],[30,62,-1],[30,64,1],[31,62,-1],[32,62,-1],[32,65,1],[33,64,-1],[34,64,-1],[34,65,1],[35,65,1],[38,8,-1],[40,10,-1],[37,8,1],[39,10,1],[41,8,-1],[41,10,-1],[37,26,-1],[39,28,-1],[41,26,-1],[41,28,-1],[41,29,1],[66,8,-1],[66,10,1],[67,8,-1],[68,8,-1],[69,10,-1],[70,10,-1],[66,26,1],[66,28,-1],[67,26,1],[68,26,1],[68,29,-1],[69,28,1],[70,28,1],[70,29,-1],[71,29,-1]]]};
const result={primal:verifyK5Mixed(k5ExactModels(cert.geometry),{dual:false,corrections:cert.corrections}),dual:verifyK5Mixed(k5ExactModels(cert.geometry,true),{dual:true,corrections:cert.corrections}),tiling:tilePair(cert.geometry)};
console.log(JSON.stringify(result));
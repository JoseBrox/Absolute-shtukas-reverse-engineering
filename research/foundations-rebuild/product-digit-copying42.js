"use strict";
// Finite group, common-factor and coefficient-budget controls for PRODUCT42.
function need(a,m){if(!a)throw Error(m);}
function permutations(a){return a.length?a.flatMap(x=>permutations(a.filter(y=>y!==x)).map(v=>[x,...v])):[[]];}
function sym(n){
 const W=permutations(Array.from({length:n},(_,i)=>i)), I=new Map(W.map((p,j)=>[p.join(','),j]));
 const mult=(a,b)=>I.get(W[b].map(k=>W[a][k]).join(',')), G=Array.from({length:W.length},(_,i)=>i);
 const inv=a=>G.find(b=>mult(a,b)===0);
 return {W,G,mult,inv,key:p=>I.get(p.join(','))};
}
function cosets(H,G,mult){
 const s=new Map;
 for(const g of G){
   const code=H.map(h=>mult(g,h)).sort((a,b)=>a-b).join(',');
   if(!s.has(code))s.set(code,g);
 }
 return [...s.values()];
}
function versions(G,sub,mult){
 const reps=cosets(sub,G,mult), tab=new Map;
 for(const t of reps)for(const h of sub){
  const z=mult(t,h);need(!tab.has(z),'duplicate factorization');tab.set(z,[t,h]);
 }
 need(tab.size===G.length,'incomplete factorization');
 return tab;
}
function directCriterion(G,H,T,mult,inv){
 const normalFailure=T.flatMap(t=>H.flatMap(h=>H.includes(mult(mult(inv(t),h),t))?[]:[[t,h,mult(mult(inv(t),h),t)]]))[0];
 if(normalFailure)return {case:'active quotient fails',witness:normalFailure};
 const L=[0],S=new Set(L);
 for(let i=0;i<L.length;i++)for(const t of T){const r=mult(L[i],t);if(!S.has(r)){S.add(r);L.push(r);}}
 const h=H.find(i=>i&&S.has(i));
 if(h!==undefined)return {case:'triviality of passive fiber fails',witness:h};
 const commutator=T.flatMap(t=>H.flatMap(h=>mult(t,h)!==mult(h,t)?[[t,h,mult(t,h),mult(h,t)]]:[]))[0];
 return commutator?{case:'passive multiplication depends on active factor',witness:commutator}:{case:'direct passive factor',complement:L.length,passive:H.length};
}
function algebra42(){
 const g=sym(3), s4=sym(4), trans=g.key([1,0,2]), cycle=g.key([1,2,0]),
    N=[0,cycle,g.inv(cycle)], youngH=[0,s4.key([0,1,3,2])],
    young=directCriterion(s4.G,youngH,cosets(youngH,s4.G,s4.mult),s4.mult,s4.inv),
    semi=directCriterion(g.G,N,cosets(N,g.G,g.mult),g.mult,g.inv);
 need(young.case==='active quotient fails'&&semi.case==='passive multiplication depends on active factor','unexpected permutation control');
 const G=Array.from({length:36},(_,j)=>j), m=(x,y)=>6*g.mult(x/6|0,y/6|0)+g.mult(x%6,y%6),
    inv=x=>6*g.inv(x/6|0)+g.inv(x%6), H=g.G, T=g.G.map(a=>a*6), direct=directCriterion(G,H,T,m,inv);
 need(direct.case==='direct passive factor','direct product rejected');
 // Two genuinely different active chains on the same nonabelian active S3.
 const prefix=[[0,trans],N].map(L=>{const step1=versions(g.G,L,g.mult);return {steps:[g.G.length/L.length,L.length,H.length],step1};});
 let directLoops=0;
 for(const f of prefix)for(const a of G)for(const u of g.G)for(const h of H){
  const [z1,z2]=f.step1.get(u), v=m(a,m(m(6*z1,6*z2),h));
  need((v/6|0)===g.mult(a/6|0,u)&&v%6===g.mult(a%6,h),'failure to split noncommutative passive group');
  directLoops++;
 }
 // Keep actual mixed coefficients on the complete fixed row and column types.
 const C=[[1,1],[1,-1]], ids=[[0,1],[1,0]], pt=ids.map(l=>ids.map(i=>C[l[0]][i[0]]*C[l[1]][i[1]]));
 const code=[[0,trans],N].map(S=>versions(g.G,S,g.mult)), clouds=new Set, hubUnion=new Map;
 let assignments=0, symmetries=0;
 for(const i of [0,1])for(const a of g.G)for(const b of g.G)for(const z of g.G)for(const w of g.G){
   const v=[g.mult(a,z),g.mult(b,w)], dig=[code[ids[i][0]].get(z),code[ids[i][1]].get(w)];
   const input=[i,a,b,...dig.flat()].join(',');
   need(!clouds.has(input),'duplicate cloud assignment');clouds.add(input);
   if(!hubUnion.has(v.join(',')))hubUnion.set(v.join(','),new Set);
   hubUnion.get(v.join(',')).add(pt.map(r=>r[i]).join(','));
   for(const l of [0,1]){
    need(pt[l][i]===pt[1-l][1-i],'slot permutation fails shared coefficient');
    assignments++;
    for(const s of g.G){
     // Left multiplication is applied only at the two relevant full labels.
     need(g.mult(s,v[0])===g.mult(g.mult(s,a),z),'digit moved under left translation');
     symmetries++;
    }
   }
 }
 need(pt[0][0]*pt[1][1]===pt[0][1]*pt[1][0]&&pt[0][0]&&hubUnion.size===36,'wrong hub rank');
 need(clouds.size===2592&&assignments===5184,'bad physical multiplicity');
 const M0=[[1,1],[1,2]], ct=ids.map(l=>ids.map(i=>M0[l[0]][i[0]]*M0[l[1]][i[1]]));
 need(ct[0][0]*ct[1][1]-ct[0][1]*ct[1][0]===3,'wrong nonfactorable count coefficient');
 const full={countCoefficient:ct,exactHubRank:2*hubUnion.size,squaredFrobenius:6**4*ct.flat().reduce((s,c)=>s+c*c,0)};
 return {young,semi,direct,directSteps:prefix.map(x=>x.steps),directLoops,walsh:{countCoefficient:pt,exactHubRank:hubUnion.size,cloudColumns:clouds.size,squaredFrobenius:assignments,leftTranslations:symmetries},full};
}
function angles42(){
 const n=1<<18, K=[[0,0],[1,.3],[.33,1.3],[-.8,.4]], S=[[0,0],[1.8,0],[0,2.1]];
 const supp=(T,u)=>Math.max(...T.map(v=>v[0]*u[0]+v[1]*u[1]));
 let newK=0,old=0,copy=0,oldGather=0,copyGather=0;
 for(let j=0;j<n;j++){
   const t=(j+.5)*2*Math.PI/n,u=[Math.cos(t),Math.sin(t)], m=K.map(v=>v[0]*u[0]+v[1]*u[1]),
    ll=Math.min(...m),hh=Math.max(...m),w=hh-ll,p=S.map(v=>v[0]*u[0]+v[1]*u[1]).sort((a,b)=>a-b);
   newK+=w;old+=p[2]-p[0];copy+=(p[2]+hh)-(p[0]+ll)+w;
   oldGather+=p[2]+p[1];copyGather+=p[2]+p[1]+2*hh;
 }
 const M=Math.PI/(2*n), wK=newK*M,xOld=old*M,xCopy=copy*M,gOld=2*oldGather*M,gCopy=2*copyGather*M;
 need(Math.abs(xCopy-xOld-2*wK)<1e-10&&Math.abs(gCopy-gOld-2*wK)<1e-10&&Math.abs(gOld-xOld)<1e-10,'binary cuts or noncomm gather control');
 // Independent convex polygon width telescoping (tag support first).
 function hull(X){
  const A=X.slice().sort((a,b)=>a[0]-b[0]||a[1]-b[1]),O=[];
  const cr=(a,b,c)=>(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);
  for(const p of A)if(!O.some(v=>v[0]===p[0]&&v[1]===p[1]))O.push(p);
  function side(q){let s=[];for(const p of q){while(s.length>1&&cr(s[s.length-2],s[s.length-1],p)<=0)s.pop();s.push(p);}return s.slice(0,-1);}
  return [...side(O),...side(O.slice().reverse())];
 }
 function width(X){const H=hull(X);return H.reduce((r,p,i)=>r+Math.hypot(p[0]-H[(i+1)%H.length][0],p[1]-H[(i+1)%H.length][1])/2,0);}
 const translate=(x,T)=>T.map(p=>[p[0]+x[0],p[1]+x[1]]),
   cloud=[...translate(S[0],K),...translate(S[1],K)], hub=translate(S[2],K),
   low=width(S), mid=width([...cloud,S[2]]), high=width([...cloud,...hub]),
   ak=width([S[0],S[2]]), bv=width([...translate(S[0],K),...hub]), exactW=width(K);
 need(Math.abs(high-low-exactW)<1e-10&&Math.abs(bv-ak-exactW)<1e-10,'Minkowski support charged incorrectly');
 return {width:exactW,tagGains:[mid-low,high-mid],localProductGain:bv-ak,
  binaryOld:xOld,binaryNew:xCopy,independentGatherOld:gOld,independentGatherNew:gCopy};
}
if(require.main===module)process.stdout.write(JSON.stringify({algebra:algebra42(),geometry:angles42()},null,2)+'\n');
module.exports={algebra42,angles42};

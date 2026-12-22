// Node.js, standard library only. x,y,z are the literal original names
// and actual integral outputs x=(1,0), y=(0,1), z=x+y in their native plane.
"use strict";
const A=(ok,what)=>{if(!ok) throw Error(what);};
const sh={x:-1,y:0,z:1}, score=w=>[...w].reduce((s,c)=>s+sh[c],0);
const b=i=>1n<<BigInt(i);
function choose(L,r){
  if(r<0||r>L.length)return [];
  if(!r)return [[]];
  return L.flatMap((x,i)=>choose(L.slice(i+1),r-1).map(R=>[x,...R]));
}
const words=n=>n?words(n-1).flatMap(w=>["x","y","z"].map(c=>w+c)):[""];
const range=n=>Array.from({length:n},(_,i)=>i);
function support(w){
  // Indices of the actual integral tensor basis x,y; every coefficient is +1.
  return [...w].reduce((L,c,j)=>c==="x"?L:c==="y"?L.map(v=>v+(1<<j)):
    L.flatMap(v=>[v,v+(1<<j)]),[0]);
}
const mod2=w=>support(w).reduce((a,i)=>a^b(i),0n);
const lead=v=>v.toString(2).length-1;
function admit(R,v){
  while(v){const j=lead(v);if(R[j])v^=R[j];else{R[j]=v;return true;}}
  return false;
}
function f2rank(C){const R=[];return C.reduce((s,v)=>s+Number(admit(R,v)),0);}
// One original exterior name fixes the local sum. A projected all-extreme
// term can occur only when local sum is congruent to length modulo 2.
for(let k=1;k<=3;k++) for(let s=-k;s<=k;s+=2){
  const W=words(k).filter(w=>score(w)===s);
  A(f2rank(W.map(mod2))===W.length,"small native slice independent");
}
const D=[["xz",1],["zx",-1]], low=[["xy",1],["yx",-1]], high=[["zy",1],["yz",-1]];
for(const n of [4,6,8]){
  const m=n/2, I=range(n), W=words(n).filter(w=>score(w)===0);
  const F=choose(I,m).map(S=>I.map(i=>S.includes(i)?"z":"x").join(""));
  const id=new Map(F.map((w,i)=>[w,i])), R=[], forms=[(1n<<BigInt(F.length))-1n,
    ...I.map(j=>F.reduce((s,w,i)=>s^(w[j]==="z"?b(i):0n),0n))];
  A(f2rank(forms)===n,"independent affine diagnostic tests");
  let rank=0, lifts=0;
  for(const Q of choose(I,4)){
    const [a,e,f,g]=Q, outside=I.filter(i=>!Q.includes(i));
    for(const [a0,a1,a2,a3] of [[a,e,f,g],[a,f,e,g],[a,g,e,f]])
      for(const S of choose(outside,m-2)){
        const base=I.map(i=>S.includes(i)?"z":"x");
        const output=Array(1<<n).fill(0); let v=0n, terms=0;
        for(const [L,R0,sign] of [[D,D,1],[low,high,-1]])
          for(const [u,cu] of L) for(const [w,cw] of R0){
            const name=[...base];
            [name[a0],name[a1]]=[...u];[name[a2],name[a3]]=[...w];
            const word=name.join("");
            A(score(word)===0,"actual retained opposed original name");
            for(const i of support(word))output[i]+=sign*cu*cw;
            if(id.has(word))v^=b(id.get(word)); terms++;
          }
        A(terms===8&&output.every(c=>c===0),"signed integer source lift");
        const pop=s=>[...s.toString(2)].filter(x=>x==="1").length;
        A(pop(v)===4&&forms.every(f=>pop(f&v)%2===0),"projected rectangle");
        if(admit(R,v))rank++;
        lifts++;
      }
  }
  A(rank===F.length-n,"exact four-site projected dimension");
  // Independently project the whole mod-2 line kernel. It is an upper
  // bound for actual integral repairs; the signed lifts above attain it.
  const global=[], projected=[]; let upper=0, lineRank=0;
  for(const w of W){
    let out=mod2(w), label=id.has(w)?b(id.get(w)):0n;
    while(out){
      const j=lead(out);
      if(global[j]){out^=global[j][0];label^=global[j][1];}
      else{global[j]=[out,label];lineRank++;break;}
    }
    if(!out&&admit(projected,label))upper++;
  }
  A(upper===rank,"whole mod-2 kernel upper bound attained");
  console.log({n,balancedNames:W.length,lineRank,extremeNames:F.length,
    signedLifts:lifts,projectedDimension:rank,wholeLineKernelProjected:upper});
}

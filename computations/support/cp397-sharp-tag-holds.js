"use strict";
const check=(x,s)=>{if(!x) throw Error(s);};
const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const sites=[0,1,2,3], weights=[4,4,4,3], words=["01","12","23","03"];
const per=a=>a.length?a.flatMap((x,i)=>per(a.filter((_,k)=>k!==i)).map(p=>[x,...p])):[[]];
const tags=per(sites), stock={source:0,tied:0,free:0,killed:0}, O=[], L=[], sourceIds=new Map();
const ties=[[2,1],[2,1],[2,1],[1,1]], names=["2013","3012"];
for(const tag of tags){
 const name=tag.join(""), s=tag[0], row=[0,0,0,0];
 const V=[[0,0],[40,-15],[5,36],[-10,29]][s];
 const j=names.indexOf(name), N=j<0?[V[0],V[1],-V[0]-2*V[1],-V[1]]:[0,0,j===0?505:0,j===1?505:0];
 sourceIds.set(name,L.length); L.push(N); O.push([0,0,0,0,j===0?1:0,j===1?1:0]); stock.source++;
 for(const t of sites)if(t!==s)for(const k of [0,1]){
  const f=(s+1)%4===t, b=(t+1)%4===s, keep=f?k<ties[s][0]:b?k<ties[t][1]:false;
  L.push(keep?N:[0,0,0,0]);const row=[0,0,0,0,0,0];
  if(keep) row[words.indexOf([s,t].sort().join(""))]=1;
  O.push(row);stock[keep?"tied":f||b?"killed":"free"]++;
 }
}
check(same(stock,{source:24,tied:66,free:48,killed:30}),"physical stock");
const tr=A=>A[0].map((_,i)=>A.map(r=>r[i]));
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0), mul=(A,B)=>A.map(r=>tr(B).map(c=>dot(r,c)));
const raw=tr(O), A=[raw[1],raw[2],raw[4],raw[5]];
const id=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>i===j?505:0));
check(same(mul(A,L),id),"same raw right inverse");
const H=[[80,-30,-20,30],[-30,87,-144,-87],[-20,-144,2328,144],[30,-87,144,1602]];
check(same(mul(tr(L),L),H.map(r=>r.map(x=>505*x))),"physical Gram");
for(const [name,j] of sourceIds){
 const s=Number(name[0]);const c=[0,0,0,0,0,0];
 for(const word of words){if(word.includes(String(s))){
  const t=Number(word[0])===s?Number(word[1]):Number(word[0]);
  const f=(s+1)%4===t; c[words.indexOf(word)]=f?ties[s][0]:ties[t][1];
 }}
 c[4]=+(name===names[0]);c[5]=+(name===names[1]);
 check(same(L[j].map(x=>x*weights[s]),mul([c.slice(1,3).concat(c.slice(4))],H)[0]),"raw orthogonality on original source direction");
}
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a); let dyadic=0,semilocal=0,smallest=18;
for(let a=1;a<=6;a++)for(let b=1;b<=6;b++)for(let c=1;c<=6;c++){
 const D=12*a*b+4*a*c+b*c, U=[[6*b+2*c,-3*b],[c,6*a],[-2*b,4*a+b]];
 const g=U.flat().reduce(gcd,0);check(g===gcd(gcd(2*a,b),c),"gcd");
 check(same([[0,1],[0,2],[1,2]].map(([i,j])=>U[i][0]*U[j][1]-U[i][1]*U[j][0]),[3*D,2*D,D]),"minors");
 const good2=D/g%2!==0,good7=D/g%7!==0;
 check(good2===(b%2===1&&c%2===1)&&good7===(D%7!==0),"semilocal classification");
 if(good2)dyadic++;if(good2&&good7){semilocal++;smallest=Math.min(smallest,18-a-b-c);}
}
check(dyadic===54&&semilocal===46&&smallest===2,"aggregate classification");
const caps=[];
for(const q of [4,49]){
 const mod=x=>((x%q)+q)%q,key=(u,v)=>mod(u)*q+mod(v), S=new Set();
 for(let k=0;k<q;k++)for(let l=0;l<q;l++)S.add(key(2*k+l,k+4*l));
 for(let u=0;u<q;u++)for(let v=0;v<q;v++)check(S.has(key(u,v))===(q===4||(u-2*v)%7===0),"joint cap");
 caps.push([q,S.size,q**4*S.size]);
}
console.log(JSON.stringify({stock,dyadic,semilocal,smallest,caps}));

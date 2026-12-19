"use strict";
const A=(x,msg="assert")=>{if(!x)throw Error(msg)};
const V=[0,1,2,3,4], E=V.flatMap(i=>V.filter(j=>i<j).map(j=>[i,j]));
const subsets=(xs,k)=>k===0?[[]]:xs.flatMap((x,i)=>subsets(xs.slice(i+1),k-1).map(z=>[x,...z]));
const perms=xs=>xs.length?xs.flatMap((x,i)=>perms(xs.filter((_,j)=>i!==j)).map(z=>[x,...z])):[[]];
const ix=(i,j)=>E.findIndex(([a,b])=>Math.min(i,j)===a&&Math.max(i,j)===b);
const edge=(i,j)=>(i?1<<(i-1):0)^(j?1<<(j-1):0);
const dot=(a,b)=>{let n=a&b,v=0;while(n){n&=n-1;v^=1}return v};
const cut=V.map(i=>E.reduce((v,[a,b],k)=>v|(((a===i||b===i)?1:0)<<k),0));
const cweight=Array.from({length:1024},(_,m)=>3*(cut.every(a=>!dot(a,m))?17:1));
A(cweight.reduce((a,b)=>a+b)===6144);
const hist=es=>{let h=Array(1<<es.length).fill(0);cweight.forEach((v,m)=>h[es.reduce((z,k,i)=>z+(((m>>k)&1)<<i),0)]+=v);return h};
const masks=t=>subsets(t,2).map(([i,j])=>ix(i,j));
const target=[0,1,2], te=masks(target);
const triangles=subsets(V,3), stars=V.map(i=>E.map(([a,b],k)=>(a===i||b===i)?k:-1).filter(k=>k>=0));
for(const [i,s] of stars.entries()){
 const h=hist(s);h.forEach((a,m)=>A(a+( ((m&(m-1))===0&&m!==0)||((15^m)&((15^m)-1))===0&&m!==15 ?384:0)===576,"literal/anchored star atom "+i+":"+m));
}
let physical=0;
for(const sigma of perms(V)){
 const pull=E.map(([i,j])=>ix(sigma[i],sigma[j]));
 const f=Array.from({length:16},(_,x)=>V.slice(1).reduce((t,i)=>t+(dot(edge(sigma[0],sigma[i]),x)<<(i-1)),0));
 A(new Set(f).size===16);
 for(let x=0;x<16;x++)for(let k=0;k<10;k++){A(dot(edge(...E[k]),f[x])===dot(edge(...E[pull[k]]),x));physical++;}
 for(let m=0;m<1024;m++){const p=pull.reduce((t,k,i)=>t+(((m>>k)&1)<<i),0);A(cweight[m]===cweight[p]);}
}
const targetInv=[3,0,1,2,4];
A(JSON.stringify([ix(1,2),ix(1,3),ix(2,3)].map(k=>ix(...E[k].map(i=>targetInv[i]))))===JSON.stringify(te));
const mod=(a,p)=>(a%p+p)%p;
function r(xs,p){let a=xs.map(row=>[...row]);let u=0;
 for(let j=0;j<4;j++){let i=a.findIndex((l,k)=>k>=u&&mod(l[j],p)!==0);if(i<0)continue;
 [a[i],a[u]]=[a[u],a[i]];
 for(let k=u+1;k<a.length;k++){let [b,c]=[a[u][j],a[k][j]];a[k]=a[k].map((x,i)=>mod(b*x-c*a[u][i],p));}
 u++;
 }return u;
}
const g=k=>V.slice(1).map(i=>(E[k][1]===i?1:0)-(E[k][0]===i?1:0));
function spanS(es,p){return r(es.map(g),p);}
function conditional(mass, kind){let a=Array(8).fill(0);
 if(mass<=4){for(const i of [1,2,4])a[i]=mass;a[0]=12-3*mass;}
 else if(mass<=6){for(const i of [1,2,4])a[i]=12-2*mass;}
 else if(mass<8){for(const i of [3,5,6])a[i]=2*mass-12;}
 else {for(const i of [3,5,6])a[i]=12-mass;a[7]=3*mass-24;}
 if(kind==="coordinate"){
   if(mass===1)a[0]-=6;
   if(mass===11)a[7]-=6;
 }
 return a;}
let profiles=0;
for(const t of triangles){
 const es=masks(t);
 const h=hist(es);A(h.every(x=>x===768)); 
 const sub=[1,3,5,7,9,11].map(v=>conditional(v,"coordinate").map(z=>128*z));
 for(let b=0;b<8;b++)A(sub.reduce((s,a)=>s+a[b],0)===h[b]);
 for(const p of [2,3,101])for(let q=1;q<8;q++){
   const sel=es.filter((_,i)=>(q>>i)&1);
   A(spanS(sel,p)===Math.min(2,sel.length));
   for(let j=0;j<6;j++){
     let actual=sub[j].reduce((z,x,m)=>z+(m&q?x:0),0);
     if(j===2||j===3)actual+=384*spanS(sel,p);
     if(j===5)actual+=768;
     A(actual===128*Math.min(12,([1,3,5,7,9,11][j])*sel.length),"conditional "+t+":"+j+":"+q);
     profiles++;
   }
 }
}
const matching=[[ix(1,2),ix(3,4)],[ix(1,3),ix(2,4)],[ix(1,4),ix(2,3)]];
let triples=[];
for(const i of [0,1])for(const j of [0,1])for(const k of [0,1]){
 const es=[matching[0][i],matching[1][j],matching[2][k]];
 const rr=spanS(es,2);A(spanS(es,3)===rr);
 const whole=6144- hist(es)[0]+384*(rr+4);
 A(whole===(rr===2?7680:8064));triples.push([rr,whole]);
}
function nullRows(rows,p){const vec=Array.from({length:p**4},(_, m)=>V.slice(1).map((_,i)=>Math.floor(m/p**i)%p));
 return vec.filter(v=>rows.every(w=>mod(w.reduce((s,x,i)=>s+x*v[i],0),p)===0));}
const restricted=[];
for(const p of [2,3]){
 let nums=[];
 for(const spot of [[],[ix(0,3)],[ix(0,4)],[ix(0,3),ix(0,4)]]){
 const qDual=spot.map(g);
 const rr=te.map(i=>nullRows([...qDual,g(i)],p));
 const dual=r(rr[0],p)+r([...rr[1],...rr[2]],p)-r(rr.flat(),p)
  -r([...nullRows([...qDual,g(te[0]),g(te[1])],p),...nullRows([...qDual,g(te[0]),g(te[2])],p)],p);
 const primal=spot.length?0:1;nums.push(384*(primal+dual));
 }
 A(nums.join(",")==="768,384,384,384");restricted.push([p,nums]);
}
console.log(JSON.stringify({N:9216,physical,profiles,triples,restricted,expectedIndependent:[768,384,384,192]}));

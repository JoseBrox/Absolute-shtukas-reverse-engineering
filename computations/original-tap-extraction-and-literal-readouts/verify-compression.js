/* AP27CR reciprocal exact finite tap and compression controls. */
const A=(x,msg)=>{if(!x)throw Error(msg);};
const bit=(x)=>{let b=0;while(x){b^=1;x&=x-1;}return b;};
function mod(x,p){return ((x%p)+p)%p;}
function det(a){
  if(!a.length)return 1;
  return a[0].reduce((z,x,j)=>z+((j&1)?-1:1)*x*det(a.slice(1).map(r=>r.filter((_,k)=>j!=k))),0);
}
function subsets(v,n,i=0){if(!n)return [[]];if(i===v.length)return [];return [...subsets(v,n-1,i+1).map(a=>[v[i],...a]),...subsets(v,n,i+1)];}
function rank(a){
  if(!a.length||!a[0].length)return 0;
  let m=a.length,n=a[0].length;
  for(let k=Math.min(m,n);k>0;k--)for(const I of subsets(Array.from({length:m},(_,i)=>i),k))
    for(const J of subsets(Array.from({length:n},(_,i)=>i),k))
      if(mod(det(I.map(i=>J.map(j=>a[i][j]))),3))return k;
  return 0;
}
const decks=[0,1,2,3], vals=(a,b)=>bit(a&b)?-1:1;
let literal=0;
for(const cs of subsets(decks,3))for(let k=1;k<=4;k++)for(const ds of subsets(decks,k)){
  let M=ds.map(d=>cs.map(c=>vals(d,c))); 
  A(rank(M)===Math.min(k,3),"Walsh rank");
  if(k===2){
    let d=new Set(cs.map((_,j)=>M[0][j]*M[1][j]));
    A(d.size===2,"two directions");
  }
  literal++;
}
let cases=0, triple=[];
for(let n=1;n<=3;n++){
  let lim=1<<(2*n),mask=(1<<n)-1,len=0;
  let vis=[[],[],[]];
  for(let a=0;a<=mask;a++){vis[0].push(a);vis[1].push(a<<n);vis[2].push((a<<n)|a)}
  let spaces=[[0]];
  for(let a=1;a<lim;a++)spaces.push([0,a]);
  for(let a=1;a<lim;a++)for(let b=a+1;b<lim;b++)if((a^b)>b)spaces.push([0,a,b,a^b]);
  for(const S of spaces)for(let l=0;l<lim;l++){
    let cur=S.map(a=>a^l);if(l!==Math.min(...cur))continue;
    const H=Array.from({length:lim},(_,i)=>i).filter(h=>S.every(s=>bit(s&h)===0));
    const visible=vis.map(v=>v.filter(c=>cur.includes(c)));
    for(let i=0;i<3;i++){
      let ki=H.filter(h=>vis[i].every(a=>bit(a&h)===0));
      A(Boolean(visible[i].length)===ki.every(h=>bit(l&h)===0),"annihilator iff coset support");
    }
    if(l!==0&&visible.every(v=>v.length)){
      A(S.length===4,"min index four");len++;
    }
    cases++;
  }
  triple.push(len);
}
const a=1,b=2<<2,c=(3<<2)|3,d=a^b^c;
A(d===6,"invisible fourth (e2,e1)"); 
const Q=[[1,1,0,0],[0,0,1,0]];
const C=[[1,1,1],[1,-1,1],[1,1,-1],[1,-1,-1]];
const U=Q.map(r=>Array.from({length:3},(_,j)=>r.reduce((v,t,k)=>v+t*C[k][j],0)));
A(JSON.stringify(U)==="[[2,0,2],[1,1,-1]]","common literal merge matrix");
A([0,1,2].every(k=>{const V=U.map(r=>r.filter((_,i)=>i!==k));return mod(det(V),3)&&!mod(det(V),2)}),"3-local complementary but dyadically raw not");
A(C.flat().every(s=>mod(s,2)===1),"all literal primitive character generators coincide modulo 2");
const QQ=Q.map(r=>Q.map(s=>r.reduce((z,x,i)=>z+x*s[i],0)));
A(JSON.stringify(QQ)==="[[2,0],[0,1]]","inherited quotient metric diag(1/2,1)");
A(rank(C)===3&&rank(U)===2,"three tap vectors collapsed, no faithful descent");
for(let j=0;j<3;j++)A(mod([...Array(4)].reduce((w,_,i)=>w+C[i][j]**2,0),3)===1,"unit self-pair");
console.log(JSON.stringify({characterCosets:cases,nontrivialTriplesByN:triple,literalCoordinateControls:literal,actualMerge:"[[2,0,2],[1,1,-1]]",rawModulo2Complement:false,retainedThreeTapArrows:false}));

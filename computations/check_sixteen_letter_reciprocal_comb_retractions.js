// Node.js: exact full 15-geometry primal comb reciprocal retractions, two rank-36 determinants.
const arrows=[{"a":3,"b":2,"u":[1,-1,-1],"v":[[[25,-1],[26,1],[27,1]],[[35,1],[37,-1],[41,-1],[43,1],[44,1]],[[49,-1],[54,1],[55,1]]]},{"a":3,"b":1,"u":[1,-1,-1],"v":[[[17,1],[18,1],[19,-1]],[[35,1],[36,1],[37,-1],[43,1]],[[49,1],[54,1],[55,-1]]]},{"a":7,"b":6,"u":[1,-1,-1],"v":[[[35,1],[36,-1],[39,-1]],[[24,1],[25,1],[26,1]],[[51,-1],[53,1],[54,1]]]},{"a":7,"b":5,"u":[1,-1,-1],"v":[[[2,-1],[3,1],[5,-1],[18,1],[19,-1],[21,1],[29,1]],[[34,1],[35,-1],[36,-1],[37,1],[42,1],[43,-1]],[[49,1],[54,1],[55,-1]]]},{"a":11,"b":10,"u":[1,-1,-1],"v":[[[24,1],[26,1],[31,1]],[[40,1],[41,1],[44,1]],[[51,1],[53,-1],[54,1]]]},{"a":11,"b":9,"u":[1,-1,-1],"v":[[[18,-1],[19,1],[20,1],[21,-1],[28,1],[29,-1]],[[3,1],[5,-1],[35,-1],[37,1],[43,-1],[44,1]],[[49,1],[54,1],[55,-1]]]},{"a":15,"b":14,"u":[1,-1,-1],"v":[[[35,1],[36,1],[39,-1]],[[19,1],[21,1],[23,-2],[24,1],[26,-1],[27,1]],[[6,-1],[7,1],[49,1],[54,1],[55,-1]]]},{"a":15,"b":13,"u":[1,-1,-1],"v":[[[34,1],[35,-1],[36,-1],[37,1],[42,1],[43,-1]],[[18,-1],[19,1],[20,1],[21,-1],[28,1],[29,-1]],[[1,1],[6,1],[7,-1],[49,-1],[54,-1],[55,1]]]}];
const V=Array.from({length:15},(_,i)=>i+1),H=V.slice(0,7);
const dot=(x,y)=>{let r=0;for(let z=x&y;z;z&=z-1)r^=1;return r;};
const I=Array.from({length:8},(_,j)=>Array.from({length:8},(_,i)=>+(i===j))), zero=()=>Array(8).fill(0);
const comb=l=>l<8?H.filter(y=>dot(l,y)).map(y=>I[y]):[Array.from({length:8},(_,i)=>i?-dot(l^8,i):1)];
const unit=(l,z)=>l<8?!z[0]&&H.every(y=>dot(l,y)||!z[y]):z.every((x,j)=>x===z[0]*comb(l)[0][j]);
const qm=(m)=>{let j=1;const a=V.find(x=>(x&m)===x);const A=[1,2,4,8].map(x=>{const t=x&m?8:0;if(x===a)return t;const u=j;j*=2;return u|t;});return x=>A.reduce((s,j,k)=>s^((x&(1<<k))?j:0),0);};
const G=new Map(V.map(m=>[m,qm(m)]));
function er(x,k){
 const E=[];if(x<8){const y0=k&7,s=(k&8)?-1:1;
 E.push(k&8?Array.from({length:8},(_,i)=>dot(i,x)):zero());
 for(const y of H)E.push(dot(y,x)?I[y]:I[y^y0].map(t=>-s*t));
 }else{const a=comb(x)[0],y0=k&7; E.push(!y0||k&8?a:zero());for(const y of H)E.push(y===y0?a.map(t=>t*((k&8)?1:-1)):zero());}return E;
}
const E=[1,2].map(i=>new Map(V.map(m=>{const f=G.get(m);return[m,er(f(i),V.find(k=>V.every(l=>dot(k,f(l))===+!!(l&i))))];})));
const ap=(A,v)=>Array.from({length:8},(_,j)=>A.reduce((s,u,i)=>s+u[j]*v[i],0));
const ar=arrows.map(({a,b,u,v})=>{
 const C=Array(64).fill(0);v.forEach((L,i)=>L.forEach(([j,x])=>C[j]+=u[i]*x));
 const M=Array.from({length:8},(_,j)=>Array.from({length:8},(_,i)=>C[8*i+j]));
 return {a,b,M};
});
if(ar.some(({a,b})=>(a&3)!==3||(b&3)===3))throw Error('nonzero degree two');
const diff=(a,b)=>a.map((x,j)=>x-b[j]);
const cor=(j,{a,b,M},v)=>diff(ap(E[j].get(b),ap(M,v)),ap(M,ap(E[j].get(a),v)));
let preserve=0,images=0;
for(const [j,i] of [1,2].entries())for(const w of ar){
 for(const l of V.filter(x=>!(x&i)))for(const v of comb(G.get(w.a)(l))){
  if(!unit(G.get(w.b)(l),cor(j,w,v)))throw Error('K mark');preserve++;
 }
 for(const v of comb(G.get(w.a)(i)))if(!unit(G.get(w.b)(i),ap(w.M,v)))throw Error('image not fixed');
 for(const v of I)if(!unit(G.get(w.b)(i),cor(j,w,v)))throw Error('image not preserved');else images++;
}
function det(A){
 const n=A.length,M=A.map(L=>L.map(BigInt));let d=1n,s=1n;
 for(let i=0;i<n-1;i++){let p=i;while(p<n&&M[p][i]===0n)p++;if(p===n)return 0n;
 if(p!==i){[M[p],M[i]]=[M[i],M[p]];s=-s;}
 const q=M[i][i];for(let j=i+1;j<n;j++){for(let k=i+1;k<n;k++){const a=q*M[j][k]-M[j][i]*M[i][k];if(a%d)throw Error('Bareiss');M[j][k]=a/d;}M[j][i]=0n;}d=q;
 }return s*M[n-1][n-1];
}
function cr(l,v){return l<8?H.filter(y=>dot(l,y)).map(y=>v[y]):[v[0]];}
const proof=[1,2].map((i,j)=>{
 const Q=V.flatMap(a=>comb(G.get(a)(3)).map(v=>{
  const N=new Map([[a,ap(E[j].get(a),v)]]);
  for(const w of ar.filter(w=>w.a===a)){const z=cor(j,w,v),u=N.get(w.b)??zero();N.set(w.b,u.map((x,k)=>x+z[k]));}
  return V.flatMap(b=>cr(G.get(b)(i),N.get(b)??zero()));
 }));
 const d=det(Q);if(d!==1n&&d!==-1n)throw Error('global reciprocal determinant');
 return {target:i,rank:Q.length,det:Number(d)};
});
console.log(JSON.stringify({arrows:ar.length,preserve,images,proof}));

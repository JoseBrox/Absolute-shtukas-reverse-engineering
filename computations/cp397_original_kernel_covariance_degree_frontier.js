// Exact rational replay of the original j3 pencil at selected arguments.
"use strict";
function gcd(a,b){if(a<0n)a=-a;while(b)[a,b]=[b,a%b];return a}
function Q(a,b=1n){a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]}
const z=Q(0), o=Q(1);
const add=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]), neg=x=>[-x[0],x[1]], sub=(x,y)=>add(x,neg(y)),
 mul=(x,y)=>Q(x[0]*y[0],x[1]*y[1]), div=(x,y)=>Q(x[0]*y[1],x[1]*y[0]),
 lt=(x,y)=>x[0]*y[1]<y[0]*x[1], sum=xs=>xs.reduce(add,z);
const vec=xs=>xs.map(x=>typeof x==="number"?Q(x):x);
const eye=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?o:z));
const trans=A=>A[0].map((_,j)=>A.map(row=>row[j]));
const dot=(x,y)=>sum(x.map((a,i)=>mul(a,y[i])));
const mat=(A,B)=>A.map(x=>trans(B).map(y=>dot(x,y)));
const mv=(A,v)=>A.map(row=>dot(row,v));
const out=(x,y)=>x.map(a=>y.map(b=>mul(a,b)));
const plus=(A,B)=>A.map((row,i)=>row.map((a,j)=>add(a,B[i][j])));
const sc=(c,A)=>A.map(row=>row.map(a=>mul(c,a)));
function inv(A){
 const n=A.length, I=eye(n), H=A.map((row,i)=>[...row,...I[i]]);
 for(let j=0;j<n;j++){
  const p=H.findIndex((r,i)=>i>=j&&r[j][0]!==0n);
  if(p<0)throw Error("singular");[H[j],H[p]]=[H[p],H[j]];
  const h=H[j][j];H[j]=H[j].map(v=>div(v,h));
  for(let i=0;i<n;i++)if(i!==j){const t=H[i][j];H[i]=H[i].map((v,k)=>sub(v,mul(t,H[j][k])))}
 }
 return H.map(x=>x.slice(n))
}
const units=eye(4), c=vec([153,18,-21,36]);
const p1=vec([0,Q(2,85),Q(1,85),0]);
const pins=[vec([0,0,0,0]),p1,p1.map(x=>mul(Q(-2),x)),p1.map(x=>mul(Q(-5,3),x))];
const Gof=j=>[4,4,4,j].reduce((A,w,i)=>{
  const x=pins[i],y=units[i].map((a,k)=>sub(a,x[k]));
  return plus(A,sc(Q(w),plus(out(x,x),sc(Q(1,5),out(y,y)))));
},sc(div(o,add(Q(86136),Q(162,j))),out(c,c)));
const G=Gof(3),F=Gof(4),y=units[3].map((a,i)=>sub(a,pins[3][i]));
const C=plus(G,plus(out(pins[3],pins[3]),sc(Q(1,5),out(y,y))));
const Tstar=plus(eye(4),sc(Q(1,15),out(vec([1,-2,4,-8]),units[3])));
const S=mat(mat(inv(C),F),Tstar);
const adj=mat(mat(inv(G),trans(S)),C), T=mat(S,adj), D=plus(eye(4),sc(Q(-1),T));
const r0=mv(inv(C),c), gamma=dot(c,r0), eps=mul(Q(3,1650567230),gamma);
function data(u){
 const R=mv(inv(plus(T,sc(neg(u),D))),r0), w=div(gamma,dot(c,R)), x=R.map(r=>mul(w,r));
 const a=div(dot(x,mv(C,mv(D,x))),gamma);
 return {a,p:add(w,mul(u,a))}
}
function root(f,low,high,n=50){
 if(!lt(z,f(low))||!lt(f(high),z))throw Error("invalid bracket");
 for(let i=0;i<n;i++){const m=div(add(low,high),Q(2));if(lt(z,f(m)))low=m;else high=m}
 return [low,high]
}
const outg=(u)=>{const {a,p}=data(u);return sub(mul(sub(o,mul(Q(2),a)),p),mul(u,mul(a,sub(o,a))))};
const [l0,h0]=root(outg,Q(408255676853534n,10n**16n),Q(408255676853535n,10n**16n),10);
const [l1,h1]=root(u=>sub(o,data(u).a),z,Q(3,20),26);
const floor=div(eps,add(o,eps)), loss=a=>div(eps,add(a,eps));
const d=mul(Q(3,2),floor), amin=div(mul(eps,sub(o,d)),d);
const [lt0,lt1]=root(u=>sub(amin,data(u).a),z,Q(3,20),26);
const show=q=>Number(q[0])/Number(q[1]);
const k=u=>{const {a,p}=data(u);return div(mul(a,sub(o,a)),p)};
console.log({
 epsilon:show(eps), lossFloor:show(floor),
 a0: [show(data(l0).a),show(data(h0).a)],
 d0: [show(loss(data(h0).a)),show(loss(data(l0).a))],
 p1: [show(data(l1).p),show(data(h1).p)],
 sample: {d:show(d),a:show(amin),factor: [show(k(lt1)),show(k(lt0))]}
});

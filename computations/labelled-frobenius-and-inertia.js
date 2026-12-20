
"use strict";
const A=(x,msg)=>{if(!x)throw Error(msg);};
const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a;};
const q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);A(b!==0n,"denominator");if(b<0n){a=-a;b=-b;}const g=gcd(a,b);return[a/g,b/g];};
const qa=([a,b],[c,d])=>q(a*d+b*c,b*d),qn=([a,b])=>[-a,b],qs=(a,b)=>qa(a,qn(b));
const qm=([a,b],[c,d])=>q(a*c,b*d),qd=([a,b],[c,d])=>q(a*d,b*c);
const zq=()=>q(0), vp=(n,p)=>{if(!n)return Infinity;let t=0;while(n%p===0n){n/=p;++t;}return t;};
const vq=([a,b],p)=>vp(a,p)-vp(b,p), Q=x=>x.map(y=>q(y));
const S=(a,b)=>a.map((y,i)=>qa(y,b[i])),N=a=>a.map(qn),T=(a,b)=>S(a,N(b)),sc=(a,n)=>a.map(v=>qm(v,n));
function M(a,b){
  const c=Array.from({length:6},zq);
  function put(i,j,v){
    if(i>=3){i-=3;v=qm(v,q(2));}
    if(j>=2){put(i,1,qn(v));put(i,0,qn(v));}
    else c[i+3*j]=qa(c[i+3*j],v);
  }
  for(let k=0;k<6;k++)for(let l=0;l<6;l++)if(a[k][0]&&b[l][0])
    put(k%3+l%3,Math.floor(k/3)+Math.floor(l/3),qm(a[k],b[l]));
  return c;
}
const old=Array.from({length:6},(_,i)=>Q(Array.from({length:6},(_,j)=>+(i===j))));
const [one,alpha,a2,z,az,a2z]=old;
const P=(x,n)=>{let r=one;while(n--)r=M(r,x);return r;};
const pi=sc(M(T(z,one),S(T(a2,alpha),one)),q(1,3));
A(M(pi,S(alpha,one)).every((q,i)=>qs(q,T(z,one)[i])[0]===0n),"uniformizer formula");
const ob=[one,alpha,a2,z,az,pi], l3=old.map((_,i)=>P(pi,i));
function geom(B,y){
  let r=0, det=q(1);
  const x=y.map((e,i)=>B.map(a=>a[i]).concat([e]));
  for(let i=0;i<x.length;i++){
    let j=x.findIndex((a,k)=>k>=i&&a[i][0]!==0n);A(j>=0,"invertible basis");
    if(j!==i){[x[i],x[j]]=[x[j],x[i]];det=qn(det);}
    const d=x[i][i];det=qm(det,d);x[i]=x[i].map(u=>qd(u,d));
    for(let k=0;k<x.length;k++)if(k!==i){
      const f=x[k][i];if(f[0])x[k]=x[k].map((u,l)=>qs(u,qm(f,x[i][l])));
    }
  }
  return[det,x.map(a=>a.at(-1))];
}
const iseq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const galois=Array.from({length:6},(_,k)=>[k%3,k<3?1:-1]);
const perm=([k,e])=>[0,1,2].map(j=>(k+e*j+3)%3);
const keys=galois.map(g=>perm(g).join()), elt=p=>galois[keys.indexOf(p.join())];
const comp=(g,h)=>elt(perm(h).map(x=>perm(g)[x]));
const inv=g=>galois.find(h=>iseq(comp(g,h),[0,1]));
function act([k,e],v){
  let res=Q([0,0,0,0,0,0]), a=M(alpha,P(z,k)), b=P(z,e===1?1:2);
  for(let i=0;i<6;i++)res=S(res,sc(M(P(a,i%3),P(b,Math.floor(i/3))),v[i]));
  return res;
}
for(const g of galois)for(const v of ob)
 A(geom(ob,act(g,v))[1].every(y=>y[1]===1n),"global integral labelled action");
const D0=geom(ob,one)[0], D3=geom(l3,one)[0];
A(D0[0]===1n&&D0[1]===3n&&vq(D3,3n)===-1,"maximal-basis index and local unit");
const poly3=geom(l3,P(pi,6))[1].map(qn).concat([q(1)]);
A(poly3.slice(0,6).every(x=>vq(x,3n)>=1)&&vq(poly3[0],3n)===1,"Eisenstein pi at 3");
function ram3(v){const c=geom(l3,v)[1];return Math.min(...c.map((x,j)=>6*vq(x,3n)+j));}
function ram2(v){
  let val=Infinity;
  for(let j=0;j<3;j++)val=Math.min(val,3*Math.min(vq(v[j],2n),vq(v[j+3],2n))+j);
  return val;
}
function newton(G,u,val){
  const nodes=G.map(g=>act(g,u)),todo=nodes.map((_,i)=>i), out=[];
  while(todo.length){
    const vals=todo.map(i=>out.reduce((s,j)=>s+val(T(nodes[i],nodes[j.i])),0));
    const k=vals.indexOf(Math.min(...vals));out.push({i:todo[k],v:vals[k]});todo.splice(k,1);
  }
  return out.map(o=>o.v);
}
const ds3=galois.map(g=>ram3(T(act(g,pi),pi)));
const ds2=galois.slice(0,3).map(g=>ram2(T(act(g,alpha),alpha)));
const s3=newton(galois,pi,ram3),s2=newton(galois.slice(0,3),alpha,ram2);
A(iseq(ds3,[Infinity,2,2,1,1,1])&&iseq(ds2,[Infinity,1,1]),"labelled different valuations");
A(iseq(s3,[0,1,3,4,6,7])&&iseq(s2,[0,1,2]),"Newton-Smith slopes");
const groups=[ds2,ds3].map(d=>[1,2,3].map(k=>d.filter(v=>v>=k).length));
A(iseq(groups,[[3,1,1],[6,3,1]]),"labelled lower groups");
const f=(a,p)=>(a%p+p)%p;
function finite(p,min){
 const d=min.length,zero=()=>Array(d).fill(0),num=t=>{const x=zero();x[0]=f(t,p);return x;};
 const add=(a,b)=>a.map((x,i)=>f(x+b[i],p));
 function mul(a,b){
   let c=Array(2*d-1).fill(0);
   for(let i=0;i<d;i++)for(let j=0;j<d;j++)c[i+j]=f(c[i+j]+a[i]*b[j],p);
   for(let k=2*d-2;k>=d;k--)for(let j=0;j<d;j++)c[k-d+j]=f(c[k-d+j]-c[k]*min[j],p);
   return c.slice(0,d);
 }
 function pow(a,n){let r=num(1);while(n){if(n%2)r=mul(r,a);a=mul(a,a);n=Math.floor(n/2);}return r;}
 function ev(v,a,b){let r=zero();for(let i=0;i<6;i++){
   let c=v[i],den=num(Number(c[1]%BigInt(p)));let s=mul(num(Number(c[0]%BigInt(p))),pow(den,p-2));
   r=add(r,mul(s,mul(pow(a,i%3),pow(b,Math.floor(i/3)))));
 }return r;}
 return {num,mul,pow,ev};
}
function mat(g){
 const r=perm(g);return [0,1].map(i=>[0,1].map(j=>+(r[j]===i)-+(r[2]===i)));
}
function audit(p,min,aa,zz,g0,gInv,expected,expectedW){
 const {pow,mul,ev,num}=finite(p,min);
 A(iseq(pow(aa,3),num(2))&&iseq(pow(zz,3),num(1))&&!iseq(zz,num(1)),"actual roots");
 const Frob=galois.filter(g=>ob.every(v=>iseq(ev(act(g,v),aa,zz),pow(ev(v,aa,zz),p))));
 const invTest=galois.filter(g=>ob.every(v=>iseq(pow(ev(act(g,v),aa,zz),p),ev(v,aa,zz))));
 A(iseq(Frob,[g0])&&iseq(invTest,[gInv]),"actual arithmetic/inverse basis congruences");
 const D=[],n=min.length;
 for(let h=[0,1];!D.some(g=>iseq(g,h));h=comp(g0,h))D.push(h);
 A(D.length===n,"full decomposition degree");
 const reps=galois.filter((g,i)=>!galois.slice(0,i).some(h=>D.some(d=>iseq(comp(h,d),g))));
 const counts={};
 for(const h of reps){const sig=comp(comp(h,g0),inv(h)).join();counts[sig]=(counts[sig]||0)+n;}
 A(Object.values(counts).every(w=>w===expectedW)&&Object.values(counts).reduce((a,b)=>a+b,0)===6,"residue degree weights");
 const A0=mat(g0), pol=[1,-A0[0][0]-A0[1][1],A0[0][0]*A0[1][1]-A0[1][0]*A0[0][1]];
 A(iseq(pol,expected),"standard denominator");
 return {p,g:perm(g0),h:perm(gInv),counts,denominator:pol,rootF:pow(aa,p),rootI:ev(act(gInv,alpha),aa,zz)};
}
const good=[audit(5,[1,1],[3,0],[0,1],[0,-1],[0,-1],[1,0,-1],2),
            audit(7,[-2,0,0],[0,1,0],[2,0,0],[2,1],[1,1],[1,1,1],3),
            audit(31,[0],[4],[5],[0,1],[0,1],[1,-2,1],6)];
A(iseq(good[1].rootF,[0,4,0])&&iseq(good[1].rootI,[0,2,0]),"pointed orientation");
const thick=[[2,3,2],[3,6,1]].map(([p,e,f])=>({p,e,f,rank:f*Math.ceil(e/p),stable:f}));
const lengths=[[2,3,2,s2,2],[3,6,1,s3,1]].map(([p,e,f,S,r])=>
 [p,...[1,2].map(h=>f*r*S.reduce((a,l)=>a+Math.max(0,e*h-l),0))]);
const deriv=poly3.slice(1).map((u,i)=>qm(u,q(i+1)));
A(Math.min(...deriv.map((u,j)=>6*vq(u,3n)+j))===7,"different by derivative");
const RR=mat([1,1]);A(RR[0][0]+RR[1][1]===-1,"standard 3-cycle");
const B=RR.map((row,i)=>row.map((u,j)=>u-+(i===j)));
A(B[0][0]*B[1][1]-B[0][1]*B[1][0]===3,"base change of inertia invariants differs");
console.log({basisIndex:D0.map(String), local3basisDet:D3.map(String),
  pi3poly:poly3.map(u=>u.map(String)), s2,s3,groups,thick,lengths,good});

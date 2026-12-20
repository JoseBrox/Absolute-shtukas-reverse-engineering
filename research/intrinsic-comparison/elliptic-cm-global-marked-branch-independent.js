'use strict';
// Independently check the two actual published pole-evaluator ratios,
// not the marked pair map posited as input by the source audit.
function audit() {
 function g(a,b=0,d=1){
  a=BigInt(a);b=BigInt(b);d=BigInt(d);
  while(d%2n===0n&&a%2n===0n&&b%2n===0n){a/=2n;b/=2n;d/=2n;}
  if(d<=0n||(d&(d-1n)))throw Error('outside Z[i,1/2]');
  return [a,b,d];
 }
 const A=([a,b,d],[c,e,f])=>g(a*f+c*d,b*f+e*d,d*f);
 const N=([a,b,d])=>g(-a,-b,d), S=(a,b)=>A(a,N(b));
 const M=([a,b,d],[c,e,f])=>g(a*c-b*e,a*e+b*c,d*f);
 const Inv=([a,b,d])=>g(a*d,-b*d,a*a+b*b);
 const eq=(x,y)=>x.every((a,j)=>a===y[j]); const ord=(x,y,m)=>{if(!eq(x,y))throw Error(m);};
 const z=g(0),o=g(1),delta=g(1,-2),bar=g(1,2),lam=N(delta);
 const c=M(g(-4),delta), a=S(o,delta), ed=S(o,M(delta,delta));
 function ring(n){
  const u=(k,x=o)=>Array.from({length:n},(_,j)=>k===j?x:z);
  const xeq=(x,y,m)=>{if(!x.every((a,j)=>eq(a,y[j])))throw Error(m);};
  const aadd=(u,v)=>u.map((x,j)=>A(x,v[j])),neg=u=>u.map(N),sub=(u,v)=>aadd(u,neg(v));
  const times=(u,v)=>{
   const p=Array(2*n-1).fill(z);
   for(let j=0;j<n;j++)for(let k=0;k<n;k++)p[j+k]=A(p[j+k],M(u[j],v[k]));
   for(let j=2*n-2;j>=n;j--)p[j-4]=A(p[j-4],M(c,p[j]));
   return p.slice(0,n);
  };
  const pw=(u,k)=>Array.from({length:k}).reduce((x)=>times(x,u),u0);
  const u0=u(0), t=u(1), r=u(2,Inv(a)), x=times(r,r);
  const sc=(u,c)=>u.map(q=>M(q,c)), constant=(c)=>u(0,c), s=x=>x.map(y=>y.map(String));
  const uInv=aadd(u0,sc(x,M(delta,Inv(ed)))),
          ku=aadd(aadd(u0,sc(x,S(M(g(4),delta),g(2)))),times(x,x)),
          dv=sub(x,constant(delta));
  xeq(times(sub(u0,sc(x,delta)),uInv),u0,'actual U ratio denominator cannot invert');
  xeq(times(r,dv),u(0,z),'actual finite branch r relation');
  const rt=times(times(r,pw(dv,2)),pw(uInv,2));
  const yt=times(times(times(t,dv),ku),pw(uInv,3));
  xeq(rt,u(0,z),'first actual r image');
  xeq(yt,times(t,dv),'first actual t image is not the literal w');
  const t2=sc(yt,lam); // second actual formula has x=r_1^2=0 and unit denominator
  xeq(times(yt,yt),u(0,z),'first actual image does not factor through O double');
  if(n===5){
   const f1=times(times(dv,ku),pw(uInv,3)),f2=sc(f1,lam);
   xeq(f1,dv,'ambient t_1/t on K');
   xeq(f2,sc(dv,lam),'ambient t_2/t on K');
   xeq(times(aadd(u0,dv),sub(f1,u0)),sub(f2,u0),'exact Lambda formula on K');
  }
  return {r1:s(rt),t1:s(yt),r2:s(rt),t2:s(t2)};
 }
 ord(M(delta,bar),g(5),'wrong dual orientations');
 ord(A(S(M(delta,delta),M(g(2),delta)),g(5)),z,'wrong CM polynomial');
 const R=ring(6),K=ring(5);
 const md=(x,j)=>{if(x[2]!==1n)throw Error('denominator expected clear');return Number((x[0]+BigInt(j)*x[1]+50n)%5n);};
 const u=x=>A(A(M(x,x),M(S(delta,g(2)),x)),g(-4)),
  du=x=>A(M(g(2),x),S(delta,g(2)));
 if(md(delta,3)!==0||md(bar,2)!==0||md(delta,2)!==2||md(u(delta),2)!==0||md(du(delta),2)!==4)
  throw Error('conjugate-place coordinate mismatch');
 return {B:R,K,residue:{delta:{i:3,delta:0,pi:'F',pi2:'F^2'},conjugate:{i:2,delta:2,pi:'V',pi2:'V^2',ambientFactorResidue:0,ambientFactorDerivative:4}}};
}
if(typeof require!=='undefined'&&require.main===module)console.log(JSON.stringify(audit(),null,2));

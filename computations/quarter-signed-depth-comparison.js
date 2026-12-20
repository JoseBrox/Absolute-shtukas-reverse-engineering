// AP-006.1: actual signed bit-cut and Smith test, no floating point.
const check=(x,s)=>{if(!x)throw Error(s)};
const cuts=(scores)=>[...new Set(scores)].sort((a,b)=>a-b);
const A=[1,1,-1,-1], B=[1,-1,1,-1], D=A.map((x,i)=>x+B[i]);
const neg=s=>s.map(x=>-x);
const ps=[2,3,5], out=[];
for(const p of ps)for(let k=0;k<=3;k++)for(let e=1;e<=3;e++){
 const n=p**e,r=p**k,N=4*e;
 const length=m=>{let i=0;while(m>1){check(m%p===0,"non-p-power");m/=p;i++}return i};
 const len=(isgood,flip)=>{
   let C=0;
   for(let x=0;x<n;x++)for(let y=0;y<n;y++){
    const v=flip?[x,r*y%n,y,0]:[x,y,r*y%n,0];
    if(isgood(v))C++;
   }
   return length(C);
 };
 // Form 8-dimensional symmetric direct sum of the two physical orientations.
 const meet=(s,t)=>len(v=>v.every((x,j)=>s[j]>=t||x===0),false)+len(v=>v.every((x,j)=>s[j]>=t||x===0),true);
 const mu=s=>{const z=cuts(s);return N*z[0]+z.slice(1).reduce((a,t,i)=>a+(t-z[i])*meet(s,t),0)};
 // The high U rank length is 4e=N; space length 2N. U jump is 2.
 const numer=s=>2*mu(s); // normalized covariance denominator 2N
 const a=numer(A),b=numer(B),d=numer(D),an=numer(neg(A)),bn=numer(neg(B)),dn=numer(neg(D));
 const r0=Math.min(e,k);
 check(a===4*r0 && b===4*r0,"positive bit covariance");
 check(d===8*e,"discrete sum covariance");
 check(an===-8*e+4*r0 && bn===an && dn===-8*e,"opposite covariances");
 let defect=(s)=>{
  const z=cuts(s);
  return 2*z.slice(1).reduce((acc,t,i)=>acc+(t-z[i])*(N-meet(s,t)-meet(neg(s),-z[i])),0);
 };
 check(defect(A)===-(a+an)&&defect(B)===-(b+bn)&&defect(D)===-(d+dn),"opposite split identity");
 check(defect(A)>=d-a-b&&defect(B)>=d-a-b,"individual defect inequalities");
 check(an<=b-d&&bn<=a-d,"literal signed add-back inequalities");
 out.push([p,k,e,a,b,d,an,bn,dn,defect(A),defect(B)]);
}
console.log("PASS",out.length,"actual finite ring cases; covariance normalizer 8e per row");
console.log(JSON.stringify(out));
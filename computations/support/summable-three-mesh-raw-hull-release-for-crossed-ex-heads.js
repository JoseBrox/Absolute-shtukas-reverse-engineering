"use strict";
const A=(ok,why)=>{if(!ok)throw Error(why);};
const pow=e=>3n**BigInt(e), abs=x=>x<0n?-x:x;
const out={baseMeshes:0,middleParents:0,regularNodeChecks:0,
  actualPhysicalTriples:0,exactThreeImageUnions:0,tupleCrossChecks:0,
  genuineSuccessorsIncluded:0,sameLowerDenominators:0,affineUpperBrackets:0,
  alphaEndpointEqualities:0,commonRightAnchorMarks:0,
  referenceHostChecks:0,disjointFlagIntervals:0,coefficientChecks:0};
const M=[[1n,-1n,0n,0n],[1n,0n,1n,-1n]];
const dot=(x,y)=>x.reduce((s,z,i)=>s+z*y[i],0n);
A(dot(M[0],M[0])===2n&&dot(M[1],M[1])===3n&&dot(M[0],M[1])===1n,"Gram");
A(dot(M[0],M[0])*dot(M[1],M[1])-dot(M[0],M[1])**2n===5n,"det");
A(M[0][1]*M[1][2]-M[0][2]*M[1][1]===-1n,"unit pivot");
out.coefficientChecks=3;
const Cw=w=>21n*w/4n, offset=w=>7n*w/4n;
const a1=[329n,329n,384n,224n], a2=[3017n,3017n,6912n,2912n];
for(let k=0;k<8;k++){
 const J=10+k,n0=27n*pow(2*k),om=n0*pow(2*(J+1))*(2n**20n),R=24n*om,L=R/256n,eta=L/32n,s0=3n*om/4n;
 const a0=(7n+BigInt(k))*R-3n*R/2n,b0=a0+3n*R;
 const e0=(16n+BigInt(k))*R+R,f0=e0-2n*R;
 const pa=(s,theta)=>a0+s-theta, pb=(s,theta)=>b0+s+theta;
 const pE=(s,theta)=>e0-s/16n-theta, pF=(s,theta)=>f0+s/16n+theta;
 const raw=(s,w,theta)=>[pE(s,theta),-pF(s,theta),pa(s-w,theta),-pb(s,theta)];
 const hold=(s,w,theta)=>{
  A(pE(s,theta)>pF(s,theta)&&pb(s,theta)>pa(s,theta)&&pa(om,theta)<pb(0n,theta),"true terminal and right anchor host gaps");
  A(s-w>5n*om/9n&&s<om&&pa(s,theta)<pa(om,theta),"true interior original head");
 };
 const at=(w,z)=>raw(s0+offset(w),w,z-Cw(w));
 const eq=(x,y)=>x.every((z,i)=>z===y[i]);
 const le=(x,y)=>x.every((z,i)=>z<=y[i]);
 const ziL=-eta/8n,ziR=eta/8n+Cw(om/(9n*n0));
 out.baseMeshes++;
 A(n0%4n===3n&&8n*om<R&&L<R/128n&&eta<L/16n,"true cofinal schedule and host parameters");
 for(let j=1;j<=J;j++){
  const n=n0*pow(2*j),w=om/n,coarse=9n*w,fine=w/9n;
  const s=s0+offset(w),sc=s0+offset(coarse),sf=s0+offset(fine),child=s-w;
  out.middleParents++;
  for(const [x,width] of [[sc,coarse],[s,w],[sf,fine],[child,w]]){
   A(x%width===0n&&x>5n*om/9n&&x<om,"actual indices and preserved leaves");
   out.regularNodeChecks++;
  }
  A(s-w>sf&&sc>s&&s>sf,"true successor between current and next original cofinal heads");
  if(j<J){A(2n*fine<w,"ordered disjoint flag intervals");out.disjointFlagIntervals++;}
  for(const theta of [-eta/8n,-eta/16n,0n,eta/16n,eta/8n]){
   const z=theta+Cw(w);
   const d0=raw(sc,coarse,theta),d=raw(s,w,theta),d1=raw(sf,fine,theta);
   const S=[d1[0],d1[1],d0[2],d1[3]],childRaw=[pE(child,theta),-pF(child,theta),pa(s-w,theta),-pb(child,theta)];
   for(const [x,width] of [[sc,coarse],[s,w],[sf,fine]])hold(x,width,theta);
   A(ziL<=z&&z<=ziR&&pa(om,theta)<pb(5n*om/9n,theta)&&pb(5n*om/9n,theta)<pb(om,theta),"original paid right anchor same under all real meshes");
   out.actualPhysicalTriples++;out.commonRightAnchorMarks++;
   A(eq(S,d0.map((v,i)=>[v,d[i],d1[i]].reduce((a,b)=>a>b?a:b))),"literal ordinary sum via the identical columns");
   out.exactThreeImageUnions++;
   A(d0[0]<d[0]&&d[0]<d1[0]&&d0[2]>d[2]&&d[2]>d1[2]&&d0[3]<d[3]&&d[3]<d1[3],"actual crossing in same physical theta");
   out.tupleCrossChecks++;
   A(le(childRaw,S)&&eq(childRaw,[...childRaw.slice(0,2),d[2],childRaw[3]]),"exact actual original successor inclusion");
   out.genuineSuccessorsIncluded++;
   const A0=at(0n,z), aw=at(w,z), bw=at(2n*w,z);
   A(eq(aw,d)&&aw.every((x,k)=>64n*(x-A0[k])===a1[k]*w),"exact lower denominator at common phase");
   out.sameLowerDenominators++;
   A(S.every((x,k)=>576n*(x-A0[k])===a2[k]*w)&&le(aw,S)&&le(S,bw),"both actual ordinary releases one enclosing bracket");
   out.affineUpperBrackets++;
   A(S[2]===bw[2],"exact dominant alpha boundary");
   out.alphaEndpointEqualities++;
  }
  for(const z of [ziL,(ziL+ziR)/2n,ziR])for(const t of [w,2n*w]){
   const x=s0+offset(t),theta=z-Cw(t);
   A(abs(theta)<=eta/8n+2n*Cw(om/(9n*n0)),"uniform compact host");
   hold(x,t,theta);
   out.referenceHostChecks++;
  }
 }
}
console.log(JSON.stringify(out,null,2));

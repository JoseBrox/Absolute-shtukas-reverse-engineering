"use strict";
// AP200–202 exact native graded basis, Tor and phase arithmetic.
function checkNative(){
 const mod=(a,m)=>(a%m+m)%m, gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a},ok=(b,s)=>{if(!b)throw Error(s)};
 let rows=0,entries=0,torCases=0,phaseCases=0,wrapCases=0,table=[];
 for(let n=1;n<=4;n++)for(let N=1;N<=n;N++){
  const M=5**n,L=5**N,g=M/L;
  for(let v of [...new Set([1,2,5,7,10,M-1,M,2*M-1])]){
   let a=0,b=0,c=0,ageD=0,ageC=0;
   for(let j=0;j<M;j++){
    const i=Math.floor(j/g),k=j%g,rd=mod(v*j,M),rc=mod(v*g*i,M);
    let x=Math.floor(v*g*i/M),y=(v*k+rc-rd)/M,z=Math.floor(v*j/M);
    ok(Number.isInteger(y)&&y>=0&&x+y===z,"invariant comparison");
    ok(M*x+rc===v*g*i&&M*y+rd===v*k+rc,"basis exponents");a+=x;b+=y;c+=z;ageD+=rd;ageC+=rc;entries++;
   }
   ok(a===g*(v*(L-1)-L+gcd(v,L))/2,"raw->intermediate");ok(c===(v*(M-1)-M+gcd(v,M))/2&&a+b===c,"raw->sat");
   ok(M*a+ageC===v*M*(M-g)/2,"carry");ok(M*b+ageD-ageC===v*M*(g-1)/2,"residual carry");
   for(let h of [...new Set([0,1,Math.max(0,g-1),g])]){
    let t=v*h;for(let P of [1,2,3]){let s=0;for(let j=0;j<M;j++){let rr=mod(v*j,M),q=Math.ceil((t-rr)/M);ok(q>=0,"tor exponent");s+=Math.min(P,q)}ok(s===Math.min(P*M,t),"tor invariants");torCases++;}
   }
   if(n===2&&N===1&&[1,5,2].includes(v))table.push({v,CtoCg:a,CgtoD:b,CtoD:c,positiveTor:v*(g-1),withW:M*v*(g-1)});rows++;
  }
  for(let d of [1,5,2]){
   for(let l of [1,2,5,2*M-1]){let v=d*l;ok(mod(-4*g*v,M)===mod((-2*d*g)*(2*l),M),"section root action");let l0=l%(2*L);ok(mod(g*d*l0-g*v,M)===0,"lower Z grading");wrapCases++;}
   for(let s=0;s<=N;s++){ok((mod(-8*d*g*5**s,M)===0)===(L<=gcd(L,8*d)*5**s),"first-two grades phase");phaseCases++;}
  }
 }
 let primitive=0;for(let M of [5,25,125])for(let i=0;i<M;i++){let c=i===0?-1:1;ok(mod(c,5)!==0,"primitive pivot");primitive++;}
 return{rows,entries,torCases,phaseCases,wrapCases,primitive,table};
}
function checkPhase(){
 const mod=(a,m)=>(a%m+m)%m,ok=(a,m)=>{if(!a)throw Error(m)};
 const mon=k=>{let a=[];for(let i=0;i<=k;i++)for(let j=0;j<=k-i;j++)a.push([i,j,k-i-j]);return a};
 const d=[1,5,2],m4=mon(4),m3=mon(3),key=x=>x.join(","),ix=new Map(m3.map((x,i)=>[key(x),i]));
 const mat=m3.map(()=>Array(m4.length).fill(0));for(let j=0;j<m4.length;j++)for(let i=0;i<3;i++){let a=m4[j];if(a[i]){let b=a.slice();b[i]--;mat[ix.get(key(b))][j]+=a[i]*d[i]}}
 let piv=[],A=mat.map(row=>row.map(x=>mod(x,5))),r=0;
 for(let c=0;c<m4.length;c++){let t=A.findIndex((a,i)=>i>=r&&a[c]);if(t<0)continue;[A[t],A[r]]=[A[r],A[t]];let u=[1,2,3,4].find(x=>mod(x*A[r][c],5)===1);A[r]=A[r].map(x=>mod(u*x,5));for(let j=0;j<A.length;j++)if(j!==r){let q=A[j][c];A[j]=A[j].map((x,i)=>mod(x-q*A[r][i],5))}piv.push(c);r++;}ok(r===10,"rank");
 const bin=(n,k)=>{let b=1;for(let j=1;j<=k;j++)b=b*(n-j+1)/j;return b};
 function expand(a,deg,L){let out=mon(deg).map(()=>0),pos=new Map(mon(deg).map((x,i)=>[key(x),i]));let [i,j,k]=a;for(let s=0;s<=j;s++)for(let t=0;t<=k;t++){let z=[i+j-s+k-t,s,t];out[pos.get(key(z))]=mod(out[pos.get(key(z))]+bin(j,s)*bin(k,t)*(-5)**(j-s)*(-2)**(k-t),L)}return out}
 let identities=0;for(let L of [5,25,125,625])for(let a of m4){let v=expand(a,4,L),dv=mat.map(row=>mod(row.reduce((x,c,i)=>x+c*v[i],0),L));let e=a.slice(),c=e[0];e[0]--;let rhs=c?expand(e,3,L).map(x=>mod(c*x,L)):m3.map(()=>0);ok(dv.join()===rhs.join(),"derivative transform");identities++;}
 return {rank:r,top:m4.length,bottom:m3.length,identities,piv};
}
console.log(JSON.stringify({native:checkNative(),phase:checkPhase()},null,2));

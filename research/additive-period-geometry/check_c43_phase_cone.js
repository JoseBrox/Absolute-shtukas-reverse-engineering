"use strict";
// AP203-205: independent determinant membership and exact valuation diagnostics.
function verifyPhaseCone(){
 const ok=(b,msg)=>{if(!b)throw Error(msg)};
 function comb(n,k){let a=[];function go(s,t){if(t.length===k){a.push(t);return}for(let i=s;i<n;i++)go(i+1,t.concat(i))}go(0,[]);return a}
 const perms={2:[[0,1,1],[1,0,-1]],3:[[0,1,2,1],[0,2,1,-1],[1,0,2,-1],[1,2,0,1],[2,0,1,1],[2,1,0,-1]]};
 function detVal(cols,rows,inds,M){let m=new Map(),l=rows.length;for(let pm of perms[l]){let e=0,u=pm[l];for(let i=0;i<l;i++){let x=cols[inds[pm[i]]][rows[i]];if(!x){u=0;break}e+=x[1];u*=x[0]}if(u)m.set(e,(m.get(e)||0)+u)}
  while(m.size){let e=Math.min(...m.keys()),u=m.get(e);m.delete(e);if(!u)continue;let r=((u%5)+5)%5;if(r!==0)return e;let y=e+M;m.set(y,(m.get(y)||0)+u/5)}return Infinity;
 }
 function minors(cols,k,M){let best=Infinity;for(let rs of comb(3,k))for(let cs of comb(cols.length,k))best=Math.min(best,detVal(cols,rs,cs,M));return best}
 const entry=(e,s=1)=>[s,e],O=null;
 let cases=0,finite=0,strict=0,phaseRows=[],pathCases=0,imageCases=0,termCases=0,pathRows=[];
 const vp=x=>{let e=0;while(x%5===0){x/=5;e++}return e};
 for(let n=1;n<=4;n++){let M=5**n;for(let h=1;h<=n;h++){let g=5**h;for(let N=1;N<=n;N++){
  for(let v of [...new Set([1,2,5,7,M-1,M,2*M,Math.floor((5**N)*N)+1])]){
   let delta=Math.min(M*h,Math.max(v,M*(h-N)+g*v));
   let A=[[entry(M*h),entry(M*N),O],[entry(v),O,entry(M*N)],[O,entry(g*v),entry(M*h+(g-1)*v,-1)]];
   let base=minors(A,2,M),B=A.concat([[entry(M*N),O,O],[O,entry(M*N),O],[O,O,entry(M*N)]]),finiteBase=minors(B,3,M);
   for(let t=Math.max(0,h-N);t<=h+1;t++){
    let q=[entry(M*t),entry(M*(N+t-h)),O];
    let actual=minors(A.concat([q]),2,M)===base,expected=M*t>=delta;ok(actual===expected,"integral Smith membership "+[M,h,N,v,t]);cases++;
    let actualF=minors(B.concat([q]),3,M)===finiteBase;ok(actualF===expected,"finite Smith membership "+[M,h,N,v,t]);finite++;
   }
  }
 }}}
 for(let n=3;n<=5;n++){let M=5**n;for(let h=2;h<n;h++)for(let h1=1;h1<h;h1++){let g=5**h,g1=5**h1,L1=M/g1,L2=M/g,N1=n-h1,N2=n-h,s=h-h1;
 for(let d of [1,5,2])for(let ell of [1,5,2*M-1]){let v=d*ell,a=3*vp(ell),delta=Math.min(M*h,Math.max(v,M*(h-N1)+g*v)),ord=Math.max(0,Math.ceil(delta/M)-h1-a);
  let zero=(h1+a>=h)|| (v<=M*(h1+a)&&v<=L2*(N2+a));ok((ord===0)===zero,"phase contact threshold");strict++;
  if(n===3&&h===2&&h1===1&&ell===1)phaseRows.push({M,g1,g2:g,L1,L2,d,v,character:s,overlap:ord,delta});
  let S=Math.min(v,M*s),ann=Math.max(M*N1-v,0);
  let pathOrd=Math.max(0,Math.ceil(S/M)-a),trueOrd=Math.max(0,Math.ceil(S/M)-N2-a),dr=M*(a+vp(v))+v-1<S;
  ok(trueOrd===Math.max(0,Math.min(s,Math.ceil(v/M))-N2-a),"true coefficient inclusion");
  if(ell===1){ok(ann>=S&&pathOrd===1&&trueOrd===0,"low path");ok(dr===(d!==5),"dr");}
  if(n===3&&h===2&&h1===1&&ell===1)pathRows.push({M,v,pathOrd,trueOrd,dr});
  pathCases++;
  for(let P of [1,2,3,N1]){
   const rho=M*s+(g-g1)*v,J=Math.ceil(M*P/rho);
   let count=0,sum=0;
   for(let i=0;i<=P;i++){const length=Math.max(0,M*P-i*rho);if(length){count++;sum+=2*g1*length}termCases++;}
   ok(count===J&&J<=P,"image degree");ok(sum===2*g1*(J*M*P-rho*J*(J-1)/2),"image length");
   imageCases++;
  }
 }}}
 return {cases,finite,strict,pathCases,imageCases,termCases,phaseRows,pathRows};
}
console.log(JSON.stringify(verifyPhaseCone(),null,2));

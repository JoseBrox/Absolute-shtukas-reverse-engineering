
const {f,q,add,mul,neg,tr,mm,show,inverse}=require("./cp397-common-holds-for-complementary-observers");
const J=[[1,0,0,0,0,0,1],[0,1,0,1,0,0,0],[1,1,1,0,0,0,0],
 [0,-1,0,0,0,1,0],[0,0,0,0,1,0,0],[-1,0,0,0,0,1,0],[0,0,0,0,0,-1,0]].map(r=>r.map(f)), Ji=inverse(J);
const specs=[[0,0,1],[0,1,1],[1,1,1],...Array.from({length:6},(_,i)=>[i,5,i<2?2:1]),...Array.from({length:3},(_,i)=>[i,6,i<2?2:1])];
const vecs=specs.map(([i,j,k])=>{const M=J.map(r=>r.map(_=>f(0)));M[i][j]=f(k);if(j===6)M[i][2]=f(-2*k);return mm(mm(J,M),Ji).flat();});
const Q=mm(vecs,tr(vecs)), n=Q.length;
const sub=(x,y)=>add(x,neg(y)), div=(a,b)=>mul(a,q(b[1],b[0]));
const L=Q.map(r=>r.map(_=>f(0))), D=[];
for(let i=0;i<n;i++){
 L[i][i]=f(1);
 D[i]=Q[i][i];for(let j=0;j<i;j++)D[i]=sub(D[i],mul(D[j],mul(L[i][j],L[i][j])));
 if(D[i][0]<=0n)throw Error("nonpositive LDL");
 for(let j=i+1;j<n;j++){let v=Q[j][i];for(let k=0;k<i;k++)v=sub(v,mul(D[k],mul(L[i][k],L[j][k])));L[j][i]=div(v,D[i]);}
}
const arr=[q(0),q(-1,3),q(1),q(-1,12),q(-1,2),q(3,2),q(1),q(0),q(-1),q(1,12),q(0),q(-1,2)];
const score=(p,t)=>{const x=p.map((v,i)=>sub(f(v),t[i]));return mm([x],mm(Q,tr([x])))[0][0];};
function floor([a,b]){let z=a/b;if(a<0n&&a%b!==0n)z--;return z;}
function isqrt(n){if(n<0n)throw Error("sqrt");if(n<2n)return n;let a=n,b=(n+1n)/2n;while(b<a){a=b;b=(a+n/a)/2n;}return a;}
const phases=[];
for(const [N,bound,wit] of [[1,3,[0,0,1,0,0,-1,0,0,-1,0,0,0]],[3,5,[0,0,3,0,-1,2,2,0,-3,0,0,-1]],[5,11,[0,0,5,0,-2,5,4,0,-5,0,0,-2]]]){
 const t=arr.map(x=>mul(x,f(N))), w=score(wit,t);
 if(show(w)!==show(f(bound)))throw Error("bad witness "+N+" score "+show(w));
 const xs=Array(n);let calls=0,leaves=0;const finals=[];
 function go(i,rem){
  calls++;if(i<0){if(rem[0]>0n)throw Error("lower point!");leaves++;finals.push(xs.slice().map(v=>Number(v)));return;}
  let cen=t[i];
  for(let j=i+1;j<n;j++)cen=sub(cen,mul(L[j][i],sub(f(xs[j]),t[j])));
  const a=floor(cen), ss=div(rem,D[i]), radius=isqrt(ss[0]/ss[1])+1n;
  for(let y=a-radius;y<=a+radius+1n;y++){
   const k=sub(f(y),cen), rr=sub(rem,mul(D[i],mul(k,k)));if(rr[0]<0n)continue;xs[i]=y;go(i-1,rr);
  }
 }
 go(n-1,f(bound));if(!leaves)throw Error("no witness via enumeration");
 phases.push({N,bound,leaves,calls,example:finals[0]});
}
console.log(JSON.stringify({phases}));

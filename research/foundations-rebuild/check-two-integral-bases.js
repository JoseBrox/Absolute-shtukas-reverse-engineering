"use strict";
// Independent AP-007.30q finite algebra: primitive product cuts and raw caps.

const A=(ok,msg)=>{if(!ok)throw Error(msg);};
const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a;};
const mat=(nr,nc,f)=>Array.from({length:nr},(_,i)=>Array.from({length:nc},(_,j)=>f(i,j)));
const eye=n=>mat(n,n,(i,j)=>i===j?1n:0n);
const trans=x=>mat(x[0].length,x.length,(i,j)=>x[j][i]);
const mul=(x,y)=>mat(x.length,y[0].length,(i,j)=>x[i].reduce((s,v,k)=>s+v*y[k][j],0n));
const det=(x)=>{let b=x.map(r=>r.slice()),old=1n,sgn=1n,m=b.length;if(m===0)return 1n;for(let i=0;i<m-1;i++){let p=i;while(p<m&&b[p][i]===0n)p++;if(p===m)return 0n;if(p!==i){[b[p],b[i]]=[b[i],b[p]];sgn=-sgn;}let c=b[i][i];for(let j=i+1;j<m;j++){for(let k=i+1;k<m;k++){const a=b[j][k]*c-b[j][i]*b[i][k];A(a%old===0n,"Bareiss");b[j][k]=a/old;}b[j][i]=0n;}old=c;}return sgn*b[m-1][m-1];};
const kron=(a,b)=>a.flatMap(x=>b.map(y=>x*y));
const mod=(a,q)=>{const x=a%q;return x<0n?x+q:x;};
const inv=(a,m)=>{let b=m,x=1n,y=0n;while(b){let k=a/b;[a,b]=[b,a-k*b];[x,y]=[y,x-k*y];}A(a===1n,"unit");return mod(x,m);};
function capLen(cols,n,p,h){if(!cols.length)return 0;const m=cols.length,q=p**BigInt(h),a=mat(n,m,(i,j)=>mod(cols[j][i],q));let tot=0;
 const vp=x=>{if(!x)return h;let s=0;while(x%p===0n){x/=p;s++;}return s;};
 for(let k=0;k<Math.min(n,m);k++){
  let br=-1,bc=-1,v=h;for(let i=k;i<n;i++)for(let j=k;j<m;j++){let w=vp(a[i][j]);if(w<v){br=i;bc=j;v=w;}}
  if(v===h)break;
  [a[k],a[br]]=[a[br],a[k]];for(let i=0;i<n;i++)[a[i][k],a[i][bc]]=[a[i][bc],a[i][k]];
  const pv=p**BigInt(v),mult=inv(a[k][k]/pv,q);
  for(let j=k;j<m;j++)a[k][j]=mod(a[k][j]*mult,q);
  for(let i=k+1;i<n;i++){A(a[i][k]%pv===0n,"minimum valuation");let c=a[i][k]/pv;for(let j=k;j<m;j++)a[i][j]=mod(a[i][j]-c*a[k][j],q);}
  tot+=h-v;
 }
 return tot;
}
function rank(cols,n){if(!cols.length)return 0;let a=mat(n,cols.length,(i,j)=>cols[j][i]),k=0;for(let j=0;j<cols.length&&k<n;j++){let z=k;while(z<n&&!a[z][j])z++;if(z===n)continue;[a[k],a[z]]=[a[z],a[k]];for(let i=k+1;i<n;i++)if(a[i][j]){const u=a[k][j],v=a[i][j];for(let c=j;c<cols.length;c++)a[i][c]=u*a[i][c]-v*a[k][c];let g=0n;for(let c=j;c<cols.length;c++)g=gcd(g,a[i][c]);if(g)for(let c=j;c<cols.length;c++)a[i][c]/=g;}k++;}return k;}

const axes=eye(2), opts=[[],[[1n,0n]],[[0n,1n]],[[1n,1n]],[[2n,1n]],[[5n,2n]],axes];
let finiteGraphCases=0,finiteRawCaps=0,positiveCaps=0,schur=0;
for(const BB of [[[1,14]],[[1,0,14,-21],[0,1,-28,35]],[[1,0,0,2,7],[0,1,0,3,-7],[0,0,1,9,14]]]){
 const B=BB.map(r=>r.map(BigInt)),m=B.length,l=B[0].length,d=m+l,bc=trans(B),T=mat(d,d,(i,j)=>i>=l&&j<l?B[i-l][j]:i===j?1n:0n);
 A(det(T)===1n,"two actual unimodular bases");
 const gram=mul(T,trans(T)).map((r,i)=>r.map((v,j)=>v+(i===j?1n:0n)));
 const lower=mul(B,trans(B)).map((r,i)=>r.map((v,j)=>v+(i===j?4n:0n)));
 A(det(gram)===2n**BigInt(l-m)*det(lower),"Schur row term");schur++;
 for(let s=0;s<19;s++){
  const R=Array.from({length:l},(_,i)=>opts[(s*s+4*i+s*i)%7]),L=Array.from({length:l},(_,i)=>opts[(2*s+5*i+i*i)%7]);
  const bCols=[],cCols=[];
  for(let i=0;i<l;i++){
   const basis=Array.from({length:d},(_,j)=>i===j?1n:0n);
   for(const r of R[i])for(const x of axes){const c=kron(T.map(row=>row[i]),kron(r,x));cCols.push(c);}
   for(const v of L[i])for(const x of axes){const c=kron(basis,kron(x,v));cCols.push(c);}
   for(const r of R[i])for(const v of L[i]){const c=kron(bc[i],kron(r,v));bCols.push(c);}
  }
  const bRank=rank(bCols,4*m),cRank=rank(cCols,4*d),top=R.reduce((a,r,i)=>a+2*r.length+2*L[i].length-r.length*L[i].length,0);
  A(cRank===bRank+top,"ordinary exact generic top projection");finiteGraphCases++;
  for(const p of [2n,3n,7n])for(let h=1;h<=4;h++){
   const bH=capLen(bCols,4*m,p,h),cH=capLen(cCols,4*d,p,h);
   A(cH===h*top+bH&&h*cRank-cH===h*bRank-bH,"same raw cap with strict primitive top sum");
   finiteRawCaps++;if(h*bRank>bH)positiveCaps++;
  }
 }
}
console.log(JSON.stringify({schur,finiteGraphCases,finiteRawCaps,positiveCaps},null,2));

// A219–220: actual odd-place pre-dlog phase and symmetric/finite-cohomological determinant checks, exact BigInt.
function run() {
 const assert=(x,msg="assert")=>{if(!x)throw Error(msg)}, mod=(x,m)=>(x%m+m)%m, eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b), comb=(n,k)=>{if(k<0||k>n)return 0n;let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n-i+1)/BigInt(i);return x}, v2=x=>{let v=0;assert(x!==0n);while(x%2n===0n){x/=2n;v++}return v};
 const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a}, inv=(a,m)=>{a=mod(a,m);let r=m,t=0n,s=1n;while(a){let q=r/a;[r,a]=[a,r-q*a];[t,s]=[s,t-q*s]}assert(r===1n);return mod(t,m)};
 const z=(r,c)=>Array.from({length:r},()=>Array(c).fill(0n)), eye=n=>z(n,n).map((r,i)=>r.map((_,j)=>BigInt(i===j))), add=(A,B)=>A.map((r,i)=>r.map((x,j)=>x+B[i][j])), sub=(A,B)=>A.map((r,i)=>r.map((x,j)=>x-B[i][j])), mul=(A,B)=>A.map(r=>Array.from({length:B[0].length},(_,j)=>r.reduce((s,x,i)=>s+x*B[i][j],0n))), join=(A,B)=>A.map((r,i)=>r.concat(B[i])), trans=A=>Array.from({length:A[0].length},(_,i)=>A.map(r=>r[i]));
 const same=(A,B)=>A.every((r,i)=>r.every((x,j)=>x===B[i][j]));
 function smith(A,rank,prec=24){let m=1n<<BigInt(prec);A=A.map(r=>r.map(x=>mod(x,m)));let out=[];
  for(let k=0;k<Math.min(A.length,A[0].length);k++){let d=m,ii=-1,jj=-1;for(let i=k;i<A.length;i++){for(let j=k;j<A[0].length;j++){let v=A[i][j];if(v&&(v&-v)<d){d=v&-v;ii=i;jj=j}if(d===1n)break}if(d===1n)break}if(d===m)break;
   [A[k],A[ii]]=[A[ii],A[k]];for(let r of A)[r[k],r[jj]]=[r[jj],r[k]];
   let u=inv(A[k][k]/d,m/d);A[k]=A[k].map(x=>mod(x*u,m));for(let i=k+1;i<A.length;i++){assert(A[i][k]%d===0n);let q=A[i][k]/d;if(q)for(let j=k;j<A[0].length;j++)A[i][j]=mod(A[i][j]-q*A[k][j],m)}out.push(v2(d));
  }
  assert(out.length===rank,"rational rank");return out;
 }
 const act=(k,s,t,w)=>Array.from({length:k+1},(_,i)=>Array.from({length:k+1},(_,j)=>i>=j?BigInt(w)*comb(k-j,i-j)*BigInt(s)**BigInt(i-j)*BigInt(t)**BigInt(j):0n));
 const morph=(k,m,n,a)=>Array.from({length:k+1},(_,i)=>Array.from({length:k+1},(_,j)=>i>=j?comb(k-j,i-j)*BigInt(n)**BigInt(k-i)*BigInt(a)**BigInt(i-j)*BigInt(m)**BigInt(j):0n));
 const push=(k,As)=>{let n=3*k+1,M=z(n,n);for(let c=0;c<3;c++){let ids=Array.from({length:k},(_,i)=>c*k+i).concat([3*k]);for(let j=0;j<k;j++)for(let i=0;i<=k;i++)M[ids[i]][ids[j]]=As[c][i][j]}M[3*k][3*k]=As[0][k][k];return M};
 function rel(p,F,I){let Ip=eye(I.length),S=z(I.length,I.length);for(let j=0;j<p;j++){S=add(S,Ip);Ip=mul(Ip,I)}return join(sub(eye(I.length),Ip),sub(F,S))}
 const total=a=>a.reduce((s,x)=>s+x,0), idx=(R,rank,f)=>total(smith(R.concat(f),rank+f.length))-total(smith(R,rank));
 const cp=[[3,96,215],[5,215,96],[7,119,215],[17,119,215],[43,215,96]];
 let rows=[];
 for(let [p,A,C] of cp){let prime=BigInt(p),a=BigInt(A),c=BigInt(C);assert(a%prime===0n&&a%(prime*prime)!==0n);
  let u=mod(16n*c*inv(a/prime,prime),prime),r=BigInt((p-1)&-(p-1));let phase=mod(u*u,prime),ord=1;for(let v=phase;v!==1n;v=mod(v*phase,prime))ord++;
  let m=p===5||p===17?2:1,odd=BigInt(ord)&-BigInt(ord);assert(odd===BigInt(m),"phase order");
  for(let k of [2,4,6,8]){let n=3*k+1,h=k+1,e=m-1;
   let fs=[act(k,0,p,p),act(k,0,p,p),act(k,(p-1)*e/m,p,p)],is=[act(k,2,1,1),act(k,2*p,1,1),act(k,4,1,1)];
   let F=push(k,fs),I=push(k,is),FW=act(k,0,p,p),IW=act(k,2*m,1,1);
   let P=z(h,n);for(let i=0;i<3;i++){let M=morph(k,m,[1,p,2][i],i===2?e:0);for(let j=0;j<k;j++)for(let t=0;t<h;t++)P[t][i*k+j]=M[t][j]}P[k][3*k]=BigInt(m)**BigInt(k);
   assert(same(mul(P,F),mul(FW,P))&&same(mul(P,I),mul(IW,P)),"equivariance");
   let ex=Array.from({length:h},(_,j)=>m===2?Math.min(k-j,2*j):0).sort((a,b)=>a-b);assert(eq(smith(P,h),ex));
   let R=rel(p,F,I),RW=rel(p,FW,IW),ft=z(1,2*n),fw=z(1,2*h);ft[0][n]=1n;ft[0][n+k]=BigInt(p)**BigInt(k);ft[0][n+2*k]=2n**BigInt(k);fw[0][h]=1n;
   assert(same(mul(R,sub(F,eye(n)).concat(sub(I,eye(n)))),z(n,n)),"complex");
   assert(idx(R,n-3,ft)===0&&idx(RW,h-1,fw)===0,"primitive top");
   let top=z(3,2*n);for(let i=0;i<3;i++)top[i][n+i*k]=1n;
   let topindex=idx(R,n-3,top);
   let tu=total(smith(sub(F,eye(n)).concat(sub(I,eye(n))),n)),su=total(smith(R,n-3)),tw=total(smith(sub(FW,eye(h)).concat(sub(IW,eye(h))),h)),sw=total(smith(RW,h-1));
   let RR=R.concat(join(P,z(h,n)),join(z(h,n),P)),f2=z(2,2*n);f2[0][n+k]=1n;f2[1][n+2*k]=1n;
   let ki=idx(RR,4*k,f2),k1=idx(RR,4*k,[f2[0]]),k2=idx(RR,4*k,[f2[1]]);
   assert(k1===0&&ki===k2);
   if(k===4){assert(topindex===0&&ki===(m===2?2:0));rows.push({p,phase:m,unit:Number(u),smith:ex,topIndex:topindex,kerIndex:ki,torsionLengths:[tu,su,tw,sw]})}
  }
 }
 assert(eq(rows.map(x=>x.torsionLengths),[[20,11,5,4],[27,17,10,8],[22,11,5,4],[38,22,15,11],[20,11,5,4]]));
 return {cases:20,rows};
}
console.log(JSON.stringify(run(),null,2));

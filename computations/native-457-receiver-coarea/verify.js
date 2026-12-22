#!/usr/bin/env node
'use strict';
const fs=require('node:fs'),path=require('node:path'),{createHash}=require('node:crypto');

// Track row/column operations for these two right-hand sides only. All
// multiplication checks use the unreduced original matrix C.
function solveReceiver(r){
const C=r.C.map(a=>a.map(BigInt)), M=C.map(a=>a.slice()), n=M.length;
const R=r.receiver.map(BigInt), B=r.added.map(BigInt), right=R.slice(), bottom=B.slice();
const rows=[],cols=[]; let det=1n;
function gcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a;}
function eg(x,y){let s=1n,t=0n,u=0n,v=1n;while(y){const q=x/y;[x,y]=[y,x-q*y];[s,u]=[u,s-q*u];[t,v]=[v,t-q*v]}return x<0n?[-s,-t]:[s,t];}
function mix(x,i,j,a,b,c,d){const u=x[i],v=x[j];x[i]=a*u+b*v;x[j]=c*u+d*v;}
function remember(list,i,j,a,b,c,d){list.push([i,j,a,c,b,d]);}
for(let k=0;k<n;k++){
 const nr=Array(n).fill(0), nc=nr.slice();for(let i=k;i<n;i++)for(let j=k;j<n;j++)if(M[i][j]){nr[i]++;nc[j]++;}
 let a=-1,b=-1,best=Infinity;
 search:for(let i=k;i<n;i++)if(nr[i])for(let j=k;j<n;j++)if(nc[j]){const q=(nr[i]-1)*(nc[j]-1);if(q<best&&(M[i][j]===1n||M[i][j]===-1n)){a=i;b=j;best=q;if(!q)break search;}}
 if(a<0){let z=null,score=Infinity;
   for(let i=k;i<n;i++)if(nr[i])for(let j=k;j<n;j++)if(M[i][j])for(let l=j+1;l<n;l++)if(M[i][l]&&nc[j]+nc[l]<score&&gcd(M[i][j],M[i][l])===1n){z=[0,i,j,l];score=nc[j]+nc[l];}
   for(let i=k;i<n;i++)if(nc[i])for(let j=k;j<n;j++)if(M[j][i])for(let l=j+1;l<n;l++)if(M[l][i]&&nr[j]+nr[l]<score&&gcd(M[j][i],M[l][i])===1n){z=[1,i,j,l];score=nr[j]+nr[l];}
   if(!z)throw Error('no unit pivot '+k);const [h,i,j,l]=z;
   if(!h){const x=M[i][j],y=M[i][l],[s,t]=eg(x,y);for(const q of M)mix(q,j,l,s,t,-y,x);mix(bottom,j,l,s,t,-y,x);remember(cols,j,l,s,t,-y,x);a=i;b=j;}
   else{const x=M[j][i],y=M[l][i],[s,t]=eg(x,y),p=M[j],q=M[l];M[j]=p.map((v,k)=>s*v+t*q[k]);M[l]=p.map((v,k)=>-y*v+x*q[k]);mix(right,j,l,s,t,-y,x);remember(rows,j,l,s,t,-y,x);a=j;b=i;}
 }
 if(a!==k){[M[a],M[k]]=[M[k],M[a]];mix(right,a,k,0n,1n,1n,0n);remember(rows,a,k,0n,1n,1n,0n);det=-det;}
 if(b!==k){for(const q of M)mix(q,b,k,0n,1n,1n,0n);mix(bottom,b,k,0n,1n,1n,0n);remember(cols,b,k,0n,1n,1n,0n);det=-det;}
 const d=M[k][k];if(d!==1n&&d!==-1n)throw Error('bad unit pivot '+k);det*=d;
 const support=[];for(let j=k+1;j<n;j++)if(M[k][j])support.push(j);
 for(let i=k+1;i<n;i++)if(M[i][k]){const c=-M[i][k]*d;for(const j of support)M[i][j]+=c*M[k][j];M[i][k]=0n;mix(right,k,i,1n,0n,c,1n);remember(rows,k,i,1n,0n,c,1n);}
 for(const j of support){const c=-M[k][j]*d;M[k][j]=0n;mix(bottom,k,j,1n,0n,c,1n);remember(cols,k,j,1n,0n,c,1n);}
}
const u=bottom.map((x,i)=>x*M[i][i]), lambda=right.map((x,i)=>x*M[i][i]);
for(const op of rows.reverse())mix(u,...op);
for(const op of cols.reverse())mix(lambda,...op);
const dot=(a,b)=>a.reduce((z,x,i)=>z+x*b[i],0n);
if(det!==1n||C.some((a,i)=>dot(a,lambda)!==R[i])||B.some((b,i)=>C.reduce((z,a,j)=>z+u[j]*a[i],0n)!==b))throw Error('failed exact inverse multiplication');
if(dot(u,R)||dot(B,lambda))throw Error('nonzero Schur complement');
return {u,lambda};
}

function metricReceipt(r,solve){
 const {u,lambda}=solve(r);
 const pm=[4,5,6,7,0,1,2,3,10,11,8,9,13,12,15,14];
 const check=(v,s)=>{if(!v)throw Error(s);};
 const ord=[0,0,0,0,1,1,1,1,2,2,3,3,4,5,6,7];
 check(r.slots.length===16&&r.slots.every((z,i)=>z.type===ord[i]&&z.raw===(z.type<4?44:96)), 'wrong primary stock');
 const gcd=(a,b)=>{if(a<0n)a=-a;while(b)[a,b]=[b,a%b];return a;};
 function q(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error('zero rational denominator');if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g];}
 const z=q(0),one=q(1), plus=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]), neg=a=>q(-a[0],a[1]),
  minus=(a,b)=>plus(a,neg(b)), times=(a,b)=>q(a[0]*b[0],a[1]*b[1]), divide=(a,b)=>q(a[0]*b[1],a[1]*b[0]),
  equals=(a,b)=>a[0]===b[0]&&a[1]===b[1], str=a=>a[1]===1n?String(a[0]):String(a[0])+'/'+String(a[1]);
 const arr=(n,f)=>Array.from({length:n},(_,i)=>f(i)), unit=n=>arr(n,i=>arr(n,j=>i===j?one:z)),
       zero=n=>arr(n,()=>arr(n,()=>z)), dot=(a,b)=>a.reduce((t,v,i)=>plus(t,times(v,b[i])),z),
       tr=(A,n=A[0]?.length??0)=>arr(n,j=>A.map(row=>row[j])),
       mul=(A,B)=>{const bt=tr(B);return A.map(row=>bt.map(col=>dot(row,col)));},
       sub=(A,B)=>A.map((row,i)=>row.map((v,j)=>minus(v,B[i][j]))),
       scale=(A,c)=>A.map(row=>row.map(v=>times(v,c))),
       zeroMatrix=A=>A.every(row=>row.every(v=>!v[0])),
       trace=A=>A.reduce((t,row,i)=>plus(t,row[i]),z),
       int=a=>{check(a[1]===1n,'nonintegral multiplicity');return Number(a[0]);};
 function elimination(A,invert=false){
   const n=A.length, M=invert?A.map((v,i)=>v.concat(unit(n)[i])):A.map(v=>v.slice()),
       width=M[0]?.length??0;let rank=0, det=one;
   if(invert)check(n===0||width===2*n,'not square for inversion');
   const use=invert?n:width;
   for(let j=0;j<use&&rank<n;j++){
     const i=M.findIndex((v,i)=>i>=rank&&v[j][0]);
     if(i<0){if(invert)throw Error('degenerate word Gram');continue;}
     if(i!==rank){[M[i],M[rank]]=[M[rank],M[i]];det=neg(det);}
     const p=M[rank][j];det=times(det,p);M[rank]=M[rank].map(v=>divide(v,p));
     for(let i=0;i<n;i++)if(i!==rank&&M[i][j][0]){
        const v=M[i][j];M[i]=M[i].map((x,k)=>minus(x,times(v,M[rank][k])));
     }
     rank++;
   }
   return {rank,det,inv:invert?M.map(v=>v.slice(n)):null};
 }
 function graphGram(d,sign){return arr(d,i=>arr(d,j=>d===1?(i===j?one:z):plus(i===j?one:z,sign?q(-1,5):one)));}
 function buildSlots(){
   let po=0,xo=0;
   const slots=r.slots.map((slot,i)=>{
     const graph=slot.raw===44?16:slot.raw, cuts=arr(graph/4,j=>[4*j,4]).concat(arr(slot.raw-graph,j=>[graph+j,1]));
     const kept=cuts.map(([offset,d])=>({offset,d,P:[],X:[],u:[],l:[],rhs:[],b:[]}));
     for(const side of ['P','X'])for(const row of slot[side]){
       const blocks=kept.filter(({offset,d})=>row.slice(offset,offset+d).some(Boolean));
       check(blocks.length===1,'old endpoint basis not componentwise supported');
       const a=blocks[0];a[side].push(row.slice(a.offset,a.offset+a.d).map(v=>q(v)));
       if(side==='P'){a.u.push(q(u[po]));a.rhs.push(q(r.receiver[po++]));}
       else{a.l.push(q(lambda[xo]));a.b.push(q(r.added[xo++]));}
     }
     for(const a of kept){
       const G=graphGram(a.d,slot.type&1), pp=mul(mul(a.P,G),tr(a.P,a.d)), xx=mul(mul(a.X,G),tr(a.X,a.d));
       const physical=(B,c)=>arr(a.d,j=>dot(B.map(x=>x[j]),c));
       a.up=physical(a.P,a.u);a.bp=physical(a.X,a.b);a.G=G;a.pp=pp;a.xx=xx;
       a.pi=elimination(pp,true);a.xi=elimination(xx,true);
     }
     return kept;
   });
   check(po===456&&xo===456,'wrong old endpoint dimensions');
   return slots;
 }
 const slots=buildSlots(), census=[];
 let pd=one,xd=one,su=z,qu=z,sl=z,sl2=z,t0=0,t3=0,t1=0;
 for(const [i,B] of slots.entries()){
   const J=slots[pm[i]];check(B.length===J.length,'wrong mate component count');
   let a0=0,a3=0,a1=0;
   for(const [k,a] of B.entries()){
     const b=J[k],d=a.P.length;
     check(a.d===b.d&&zeroMatrix(sub(mul(a.G,b.G),unit(a.d))),'word Gram on opposite component not reciprocal');
     for(const [j,row] of a.X.entries())check(equals(dot(row,b.up),a.l[j]),'receiver is not the literal signed covector');
     for(const [j,row] of a.P.entries())check(equals(neg(dot(row,b.bp)),a.rhs[j]),'added old column has wrong literal mate');
     pd=times(pd,a.pi.det);xd=times(xd,a.xi.det);
     su=plus(su,d?dot(a.u,mul(a.pp,tr([a.u])).map(x=>x[0])):z);
     sl=plus(sl,a.X.length?dot(a.l,mul(a.xi.inv,tr([a.l])).map(x=>x[0])):z);
     let Q=zero(d);
     if(d&&b.X.length){const A=mul(a.P,tr(b.X,a.d));Q=mul(mul(mul(a.pi.inv,A),b.xi.inv),tr(A));}
     const E=unit(d),QQ=mul(Q,Q);
     check(zeroMatrix(mul(mul(Q,sub(Q,E)),sub(scale(Q,q(4)),scale(E,q(3))))),'wrong signed cross-pair spectrum');
     const rank=elimination(Q).rank,m=int(times(q(4),minus(q(rank),trace(Q)))),n=rank-m,j=d-rank;
     check(Math.min(m,n,j)>=0,'invalid spectral multiplicity');a0+=j;a3+=m;a1+=n;
     if(d){
       const pi=scale(sub(scale(Q,q(7)),scale(QQ,q(4))),q(1,3)), col=tr([a.u]);
       qu=plus(qu,dot(a.u,mul(mul(a.pp,pi),col).map(y=>y[0])));
       sl2=plus(sl2,dot(a.u,mul(mul(a.pp,Q),col).map(y=>y[0])));
     }
   }
   census.push([a0,a3,a1]); t0+=a0;t3+=a3;t1+=a1;
 }
 check(t0===276&&t3===24&&t1===156&&equals(sl,sl2),'wrong core pairing census or receiver norm');
 const J2=divide(xd,pd), Jborder=times(J2,times(plus(one,su),plus(one,sl)));
 check(str(J2)==='1/1000000000000','wrong old word-metric covolume ratio');
 check(str(su)==='12186894132867873498826196532170271561/5'&&str(qu)==='1854893033769800128127394564684229626'&&str(sl)==='3709763400442921512177616221858711623/2','wrong exact receiver terms');
 check(str(Jborder)==='180841975276743246879414897498596465858203968999128780691223883036524619/40000000000','wrong unit-extension border volume');
 return {perSlotSquaredSingularMultiplicityOrder:['0','3/4','1'],perSlotSquaredSingularMultiplicities:census,
  squaredSingularMultiplicities:{'0':t0,'3/4':t3,'1':t1},receiver:{sourceVectorSquaredNorm:str(su),sourceQuotientSquaredNorm:str(qu),targetCovectorSquaredNorm:str(sl)},
  known456SquaredJacobian:str(J2),conditional457Border:{normalization:'orthogonal unit added scalar lines',rank456VolumeSquared:str(Jborder)}};
}

if(process.argv.length!==3)throw Error('usage: node verify.js REPOSITORY_ROOT');
const dir=path.join(path.resolve(process.argv[2]),'research','intrinsic-comparison');
const nativePin='759be211f6c56c283e7ea868634e2ea6fff217f1';
const nativeBytes=fs.readFileSync(path.join(dir,'sixteen-letter-fixed-UW-integral-signed-second-head.js'));
const h=createHash('sha1').update('blob '+nativeBytes.length+'\0').update(nativeBytes).digest('hex');
if(h!==nativePin)throw Error('wrong released native replay blob');
const native=nativeBytes.toString('utf8'), anchor=' const tr22=[2,5,7]', output='console.log(JSON.stringify(result,null,2));';
if(native.split(anchor).length!==2||native.split(output).length!==2)throw Error('wrong native replay anchors');
// Run the checked original 456/border release and return before the separate
// 458 construction. Full matrix data remain in this process only.
const payload='\n const _receipt={slots:R.map(j=>({type:j.a,raw:N[j.a],P:p[j.a],X:x[j.a]})),C,receiver:Crecv.map(w=>w[456]).slice(0,456),added:Crecv[456].slice(0,456)};\n'+
 ' return {receiverMetricReplay:('+metricReceipt.toString()+')(_receipt,('+solveReceiver.toString()+'))};\n';
const program=native.replace(anchor,payload+anchor).replace(output,'console.log(JSON.stringify(result.repairedSecond.receiverMetricReplay,null,2));');
process.argv[2]=dir;
new Function('require',program)(require);

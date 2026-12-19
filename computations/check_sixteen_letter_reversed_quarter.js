console.log(JSON.stringify((()=>{
const vals=[-3,-1,1,3], bits=x=>x>0;
const rows=[]; for(const a of vals)for(const b of vals)for(const c of vals)for(const d of vals)rows.push([a,b,c,d]);
const full=255, v6=[65,2,4,8,16,32], v7=v6.concat(128);
const mask=([a,b,c,d],i,j)=>bits([a,b,c,d][i])&&bits([a,b,c,d][j]);
const generators=(r,i,j)=>mask(r,i,j)?v7:v6;
const dim=(gs,cols)=>gs.filter(g=>(g&cols)===g).length;
const tau=(r,i,j,k)=>{let x=r.slice();if(bits(x[i]))[x[j],x[k]]=[x[k],x[j]];return x;};
const count=(f)=>rows.reduce((s,r)=>s+f(r),0), levels=15, neg=3;
const inBin=(v,m)=>(m>>vals.indexOf(v))&1, pop=x=>x.toString(2).split('1').length-1;
function ok(x){if(!x)throw Error('assertion');}
let permutations=0, productTests=0;
for(const [i,j,k] of [[0,1,2],[1,0,2]]) {
 for(const r of rows) {
   const y=tau(r,i,j,k); ok(tau(y,i,j,k).join()==r.join()&&y[3]===r[3]);
   ok(mask(r,i,j)===mask(y,i,k));
   ok(generators(r,i,j)===generators(y,i,k));
   if(!bits(r[i])) ok(y.join()==r.join());
   permutations++;
 }
 for(let a=1;a<=neg;a++)for(let b=1;b<=levels;b++)for(let d=1;d<=levels;d++){
   const lhs=count(r=>inBin(r[i],a)*inBin(r[j],b)*inBin(r[3],d)*dim(generators(r,i,k),full));
   const rhs=count(r=>inBin(r[i],a)*dim(generators(r,i,k),full));
   ok(16*lhs===rhs*pop(b)*pop(d)); productTests++;
 }
}
const D=r=>r[0]+r[1]>-3?full:0;
const Dp=r=>r[0]===-3&&r[1]===-3?2:r[0]===-1&&r[1]===1?127:D(r);
const lowNeg=r=>r[0]<0&&r[1]<0&&D(r)===0;
const U=r=>generators(r,0,1);
const dimU=count(r=>U(r).length), dimB=count(r=>(r[1]<0)*U(r).length);
let rectChecks=0;
for(let a=1;a<=neg;a++)for(let b=1;b<=neg;b++){
 const matches=count(r=>inBin(r[0],a)*inBin(r[1],b)*U(r).length);
 ok(8*matches===dimB*pop(a)*pop(b)); rectChecks++;
}
const dimR=count(r=>lowNeg(r)*8), UR=count(r=>lowNeg(r)*U(r).length);
const UD=count(r=>dim(U(r),D(r))), UDp=count(r=>dim(U(r),Dp(r)));
const W=count(r=>lowNeg(r)*dim(U(r),Dp(r)));
const dimD=count(r=>pop(D(r))), dimDp=count(r=>pop(Dp(r)));
ok(dimD===dimDp && UD<UDp && W===UDp-UD && W>=UR+UDp-dimU);
const checkPrimitivity=(gs)=>{let support=0;for(const g of gs){ok(g&&!(support&g));support|=g;}};
for(const r of rows)for(const cut of [D(r),Dp(r),lowNeg(r)?Dp(r):0])checkPrimitivity(U(r).filter(g=>(g&cut)===g));
return {physicalWordBlocks:16, coordinates:8*rows.length, permutations,productTests,rectChecks,
        dimU, dimB, dimR, UR, dimD, dimDp, UD, UDp, W,
        arithmetic:[2,3,5].flatMap(p=>[1,2,7].map(h=>[p,h,h*UD,h*UDp,h*W]))};
})(),null,2));

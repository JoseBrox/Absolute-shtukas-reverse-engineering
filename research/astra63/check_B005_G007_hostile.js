"use strict";
const A=require("node:assert/strict"), range=n=>Array.from({length:n},(_,i)=>i);
const v=[[1,0],[1,2],[0,1],[1,-1]], col=[[0,0],[1,0],[0,1],[1,1]];
const pars=[[8,1,4],[7,2,4],[11,4,4],[12,5,4]];
const det=(a,b)=>a[0]*b[1]-a[1]*b[0], mod=(n,p)=>(n%p+p)%p;
const perm=s=>s.length?s.flatMap(a=>perm(s.filter(b=>a!==b)).map(t=>[a,...t])):[[]];
const path=(N,b=pars)=>range(4).flatMap(j=>range(N).flatMap(i=>range(N).map(k=>
 {const [h,u,w]=b[j];return {j,i,k,z:h-u*i-w*k};}))).sort((a,b)=>
 b.z-a.z||a.i+a.k-b.i-b.k||a.j-b.j||a.i-b.i);
const mrank=(ids,p)=>{
 let u=ids.filter(i=>v[i].some(x=>p?mod(x,p)!==0:x!==0));
 if(!u.length)return 0;
 return u.some(j=>u.some(k=>p?mod(det(v[j],v[k]),p)!==0:det(v[j],v[k])!==0))?2:1;
};
const pv=(a,p)=>{let b=Math.abs(a),k=0;if(!b)throw Error("zero det");while(b%p===0){b/=p;k++;}return k;};
const atom=(N,{j,i,k},pi,rho)=>(col[j][0]?pi[i]:i)*N+(col[j][1]?rho[k]:k);
function profile(N,paths,pi,rho,p){
 const labs=range(N*N).map(()=>[]);
 let rank=0;
 return paths.map(c=>{
   const z=labs[atom(N,c,pi,rho)],old=mrank(z,p);
   z.push(c.j);rank+=mrank(z,p)-old;return rank;
 });
}
const N=4, paths=path(N),rev=range(N).reverse(), ranks=[0,2,3].map(p=>profile(N,paths,rev,rev,p));
let coordinateChecks=0,strictComparisons=0;
for(const pi of perm(range(N)))for(const rho of perm(range(N)))for(const [i,p] of [0,2,3].entries()){
 const rs=profile(N,paths,pi,rho,p);
 rs.forEach((v,j)=>{A(v<=ranks[i][j]);coordinateChecks++;if(v<ranks[i][j])strictComparisons++;});
}
const b=range(N*N).map(()=>[]), count=[0,0,0,0], tally=[0,0,0,0], W=[Array(4).fill(0),Array(4).fill(0)];
for(const c of paths){
 const a=b[atom(N,c,rev,rev)],R=mrank(a.map(z=>z.j),0);
 if(mrank([...a.map(z=>z.j),c.j],0)>R){a.push(c);count[c.j]++;}
}
for(const a of b){
 A.equal(a.length,2);
 const [j,k]=a.map(x=>x.j);
 const t=Math.abs(det(v[j],v[k]));tally[t]++;
 const X=Math.abs(v[j][0]*v[k][1]),Y=Math.abs(v[k][0]*v[j][1]);
 A((3*X)%(X+Y)===0&&(3*Y)%(X+Y)===0);
 W[0][j]+=3*X/(X+Y);W[1][k]+=3*X/(X+Y);
 W[0][k]+=3*Y/(X+Y);W[1][j]+=3*Y/(X+Y);
}
A.deepEqual(count,[9,8,8,7]); A.deepEqual(tally,[0,8,6,2]);
A.deepEqual(W,[[27,2,0,19],[0,22,24,2]]);
for(let j=0;j<4;j++)A.equal(W[0][j]+W[1][j],3*count[j]);
for(const r of W)A.equal(r.reduce((a,b)=>a+b,0),48);
const lower=[1,2].map(i=>{
 const z=ranks[0].map((x,j)=>x-ranks[i][j]);const m=Math.max(...z);return [m,1+z.indexOf(m)];
});
A.deepEqual(lower,[[5,25],[1,15]]);
let priceChecks=0,s=63;const nr=n=>{s=s*48271%2147483647;return s%n;};
for(let l=0;l<100;l++){
 const c=range(4).map(()=>[nr(31)-18,1+nr(6),1+nr(7)]);
 function amt({j,i,k}){return c[j][0]-c[j][1]*i-c[j][2]*k;}
 const all=range(N*N).map(()=>[]);
 for(const x of paths)all[atom(N,x,rev,rev)].push(x);
 for(const p of [2,3,5]){
   let target=0,price=0,cost=0;
   for(let j=0;j<b.length;j++){
     const [a,c]=b[j];target+=amt(a)+amt(c);cost+=pv(det(v[a.j],v[c.j]),p);
     const S=all[j]; let best=-Infinity;
     for(let i=0;i<4;i++)for(let k=i+1;k<4;k++){
       const q=det(v[S[i].j],v[S[k].j]);
       if(q)best=Math.max(best,amt(S[i])+amt(S[k])-pv(q,p));
     }
     price+=best;
   }
   A(target-price<=cost);priceChecks++;
 }
}
const frames=[
 [[1,0],[0,1]],[[0,1],[1,0]],[[1,1],[0,1]],[[1,0],[1,1]],
 [[2,1],[1,1]],[[-1,0],[1,-1]],[[1,2],[-1,-1]],[[0,-1],[1,2]]
];
for(const f of frames)A.equal(Math.abs(det(f[0],f[1])),1);
function tensor(f,g,{j,i,k},colours=col){
 return v[j].flatMap(a=>range(2).flatMap(x=>range(2).map(y=>a*f[colours[j][0]][x][i]*g[colours[j][1]][y][k])));
}
function gcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a;}
function rankExact(cols,p){
 const t=cols.map(c=>c.map(x=>p?BigInt(mod(x,p)):BigInt(x))), P=BigInt(p);
 let r=0;
 for(let j=0;j<8;j++){
    const i=t.findIndex((v,i)=>i>=r&&v[j]!==0n);
    if(i<0)continue;
    [t[i],t[r]]=[t[r],t[i]];
    for(let k=r+1;k<t.length;k++)if(t[k][j]){
      const x=t[r][j],y=t[k][j];
      for(let m=j;m<8;m++){
        t[k][m]=x*t[k][m]-y*t[r][m];
        if(p)t[k][m]=(t[k][m]%P+P)%P;
      }
      if(!p){
       const g=t[k].reduce(gcd,0n);
       if(g>1n)t[k]=t[k].map(a=>a/g);
      }
    }
    r++;
 }
 return r;
}
const path2=path(2),opp=[0,2,3].map(p=>profile(2,path2,[1,0],[1,0],p)); let rawChecks=0;
for(const f of frames)for(const g of frames)for(const [j,p] of [0,2,3].entries()){
 const cols=[];
 path2.forEach((x,i)=>{
   cols.push(tensor([frames[0],f],[frames[0],g],x));
   A(rankExact(cols,p)<=opp[j][i]);rawChecks++;
 });
}

/* E antialignment compares ranks with the SAME genuine noncoordinate
 * three-colour F packet held fixed, not with a replacement F frame. */
const c3=[[0,0],[1,1],[0,2],[1,0]], threeSets=[[0,1,3],[0,3,7],[1,2,4],[0,4,5]];
let onePacketChecks=0;
for(const inds of threeSets)for(const p of [0,2,3]){
 const F=inds.map(i=>frames[i]), optimal=[];
 const top=path2.map(x=>{optimal.push(tensor([frames[0],frames[1]],F,x,c3));return rankExact(optimal,p);});
 for(const K of frames){
   const test=[];
   for(const [i,x] of path2.entries()){
     test.push(tensor([frames[0],K],F,x,c3));
     A(rankExact(test,p)<=top[i]);onePacketChecks++;
   }
 }
}
// Three-colour boundary:
// All pairs of E half-spaces are primitive
// complements. Three half-sets in a common coordinate E frame cannot
// be pairwise disjoint; finite controls check the exact primitive foil.
const lines=[[1,0],[0,1],[1,1]];
for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)A.equal(Math.abs(det(lines[i],lines[j])),1);
let threeColourCoordinate=0;
for(let a=0;a<16;a++)for(let b=0;b<16;b++)for(let c=0;c<16;c++){
 const hw=x=>x.toString(2).replaceAll("0","").length;
 if(hw(a)===2&&hw(b)===2&&hw(c)===2){
    A((a&b)||(a&c)||(b&c));threeColourCoordinate++;
 }
}
console.log(JSON.stringify({coordinateChecks,strictComparisons,rawChecks,priceChecks,onePacketChecks,threeColourCoordinate,
 selectedMinorCounts:tally.slice(1),selectedColumnCounts:count,wDenominator:48,wNumerators:W,
 binaryNativeGaps:{p2:lower[0],p3:lower[1]}}));

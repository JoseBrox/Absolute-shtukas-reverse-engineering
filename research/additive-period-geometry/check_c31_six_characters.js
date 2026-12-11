"use strict";
// Necessary-condition test only. AP148/A214/A218 fixed fiber; no construction of global F7/F8.
function marked(M=128) {
 const mod=(a,m=M)=>((a%m)+m)%m, id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j))), zero=(n,m)=>Array.from({length:n},()=>Array(m).fill(0));
 const mul=(A,B,m=M)=>A.map(r=>B[0].map((_,j)=>mod(r.reduce((s,x,i)=>s+x*B[i][j],0),m)));
 const add=(A,B,s=1,m=M)=>A.map((r,i)=>r.map((v,j)=>mod(v+s*B[i][j],m)));
 const inv=(x,m)=>{for(let a=1;a<m;a++)if(mod(a*x,m)===1)return a;throw Error("nonunit")};
 const inv2=(g,m=M)=>{let [[a,b],[c,d]]=g;let q=inv(a*d-b*c,m);return [[d,-b],[-c,a]].map(r=>r.map(x=>mod(q*x,m)))};
 const choose=(n,k)=>{let r=1;for(let i=1;i<=k;i++)r=r*(n-i+1)/i;return r};
 const dual=(g,m=M)=>{let [[a,b],[c,d]]=inv2(g,m),S=zero(5,5);for(let j=0;j<5;j++)for(let i=0;i<=4-j;i++)for(let l=0;l<=j;l++)S[j][i+l]=mod(S[j][i+l]+choose(4-j,i)*a**(4-j-i)*c**i*choose(j,l)*b**(j-l)*d**l,m);return S};
 const chi=g=>mod(g[0][1]/2,2), r0=g=>mod(Math.floor(g[0][1]/4)+Math.floor((g[1][1]-1)/4),2);
 const emu=g=>mod(g[0][1]/2+2*((g[1][1]-1)/2)*(1-chi(g)),4);
 const G=[[[1,0],[2,1]],[[7,0],[0,1]],[[5,0],[0,1]],[[1,0],[0,5]],[[1,2],[0,1]]],v=[[0,0,0,0,0],[0,0,0,0,0],[0,4,4,0,0],[0,0,0,0,0],[0,0,0,1,4]];
 const q=[id(2)], tab=new Map([[id(2).flat().join(),Array(5).fill(0)]]);
 for(let i=0;i<q.length;i++){let g=q[i],x=tab.get(g.flat().join());if(mod(x[3]-emu(g),4)!==0||x[2]%2)throw Error("section mod4");for(let j=0;j<5;j++){let h=G[j],gh=mul(g,h,8),key=gh.flat().join(),det=mod(g[0][0]*g[1][1]-g[0][1]*g[1][0],8),c=mod(emu(g)+det*emu(h)-emu(gh),8);if(c%4)throw Error("emu");let z=x.map((a,k)=>mod(a+dual(g,8)[k].reduce((s,w,l)=>s+w*v[j][l],0)-(k===3?c:0),8));if(!tab.has(key)){tab.set(key,z);q.push(gh)}else if(z.some((a,k)=>a!==tab.get(key)[k]))throw Error("A218 mod8 edge");}}
 if(q.length!==128)throw Error("A218 mod8 image");
 const y02=g=>tab.get(g.map(r=>r.map(x=>mod(x,8))).flat().join())[2];
 const U=[-1,2,3,5,7,17,43], vp=(a,p)=>{let v=0;while(a%p===0){a/=p;v++}return v};
 const leg=(a,p)=>{let z=1;for(let i=0;i<(p-1)/2;i++)z=mod(z*a,p);return +(z===p-1)};
 const local=(u,p)=>{if(!p)return [+(u<0)];let [a,b]=p===3?[96,215]:[5,43].includes(p)?[215,96]:[119,215];let t=mod((a/p)*inv(16*b,p),p),v=vp(u,p);return [leg(u/p**v,p)^(v%2*leg(t,p)),v%2]};
 const hilbert=(a,b,p)=>{if(!p)return +(a<0&&b<0);let i=vp(a,p),j=vp(b,p),u=a/p**i,v=b/p**j;if(p===2)return mod((u-1)/2*((v-1)/2)+i*(v*v-1)/8+j*(u*u-1)/8,2);return mod(i*j*((p-1)/2)+i*leg(v,p)+j*leg(u,p),2)};
 function span(A) {let rows=A.map(r=>r.slice()),piv=[];while(1){let bi=-1,bj=-1,bv=1e6;for(let i=0;i<rows.length;i++)for(let j=0;j<rows[i].length;j++)if(rows[i][j]&&vp(rows[i][j],2)<bv){bi=i;bj=j;bv=vp(rows[i][j],2)}if(bi<0)break;let r=rows.splice(bi,1)[0],p=2**bv,u=inv(r[bj]/p,M);r=r.map(x=>mod(x*u));piv.push([r,bj,p]);rows=rows.map(s=>s.map((x,j)=>mod(x-(s[bj]/p)*r[j])));}
 return v=>{let s=v.slice();for(const [r,j,p] of piv){if(s[j]%p)return false;let q=s[j]/p;s=s.map((x,k)=>mod(x-q*r[k]))}return s.every(x=>x===0)};}
 const eqs=[], details=[], all=[];
 const bitpar=n=>{let t=0;while(n){t^=1;n&=n-1n;}return t;};
 for(const p of [3,5,7,17,43,0]){
   let masks=null,frames=[];for(const sw of (p?[1,3]:[1])){
   let gs,A,rhs=Array(5).fill(0);
   if(p){let B=p===3?[[0,1],[1,0]]:[5,43].includes(p)?[[0,1],[1,-1]]:id(2);B=mul(B,[[1,0],[0,sw]]);
    gs=[[[p,0],[0,1]],[[1,2],[0,1]]].map(T=>{let g=mul(mul(inv2(B),T),B);if(g[1][1]%4===3)g=g.map(r=>r.map(x=>mod(-x)));return g});
    let D=dual(gs[0]),E=dual(gs[1]),P=id(5),S=zero(5,5);for(let i=0;i<p;i++){S=add(S,P);P=mul(P,E)}let L=add(id(5),P,-1),R=add(D,S,-1);A=L.map((r,i)=>r.concat(R[i]));
   }else{gs=[[[M-1,0],[0,1]]];A=add(id(5),dual(gs[0]));}
   let n=5*gs.length,at=(j,row)=>Array(5*j).fill(0).concat(row,Array(n-5*j-5).fill(0));
   function constrain(j,row,b,d){A.push(at(j,row).map(x=>mod(x*M/d)));rhs.push(mod(b*M/d))}
   gs.forEach((g,j)=>{for(let i=0;i<5;i++)constrain(j,id(5)[i],i===3?chi(g):0,2);constrain(j,[1,0,0,0,0],0,8);constrain(j,[0,0,0,0,1],4*chi(g),8);constrain(j,[1,4,6,4,1],0,8);constrain(j,id(5)[2],y02(g),4)});
   let member=span(A.map((r,i)=>r.concat(mod(-rhs[i])))),mset=[];
   if(member(Array(n).fill(0).concat(M/2)))throw Error("inconsistent affine system");
   let lr=[],cr=[];
   gs.forEach((g,j)=>[[1,0,0,0,0],[0,0,0,0,1],[0,4,0,0,0],[1,4,6,4,1],[0,0,0,4,0],[0,0,2,0,0]].forEach((row,h)=>{lr.push(at(j,row).map(x=>mod(x*M/16)));cr.push([0,4*chi(g),0,8*r0(g),4*emu(g),2*y02(g)][h]*M/16)}));
   for(let mask=1;mask<(1<<(6*gs.length));mask++){
     let l=Array(n).fill(0),C=0;for(let i=0;i<lr.length;i++)if(mask>>i&1){l=l.map((x,j)=>mod(x+lr[i][j]));C+=cr[i];}
     for(let c=0;c<2;c++)if(member(l.concat(mod(-C-c*M/2))))mset.push([mask,c]);
   }
   frames.push(mset);
   masks=masks===null?mset:masks.filter(a=>mset.some(b=>a[0]===b[0]&&a[1]===b[1]));
   }details.push([p,masks.length,frames.map(f=>f.length)]);
   all.push([p,frames]);
   for(const [mask,c] of masks){let global=BigInt(c)<<42n;for(let j=0;j<(p?12:6);j++)if(mask>>j&1)for(let i=0;i<7;i++)global^=BigInt(local(U[i],p)[Math.floor(j/6)])<<BigInt(7*(j%6)+i);eqs.push(global);}
 }
 let basis=Array(42).fill(0n),rank=0;
 function add2(v){let c=v>>42n;v &= (1n<<42n)-1n;for(let i=41;i>=0;i--)if(v>>BigInt(i)&1n){if(basis[i]){v^=basis[i]&((1n<<42n)-1n);c^=basis[i]>>42n;}else{basis[i]=v+(c<<42n);rank++;return;}}if(c)throw Error("inconsistent global");}
 for(let v of eqs)add2(v);
 const target=(terms,p)=>terms.reduce((v,[j,a])=>U.reduce((w,u,i)=>w^(BigInt(hilbert(u,a,p))<<BigInt(7*j+i)),v),0n);
 let before=rank;
 for(let p of [2,3,5,7,17,43,0]){add2(target([[5,1290],[4,1290]],p));add2(target([[5,25585],[2,25585]],p));add2(target([[5,-1290*25585]],p));}
 const free=[];for(let i=0;i<42;i++)if(!basis[i])free.push(i);
 const counts=[0,0],examples=[null,null],ht=[0,0],eta=[0,0];let survive=0;
 let btar=target([[1,2]],2), ttar=target([[0,-10],[2,10],[3,-5]],2),etar=target([[0,10],[2,10]],2);
 for(let m=0;m<2**free.length;m++){let x=0n;free.forEach((j,i)=>{if(m>>i&1)x|=1n<<BigInt(j)});for(let i=0;i<42;i++)if(basis[i]&&(bitpar((basis[i]&((1n<<42n)-1n))&x)!==Number(basis[i]>>42n)))x|=1n<<BigInt(i);
 let ok=all.every(([p,frames])=>{let pat=0;for(let j=0;j<(p?12:6);j++)for(let i=0;i<7;i++)if(x>>BigInt(7*(j%6)+i)&1n)pat^=local(U[i],p)[Math.floor(j/6)]<<j;return frames.some(f=>f.every(([mask,c])=>bitpar(BigInt(mask&pat))===c));});
 if(!ok)continue;survive++;let b=bitpar(x&btar);counts[b]++;if(examples[b]===null)examples[b]=Array.from({length:6},(_,j)=>Number(x>>BigInt(j*7)&127n));ht[bitpar(x&ttar)]++;eta[bitpar(x&etar)]++;
 }
 return {M,details,before,rank,candidates:2**free.length,survive,d_counts:counts,theta_expression_counts:ht,eta_counts:eta,examples,A218_edges:128*5};
}
console.log(JSON.stringify([marked(128),marked(256)],null,2));

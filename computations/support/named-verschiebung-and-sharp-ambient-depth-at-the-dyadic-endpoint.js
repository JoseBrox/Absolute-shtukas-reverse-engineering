"use strict";
const A=(x,s)=>{if(!x)throw Error(s)};
const z=new Map(),one=new Map([["0,0,0,0",1n]]);
const mon=i=>new Map([[Array.from({length:4},(_,j)=>Number(j+1===i)).join(),1n]]);
const h=[one,mon(1),mon(2),mon(3),mon(4)];
const mod=(a,m)=>(a%m+m)%m;
function add(f,g,b=1n){const t=new Map(f);for(const [k,v] of g){const w=(t.get(k)||0n)+b*v;if(w)t.set(k,w);else t.delete(k);}return t;}
function sc(f,b){return add(z,f,b);}
function mul(f,g){let t=new Map();for(const [k,a] of f)for(const [l,b] of g){
 const p=k.split(",").map((v,i)=>Number(v)+Number(l.split(",")[i])).join();t=add(t,new Map([[p,a*b]]));
}return t;}
function pow(f,n){let g=one;for(let i=0;i<n;i++)g=mul(g,f);return g;}
const same=(f,g)=>add(f,g,-1n).size===0;
const C=(f,k)=>f.get(k)||0n;
function B(q,i){let g=z;for(let j=0;j<=i;j++)g=add(g,sc(mul(h[i-j],h[j]),q**BigInt(j)));return g;}
function V(f){let g=z;for(const [k,b] of f){const [i,j,l,m]=k.split(",").map(Number);if(i||l)continue;
 g=add(g,new Map([[[j,m,0,0].join(),b]]));}return g;}
const aa=B(-1n,4), bb=pow(B(-1n,2),2), cc=add(sc(aa,4n),bb,-1n);
const v=B(1n,2), w=sc(h[2],8n);
A(same(V(aa),v)&&same(V(bb),sc(pow(h[1],2),4n))&&same(V(cc),w),"actual named V2 rows");
A(C(aa,"0,2,0,0")*C(bb,"4,0,0,0")-C(aa,"4,0,0,0")*C(bb,"0,2,0,0")===1n,"primitive original source minor");
const wrong=(f,q)=>mod(C(f,"0,1,0,0")+2n*C(f,"2,0,0,0"),q)===0n;
A(wrong(v,4n)&&!wrong(v,8n)&&wrong(w,8n)&&!wrong(w,16n),"unmoved endpoint at q=-1");
A(same(V(B(-1n,2)),sc(h[1],2n)),"independent weight-two control");
let pullRows=0;
for(const q of [-3n,-1n,1n,2n,3n,5n])for(let i=0;i<=4;i++){
 A(same(V(B(q,i)),i%2?z:B(q*q,i/2)),"semilinear endpoint equation");pullRows++;
}
// The same Euler coordinates and no h3 data in these named bounds.
const X=[one,mon(1),mon(2),mon(3),mon(4)];
const elH=[one,X[1],add(pow(X[1],2),X[2]),add(add(pow(X[1],3),mul(X[1],X[2])),X[3]),
 add(add(add(add(pow(X[1],4),mul(pow(X[1],2),X[2])),pow(X[2],2)),mul(X[1],X[3])),X[4])];
function subst(f,x){let g=z;for(const [k,b] of f){
 const t=k.split(",").map(Number).reduce((a,d,i)=>mul(a,pow(x[i+1],d)),one);
 g=add(g,sc(t,b));
}return g;}
const ec=add(add(add(sc(pow(X[1],4),3n),sc(mul(pow(X[1],2),X[2]),4n)),sc(pow(X[2],2),8n)),sc(X[4],8n));
A(same(subst(cc,elH),ec)&&same(subst(ec,[one,z,X[1],z,X[2]]),sc(elH[2],8n)),"actual 2-typical read before/after");
let ordinaryCases=0, recoveryChecks=0, handled=[];
const image=(x,y)=>[x,2n*x+8n*y]; // literal h1^2 row, then h2 row
for(const p of [2n,3n,5n,7n])for(let h=1;h<=9;h++){
 const q=p**BigInt(h), dq=p===2n?3:0,cap=p**BigInt(h+dq);
 for(const x of [0n,1n,2n,7n,q-1n])for(const y of [0n,1n,2n,5n,q-1n]){
  const pair=image(x,y), low=pair.map(u=>mod(u,q)), hi=pair.map(u=>mod(u,cap));
  const diff=mod(hi[1]-2n*hi[0],cap);
  const approx=p===2n?diff/8n:diff;
  if(p===2n)A(diff%8n===0n&&mod(approx,q)===mod(y,q),"all marked ordinary h+3 reconstructions");
  else A(mod(8n*y-diff,q)===0n&&mod(low[0],q)===mod(x,q),"odd cap unit naturality");
  recoveryChecks++;
 }
 if(p===2n){
  const [zero,ob]=image(0n,q/2n);
  A(!zero&&mod(ob,4n*q)===0n&&mod(ob,8n*q)!==0n,"fixed witness minimal extra depth");
  if(h<=6){
   const imageSet=new Set([]),qc=Number(q);
   for(let x=0;x<qc;x++)for(let y=0;y<qc;y++){
    imageSet.add(image(BigInt(x),BigInt(y)).map(u=>String(mod(u,q))).join());ordinaryCases++;
   }
   const loss=2n**BigInt(Math.min(h,3));
   A(BigInt(imageSet.size)===q*q/loss,"whole ordinary image rank");
   handled.push({h,ordinary:imageSet.size,hidden:Number(loss),sharpDepth:h+3});
  }
 }
}
console.log(JSON.stringify({pullRows,ordinaryCases,recoveryChecks,handled}));

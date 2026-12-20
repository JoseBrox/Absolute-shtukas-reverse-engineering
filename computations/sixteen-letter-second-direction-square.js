
"use strict";
const rc=x=>((x%6)+6)%6, pos=j=>[0,1,5].includes(j), nu=j=>pos(j)?0:3, off=(e,j)=>e[pos(j)?0:1];
const v=(N,entries=[])=>{const x=Array(N).fill(0);for(const [i,t] of entries)x[i]+=t;return x;};
const a=(y,j)=>6*y+rc(j),b=(y,j)=>12+a(y,j);
function ba(e,y,j){const k=rc(j-nu(j));return [[a(y,k),1],...(y===0?[[a(1,k+off(e,j)),1]]:[])];}
function u(e,y,l){const entries=[[b(y,l),1],...ba(e,y,l).map(([i,c])=>[i,-c])];if(y===0){const k=rc(l+e[2]);entries.push([b(1,k),1],...ba(e,1,k).map(([i,c])=>[i,-c]));}return v(24,entries);}
function w(e,y,l){const j=rc(l+2),entries=[[a(y,l),1],[b(y,j),1],...ba(e,y,j).map(([i,c])=>[i,-c])];if(y===0)entries.push([a(1,l+e[2]),1]);return v(24,entries);}
const cols=(e,ls)=>[0,1].flatMap(y=>ls.flatMap(l=>[u(e,y,l),w(e,y,l)]));

const eq=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]);
const chk=(x,k)=>{if(!x)throw Error(k)};
const add=(a,b,s=1)=>a.map((x,j)=>x+s*b[j]);
const iszero=v=>v.every(u=>u===0);
function unitRank(columns){
 let M=columns.map(x=>x.map(BigInt)), count=0;
 while(M.length&&M[0].length){
  let ih=-1,jh=-1;
  for(let i=0;i<M.length&&ih<0;i++){
   for(let j=0;j<M[i].length;j++)if(M[i][j]===1n||M[i][j]===-1n){ih=i;jh=j;break;}
  }
  if(ih<0)break;
  const x=M[ih],p=x[jh];
  M=M.filter((_,i)=>i!==ih).map(y=>y.map((v,j)=>v-y[jh]/p*x[j]).filter((_,j)=>j!==jh));
  count++;
 }
 chk(M.every(v=>v.every(x=>x===0n)),"all nonzero Smith entries must be units here");
 return count;
}
function apply(images,x){
 return x.slice(0,12).reduce((s,c,i)=>add(s,images[i],c),v(12));
}
const idl=j=>v(12,[[j,1]]);
const zeros=()=>Array.from({length:12},()=>v(12));
function projector(k){const T=zeros();for(const i of k)T[i]=idl(i);return T;}
function doTest(e,kind){
 const P=cols(e,[0]),C=cols(e,[0,1,5]),farP=P.slice(2),farC=C.slice(6);
 const adjP=[u(e,0,0),u(e,1,0)],adjC=[0,1,5].flatMap(l=>[u(e,0,l),u(e,1,l)]);
 const zfar=add(w(e,1,5),u(e,1,1),-1);
 chk(eq(zfar,v(24,[[11,1]])),"far literal vertical");
 let Dcols=C.map(c=>c.slice(0,12)),Gcols=C.map(c=>c.slice(12)),good=unitRank(Gcols),bad=unitRank(Dcols);
 chk(unitRank(P)===4&&unitRank(C)===12&&unitRank(P.map(x=>x.slice(12)))===4,"actual full cuts, P good injects");
 chk(unitRank(farP.concat(adjP))===3&&unitRank(farC.concat(adjC))===9,"actual raw union ranks");
 const checkProjector=(T)=>{for(let i=0;i<12;i++)chk(eq(apply(T,T[i]),T[i]),"integer retraction");};
 if(kind===0){
   const z=add(add(w(e,0,5),u(e,0,1),-1),w(e,1,1));
   chk(eq(z,v(24,[[5,1],[7,2]]))&&good===10&&bad===8,"folded exact vertical/bad ranks");
   chk(Dcols.every(U=>[2,3,4,10].every(i=>U[i]===0)),"coordinate bad lattice support");
   const T18=projector([8,9,10]);
   chk(farC.concat(adjC).every(c=>iszero(apply(T18,c))),"union q18 marked section");
   chk(eq(apply(T18,w(e,0,0)),idl(8)),"full hull rejects q18 at original P");
   const T19=zeros(),zb=z.slice(0,12);T19[5]=zb;T19[8]=zb;T19[10]=idl(10);checkProjector(T19);
   chk(P.every(c=>iszero(apply(T19,c)))&&C.every(c=>{const t=apply(T19,c);return eq(t,zb.map(s=>s*t[5]));}),"hull-alone q19 preserves P and C");
   chk(eq(apply(T19,u(e,0,5)),zb.map(x=>-x)),"q19 loses original adjacent C");
   const T20=projector([10]);checkProjector(T20);
   chk(C.concat(adjC,farC).every(c=>iszero(apply(T20,c))),"q20 exact full hull and both faces");
 }else{
   chk(good===11&&bad===9,"second square unit good and bad ranks");
   chk(Dcols.every(U=>[2,3,4].every(i=>U[i]===0)),"second square bad coordinate support");
   const T21=projector([2,3,4]);checkProjector(T21);
   chk(C.concat(adjC,farC).every(c=>iszero(apply(T21,c))),"q21 exact full square and both faces");
 }
 return {e,full:[4,12],faceUnion:[3,9],goodC:good,badC:bad,verticalC:12-good};
}
console.log([doTest([0,0,2],0),doTest([0,3,3],1)]);

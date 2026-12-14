// CP-A55 exact finite replay; requires the certified archived CP-A54 ray log.
function check(s){
 const A=(b,m)=>{if(!b)throw Error(m||"check")},mod=(x,m)=>(x%m+m)%m;
 const take=p=>s.split("\n").find(x=>x.startsWith(p)).slice(p.length).replace(/~$/,"");
 const D=JSON.parse(take("prime data ")),w=JSON.parse(take("chi10 lift ")),C=JSON.parse(take("mod8 quartic ray cyclic ")),L=take("ray log columns ").slice(1,-1).split(";").map(x=>JSON.parse("["+x+"]"));
 A(take("BNF certification ")==="1"&&C.join(",")==="8,8,8,8,8,8,2,2,2,2,2,2,2");
 const read=(j,c=w)=>mod(L.reduce((a,row,i)=>a+c[i]*row[j],0),8);
 A(w.every((x,i)=>mod(x*C[i],8)===0)&&D.every((x,j)=>read(j)%2===x[3]));
 const ell=p=>{let a=1;for(let i=0;i<(p-1)/2;i++)a=a*2%p;return +(a===p-1)};
 const data=D.map((v,j)=>({...Object.fromEntries(["p","j","f","parity"].map((k,i)=>[k,v[i]])),value:read(j)}));
 A(data[0].p===11&&data[1].p===11&&data[0].f===2&&data[1].f===2&&data[0].value===4&&data[1].value===0);
 // At p=11 mu=119/215=9/6=7 mod 11, a nonsquare; x^4-mu has two irreducible quadratics.
 const mu11=mod(119*2,11); // 215=6, inverse 2
 A(mu11===7 && !Array.from({length:11},(_,a)=>a*a%11).includes(mu11));
 const inv=(x,m)=>{for(let a=1;a<m;a+=2)if(mod(x*a,m)===1)return a;throw Error("inverse")};
 const dual=(g,m)=>{const [a,b,c,d]=g,z=inv(a*d-b*c,m),h=[d*z,-b*z,-c*z,a*z].map(x=>mod(x,m));return Array.from({length:5},(_,j)=>{let r=[1];for(let n=0;n<4;n++){let x=n<4-j?h[0]:h[1],y=n<4-j?h[2]:h[3],u=Array(r.length+1).fill(0);r.forEach((v,k)=>{u[k]=mod(u[k]+v*x,m);u[k+1]=mod(u[k+1]+v*y,m)});r=u}return r})};
 let matrices=0,columns=0;
 const ds=[4,1,2,1,4],M=32;
 for(let a=1;a<M;a+=2)for(let b=0;b<M;b+=2)for(let c=0;c<M;c+=2)for(let d=1;d<M;d+=4){
   let g=[a,b,c,d],Q=dual(g,M),chi=mod(a*d-b*c,4),k=mod(a*b/2,4);matrices++;
   for(let j=0;j<5;j++){let v=Q.map(row=>mod(row[j]*ds[j],32));A(v[0]%4===0&&v[4]%4===0&&v[2]%2===0,"stable M");
     let q=j===4?1:0,t=j===2?2:j===3?-1:0;
     A(mod(v[4]/4-q-2*k*t,8)===0,"q action");A(mod(v[2]-v[3]-chi*t,4)===0,"t action");columns++;
   }
 }
 // The quartic Bockstein comparison: only p=5,43 have nonzero (mu,2).
 const locals=[2,3,5,7,17,43,0].map(p=>{let hil=(p===2||p===0||p===3)?0:ell(p),q4minus=(p===5||p===43)?2:0;A(q4minus===2*hil);return {p,hilbert:hil,q4minus}});
 // Exact finite replay of all opposite-binary characters and the nine paired-prime tests.
 const masks=["2dc04e","1818500","284850c","4448542","841854e","100dfc00","c0018500","360003c00","420018500"].map(x=>BigInt("0x"+x));let H=[0n];for(let x of masks)H=H.concat(H.map(y=>y^x));A(new Set(H).size===512);
 const opp=H.filter(v=>[10,114].includes(Number((v>>7n)&127n)));A(opp.length===256);
 const ps=[-1,2,3,5,7,17,43],bit=(mask,p)=>{let a=1;for(let i=0;i<7;i++)if(mask>>i&1)a=mod(a*ps[i],p);let z=1;for(let i=0;i<(p-1)/2;i++)z=z*a%p;A(z===1||z===p-1);return +(z!==1)};
 const groups=[...new Set(D.map(v=>v[0]))].map(p=>{let ix=D.map((v,j)=>v[0]===p?j:-1).filter(j=>j>=0);return {p,ix,f:ix.map(j=>D[j][2])}});
 const pairs=[];for(let {p,ix,f} of groups){if(String(f)==="1,1,2")pairs.push({p,i:ix[0],j:ix[1],f:1});if(String(f)==="2,2"&&p%4===3)pairs.push({p,i:ix[0],j:ix[1],f:2})}
 const dr=pairs.map(({i,j})=>L.map(row=>mod(row[j]-row[i],8))),target=new Set;
 for(let x of opp){let m=Number(x>>28n&127n);target.add(pairs.reduce((v,a,i)=>v|((a.f===1?bit(m,a.p):0)<<i),0))}
 let deg2=0,all=0;
 for(let n=0;n<524288;n++){let z=n,c=w.map((v,i)=>{let f=i<6?4:2,k=z%f;z=Math.floor(z/f);return i<6?v%2+2*k:4*k});let vals=dr.map(row=>mod(row.reduce((a,v,i)=>a+v*c[i],0),8));if(vals.some((v,i)=>pairs[i].f===2&&v))continue;deg2++;if(vals.some(v=>v%4))continue;let code=vals.reduce((s,v,i)=>s|((v/4)<<i),0);if(target.has(code))all++}
 A(matrices===32768&&columns===163840&&deg2===131072&&all===32768);
 return {matrices,columns,p11:data.slice(0,2),locals,homogeneous:512,oppositeDirections:opp.length,characterCount:524288,pairs:pairs.map(x=>({p:x.p,f:x.f})),degreeTwoPairSurvivors:deg2,allNinePairSurvivors:all};
}
console.log(JSON.stringify(check(require('fs').readFileSync(__dirname+'/../CP-A54/ray-difference-output.txt','utf8')),null,2));

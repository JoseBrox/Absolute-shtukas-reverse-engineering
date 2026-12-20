"use strict";
// LAW40: exact primary quotient word Gram and forced W obstruction.
function quotient40(uwText,pub,E,D,small,helpers,progress=()=>{}){
 const marker='if(require.main===module)', j=uwText.lastIndexOf(marker);if(j<0)throw Error('wrong UW32 input');
 const u=new Function(uwText.slice(0,j)+'\nreturn {finitePorts,portsW,targetUWI};')();
 const z=u.finitePorts(), f=new Function(helpers.slice(helpers.indexOf('const ck='),helpers.indexOf('const W='))+
              '\nreturn {herm,annih,coords,mm,big,row,tr};')(), end=pub.indexOf('const fs=require("node:fs")');
 const Q=new Function('E','D','S',pub.slice(0,end)+'\nreturn auditSmall(E,D,JSON.parse(S));')(E,D,small);
 if(Q.seed!==2195225099||Q.rawPeak[3]!=='9')throw Error('wrong old frozen named target');
 const A=u.targetUWI(Q,z,f), t=new Function('E','D',pub.slice(0,pub.indexOf('function integerRaw('))+'\nreturn intTypes(E,D);')(E,D);
 const w=u.portsW(t,z,f,[]), layers=w.P.map((s,i)=>s<4?z.E:s<6?z.eA:z.eJ),
   cases={P:w.P.map(i=>f.big(z.type(i,[3]))),X:w.P.map(i=>f.big(z.type(i,[2]))),D:w.P.map(i=>f.big(z.type(i,[3,2],true)))},
   pick=A.find(a=>a.name==='W'&&a.i===0&&JSON.stringify(a.v)==='[[26,"1"]]'),
   V=w.raw(pick.b,456), Y=w.X.map((U,i)=>f.row(V.slice(w.XO[i],w.XO[i]+U.length),U,w.n[i])),
   x=w.one(0,w.unit(44,26)), sp=v=>w.sp(v).map(([j,x])=>[j,String(x)]),
   show=V=>V.flatMap((v,i)=>v.some(Boolean)?[[i,sp(v)]]:[]), zz=()=>({n:1n,d:1n});
 if(Y[0][21]!==-1n||w.T0[0][26].some(Boolean))throw Error('wrong held-free named W source or fixed coefficient');
 const slotP=z.type(w.P[0],[3]), slotX=z.type(w.P[0],[2]), has=(A,i)=>A.some(v=>v[i]!==0);
 if(!has(slotP,26)||has(slotX,26)||has(slotP,21)||!has(slotX,21))throw Error('wrong quotient survival from actual scalar masks');
 const count=[3,2].map(k=>{
  const c=[0,0,0];for(const [i,s]of w.P.entries())if(!(s&1))for(const a of layers[i])if(a.kind==='graph'){
    const r=z.graphmark(a.A,k,false).length;c[r===1?0:r===4?1:2]++;
  }return c;
 });
 function gcd(a,b){if(a<0n)a=-a;while(b)[a,b]=[b,a%b];return a;}
 function rat(n,d){if(d<=0n)throw Error('bad denominator');const b=gcd(n,d);return {n:n/b,d:d/b};}
 const plus=(a,b)=>rat(a.n*b.d+b.n*a.d,a.d*b.d), mult=(a,b)=>rat(a.n*b.n,a.d*b.d),
    quot=(a,b)=>rat(a.n*b.d,a.d*b.n), rw=a=>[String(a.n),String(a.d)];
 function J5(v,a,s){
   if(a.kind==='scalar')return [5n*v[0]];
   const m=v.reduce((r,x)=>r+x,0n);
   return s&1?[-m,...v.map(x=>5n*x-m)]:[-5n*m,...v.map(x=>5n*x)];
 }
 function gram(V){return V.map(u=>V.map(v=>w.dot(u,v)));}
 function det(M){if(!M.length)return 1n;
  return M[0].reduce((r,x,j)=>r+((j&1)?-x:x)*det(M.slice(1).map(u=>u.filter((_,k)=>k!==j))),0n);
 }
 const record={P:zz(),X:zz(),D:zz()}, dims={P:0,X:0,D:0}, quotient=[{n:0n,d:1n},{n:0n,d:1n}], slotsQ=[], alternate=[], types={};
  const prim=[];let forestDet=zz();
 for(const [i,C]of layers.entries()){
  let off=0, iq=[{n:0n,d:1n},{n:0n,d:1n}], aq={n:0n,d:1n};
  for(const a of C){
   const parts={};
   for(const [k,F]of Object.entries(cases)){
    const U=F[i].filter(v=>v.slice(off,off+a.d).some(Boolean));
    if(U.some(v=>v.some((x,l)=>x&&(l<off||l>=off+a.d))))throw Error('mark has unexpected intercomponent support');
    const local=U.map(v=>v.slice(off,off+a.d)), B=local.map(v=>J5(v,a,w.P[i]));
    parts[k]={local,B};dims[k]+=B.length;
    record[k]=mult(record[k],rat(det(gram(B)),25n**BigInt(B.length)));
   }
   for(const k of ['P','X']){
    const B=parts[k].local, co=f.coords(B,a.d), change=parts.D.local.map(co), H=f.herm(change,B.length);
    if(H.P.some((p,i)=>H.B[i][p]!==1n))throw Error('nonprimitive common cut');
    prim.push([i,off,k,H.r]);
   }
   const G=parts.D.B, den=25n*det(gram(G));
   for(const [j,T]of [x,Y].entries()){
    const v=J5(T[i].slice(off,off+a.d),a,w.P[i]), num=det(gram([...G,v]));
    const b=rat(num,den);quotient[j]=plus(quotient[j],b);iq[j]=plus(iq[j],b);
   }
   // Independent physical check: forest equations by averaging word classes, and primitive cut discriminants.
   const word=J5(Y[i].slice(off,off+a.d),a,w.P[i]), nn=w.dot(word,word);
   let dist=rat(nn,25n), Dloc=zz(), key='';
   if(a.kind==='scalar'){
    if(parts.D.local.length)dist={n:0n,d:1n};
   }else{
    const V=[3,2].map(h=>z.graphmark(a.A,h,false));
    const edges=V.filter(u=>u.length===1).map(u=>{const b=u[0].map(BigInt);return [-b.reduce((r,x)=>r+x,0n),...b]});
    const full=V.some(v=>v.length===4), empty=V.some(v=>!v.length), sg=w.P[i]&1;
    if(!sg){
     if(V.every(v=>v.length===4)){Dloc=rat(5n,1n);dist={n:0n,d:1n};key='positive full';}
     else if(!empty&&full&&edges.length===1){
      Dloc=rat(2n,1n);const p=w.dot(word,edges[0]);
      dist=rat(2n*nn-p*p,50n);key='positive edge';
     }else key='positive zero';
    }else if(!full){
     const forest=Array.from({length:5},(_,i)=>i), find=i=>forest[i]===i?i:find(forest[i]);
     for(const a of edges){const [u,v]=w.sp(a).map(x=>x[0]);if(find(u)===find(v))throw Error('repeated edge');forest[find(u)]=find(v);}
     Dloc=rat(det(gram(edges)),5n);dist={n:0n,d:1n};
     const roots=[...new Set(forest.map((_,i)=>find(i)))];
     for(const u of roots){
      const U=word.filter((_,i)=>find(i)===u), n=BigInt(U.length), sum=U.reduce((r,x)=>r+x,0n);
      dist=plus(dist,rat(n*w.dot(U,U)-sum*sum,25n*n));
     }
     key='negative forest '+String(det(gram(edges)));
    }else key='negative zero';
    types[key]=1+(types[key]||0);
   }
   aq=plus(aq,dist);forestDet=mult(forestDet,Dloc);
   off+=a.d;
  }
  slotsQ.push(iq.map(rw));alternate.push(rw(aq));
 }
 progress('full signed domain and quotient Gram census');
 const dispersion=quot(record.X,record.P), qP=quot(record.P,record.D), qX=quot(record.X,record.D);
 if(forestDet.n!==record.D.n||forestDet.d!==record.D.d||JSON.stringify(alternate)!==JSON.stringify(slotsQ.map(q=>q[1])))throw Error('independent word-forest replay differs');
 if(JSON.stringify(count)!=='[[54,6,12],[48,0,24]]'||JSON.stringify(dims)!=='{"P":456,"X":456,"D":276}'||dispersion.n!==1n||dispersion.d!==1000000000000n||
   quotient[0].n!==1n||quotient[0].d!==1n||quotient[1].n!==35n||quotient[1].d!==2n||quot(qX,qP).d!==dispersion.d||quot(qX,qP).n!==dispersion.n)
    throw Error('wrong signed Gram determinant or quotient census');
 if(record.P.n!==2n**108n||record.P.d!==5n**60n||record.X.n!==2n**96n||record.X.d!==5n**72n||record.D.n!==2n**78n*3n**12n||record.D.d!==5n**66n||prim.length!==960)throw Error('wrong exact Gram factors');
 if(35n**90n*10n**6n*20n**179n<=2n**90n*91n**179n)throw Error('incorrect strict condition-number certificate');
 return {count,dims,forestCases:types,forestDet:rw(forestDet),allPrimitivityTests:prim.length,gram:Object.fromEntries(Object.entries(record).map(([k,a])=>[k,rw(a)])),
  qGram:[rw(qP),rw(qX)],ratio:rw(dispersion),W:show(Y),quotientNorm2:quotient.map(rw),slotsQ};
}

if(require.main===module){
 const fs=require('node:fs'), crypto=require('node:crypto'), files=process.argv.slice(2);
 const pins=[
   'e35fdb6fc2d4954d322f10fa75e21a9bb8c35d93',
   '6e60551abe5ece6be170b5b3cd3254f2b4a03231','5bfdcda3130ace3ce3671444882e0fb5add23fe7',
   '4f8479776deb26dcb086e4b751b2b1c1ad38b71a','2eb2fd3e7697220d80fe8a58e2b364be239e489c',
   '6466990b322bf5b560f12a62bab930aa28b7e556'
 ];
 if(files.length!==pins.length)throw Error('Usage: node primary-finite-metric-selection-law40.js rebuild-joint-uw32.js outgoing.js exceptional.js clean.js old-max9.json scalar-obstruction.js');
 const data=files.map((p,i)=>{
   const bytes=fs.readFileSync(p);
   const id=crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
   if(id!==pins[i])throw Error('source blob does not match pin '+pins[i]);
   return bytes.toString('utf8');
 });
 process.stdout.write(JSON.stringify(quotient40(...data),null,2)+'\n');
}
module.exports={quotient40};

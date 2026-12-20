"use strict";

function independentLiteralJoin(C,E,D){
 const core=C.slice(0,C.indexOf('const fs=require("node:fs"),Esource='));
 const G=new Function("E","D",core+"\nreturn fourfoldPhysical(E,D).quarters;")(E,D);
 const es=E.slice(0,E.indexOf("const R=degreeOneNaturalCompanionQuartets(),atlas="))
  .replace(" return {frames:base.frames,masks:scalarDonors"," return {ambient:W,R:Q,frames:base.frames,masks:scalarDonors");
 const ES=new Function(es+"\nconst g=degreeOneNaturalCompanionQuartets();return graphQuartetOrbitClasses(1,g).allBad.map(r=>[r.join(),complementaryCoordinatePacket(g,r)]);")();
 const Epack=new Map(ES),Vs=[0,1,2,4,8], edges=new Map(), U=[1,5,13], W=[4,9,12];
 for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)edges.set(Vs[i]^Vs[j],[i,j]);
 const act=(f,m)=>f.reduce((s,x,i)=>s^((m>>i&1)?x:0),0), seen=new Set(), complete=[[0,1],[0,2],[0,3],[0,4]];
 const ok=(x,m)=>{if(!x)throw Error(m)};
 function signedEdges(f,L){return L.flatMap(l=>{const x=act(f,l);return x===15?complete:edges.has(x)?[edges.get(x)]:[]});}
 function partition(A){
   const b=[0,1,2,3,4];for(const [i,j]of A){const u=b[i],v=b[j];for(let k=0;k<5;k++)if(b[k]===u)b[k]=v;}
   return {b,d:new Set(b).size-1};
 }
 function count(set){
  let P=0,X=0, negTests=0, positiveTests=0, proper=0, possible=0;
  let u=[0,0],w=[0,0],i=[0,0];
  for(const f of set){
   const key=f.join();ok(!seen.has(key),"reused physical frame");seen.add(key);
   const ue=signedEdges(f,U),we=signedEdges(f,W),a=partition(ue),b=partition(we),c=partition(ue.concat(we));
   const primalZero=L=>{const e=L.map(l=>act(f,l));return e.includes(15)?e.filter(x=>x!==15).length===2:e.length===3};
   // A proper primal row is an edge unique to its own label; two different roots
   // never coincide, and the frame can carry at most one label to 15.
   ok(new Set(U.map(l=>act(f,l))).size===3&&new Set(W.map(l=>act(f,l))).size===3&&primalZero(U)&&primalZero(W),"bad primal intersection label pattern");
   positiveTests+=2;
   for(const [j,l]of [3,2].entries()){
    const x=act(f,l),e=edges.get(x);
    let ua,wb,ic,join;
    if(x===15){ua=wb=ic=join=0;}else if(!e){ua=a.d;wb=b.d;ic=c.d;join=a.d+b.d-c.d;}else{
     proper++;
     const active=p=>+(p.b[e[0]]!==p.b[e[1]]), ka=active(a),kb=active(b),kc=active(c);
     if(ka&&kb)possible++;
     ok(!(ka&&kb&&!kc),"actual closure defect: root disconnected in each cut and connected in the union");
     ua=a.d-ka;wb=b.d-kb;ic=c.d-kc;join=a.d+b.d-c.d-+(ka||kb);
    }
    ok(join===ua+wb-ic,"join/sum mismatch");
    if(j===0)P+=join;else X+=join; u[j]+=ua;w[j]+=wb;i[j]+=ic;negTests++;
   }
  }
  return {P,X,u,w,i,proper,negTests,positiveTests,possible};
 }
 const donor=(f)=>[1,4,5].flatMap(a=>[1,4,5].filter(x=>x!==a).flatMap(b=>[0,2].flatMap(c=>[0,2].map(d=>[a^c,2,b^d,8].map(x=>act(f,x))))));
 const out=[];
 for(const q of G){
   const mats=q.E0.concat(q.E1).map(a=>Epack.get(a.rep.join()));
   ok(mats.every(Boolean),"missing E raw geometry");
   const E=count(mats.flatMap(p=>p.ambient.slice(0,4).map(t=>t.A))),A=count(donor(q.A.r)),J=count(donor(q.J.r));
   const s=[0,0];let scalars=0;
   for(const p of mats)for(const r of p.ambient.slice(4)) {
    ok(r.d===1,"not actual scalar line");scalars++;
    for(const z of [r.P,r.Q])for(const [j,l]of [3,2].entries()){
      const has=L=>L.every(k=>z[k].length>0);
      if(has([l])&&(has(U)||has(W)))s[j]++;
    }
   }
   const total=[E.P+A.P+J.P+s[0],E.X+A.X+J.X+s[1]];
   ok(total.join()==="212,230"&&scalars===168,"wrong raw quarter counts");
   out.push({E,A,J,scalarRelative:s,scalars,total});
 }
 ok(seen.size===288,"wrong global raw chart inventory");
 return out;
}

if(typeof require!=="undefined"&&require.main===module){const fs=require("node:fs"),a=process.argv.slice(2);if(a.length!==3)throw Error("pass original isomorphism JS, raw E JS, raw clean JS");console.log(JSON.stringify(independentLiteralJoin(...a.map(x=>fs.readFileSync(x,"utf8"))),null,2));}

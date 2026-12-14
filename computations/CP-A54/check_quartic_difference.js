function verifyDifference(s){
 const take=(p)=>{let l=s.split("\n").find(x=>x.startsWith(p));if(!l)throw Error(p);return l.slice(p.length).replace(/~$/,"")};
 const C=JSON.parse(take("mod8 quartic ray cyclic ")),data=JSON.parse(take("prime data ")),w=JSON.parse(take("chi10 lift "));
 const L=take("ray log columns ").slice(1,-1).split(";").map(x=>JSON.parse("["+x+"]"));
 if(C.length!==13||w.length!==13||L.length!==13||L.some(x=>x.length!==data.length))throw Error("dimensions");
 if(C.some((x,i)=>x*w[i]%8))throw Error("order relations");
 let rank=0,cols=data.map((_,j)=>L.reduce((a,row,i)=>a|((row[j]&1)<<i),0));
 for(let k=0;k<13;k++){let j=cols.findIndex((v,i)=>i>=rank&&(v>>k&1));if(j<0)continue;[cols[rank],cols[j]]=[cols[j],cols[rank]];for(let i=rank+1;i<cols.length;i++)if(cols[i]>>k&1)cols[i]^=cols[rank];rank++;}
 if(rank!==13)throw Error("rank");
 for(let j=0;j<data.length;j++)if(((L.reduce((a,row,i)=>a+w[i]*row[j],0)&1)!==data[j][3]))throw Error("parity "+j);
 if(take("BNF certification ")!=="1")throw Error("uncertified");
 return {cyclicFactors:C,character:w,rank,parityChecks:data.length,certificate:"BNF certification 1 (PARI log); independent finite congruence checks passed"};
}
console.log(JSON.stringify(verifyDifference(require('fs').readFileSync(__dirname+'/ray-difference-output.txt','utf8')),null,2));

'use strict';
function check(ok,msg){if(!ok)throw new Error(msg);}
const sites=[0,1,2,3],perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,k)=>i!==k)).map(t=>[x,...t])):[[]];
const tags=perm(sites).map(v=>v.join('')),weights=[4n,4n,4n,3n];
const oldFree=['0123/2/0','0123/2/1','0132/2/0','0132/2/1'],e='3012/1/1';
const U={'0231':1,'1320':-2,'2103':4,'3102':51,'3120':-59,[oldFree[0]]:28,[oldFree[1]]:-28};
const V={'1320':1,'2031':-2,'3021':-29172,'3210':29176,'0132':1428,'0321':-1428,[oldFree[0]]:-17,[oldFree[1]]:17};
const free=tags.flatMap(t=>sites.filter(j=>j===(Number(t[0])+2)%4).flatMap(j=>[0,1].map(k=>t+'/'+j+'/'+k)));
check(free.length===48&&free.includes(e)&&!oldFree.includes(e)&&!U[e]&&!V[e],'literal spare unit axis');
const pins=['0123','1023','2013','3012'];
const theta=[[184,-184,204,-204,0],[220,-220,220,-220,0],[0,0,0,0,0],[9,-9,0,0,0]],q9=[-153,-18,21,-36];
function held(z){
 const X=sites.map(i=>tags.reduce((s,t)=>s+(Number(t[0])===i?z[t]||0:0),0));
 const Y=[2*X[0]+X[1],2*X[1]+X[2],2*X[2]+X[3],X[0]+X[3]];
 const [P0,P1,P2,P3]=pins.map(k=>z[k]||0);
 const gz=oldFree.map((x,j)=>[93,110,111,117][j]*(z[x]||0)).reduce((a,b)=>a+b);
 const past=[0,0,0,0];
 const Ws=tags.reduce((a,t)=>{const s=Number(t[0]);return a+(z[t]||0)*(q9[s]+(pins.includes(t)?0:theta[s][past[s]++]));},0);
 return {X,Y,holds:[P0,P2+2*P1,5*P1+3*P3,85*P1-Y[1],gz-17*(Y[0]+4*Y[3]),Ws]};
}
const useful=[held(U),held(V)];
check(JSON.stringify(useful.map(z=>z.X))==='[[1,-2,4,-8],[0,1,-2,4]]','literal split X');
check(JSON.stringify(useful.map(z=>z.Y))==='[[0,0,0,-7],[1,0,0,4]]','literal Y');
for(const z of [U,V,{[e]:1}]){
 const a=held(z);check(a.holds.every(x=>x===0),'all holds');
 if(z[e])check([...a.X,...a.Y].every(x=>x===0),'port in kernel of marked rows');
}
function dot(a,b){return [...tags,...free].reduce((sum,k)=>sum+BigInt(a[k]||0)*BigInt(b[k]||0)*(k.includes('/')?1n:weights[Number(k[0])]),0n);}
const gram=[dot(U,U),dot(U,V),dot(V,V)];
check(gram.join(',')==='19898,-960,5123047750','original raw Gram');
check(dot({[e]:1},{[e]:1})===1n&&dot(U,{[e]:1})===0n&&dot(V,{[e]:1})===0n,'sentinel metric');
const portGram=[];
for(const p of [7n,11n,19n,23n])for(let h=1;h<=4;h++){
 const m=p**BigInt(h),w=[[3n,7n,1n],[13n,-2n,1n],[0n,6n,1n]];
 const all=w[0].flatMap(a=>w[1].flatMap(b=>w[2].map(c=>a*b*c)));
 for(let j=0;j<w.length;j++)for(let d=0;d<2;d++){
  const i=[2,2,2];i[j]=d;
  check((all[i[0]*9+i[1]*3+i[2]]-w[j][d])%m===0n,'ordered cap through actual tensor contraction');
 }
 portGram.push([String(p),h]);
}
const normOld=dot(V,V),relationNorm=32n*normOld;
check(relationNorm>0n,'ordered gauge is separated at positive norm cost');
console.log(JSON.stringify({oldGram:gram.map(String),unitPort:e,decoderChecks:portGram.length,swappedWordNormSquared:String(relationNorm)}));

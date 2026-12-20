
'use strict';
const assert=(x,msg)=>{if(!x)throw Error(msg);};
const pos=x=>Math.max(0,x),up=(a,b)=>Math.floor((a+b-1)/b);
const defect=(h,l,u)=>pos(h-l)-pos(h-u);
let towers=0,depths=0,corners=0;
for(const p of [2,3,5,7,11])for(let c=0;c<=30;c++)for(let e=1;e<=10;e++)for(let f=1;f<=10;f++){
 const m0=up(c,p-1),m1=up(e*c,p-1),m2=up(e*f*c,p-1);
 assert((p-1)*m0>=c&&(m0===0||(p-1)*(m0-1)<c),'minimum');
 const a=e*m0-m1,b=f*m1-m2,g=f*e*m0-m2;
 assert(0<=a&&a<e&&0<=b&&b<f&&0<=g&&g<e*f&&g===f*a+b,'tower');
 for(const h of [0,m2,Math.max(0,m2-1),m2+1,f*m1,f*m1+1,f*e*m0,f*e*m0+3]){
  assert(defect(h,m2,f*e*m0)===defect(h,m2,f*m1)+defect(h,f*m1,f*e*m0),'depth additivity');
  if(h%f===0)assert(defect(h,f*m1,f*e*m0)===f*defect(h/f,m1,e*m0),'literal scaled depth');
  depths++;
 }
 towers++;
}
for(const P of [1,2,3,4,5,8])for(let d=1;d<=6;d++)for(let j=1;j<=4;j++){
 const L=P*d,atom=[];
 for(let a=0;a<L;a++)for(let b=0;b<L;b++)for(let z=0;z<j;z++)atom.push([a,b,z]);
 const count=f=>atom.filter(f).length;
 assert(count(([a,b])=>a>=P&&b>=P)===(L-P)*(L-P)*j,'intersection/product');
 const vx=count(([a])=>a<P),vy=count(([,b])=>b<P);
 const m=count(([a,b])=>a<P&&b<P),u=count(([a,b])=>a<P||b<P);
 assert(vx+vy===m+u&&m===P*P*j,'strip exactness');
 const shifts=new Map();
 for(const [a,b,z]of atom){const r=a%P+','+b%P;shifts.set(r,(shifts.get(r)||0)+1);}
 assert(shifts.size===P*P&&[...shifts.values()].every(s=>s===d*d*j),'free coefficient grouping');
 corners++;
}
assert(defect(6,3,10)===3&&defect(6,3,5)===2&&defect(6,5,10)===1,'wild explicit example');
console.log(JSON.stringify({towers,depths,corners}));

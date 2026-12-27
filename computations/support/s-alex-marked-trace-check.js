"use strict";
// Exact Q_2(sqrt(2)) lattice test; pi^2=2, all rationals in the grid have denominator 8.
const assert = (want, why) => { if (!want) throw Error(why); };
const min = (x,y) => x<y?x:y;
const v = x => {if (!x) return Infinity; let s=0; while (x%2===0){x/=2;s++;}return s;};
const records=[];
for (let j=0;j<=3;j++) {
 let finite=0, retractions=0;
 for(let X=-8;X<=8;X++) for(let Y=-8;Y<=8;Y++){
  // a=(X+Y*pi)/8; trace on (1/4,pi/4) gives X/16 and Y/8.
  const allowed = v(X)>=3-j && v(Y)>=2-j;
  // v_pi(a) = min(2 v_2(X)-6,2 v_2(Y)-5); parity prevents cancellation.
  const coefficientIdeal = min(2*v(X)-6,2*v(Y)-5)>=-1-2*j;
  assert(allowed===coefficientIdeal,"coefficient ideal");
  if(allowed){finite++;if(X===4)retractions++;}
 }
 assert((retractions>0)===(j>=1),"first retraction at j=1");
 records.push({j,finite,retractions});
}
console.log(JSON.stringify({marked_quadratic_case:"Q_2(sqrt(2))/Q_2",gridTests:4*17*17,records}));
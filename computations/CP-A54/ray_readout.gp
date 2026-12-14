\\ A-044: degree-eight restriction of actual Y4, not a transfer.
default(parisizemax,2000000000);default(realprecision,100);
main()={
 my(S=[2,3,5,7,17,43],mu=119/215,lam=96/215,P,B,N,w,v,s,u,A,M,R,C,fac,pr,bits,sg,z,d,i,q,rows=List(),nr,ar,relation,PS,rho);
 P=y^8-119*215^3*y^4-119*576*215^5;
 if(!polisirreducible(P),error("field reducible"));
 B=bnfinit(P,1);N=B.nf;
 print("base P ",P," signature ",N.sign," disc ",N.disc," nf certificate ",nfcertify(N));
 w=Mod(y,P);v=2*w/215;s=(v^4-8*mu)/(4*(1+mu));u=v^2/(2*(1+s));
 if(s^2!=mu||u^2!=s||u^4!=mu||v^2!=2*u*(1+u^2),error("field identity"));
 A=u*(160+215*s);
 print("radicand A ",lift(A)," norm ",nfeltnorm(N,A));
 M=32*3*5*7*17*43; ar=vector(N.sign[1],j,1);
 R=bnrinit(B,[M,ar],1);C=R.cyc;print("ray cyclic factors ",C);print("class cyclic factors ",B.cyc);
 PS=concat(vector(#S,j,idealprimedec(N,S[j])));nr=#PS;
 for(i=1,#C,
   if(valuation(C[i],2)>=3 || valuation(C[i],2)==0,next);
   d=C[i];fac=idealfactor(N,R.gen[i]);
   bits=vector(8,j,0);
   for(k=1,matsize(fac)[1],
     pr=fac[k,1];if(M%pr.p==0,error("not coprime"));
     if(fac[k,2]%2,
       bits[1]= (bits[1]+1-nfislocalpower(N,pr,A,2))%2;
       for(j=1,7, q=if(j==1,-1,S[j-1]);bits[j+1]=(bits[j+1]+1-nfislocalpower(N,pr,q,2))%2)
     )
   );
   print("candidate restriction row ",[i,d,bits]);
   if(!sum(j=1,8,bits[j]),next);
   relation=bnrisprincipal(R,idealpow(N,R.gen[i],d),1);
   if(relation[1]!=vectorv(#C,j,0),error("not principal"));
   z=relation[2];
   if(idealhnf(N,z)!=idealhnf(N,idealpow(N,R.gen[i],d)),error("ideal mismatch"));
   for(j=1,nr,if(idealval(N,z-1,PS[j])<PS[j].e*valuation(M,PS[j].p),error("bad ray congruence")));
   if(sum(j=1,N.sign[1],nfeltrealsign(N,z)[j]<0),error("bad real sign"));
   print("CERTIFIED relation ",[i,d,bits]);
   print("ideal HNF ",idealhnf(N,R.gen[i]));
   print("generator z ",z);
   listput(rows,bits)
 );
 print("all exact exclusion rows ",Vec(rows));
 print("BNF certification ",bnfcertify(B));
};
iferr(main(),err,print("FAIL ",err);quit(1));quit(0);

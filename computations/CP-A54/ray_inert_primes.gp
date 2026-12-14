\\ Small prime ideals avoid factoring enormous generators of the full ray group.
default(parisizemax,2000000000);default(realprecision,100);
main()={
 my(S=[2,3,5,7,17,43],mu=119/215,P,B,N,w,v,s,u,A,M,R,C,ar,eta,ta,mat,L=List(),Q=List(),D=List(),pr,r,t,bits,rank=0,sol1,sol2,rr,rows,rhs,b1,b2,F,i,A0,prtau,rr0,bb,extra=List(),extraBits=List(),res);
 P=y^8-119*215^3*y^4-119*576*215^5; B=bnfinit(P,1);N=B.nf;
 if(#nfcertify(N),error("nf uncertified"));
 w=Mod(y,P);v=2*w/215;s=(v^4-8*mu)/(4*(1+mu));u=v^2/(2*(1+s));
 if(s^2!=mu||u^2!=s,error("field identity"));
 A=u*(160+215*s);eta=30*u;A0=2*(1+s)*(160+215*s);
 M=32*3*5*7*17*43; ar=vector(N.sign[1],j,1);
 R=bnrinit(B,[M,ar],0,8); C=R.cyc;print("mod8 ray cyclic factors ",C);print("class cyclic factors ",B.cyc);
 ta=Mod(-y,P);
 forprime(p=11,500,if(M%p==0,next);
  F=idealprimedec(N,p);
  for(j=1,#F,pr=F[j]; r=bnrisprincipal(R,pr,0); prtau=nfgaloisapply(N,ta,pr);t=bnrisprincipal(R,prtau,0);
   bits=[1-nfislocalpower(N,pr,6*A,2),1-nfislocalpower(N,pr,15*A,2),1-nfislocalpower(N,pr,eta,2)];
   listput(L,r);listput(Q,t);listput(D,[p,j,pr.f,bits]);
   if(idealhnf(N,prtau)==idealhnf(N,pr),
    if(pr.f%2,error("inert residue degree"));
    bb=vector(2,k,my(z=nfmodpr(N,if(k==1,6,15)*A0,pr)^((p^(pr.f/2)-1)/2));if(z!=1&&z!=-1,error("bad subfield symbol"));z==-1);
    listput(extra,r);listput(extraBits,[p,j,bb])
   );
  );
  rank=matrank(Mod(Mat(Vec(L)),2));if(rank==#C&&p>=97,break)
 );
 print("rank mod2 ",rank);print("prime data ",Vec(D));print("ray log columns ",Mat(Vec(L)));print("tau columns ",Mat(Vec(Q)));print("inert data ",Vec(extraBits));print("inert columns ",Mat(Vec(extra)));
 mat=matconcat([matdiagonal(C);4*Mat(Vec(L))~;(Mat(Vec(Q))-Mat(Vec(L)))~;2*Mat(Vec(extra))~]);
 for(k=1,2,b1=vectorv(#D,j,4*D[j][4][k]);b2=vectorv(#D,j,4*D[j][4][3]);b=concat(concat(vectorv(#C,j,0),b1),b2);b=concat(b,vectorv(#extra,j,4*extraBits[j][3][k]));rr=matsolvemod(mat,8,b);if(type(rr)=="t_COL",print("candidate ",if(k==1,6,15)," provisional solution ",lift(rr%8)),print("candidate ",if(k==1,6,15)," NO provisional solution")));
 print("BNF certification ",bnfcertify(B));
};
iferr(main(),err,print("FAIL ",err);quit(1));quit(0);

\\ Difference test for the mixed character equation: does chi_10 lift to Z/8?
default(parisizemax,2000000000);default(realprecision,100);
main()={
 my(S=[2,3,5,7,17,43],P=y^4-119*215^3,B,N,R,M=32*3*5*7*17*43,C,L=List(),D=List(),F,r,rank=0,mat,rhs,w,cert);
 B=bnfinit(P,1);N=B.nf;
 if(#nfcertify(N),error("nf uncertified"));
 R=bnrinit(B,[M,vector(N.sign[1],j,1)],0,8);C=R.cyc;print("mod8 quartic ray cyclic ",C);
 forprime(p=11,500,if(M%p==0,next);
 F=idealprimedec(N,p);for(j=1,#F,r=bnrisprincipal(R,F[j],0);listput(L,r);listput(D,[p,j,F[j].f,1-nfislocalpower(N,F[j],10,2)]));
 rank=matrank(Mod(Mat(Vec(L)),2));if(rank==#C,break));
 print("rank mod2 ",rank);print("prime data ",Vec(D));print("ray log columns ",Mat(Vec(L)));
 if(rank!=#C,error("rank incomplete"));
 mat=matconcat([matdiagonal(C);4*Mat(Vec(L))~]);rhs=concat(vectorv(#C,j,0),vectorv(#D,j,4*D[j][4]));w=matsolvemod(mat,8,rhs);
 if(type(w)=="t_COL",if(mat*w%8!=rhs%8,error("bad solution"));print("chi10 lift ",lift(w%8)),print("chi10 lift NONE"));
 cert=bnfcertify(B);print("BNF certification ",cert);if(cert!=1,error("BNF not certified"));
};
iferr(main(),err,print("FAIL ",err);quit(1));quit(0);

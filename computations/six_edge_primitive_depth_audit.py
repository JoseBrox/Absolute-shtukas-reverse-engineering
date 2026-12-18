#!/usr/bin/env python3
"""Verify rank-one and indistinguishable-two-raw-profile primitive controls."""
from sympy import Matrix,diag,eye,zeros
from cyclotomic_bit_atlas import smith
from two_row_parity import manual_smith
from triangle_particle_torsion import double
from triangle_depth_blocks import rows
from six_edge_primitive_price import split_coeff,joins,kernel_image,output


def model(old):
    new,P=split_coeff(old);n=len(new)
    I,J,T=joins(n,P,3)
    # First old input-generator tag x_0=1 in slot zero.  Its record
    # minus the baseline is a root basis vector.
    j=next(j for j,r in enumerate(old) if r[0]==1)
    return I,J,T[:,j-1:j]


def rankone():
    for m in (2,3,7):
        old,q=double(m,False);I,J,T=model(old)
        for c in (0,1,2):
            d=output(I,J,T,c,dual=True)
            assert len(d)==10
            assert [v for v in d if v!=1]==([] if not c else [q//c])
            A=Matrix.hstack(I,J,-c*T);P=Matrix.hstack(zeros(1,I.cols+J.cols),eye(1))
            d1=smith(kernel_image(P,A));assert d1==[q//c if c else 1]
    print('Nine rank-one and paired rank-19 controls passed in the affected occupancy.')


def two_profiles(Gold,Hold,p):
    I,J,T=model(Gold);IG=Matrix.hstack(I,J)
    I,J,V=model(Hold);IH=Matrix.hstack(I,J)
    a,b=IG.cols,IH.cols;n,q=IG.rows,IH.rows
    F=Matrix.vstack(Matrix.hstack(IG,zeros(n,b),-T,zeros(n,2)),Matrix.hstack(zeros(q,a),IH,zeros(q,1),-V,zeros(q,1)))
    z=zeros(1,a+b);t=Matrix.hstack(z,Matrix([[1,0,0]]));w=Matrix.hstack(z,Matrix([[0,1,0]]));s=Matrix.hstack(z,Matrix([[0,0,1]]))
    Ash=Matrix.vstack(F,w);Al=Matrix.vstack(F,t+p*s)
    Psh=Matrix.vstack(t,s);Pl=Matrix.vstack(w,s)
    assert smith(Ash)==smith(Al)==manual_smith(Ash)==manual_smith(Al)
    A=Matrix.vstack(Ash,Psh);B=Matrix.vstack(Al,Pl)
    assert smith(A)==smith(B)==manual_smith(A)==manual_smith(B)
    S=kernel_image(Psh,Ash);L=kernel_image(Pl,Al)
    assert smith(S)==manual_smith(S)==[1,p*p]
    assert smith(L)==manual_smith(L)==[p,p]
    print('p=',p,'same two full raw Smith profiles; output layers differ:',smith(S),smith(L))


if __name__=='__main__':
    rankone()
    two_profiles(double(2,False)[0],double(1,False)[0],2)
    a=(4,2,4,0,5,0,4,5,0) # 9
    b=(4,2,4,5,0)         # 3
    two_profiles(rows(a,1),rows(b,1),3)

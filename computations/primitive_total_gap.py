#!/usr/bin/env python3
"""Exact total-charge gap with the same two raw Smith lists."""
from sympy import Matrix,eye,zeros
from cyclotomic_bit_atlas import smith
from two_row_parity import manual_smith
from six_edge_primitive_price import split_coeff,joins,kernel_image
from triangle_particle_torsion import double
from triangle_depth_blocks import rows,PROGRAMS


def test(old,p):
    new,parts=split_coeff(old);n=len(new);I,J,T=joins(n,parts,3)
    v=next(i for i,r in enumerate(old) if r[0]==1)
    t=T[:,v-1:v];D=Matrix.hstack(I,J);a,N=D.cols,D.rows
    A1=Matrix.vstack(Matrix.hstack(D,-t,zeros(N,1)),Matrix.hstack(zeros(1,a+1),Matrix([[p]])))
    A2=Matrix.vstack(Matrix.hstack(D,zeros(N,2)),Matrix.hstack(zeros(1,a+1),Matrix([[1]])))
    P=Matrix.hstack(zeros(2,a),eye(2))
    assert smith(A1)==smith(A2)==manual_smith(A1)==manual_smith(A2)
    B1=Matrix.vstack(A1,P);B2=Matrix.vstack(A2,P)
    assert smith(B1)==smith(B2)==manual_smith(B1)==manual_smith(B2)
    M1=kernel_image(P,A1);M2=kernel_image(P,A2)
    assert smith(M1)==manual_smith(M1)==[p]
    assert smith(M2)==manual_smith(M2)==[1]
    print('p=',p,'same constraint and same border; primitive Smith entries',smith(M1),smith(M2))


if __name__=='__main__':
    test(double(1,False)[0],2);test(rows(PROGRAMS[2][0],1),47)

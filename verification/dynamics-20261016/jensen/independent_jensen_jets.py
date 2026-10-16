"""Jensen jets via finite Fourier convolution and exact inverse Fourier modes.

This does not import the author's Chebyshev implementation or use SymPy.
"""
from fractions import Fraction as F
from pathlib import Path
import json

ALPHA=F(19,20)
S=F(17,7)

def add(*args):
    out={}
    for a in args:
        for n,x in a.items():out[n]=out.get(n,F(0))+x
    return {n:x for n,x in out.items() if x}

def scale(a,c):return {n:c*x for n,x in a.items()}

def conv(a,b):
    out={}
    for n,x in a.items():
        for k,y in b.items():out[n+k]=out.get(n+k,F(0))+x*y
    return out

def B(a):return {n:x/(1+S*n*n) for n,x in a.items()}

def nonlinear(a,b):
    out={}
    for j,x in a.items():
        for k,y in b.items():
            n=j+k
            c=-1+ALPHA*S*n*k/(1+S*k*k)
            out[n]=out.get(n,F(0))+c*x*y
    return out

def inv_average(a,m,amplitude,root,power):
    q=amplitude/(m+root)
    out=F(0)
    for n,x in a.items():
        n=abs(n)
        if power==1:c=(-q)**n/root
        elif power==2:c=(-q)**n*(m+n*root)/root**3
        elif power==3:c=(-q)**n*((n*n-1)*root*root+3*n*m*root+3*m*m)/(2*root**5)
        else:raise ValueError(power)
        out+=x*c
    return out

def audit(m,lam):
    u={0:m,-1:m*F(12,25),1:m*F(12,25)}
    def linear(a):return {n:(1-S*n*n/lam)*x for n,x in a.items()}
    u1=add(linear(u),nonlinear(u,u))
    u2=add(linear(u1),nonlinear(u1,u),nonlinear(u,u1))
    u3=add(linear(u2),nonlinear(u2,u),nonlinear(u,u2),scale(nonlinear(u1,u1),2))
    v1,v2,v3=B(u1),B(u2),B(u3)
    def iu(a,p=1):return inv_average(a,m,m*F(24,25),m*F(7,25),p)
    def iv(a,p=1):return inv_average(a,m,m*F(7,25),m*F(24,25),p)
    j1=iv(v1)-iu(u1)
    j2=iv(v2)-iv(conv(v1,v1),2)-iu(u2)+iu(conv(u1,u1),2)
    j3=iv(v3)-3*iv(conv(v1,v2),2)+2*iv(conv(conv(v1,v1),v1),3)-iu(u3)+3*iu(conv(u1,u2),2)-2*iu(conv(conv(u1,u1),u1),3)
    return {'mean':str(m),'lambda':str(lam),'J_tau':str(j1),'J_tautau':str(j2),'J_tautautau':str(j3)}

def main():
    records=[audit(F(1),F(400)),audit(F(1,100),F(1000000))]
    assert records[0]['J_tau']=='1088527/352800000'
    assert records[0]['J_tautau']=='-1760129668692593599/20910597120000000000'
    assert records[1]['J_tau']=='6290527/35280000000'
    assert records[1]['J_tautau']=='36332033826840184481/209105971200000000000000'
    assert records[0]['J_tautautau']=='777706795537086860383569840169/12806921040592896000000000000000'
    assert records[1]['J_tautautau']=='1955152583097859437916602793620409/12806921040592896000000000000000000000'
    shape={0:F(1),-1:F(12,25),1:F(12,25)}
    aa=inv_average(B(conv(shape,shape)),F(1),F(7,25),F(24,25),1)-1
    hh=S*(F(25,7)-F(25,24))
    dd=F(records[0]['J_tau'])+hh/400
    tt=(dd+aa)/ALPHA
    assert aa==F(46121,105000)
    assert hh==F(7225,1176)
    assert dd==F(929611,50400000)
    assert tt==F(1214089,2520000)
    Path(__file__).with_name('independent-jensen-jets.json').write_text(json.dumps(records,indent=2)+'\n')
    print(json.dumps(records,indent=2))

if __name__=='__main__':main()

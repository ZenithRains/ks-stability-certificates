#!/usr/bin/env python3
"""Independent exact Laurent integration for an even two-segment density.

The piecewise resolvent is derived from the three slope jumps. Integration
is symbolic in E=exp(-L), before unrounded Fraction interval evaluation.
No primary capacity-replay code is imported.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import argparse
import hashlib
import json


def plus(*polys):
    out = {}
    for poly in polys:
        for key, value in poly.items():
            out[key] = out.get(key, F(0)) + value
    return {key:value for key,value in out.items() if value}


def scale(poly, value):
    return {key:value*x for key,x in poly.items() if value*x}


def product(left, right):
    out = {}
    for i,x in left.items():
        for j,y in right.items():
            out[i+j] = out.get(i+j,F(0)) + x*y
    return {key:value for key,value in out.items() if value}


def mono(exponent, coefficient=F(1)):
    return {exponent:coefficient} if coefficient else {}


def sum_terms(*polys):
    out = {}
    for poly in polys:
        for key,value in poly.items():
            out[key] = plus(out.get(key,{}),value)
    return {key:value for key,value in out.items() if value}


def multiply_terms(left,right):
    out = {}
    for (i,j),x in left.items():
        for (k,l),y in right.items():
            out[i+k,j+l] = plus(out.get((i+k,j+l),{}),product(x,y))
    return {key:value for key,value in out.items() if value}


def derivative_terms(poly):
    out = {}
    for (i,k),coefficient in poly.items():
        if i:
            out[i-1,k] = plus(out.get((i-1,k),{}),scale(coefficient,i))
        if k:
            out[i,k] = plus(out.get((i,k),{}),scale(coefficient,k))
    return {key:value for key,value in out.items() if value}


def iadd(x,y):
    return x[0]+y[0],x[1]+y[1]


def imul(x,y):
    values = [a*b for a in x for b in y]
    return min(values),max(values)


def ipow(x,n):
    if n<0:
        assert x[0]>0
        x,n=(1/x[1],1/x[0]),-n
    out=(F(1),F(1))
    for _ in range(n):
        out=imul(out,x)
    return out


def ieval(poly,x):
    out=(F(0),F(0))
    for n,c in poly.items():
        out=iadd(out,imul((c,c),ipow(x,n)))
    return out


def idiv(x,y):
    assert y[0]>0
    return imul(x,(1/y[1],1/y[0]))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def show(bounds):
    return {'lower':str(bounds[0]),'upper':str(bounds[1]),
            'display_lower':float(bounds[0]),'display_upper':float(bounds[1])}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('descriptor',type=Path)
    parser.add_argument('--output',required=True,type=Path)
    parser.add_argument('--primary-receipt',type=Path)
    args=parser.parse_args()
    data=json.loads(args.descriptor.read_text())
    required={'alpha','a','V','spacing','shape_values'}
    optional={'gap_floor','slope_ceiling','density_upper'}
    assert required <= set(data) <= required | optional
    alpha,a,V,L=map(F,(data['alpha'],data['a'],data['V'],data['spacing']))
    values=list(map(F,data['shape_values']))
    assert 0<alpha<1 and 0<a<1<V and 0<L<10
    assert len(values)==3 and values[0]==1 and 0<values[1]<1 and values[2]==0
    assert (1-alpha)*a==1-alpha*V
    middle=values[1]
    m1,m2=(middle-1)/L,-middle/L
    j1,j2=m2-m1,-m2
    d=V-a
    # Even shape: derivative jumps 2*m1 at 0, j1 at +/-L, j2 at +/-2L.
    # Bf=f+B(f''). D=Bf(0)=1+m1+j1*E+j2*E^2.
    D=plus(mono(0,1+m1),mono(1,j1),mono(2,j2))
    A0=plus(mono(1,j1/2),mono(2,j2/2))
    C0=plus(mono(0,m1),A0)
    A1=mono(2,j2/2)
    C1=plus(mono(0,m1),mono(-1,j1/2),mono(1,j1/2),mono(2,j2/2))
    C2=plus(C1,mono(-2,j2/2))
    regions=[(0,1,F(1),m1,A0,C0),
             (1,2,2*middle,m2,A1,C1),
             (2,None,F(0),F(0),{},C2)]

    def primitive(i,k,n):
        if n is None:
            assert k<0
            return {}
        x=n*L
        if k==0:
            return mono(0,x**(i+1)/F(i+1))
        coefficient=sum(F((-1)**j*factorial(i),factorial(i-j))*x**(i-j)/F(k)**(j+1)
                        for j in range(i+1))
        return mono(-k*n,coefficient)

    def integrate(poly,left,right):
        out={}
        for (i,k),coefficient in poly.items():
            out=plus(out,product(coefficient,plus(primitive(i,k-1,right),scale(primitive(i,k-1,left),-1))))
        return out

    def evaluate_terms(poly,n):
        return plus(*(product(coefficient,mono(-k*n,(n*L)**i))
                      for (i,k),coefficient in poly.items()))

    integrals={key:{} for key in ('U2','UV','V2','D1','D2')}
    preceding_v=preceding_vp=None
    for left,right,b,slope,A,C in regions:
        u={(0,0):plus(scale(D,a),mono(0,d*b)),(1,0):mono(0,d*slope)}
        v=sum_terms(u,{(0,1):scale(A,d),(0,-1):scale(C,d)})
        vp=derivative_terms(v)
        vpp=derivative_terms(vp)
        # Exact resolvent equation, interface continuity, and derivative continuity.
        assert sum_terms(v,{key:scale(value,-1) for key,value in vpp.items()})==sum_terms(u)
        if preceding_v is None:
            assert evaluate_terms(v,0)==scale(D,V)
            assert evaluate_terms(vp,0)=={}
        else:
            assert evaluate_terms(preceding_v,left)==evaluate_terms(v,left)
            assert evaluate_terms(preceding_vp,left)==evaluate_terms(vp,left)
        for key,x,y in [('U2',u,u),('UV',u,v),('V2',v,v),('D1',vp,vp),('D2',vpp,vpp)]:
            integrals[key]=plus(integrals[key],integrate(multiply_terms(x,y),left,right))
        preceding_v,preceding_vp=v,vp
    denom=product(D,D)
    U2,UV,V2,D1,D2=(integrals[key] for key in ('U2','UV','V2','D1','D2'))
    # The integration-by-parts reductions are exact polynomial identities.
    assert plus(D2,scale(U2,-1),scale(UV,2),scale(V2,-1))=={}
    assert plus(UV,scale(denom,-V*V/2),scale(V2,-F(1,2)),scale(D1,-1))=={}
    slope_num=plus(scale(UV,-F(1,2)),scale(V2,F(3,4)),scale(denom,-V*V/4))
    numerator=plus(U2,scale(slope_num,alpha))
    original=plus(scale(U2,1-alpha),scale(denom,alpha*V*V/2),
                  scale(V2,alpha/2),scale(D1,3*alpha/2),scale(D2,alpha))
    assert numerator==original

    lower=sum(L**j/F(factorial(j)) for j in range(81))
    ratio=L/F(82)
    assert ratio<1
    upper=lower+L**81/F(factorial(81))/(1-ratio)
    E=(1/upper,1/lower)
    D_interval=ieval(D,E)
    assert D_interval[0]>0
    qb=idiv(ieval(numerator,E),ieval(denom,E))
    sb=idiv(ieval(slope_num,E),ieval(denom,E))
    density_max=iadd((a,a),idiv((d,d),D_interval))
    assert qb[1]<V and sb[1]<0
    if 'gap_floor' in data:
        assert F(data['gap_floor'])>0 and V-qb[1]>F(data['gap_floor'])
    if 'slope_ceiling' in data:
        assert sb[1]<F(data['slope_ceiling'])<0
    if 'density_upper' in data:
        assert density_max[1]<F(data['density_upper'])
    assert qb[1]-qb[0]<F(1,10**70) and sb[1]-sb[0]<F(1,10**70)
    source_hashes={'descriptor':sha(args.descriptor),'independent_verifier':sha(Path(__file__))}
    if args.primary_receipt:
        primary=json.loads(args.primary_receipt.read_text())
        for key,bounds in [('Q',qb),('Q_original',qb),('dQ_dalpha',sb),('density_maximum',density_max)]:
            assert F(primary[key]['lower'])<=bounds[0]<=bounds[1]<=F(primary[key]['upper'])
        source_hashes['primary_receipt']=sha(args.primary_receipt)
    record={'status':'independent exact Laurent integration passed',
            'alpha':str(alpha),'a':str(a),'V':str(V),'spacing':str(L),'middle':str(middle),
            'slopes':[str(m1),str(m2)],'slope_jumps':[str(2*m1),str(j1),str(j2)],
            'Q':show(qb),'dQ_dalpha':show(sb),'gap':show((V-qb[1],V-qb[0])),
            'density_maximum':show(density_max),'E':show(E),
            'exact_checks':['resolvent equation in all three regions','signal and derivative continuity',
                            'signal maximum value and zero derivative at origin',
                            'two integration-by-parts polynomial identities',
                            'original and reduced Q symbolic identity',
                            'strict negative capacity reaction gap','strict negative alpha slope'],
            'maximum_property':'even nonincreasing positive shape convolved with the even decreasing positive resolvent kernel',
            'numerator_polynomial':{str(k):str(v) for k,v in sorted(numerator.items())},
            'slope_numerator_polynomial':{str(k):str(v) for k,v in sorted(slope_num.items())},
            'denominator_polynomial':{str(k):str(v) for k,v in sorted(denom.items())},
            'source_sha256':source_hashes}
    if alpha==F(457,500):
        assert qb[1]<V-F(9,10**8) and sb[1]<-F(91,1000)
        record['short_bounds']=['Q < V - 9/100000000','dQ/dalpha < -91/1000']
    args.output.write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps({'status':record['status'],'alpha':str(alpha),
                      'Q_upper':float(qb[1]),'gap_lower':float(V-qb[1]),
                      'slope_upper':float(sb[1]),
                      'symbolic_degrees':[max(numerator),max(slope_num),max(denom)]}))


if __name__=='__main__':
    main()

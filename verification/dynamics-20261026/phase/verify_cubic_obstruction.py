"""Exact full-PDE canonical cubic normal-form obstruction.

All acceptance calculations use Python's standard-library Fraction.  This
program uses the full quartic derivative evaluated at a finite Fourier state;
it does not project the PDE's generated harmonics back onto that state.
"""
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import json


def trim(p):
    p=list(p)
    while len(p)>1 and p[-1]==0:
        p.pop()
    return p


def add(p,q):
    r=[F(0)]*max(len(p),len(q))
    for i,a in enumerate(p):r[i]+=a
    for i,a in enumerate(q):r[i]+=a
    return trim(r)


def scale(p,a):return trim([a*x for x in p])


def mul(p,q):
    r=[F(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):r[i+j]+=a*b
    return trim(r)


def ev(p,x):
    value=F(0)
    for a in reversed(p):value=value*x+a
    return value


def d(n):return [1+F(n*n,25),-1+F(1,1+4*n*n)]


def nonlinearity(j,k):
    return [-F(1),2*(j+k)*(F(j,1+4*j*j)+F(k,1+4*k*k))]


def cubic(a,b,c):
    assert a+b+c==0
    return [-F(1),F(2,3)*sum(F(n*n,1+4*n*n) for n in (a,b,c))]


def gap(a,b,c):return add(add(d(a),d(b)),d(c))


def rectangle_bernstein(p,a0,da,t0,dt):
    """Monomial dictionary (alpha exponent,theta exponent) on a rectangle."""
    nx=max(i for i,j in p)
    ny=max(j for i,j in p)
    c={}
    for (i,j),v in p.items():
        for k in range(i+1):
            for l in range(j+1):
                c[k,l]=c.get((k,l),F(0))+v*comb(i,k)*a0**(i-k)*da**k*comb(j,l)*t0**(j-l)*dt**l
    b=[]
    for i in range(nx+1):
        for j in range(ny+1):
            b.append(sum(v*F(comb(i,k),comb(nx,k))*F(comb(j,l),comb(ny,l))
                         for (k,l),v in c.items() if k<=i and l<=j))
    return nx,ny,b


def cert(p):
    nx,ny,b=rectangle_bernstein(p,F(9,10),F(1,10),F(99,100),F(1,100))
    assert min(b)>0
    return {'degree':[nx,ny],'bernstein_coefficients':[str(x) for x in b],
            'minimum':str(min(b)),'minimum_decimal':float(min(b))}


def main():
    S=(-1,0,1)
    q={-1:F(133,400),0:-F(3,10),1:F(133,400)}
    triples=((0,0,0),(0,1,-1),(2,-1,-1))
    C=[cubic(*t) for t in triples]
    D=[gap(*t) for t in triples]
    assert D==[[F(3)],[F(77,25),-F(8,5)],[F(81,25),-F(216,85)]]
    # E2 and its linear dissipation at theta=1.
    E2=sum(x*x for x in q.values())/2
    assert E2==F(24889,160000)
    diss=[F(0)]
    for n,x in q.items():diss=add(diss,scale(d(n),x*x))

    # Cubic correction numerators, grouped by the three possible denominators.
    E3cat=[[F(0)] for _ in triples]
    for a,b,c in product(S,repeat=3):
        if a+b+c:continue
        cat=0 if a==b==c==0 else 1
        E3cat[cat]=add(E3cat[cat],scale(cubic(a,b,c),q[a]*q[b]*q[c]))

    # FULL PDE derivative: j+k may equal +/-2 although q_{+/-2}=0.
    Rcat=[[F(0)] for _ in triples]
    generated_second_harmonic=False
    for j,k,b,c in product(S,repeat=4):
        if j+k+b+c:continue
        if j+k==b==c==0:cat=0
        elif max(abs(j+k),abs(b),abs(c))<=1:cat=1
        else:cat=2; generated_second_harmonic=True
        numerator=mul(cubic(j+k,b,c),nonlinearity(j,k))
        Rcat[cat]=add(Rcat[cat],scale(numerator,3*q[j]*q[k]*q[b]*q[c]))
    assert generated_second_harmonic

    denominator=mul(mul(D[0],D[1]),D[2])
    multipliers=[mul(D[1],D[2]),mul(D[0],D[2]),mul(D[0],D[1])]
    E3num=[F(0)];Rnum=[F(0)]
    for i in range(3):
        E3num=add(E3num,mul(E3cat[i],multipliers[i]))
        Rnum=add(Rnum,mul(Rcat[i],multipliers[i]))

    # ENF'=theta^4 R4-theta^2 diss > 1/200.
    positivity={}
    for i,v in enumerate(Rnum):positivity[i,4]=v
    for i,v in enumerate(mul(diss,denominator)):positivity[i,2]=-v
    for i,v in enumerate(denominator):positivity[i,0]=-v/200
    # E3>0 and 0.7 E2 - theta E3>0 imply E2<ENF<1.7 E2.
    energy_positive={(i,0):v for i,v in enumerate(E3num)}
    energy_upper={(i,0):F(7,10)*E2*v for i,v in enumerate(denominator)}
    for i,v in enumerate(E3num):energy_upper[i,1]=-v
    certificates={
        'normal_form_derivative_exceeds_1_over_200':cert(positivity),
        'cubic_energy_positive':cert(energy_positive),
        'normal_form_energy_less_than_17_over_10_E2':cert(energy_upper),
    }
    for i,den in enumerate(D):
        certificates['positive_denominator_'+str(i)]=cert({(k,0):v for k,v in enumerate(den)})

    samples=[]
    for alpha in (F(9,10),F(99,100),F(1)):
        den=ev(denominator,alpha)
        r4=ev(Rnum,alpha)/den
        e3=ev(E3num,alpha)/den
        df=r4-ev(diss,alpha)
        samples.append({'alpha':str(alpha),'theta':'1','E2':str(E2),'E3':str(e3),
                        'normal_form_energy':str(E2+e3),'normal_form_derivative':str(df),
                        'normal_form_derivative_decimal':float(df),
                        'linear_dissipation':str(ev(diss,alpha)),'quartic_remainder':str(r4)})

    receipt={'scope':{'domain':'one-dimensional circle of length pi','lambda':'100',
                      'alpha_interval':['9/10','1'],'theta_interval':['99/100','1'],
                      'initial_state':'1+theta*(-3/10+(133/200)*cos(2x))',
                      'density_bounds':['7/200','273/200'],
                      'time':'tau=100*t'},
             'normalization':'E2=<q^2>/2; ordered Fourier triples and quadruples',
             'C_numerators':[[str(v) for v in p] for p in C],
             'D_denominators':[[str(v) for v in p] for p in D],
             'E3_numerators_by_denominator':[[str(v) for v in p] for p in E3cat],
             'R4_numerators_by_denominator':[[str(v) for v in p] for p in Rcat],
             'common_denominator':[str(v) for v in denominator],
             'E3_common_numerator':[str(v) for v in E3num],
             'R4_common_numerator':[str(v) for v in Rnum],
             'linear_dissipation_polynomial':[str(v) for v in diss],
             'certificates':certificates,'samples':samples,
             'status':'PASS: exact full-PDE initial obstruction on the entire parameter rectangle'}
    Path(__file__).with_name('cubic_obstruction_certificate.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps({'status':receipt['status'],'samples':samples,
                      'minimum_Bernstein_coefficients':{k:v['minimum'] for k,v in certificates.items()}},indent=2))


if __name__=='__main__':main()

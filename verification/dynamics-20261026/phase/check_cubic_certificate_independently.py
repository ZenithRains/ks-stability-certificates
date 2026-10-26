"""Audit every Bernstein coefficient list against the original u PDE.

This script does not import the author's verifier or its quartic grouping.
At an unisolvent tensor grid it evaluates the original u vector field and
the differential of the cubic form, then compares with the certificate's
Bernstein polynomial. The degree bounds are checked analytically in the
companion review. Positivity of all Bernstein coefficients then proves the
whole parameter-rectangle claims, rather than only the grid claims.
"""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
from itertools import permutations, product
import json

here = Path(__file__).resolve().parent
certificate_path = here/'cubic_obstruction_certificate.json'
if not certificate_path.exists():
    certificate_path = here.parent/'phase'/'cubic_obstruction_certificate.json'
certificate = json.loads(certificate_path.read_text())

def direct(alpha, theta):
    q={-1:theta*Q(133,400),0:-theta*Q(3,10),1:theta*Q(133,400)}
    u=dict(q);u[0]+=1
    v={n:z/Q(1+4*n*n) for n,z in u.items()}
    field={n:(1-Q(n*n,25))*u.get(n,0) for n in range(-2,3)}
    for j,k in product(u,repeat=2):
        n=j+k
        field[n]+=-u[j]*u[k]+4*alpha*n*k*u[j]*v[k]
    def decay(n):return Q(n*n,25)+1-alpha+alpha/Q(1+4*n*n)
    def cubic(a,b,c):
        total=sum(-1+4*alpha*(i+j)*Q(j,1+4*j*j)
                  for i,j,k in permutations((a,b,c)))
        return total/6/(decay(a)+decay(b)+decay(c))
    e2=sum(z*z for z in q.values())/2
    e3=sum(cubic(a,b,c)*q[a]*q[b]*q[c]
           for a,b,c in product(q,repeat=3) if a+b+c==0)
    derivative=sum(q[n]*field[-n] for n in q)
    derivative+=3*sum(cubic(-b-c,b,c)*field[-b-c]*q[b]*q[c]
                      for b,c in product(q,repeat=2))
    denominators=[Q(3),Q(77,25)-Q(8,5)*alpha,
                  Q(81,25)-Q(216,85)*alpha]
    den=denominators[0]*denominators[1]*denominators[2]
    return {
        'normal_form_derivative_exceeds_1_over_200':(derivative-Q(1,200))*den,
        'cubic_energy_positive':e3*den/theta**3,
        'normal_form_energy_less_than_17_over_10_E2':
            (Q(7,10)*e2-e3)*den/theta**2,
        **{'positive_denominator_'+str(i):d for i,d in enumerate(denominators)},
    }

def bernstein_value(coefficients,nx,ny,x,y):
    result=Q(0)
    for i in range(nx+1):
        for j in range(ny+1):
            result+=Q(coefficients[i*(ny+1)+j])*comb(nx,i)*x**i*(1-x)**(nx-i)*comb(ny,j)*y**j*(1-y)**(ny-j)
    return result

rows=[]
for name,record in certificate['certificates'].items():
    nx,ny=record['degree']; coeffs=record['bernstein_coefficients']
    assert len(coeffs)==(nx+1)*(ny+1)
    assert min(map(Q,coeffs))==Q(record['minimum'])>0
    count=0
    for i in range(nx+1):
        x=Q(i,nx) if nx else Q(0)
        for j in range(ny+1):
            y=Q(j,ny) if ny else Q(0)
            alpha=Q(9,10)+x/10
            theta=Q(99,100)+y/100
            lhs=direct(alpha,theta)[name]
            rhs=bernstein_value(coeffs,nx,ny,x,y)
            assert lhs==rhs,(name,x,y,lhs,rhs)
            count+=1
    rows.append({'claim':name,'degree':[nx,ny],
                 'unisolvent_exact_equalities':count,'positive_minimum':record['minimum']})
receipt={'status':'PASS','method':'original density PDE + direct differential + unisolvent Bernstein reconstruction',
         'total_exact_grid_equalities':sum(r['unisolvent_exact_equalities'] for r in rows),
         'checks':rows}
Path(__file__).with_name('independent-cubic-certificate.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))

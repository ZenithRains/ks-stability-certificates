"""Independent finite algebra replay using the unsymmetrized PDE vector field.

This script evaluates d(E2+E3)[F(q)] directly and compares it with the
certificate's rational derivatives. It does not import the certificate
generator or use its grouped quartic numerators.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json

q={0:-F(3,10),-1:F(133,400),1:F(133,400)}
receipt=json.loads(Path(__file__).with_name('cubic_obstruction_certificate.json').read_text())
checks=[]
for row in receipt['samples']:
    alpha=F(row['alpha'])
    def decay(n):return F(n*n,25)+1-alpha+alpha/F(1+4*n*n)
    def sym_cubic(a,b,c):
        # Build the energy cubic by averaging the original nonsymmetric
        # q_a q_b q_c coefficient over all six permutations, including repeats.
        vals=[]
        for i,j,k in ((a,b,c),(a,c,b),(b,a,c),(b,c,a),(c,a,b),(c,b,a)):
            vals.append(-1+4*alpha*(i+j)*F(j,1+4*j*j))
        return sum(vals)/6
    def h(a,b,c):return sym_cubic(a,b,c)/(decay(a)+decay(b)+decay(c))
    f={n:-decay(n)*q.get(n,F(0)) for n in range(-2,3)}
    for j,k in product(q,repeat=2):
        n=j+k
        f[n]+=(-1+4*alpha*n*F(k,1+4*k*k))*q[j]*q[k]
    de2=sum(q[n]*f[-n] for n in q)
    de3=F(0)
    for a,b,c in product(range(-2,3),repeat=3):
        if a+b+c:continue
        de3+=h(a,b,c)*(f[a]*q.get(b,0)*q.get(c,0)
                      +q.get(a,0)*f[b]*q.get(c,0)
                      +q.get(a,0)*q.get(b,0)*f[c])
    assert de2+de3==F(row['normal_form_derivative'])
    assert f[2]==f[-2]>0
    e3=sum(h(a,b,c)*q[a]*q[b]*q[c] for a,b,c in product(q,repeat=3) if a+b+c==0)
    assert e3==F(row['E3'])
    checks.append({'alpha':str(alpha),'direct_E2_derivative':str(de2),
                   'direct_E3_derivative':str(de3),'direct_ENF_derivative':str(de2+de3),
                   'generated_q2_derivative':str(f[2]),'status':'PASS'})
out={'method':'unsymmetrized full-PDE vector field and direct cubic differential',
     'checks':checks,'status':'PASS'}
Path(__file__).with_name('direct-derivative-receipt.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))

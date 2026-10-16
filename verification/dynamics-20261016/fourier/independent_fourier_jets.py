"""Independent exact initial jets, using the unsymmetrized PDE symbol."""
from fractions import Fraction as F
from pathlib import Path
import json

ALPHA=F(9,10)
LAM=F(100)

def add(a,b):
    out=dict(a)
    for n,x in b.items():
        out[n]=out.get(n,F(0))+x
    return {n:x for n,x in out.items() if x}

def bilinear(a,b):
    out={}
    for j,x in a.items():
        for k,y in b.items():
            n=j+k
            # Physical time; taxis derivative is placed on the second input.
            c=LAM*(-1+4*ALPHA*n*k/F(1+4*k*k))
            out[n]=out.get(n,F(0))+c*x*y
    return {n:x for n,x in out.items() if x}

def linear(a):
    return {n:(LAM-4*n*n)*x for n,x in a.items()}

def inner(a,b):
    return sum((x*b.get(-n,F(0)) for n,x in a.items()),F(0))

def main():
    a={0:F(7,10),1:F(133,400),-1:F(133,400)}
    q=add(a,{0:F(-1)})
    first=add(linear(a),bilinear(a,a))
    second=add(linear(first),add(bilinear(first,a),bilinear(a,first)))
    out={
        'E0':inner(q,q)/2,
        'Eprime0':inner(q,first),
        'Esecond0':inner(first,first)+inner(q,second),
        'Aprime0':2*first[1],
        'Asecond0':2*second[1],
        'mean_prime0':first[0],
        'second_harmonic_prime0':2*first[2],
    }
    assert out['E0']==F(24889,160000)
    assert out['Eprime0']==F(349699,200000)
    assert out['Esecond0']==F(-1051410855509,13600000000)
    assert out['Aprime0']==F(532,125)
    assert out['Asecond0']==F(-1319734927,2125000)
    assert out['mean_prime0']==F(-889,800)
    assert out['second_harmonic_prime0']==F(194579,20000)
    receipt={k:{'rational':str(v),'decimal':float(v)} for k,v in out.items()}
    Path(__file__).with_name('independent-fourier-jets.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt,indent=2))

if __name__=='__main__':main()

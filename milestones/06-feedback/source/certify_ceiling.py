"""Exact exclusion certificate for the specified scalar closure at alpha=.7533.

No floating-point quantities participate in acceptance. The companion module
rational_intervals.py bounds the elementary feedback formula, while integer
Euler recursion excludes every convex scalar entropy covering u>=.3876.
This certificate concerns the specified comparison/entropy method, not PDE
instability.
"""
from fractions import Fraction as Q
from math import isqrt
from time import perf_counter
from rational_intervals import I

# Necessary-condition failure for every convex density entropy with the
# specified scalar resolvent criterion on [floor,1]. Entire Euler step is exact.
def entropy_obstruction(gamma:Q, floor:Q, N:int=200000, D:int=10**22):
    # p_i = P/D is a lower bound for every admissible convex p(x_i).
    P=0
    count=int((1-floor)*N)
    start=perf_counter()
    for i in range(1,count+1):
        x=Q(i,N);p=Q(P,D)
        budget=x*(1-gamma)/gamma
        if p>budget:
            return {'proved':True,'x':str(x),'p_lower':str(p),'budget':str(budget),'N':N,'digits':D,'seconds':perf_counter()-start}
        if i==count:break
        disc=1-gamma*(1+p/x)
        if disc<0:raise AssertionError('discriminant missed')
        # Rational upper bound sqrt(disc)<=S/D.
        nn=disc.numerator*D*D;dd=disc.denominator
        S=isqrt(nn//dd)
        if S*S*dd<nn:S+=1
        root_up=Q(S,D)
        slope=x*(1-root_up)**2/(gamma*(1-x))
        newp=p+slope/N
        P=(newp.numerator*D)//newp.denominator
    return {'proved':False,'x':str(x),'p_lower':str(p),'budget':str(budget),'N':N,'seconds':perf_counter()-start}


def feedback_pair(alpha:Q, floor:Q):
    # Every interval endpoint is a Fraction. Square-root enclosures use
    # integer square roots, and log enclosures use an atanh series with a
    # geometric tail bound after dyadic range reduction.
    a=I(alpha);m=I(floor);be=1-a
    xi=((1+2*a/be).sqrt()-1)/2
    z=((1-m)/(1-be*m)).sqrt()
    value=-xi/(2*xi+1)*(1-z/xi).log()-(xi+1)/(2*xi+1)*(1+z/(xi+1)).log()+(1-z*z).log()
    assert value.lo>Q(-56,10000) and value.hi<Q(-55,10000)
    print('PASS signal-compatible pair:',alpha,floor,'exact log enclosure: (-0.0056,-0.0055)')
    return '-0.0056 < margin < -0.0055'

if __name__=='__main__':
    a=Q(7533,10000);m=Q(969,2500) # .3876
    feedback_pair(a,m)
    r=entropy_obstruction(a,m)
    print(r)
    assert r['proved']
    print('PASS: at alpha=0.7533 the optimized scalar feedback admits m=0.3876, but no convex density entropy in this scalar class can cover that floor, even with gamma=alpha.')

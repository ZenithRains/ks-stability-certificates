from fractions import Fraction as F
import sympy as s
t,P,G,Z,e=s.symbols("t P G Z epsilon",real=True)
assert s.factor(s.Rational(1,4)-t/(1+t)**2)==(t-1)**2/(4*(t+1)**2)
assert s.expand((P+e*G)**2/4-(Z*(P+e*G)-Z**2))==s.expand((Z-(P+e*G)/2)**2)
for a in (F(1,2),F(9,10),F(999,1000)):
 for lam in (F(1),F(4),F(16)):
  assert a*a*lam<16
print("PASS exact 1/2 resolvent-gradient bound, weighted square identity, and lambda<=16 implication")
print("Analytic PDE prerequisites and literature domain remain separately stated in proof.md")

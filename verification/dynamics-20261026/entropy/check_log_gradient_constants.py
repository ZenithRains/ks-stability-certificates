"""Exact rational constants in the fixed-box analytic obstruction.

The proof is in log-gradient-compensation.md. This small replay verifies
the displayed box, coefficient, and high-frequency lower-bound factors;
it does not replace the analytic proof or its independent review.
"""
from fractions import Fraction as F
from pathlib import Path
import json

a=F(53,100); b=F(147,100); c=F(1,4)
M=F(9,4); V=F(24,25); alpha=F(9,10)
assert a+b==2
assert 2+c==M
assert 2-c==F(7,4)
assert a+(b+c)/4==V
coefficient=(1-3*alpha/2)*F(7,4)+alpha*V/2
assert coefficient==-F(361,2000)
assert (-3*F(7,4)+V)/2<0
# z^2 >= N^2 sin^2(Nx)/81 on an interval of length 1/16.
# Its normalized sin^2 integral is >= 1/(128*pi) for N>=32.
assert (c/M)**2==F(1,81)
assert F(1,81*128)==F(1,10368)
assert F(361,2000)*F(1,10368)==F(361,20736000)
assert (F(8,9)-a)/b==F(323,1323)
assert (1-a)/b==F(47,147)
assert F(323,1323)>F(1,8)
assert 4*alpha-3==F(3,5)
receipt={
  'density_interval':[str(a),str(M)],
  'signal_interval':[str(a),str(V)],
  'alpha_interval':['9/10','1'],
  'gradient_coefficient_upper':str(coefficient),
  'production_lower_N2_over_pi':str(F(361,20736000)),
  'growth_rate_sequence':'lambda_N=N^4',
  'weighted_balanced_pair':['2','2-1/alpha'],
  'weighted_production_coefficient_lower':'(3/5) w(2)',
  'weighted_scope':'each fixed positive C2 w, independent of lambda',
  'status':'PASS: displayed rational constants; analytic asymptotic proof separate',
}
Path(__file__).with_name('log-gradient-constants.json').write_text(
  json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))

"""Independent rational acceptance of the explicit local-basin constants."""
from fractions import Fraction
from math import factorial
from pathlib import Path
import json

Q = Fraction
lam = Q(100)
critical_frequency_squared = Q(9)
gamma = critical_frequency_squared + lam / (1 + critical_frequency_squared)
assert (1 + critical_frequency_squared) ** 2 == lam
assert gamma == 19
rate = gamma / 8
linear_constant = 4 + 2 * (1 + lam)
gradient_constant = 4 * 11 * linear_constant
assert 101 < 11 ** 2
assert 1 / rate < Q(1, 2)
assert rate > 1
nonlinear_bound = lam * (linear_constant * Q(1, 2)
                        + 2 * gradient_constant * (Q(1, 2) + 2))
radius = Q(1, 10 ** 10)
assert linear_constant == 206
assert gradient_constant == 9064
assert nonlinear_bound == 4542300
bootstrap = 8 * linear_constant * nonlinear_bound * radius
tube = 4 * linear_constant * radius
assert bootstrap < 1 and tube < 1

# For x>0 and n+2>x, the ratio of successive omitted Taylor terms is
# bounded by x/(n+2); this bounds the entire remaining positive tail.
x = Q(5, 4)
n = 20
partial = sum((x ** j / factorial(j) for j in range(n + 1)), Q(0))
first_omitted = x ** (n + 1) / factorial(n + 1)
exp_upper = partial + first_omitted / (1 - x / (n + 2))
assert exp_upper < 4

receipt = {
    'scope': 'd=1, lambda=100, alpha in [0,1]; R or any circle',
    'critical_frequency_squared': str(critical_frequency_squared),
    'gamma': str(gamma),
    'rate': str(rate),
    'C0': str(linear_constant),
    'C1': str(gradient_constant),
    'K_upper': str(nonlinear_bound),
    'radius': str(radius),
    'density_prefactor': str(2 * linear_constant),
    'bootstrap_product': str(bootstrap),
    'tube_product': str(tube),
    'exp_5_over_4_rational_upper': str(exp_upper),
    'exp_5_over_4_upper_below_4': True,
    'status': 'PASS',
}
target = Path(__file__).with_name('independent-endpoint-constants.json')
target.write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps({k: v for k, v in receipt.items()
                  if k != 'exp_5_over_4_rational_upper'}, indent=2))

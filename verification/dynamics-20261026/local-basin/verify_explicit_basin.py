"""Exact final bootstrap for the analytically proved 1D endpoint basin."""
from fractions import Fraction as F
from pathlib import Path
import json

gamma=F(19)
nu=gamma/8
c0=F(206)
c1=F(9064)
k=100*(c0/2+2*c1*(F(1,2)+2))
delta=F(1,10**10)
assert gamma==2*10-1 and c0==4+2*101
assert 101<11**2 and c1==4*11*c0
assert 1/nu<F(1,2) and nu>1
# pi<4 gives b_1<2 and sqrt(pi)/sqrt(nu)<2.
assert k==4542300
assert 8*c0*k*delta<1 and 4*c0*delta<1
out={
 'scope':'d=1, lambda=100, alpha in [0,1], R or any circle',
 'gamma':str(gamma),'nu':str(nu),'C0':str(c0),'C1':str(c1),
 'K_upper':str(k),'initial_Linf_radius':str(delta),
 'density_prefactor':str(2*c0),
 'bootstrap_product_8C0Kdelta':str(8*c0*k*delta),
 'tube_product_4C0delta':str(4*c0*delta),
 'status':'PASS; kernel and PDE estimates have a separate analytic review',
}
Path(__file__).with_name('explicit-basin-receipt.json').write_text(
 json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))

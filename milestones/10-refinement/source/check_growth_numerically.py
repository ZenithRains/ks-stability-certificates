"""Independent Fourier diagnostic for the analytic long-wave counterexample.
The limiting rational coefficient is proved in the note; these floating-point
values are diagnostics rather than finite-k certificates.
"""
import numpy as np
from fractions import Fraction
N=65536
x=np.arange(N)*2*np.pi/N
u=(10001-9999*np.cos(x))/(91*(101-99*np.cos(x)))
al,lam,p=.8,1.,4.
print('Exact limiting coefficient:',Fraction(127975383,120571360))
print('k, D_p, derivative(D_p/mean), derivative/(lambda*p*(p+1)*k^2)')
for k in [.002,.001,.0005,.00025]:
 freq=np.fft.fftfreq(N,1/N)*k
 def B(f):return np.fft.ifft(np.fft.fft(f)/(1+freq**2)).real
 def der(f):return np.fft.ifft(np.fft.fft(f)*1j*freq).real
 def lap(f):return np.fft.ifft(np.fft.fft(f)*(-freq**2)).real
 v=B(u);A=B(u**(-p));D=np.mean(v**(p+1)*A)-u.mean()
 psi=(p+1)*B(v**p*A)-p*u**(-p-1)*B(v**(p+1))-1
 ut=lap(u)-al*lam*der(u*der(v))+lam*u*(1-u)
 rate=np.mean(psi*ut)/u.mean()-D*ut.mean()/u.mean()**2
 print(k,D,rate,rate/(lam*p*(p+1)*k*k))

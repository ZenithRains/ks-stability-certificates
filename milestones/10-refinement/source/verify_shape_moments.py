import sympy as s
c=s.symbols('c');f=(10001-9999*c)/(91*(101-99*c))
fc=s.diff(f,c)

def avg_rat(ex):
 ex=s.apart(ex,c)
 terms=s.Add.make_args(ex);res=0
 for tt in terms:
  num,den=s.fraction(tt);poly=s.Poly(den,c)
  if poly.degree()==0:
   pp=s.Poly(num/den,c)
   for (n,),co in pp.terms():
    if n%2==0:res+=co*s.binomial(n,n//2)/2**n
   continue
  coef,factors=s.factor_list(den,c)
  assert len(factors)==1
  fact,n=factors[0];pp=s.Poly(fact,c);assert pp.degree()==1
  A=pp.nth(0);B=-pp.nth(1)
  if A<0:A=-A;B=-B;coef*=(-1)**n
  disc=s.sqrt(A*A-B*B)
  assert disc.is_Rational
  # E [(A-B cos)^(-n)] = disc^(-n) P_{n-1}(A/disc)
  res+=num/coef*disc**(-n)*s.legendre(n-1,A/disc)
 return s.factor(res)
M=avg_rat(f);M2=avg_rat(f*f);F=avg_rat((1-c*c)*fc*fc/f);G=avg_rat((1-c*c)*fc*fc)
assert M==1
C=s.factor(M2*F-3*G)
print('f(theta)=(10001-9999 cos(theta))/(91(101-99 cos(theta)))')
for name,q in [('mean',M),('M2',M2),('Fisher',F),('gradient_square',G),('M2_Fisher-3_gradient_square',C)]:print(name,q,'=',float(q))
assert C>0

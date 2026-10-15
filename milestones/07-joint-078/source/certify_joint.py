"""Exact polynomial certificate for a joint density--signal entropy.

All coefficients are fixed integers after the proposal file is frozen.
Acceptance uses Fraction and SymPy rational polynomial arithmetic; no mesh
sampling enters the verification. Two triangles resolve the quadratic zero
at the equilibrium in each rectangle. Run: python certify_joint.py
"""
from fractions import Fraction as Q
from collections import deque
from math import comb
from pathlib import Path
import json,sys,time
import sympy as sp
OUT=Path(__file__).resolve().parent

def freeze(src):
 r=json.loads(Path(src).read_text());scale=10**10;nu,nh,ng=r['nu'],r['nh'],r['ng']
 cs=[int(round(c*scale)) for c in r['coeffs'][:-1]]
 lo=cs[:nu+1];hi=cs[nu+1:nu+nh+2];gg=cs[nu+nh+2:]
 lo[0]=scale//2-sum((-1)**j*lo[j] for j in range(1,len(lo)))
 hi[0]=scale//2-sum((-1)**j*hi[j] for j in range(1,len(hi)))
 d=dict(alpha='39/50',a='183/1000',V='1231/1000',M='23/5',denominator=scale,lo=lo,hi=hi,G=gg,delta='1/20000',h_convexity='1/100',G_derivative='1/200')
 (OUT/'joint_coefficients.json').write_text(json.dumps(d,indent=2))

def rat(x):return Q(int(sp.numer(x)),int(sp.denom(x)))
def coeffs2(expr,x,y):
 p=sp.Poly(sp.expand(expr),x,y);nx=p.degree(x);ny=p.degree(y)
 pp=[[Q(0) for _ in range(ny+1)] for i in range(nx+1)]
 for (i,j),v in p.terms():pp[i][j]=rat(v)
 tmp=[[sum((pp[k][j]*Q(comb(i,k),comb(nx,k)) for k in range(i+1)),Q(0)) for j in range(ny+1)] for i in range(nx+1)]
 bb=[[sum((tmp[i][k]*Q(comb(j,k),comb(ny,k)) for k in range(j+1)),Q(0)) for j in range(ny+1)] for i in range(nx+1)]
 return bb

def split1(row):
 a=list(row);left=[a[0]];right=[a[-1]]
 while len(a)>1:
  a=[(s+t)/2 for s,t in zip(a,a[1:])];left.append(a[0]);right.append(a[-1])
 return left,right[::-1]

def split2(mat,axis):
 nx,ny=len(mat),len(mat[0]);l=[[Q(0)]*ny for i in range(nx)];r=[[Q(0)]*ny for i in range(nx)]
 if axis==0:
  for j in range(ny):
   aa,bb=split1([mat[i][j] for i in range(nx)])
   for i in range(nx):l[i][j]=aa[i];r[i][j]=bb[i]
 else:
  for i in range(nx):l[i],r[i]=split1(mat[i])
 return l,r

def certificate(expr,x,y,name,maxdepth=40):
 mat=coeffs2(expr,x,y); todo=deque([(mat,0,(Q(0),Q(1),Q(0),Q(1)))]);leaves=[];seen=0;t0=time.time()
 while todo:
  co,dep,box=todo.popleft();seen+=1;mn=min(min(row) for row in co);mx=max(max(row) for row in co)
  if mn>=0:
   leaves.append(dict(box=[str(z) for z in box],minimum=str(mn),depth=dep));continue
  if mx<0 or dep>=maxdepth:
   raise AssertionError(f'{name}: failure {box} depth={dep} min={float(mn)} max={float(mx)}')
  dx=max((abs(co[i+1][j]-co[i][j]) for i in range(len(co)-1) for j in range(len(co[0]))),default=Q(0))
  dy=max((abs(co[i][j+1]-co[i][j]) for i in range(len(co)) for j in range(len(co[0])-1)),default=Q(0))
  axis=0 if dx>dy else 1
  left,right=split2(co,axis);a,b,c,d=box
  if axis==0:
   mid=(a+b)/2;bl=(a,mid,c,d);br=(mid,b,c,d)
  else:
   mid=(c+d)/2;bl=(a,b,c,mid);br=(a,b,mid,d)
  todo.append((left,dep+1,bl));todo.append((right,dep+1,br))
  if seen%2000==0:print('  progress',name,seen,'pending',len(todo),flush=True)
 print(f'PASS {name}: degree=({len(mat)-1},{len(mat[0])-1}), leaves={len(leaves)}, depth={max(z["depth"] for z in leaves)}, seconds={time.time()-t0:.1f}',flush=True)
 return dict(name=name,degrees=[len(mat)-1,len(mat[0])-1],leaves=leaves)

def main():
 d=json.loads((OUT/'joint_coefficients.json').read_text());alpha,a,V,M,delta=[sp.Rational(d[k]) for k in ['alpha','a','V','M','delta']];den=d['denominator'];q,z,x,y=sp.symbols('q z x y')
 def poly(cs,arg):return sp.expand(sum(sp.Rational(c,den)*sp.legendre(j,arg) for j,c in enumerate(cs)))
 hlow=sp.expand(q*q*poly(d['lo'],-2*q/(1-a)-1));hhigh=sp.expand(q*q*poly(d['hi'],2*q/(M-1)-1));G=sp.expand(z*poly(d['G'],2*(1+z-a)/(V-a)-1))
 assert hlow.subs(q,0)==hhigh.subs(q,0)==0
 assert sp.diff(hlow,q).subs(q,0)==sp.diff(hhigh,q).subs(q,0)==0
 assert sp.diff(hlow,q,2).subs(q,0)==sp.diff(hhigh,q,2).subs(q,0)==1
 assert G.subs(z,0)==0
 checks=[]
 for name,h,Qmax,sgn in [('low',hlow,1-a,-1),('high',hhigh,M-1,1)]:
  cc=sp.diff(h,q,2).subs(q,sgn*Qmax*x)-sp.Rational(d['h_convexity'])
  checks.append(certificate(cc,x,y,'convex_'+name))
 cc=sp.diff(G,z).subs(z,a-1+(V-a)*x)-sp.Rational(d['G_derivative'])
 checks.append(certificate(cc,x,y,'G_increasing'))
 for name,h,Qmax,sgn in [('low',hlow,1-a,-1),('high',hhigh,M-1,1)]:
  hp=sp.diff(h,q);H=(1+q)*hp-h;R=(1+q)*q*hp
  P=sp.Poly(sp.expand(R-(alpha*H+G)*(q-z)-delta*(q*q+z*z)),q,z)
  assert all(i+j>=2 for (i,j),c in P.terms())
  for zn,Zmax,zsgn in [('low',1-a,-1),('high',V-1,1)]:
   for tri in [0,1]:
    # q=sign*Q*x, z=sign*Z*x*y on first triangle; reverse on second.
    terms=[]
    for (i,j),c in P.terms():
     terms.append(c*(sgn*Qmax)**i*(zsgn*Zmax)**j*x**(i+j-2)*y**(j if tri==0 else i))
    checks.append(certificate(sum(terms),x,y,f'P_{name}_{zn}_triangle{tri}'))
 # The original scalar comparisons imply a<u and v<V eventually.
 beta=1-alpha;kreq=max(1/V,alpha/(1-beta*a));vreq=2*kreq-1
 assert vreq>0 and 1-alpha**2>vreq**2 and M>1/beta
 print('PASS exact comparison bounds',flush=True)
 (OUT/'joint_certificate.json').write_text(json.dumps(dict(parameters=d,checks=checks),indent=2))
 print('ALL JOINT POLYNOMIAL CERTIFICATES PASSED',flush=True)
if __name__=='__main__':
 if len(sys.argv)>1 and sys.argv[1]=='freeze':freeze(sys.argv[2])
 else:main()

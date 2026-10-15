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


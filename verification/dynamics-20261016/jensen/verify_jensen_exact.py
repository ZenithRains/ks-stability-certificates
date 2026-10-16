#!/usr/bin/env python3
"""Exact checks of full-PDE initial Jensen jets. Python standard library only."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import hashlib,json

Z=F(0);O=F(1)
def trim(p):
 p=list(map(F,p))
 while len(p)>1 and not p[-1]:p.pop()
 return p

def add(p,q):
 r=[Z]*max(len(p),len(q))
 for i,v in enumerate(p):r[i]+=v
 for i,v in enumerate(q):r[i]+=v
 return trim(r)
def scale(p,c):return trim([c*v for v in p])
def sub(p,q):return add(p,scale(q,-1))
def mul(p,q):
 r=[Z]*(len(p)+len(q)-1)
 for i,a in enumerate(p):
  for j,b in enumerate(q):r[i+j]+=a*b
 return trim(r)
def der(p):return trim([i*p[i] for i in range(1,len(p))] or [Z])
def lap(p):return sub(mul([1,0,-1],der(der(p))),mul([0,1],der(p)))
def div(p,q):
 return sub(mul([1,0,-1],add(mul(der(p),der(q)),mul(p,der(der(q))))),mul([0,1],mul(p,der(q))))
def cheb(n):
 if n==0:return [O]
 if n==1:return [Z,O]
 a,b=[O],[Z,O]
 for j in range(2,n+1):a,b=b,sub(mul([0,2],b),a)
 return b

def resolvent(p,s):
 rem=trim(p);out=[Z]
 for n in range(len(rem)-1,-1,-1):
  c=cheb(n);a=rem[n]/c[-1] if n<len(rem) else Z
  out=add(out,scale(c,a/(1+n*n*s)))
  rem=sub(rem,scale(c,a))
 assert rem==[Z]
 return out

def vector(u,s,alpha,eps):
 return add(add(scale(lap(u),eps*s),scale(div(u,resolvent(u,s)),-alpha*s)),sub(u,mul(u,u)))
def lin(u,w,s,alpha,eps):
 tax=add(div(w,resolvent(u,s)),div(u,resolvent(w,s)))
 return add(add(scale(lap(w),eps*s),scale(tax,-alpha*s)),sub(w,scale(mul(u,w),2)))

def avgcos(n):return F(comb(n,n//2),2**n) if n%2==0 else Z

def invmom(p,m,a,root,j):
 assert m*m-a*a==root*root and root>0
 deg=len(p)-1;table=[[avgcos(n) for n in range(deg+1)]]
 for r in range(1,j+1):
  I0={1:1/root,2:m/root**3,3:(2*m*m+a*a)/(2*root**5)}[r]
  line=[I0]
  for n in range(1,deg+1):line.append((table[r-1][n-1]-m*line[n-1])/a)
  table.append(line)
 return sum((p[n]*table[j][n] for n in range(deg+1)),Z)

def jets(m,lam):
 alpha=F(19,20);s=F(17,7);eps=1/lam
 u=[m,m*F(24,25)];v=resolvent(u,s)
 assert v==[m,m*F(7,25)]
 u1=vector(u,s,alpha,eps);u2=lin(u,u1,s,alpha,eps)
 u3=sub(sub(lin(u,u2,s,alpha,eps),scale(div(u1,resolvent(u1,s)),2*alpha*s)),scale(mul(u1,u1),2))
 v1,v2,v3=[resolvent(p,s) for p in (u1,u2,u3)]
 iu=lambda p,j=1:invmom(p,m,m*F(24,25),m*F(7,25),j)
 iv=lambda p,j=1:invmom(p,m,m*F(7,25),m*F(24,25),j)
 j1=iv(v1)-iu(u1)
 j2=iv(v2)-iv(mul(v1,v1),2)-iu(u2)+iu(mul(u1,u1),2)
 j3=iv(v3)-3*iv(mul(v1,v2),2)+2*iv(mul(mul(v1,v1),v1),3)-iu(u3)+3*iu(mul(u1,u2),2)-2*iu(mul(mul(u1,u1),u1),3)
 # Scalar square roots make all the inverse moments rational.
 return j1,j2,j3

expected=[(F(1),F(400),(
 F(1088527,352800000),
 -F(1760129668692593599,20910597120000000000),
 F(777706795537086860383569840169,12806921040592896000000000000000))),
 (F(1,100),F(1000000),(
 F(6290527,35280000000),
 F(36332033826840184481,209105971200000000000000),
 F(1955152583097859437916602793620409,12806921040592896000000000000000000000)))]
checks=[]
for m,lam,want in expected:
 got=jets(m,lam);assert got==want
 checks.append({'mean':str(m),'lambda':str(lam),'J_tau':str(got[0]),'J_tautau':str(got[1]),'J_tautautau':str(got[2]),'pass':True})
# Independent first-derivative terms from the sinusoidal resolvent formulas.
s=F(17,7);a=F(24,25);b=F(7,25);ru=F(7,25);rv=F(24,25);q=b/(1+rv)
L=s/(1+s)*(1-ru)
T=L+s*(-b*q/((1+s)*rv)+a*b*q*q/((1+4*s)*rv))
A=(1+a*a/2-2*b*q+a*a*q*q/(2*(1+4*s)))/rv-1
H=s*(1/ru-1/rv);D=F(19,20)*T-A
assert (L,T,A,H,D)==(F(51,100),F(1214089,2520000),F(46121,105000),F(7225,1176),F(929611,50400000))
for m,lam,want in expected:assert m*D-H/lam==want[0]
assert all(x>0 for x in jets(F(1,100),F(1000000)))
# Polynomial instance of (I-dxx)W=(vxx)^2+2(vx)^2.
v=[F(1),b];u=sub(v,scale(lap(v),s));u2=mul(u,u);vv=mul(v,v)
W=sub(resolvent(u2,s),vv)
rhs=add(scale(mul(lap(v),lap(v)),s*s),scale(mul([1,0,-1],mul(der(v),der(v))),2*s))
assert sub(W,scale(lap(W),s))==rhs
files=['jensen_bad_state_lifetime.md','verify_jensen_exact.py','derive_initial.py','initial_derivatives.json','initial_derivatives_small_mean.json']
root=Path(__file__).resolve().parent
receipt={'status':'PASS','scope':'exact full-PDE initial derivatives and a polynomial variance identity; analytic lifespan proof separately reviewed','checks':checks,'base_terms':{k:str(v) for k,v in [('L',L),('T',T),('A',A),('H',H),('D',D)]},'sha256':{f:hashlib.sha256((root/f).read_bytes()).hexdigest() for f in files}}
(root/'verification.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))

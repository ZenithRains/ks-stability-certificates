#!/usr/bin/env python3
"""Replay an obstruction for convex density entropy and an arbitrary signal multiplier."""
from fractions import Fraction as F
from pathlib import Path
import json,sys,hashlib

if not __debug__:
 raise RuntimeError("Run this exact certificate verifier without Python optimization.")

def verify(path):
 d=json.loads(Path(path).read_text());assert d['schema']=='joint-entropy-convex-obstruction-v1';alpha=F(d['alpha']);eta=F(str(d['eta']));s=list(map(F,d['s']));r=list(map(F,d['r']));n=len(s);m=len(r)
 assert 0<alpha<1 and eta in [F(0),F(1,4)]
 a,V,M=(F('.098'),F('1.239'),F('4.39')) if eta==0 else (F('.207'),F('1.186'),F('4.38'))
 assert s[0]==r[0]==a and s[-1]==M and r[-1]==V
 assert all(x<y for x,y in zip(s,s[1:])) and all(x<y for x,y in zip(r,r[1:]))
 assert s.count(F(1))==r.count(F(1))==1
 is1=s.index(F(1));ir1=r.index(F(1));fixed={is1,n+is1,2*n+ir1};free=[j for j in range(2*n+m) if j not in fixed];reindex={j:k for k,j in enumerate(free)}
 # The rational finite rectangle is contained in every comparison rectangle at alpha.
 rad=(1+alpha*eta)**2-alpha**2
 for threshold in [1/V,alpha/(1-(1-alpha)*a)]:
  root_req=2*threshold-1+alpha*eta
  assert root_req>0 and rad<root_req**2
 assert M<(1-alpha*a)/(1-alpha)
 total=[F(0)]*len(free);brhs=F(0);weights=list(map(F,d['weights']));labels=d['labels']
 assert len(weights)==len(labels)>0 and all(y>=0 for y in weights)
 for y,label in zip(weights,labels):
  kind=label[0];i=label[1];assert kind in ['joint','convex_up']
  if kind=='joint':
   assert len(label)==3 and 0<=i<n
   j=label[2];assert isinstance(i,int) and isinstance(j,int) and 0<=j<m
   dd=s[i]-r[j];q=s[i]-1;z=r[j]-1;row={i:-alpha*dd,n+i:-s[i]*(q-alpha*dd),2*n+j:dd};rhs=-(q*q+z*z)
  elif kind=='convex_up':
   assert len(label)==2 and isinstance(i,int) and 0<=i<n-1
   dx=s[i+1]-s[i];row={i:F(-1),i+1:F(1),n+i+1:-dx};rhs=F(0)
  else:raise ValueError(kind)
  row={reindex[j]:v for j,v in row.items() if j not in fixed and v};scale=max(map(abs,row.values()),default=F(1))
  for j,v in row.items():total[j]+=y*v/scale
  brhs+=y*rhs/scale
 assert all(v==0 for v in total) and brhs==-1
 return {'status':'exact-infeasibility-certified','alpha':str(alpha),'eta':str(eta),'inner_rectangle':{'a':str(a),'V':str(V),'M':str(M)},'dual_terms':len(weights),'free_variables':len(free),'A_transpose_y':'0','b_dot_y':'-1','sha256':hashlib.sha256(Path(path).read_bytes()).hexdigest()}
if __name__=='__main__':
 for p in sys.argv[1:]:print(json.dumps(verify(p),ensure_ascii=False))

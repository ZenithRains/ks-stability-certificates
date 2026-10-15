#!/usr/bin/env python3
"""Independent Fraction reconstruction of piecewise potential entropy and covers."""
from fractions import Fraction as F
from pathlib import Path
from math import comb,factorial
import argparse,hashlib,json,sys

def hashes(paths,base):
    digest=hashlib.sha256();individual={}
    for path in sorted(paths):
        key=str(path.relative_to(base));raw=path.read_bytes();digest.update(key.encode());digest.update(b'\0');digest.update(raw);individual[key]=hashlib.sha256(raw).hexdigest()
    return digest.hexdigest(),individual

def floor_descriptor(data,comparison):
    """Aggregate normalized atoms and solve the adjoint independently of checker code."""
    desc=data['floor'];alpha=F(data['alpha']);S,P,g=[F(desc[k]) for k in ('square_S','square_P','gamma')]
    assert S>0 and P>0 and g>F(1,2)
    def add(*ps):
        out={}
        for p in ps:
            for k,v in p.items():out[k]=out.get(k,F(0))+v
        return {k:v for k,v in out.items() if v}
    def scale(p,c):return {k:v*c for k,v in p.items() if v*c}
    def diff(p):return {k-1:k*v for k,v in p.items() if k}
    def moment(p,rate):return sum((v*F(factorial(k))/rate**(k+1) for k,v in p.items()),F(0))
    psi={}
    for atom in desc['atoms']:
        k=atom['degree'];w=F(atom['weight']);assert type(k) is int and 2<=k<=64 and w>0
        psi[k]=psi.get(k,F(0))+w*g**(k+1)/factorial(k)
    rhs=add(scale(psi,1-g*g),scale(diff(psi),2*g),scale(diff(diff(psi)),-1));diag=g*g+S*g+P;p={}
    for k in range(max(rhs),-1,-1):p[k]=(rhs.get(k,F(0))+(2*g+S)*(k+1)*p.get(k+1,F(0))-(k+2)*(k+1)*p.get(k+2,F(0)))/diag
    assert add(diff(diff(p)),scale(diff(p),-(2*g+S)),scale(p,diag),scale(rhs,-1))=={}
    psq={}
    for i,v in p.items():
        for j,w in p.items():psq[i+j]=psq.get(i+j,F(0))+v*w
    I=moment(psi,g);C=p.get(1,F(0))-(S+g)*p.get(0,F(0));N=moment(psq,2*g-1)
    c1=2-alpha/2-S*S-S+2*P;c0=alpha/2-P*P-(1+S)*P;K=1-alpha/2+P*(1+S)
    compatibility=(1-K)*N-max(F(0),I+C)**2
    assert c0>=0 and c1>=0 and alpha<K<1 and N>0 and I>0 and I+C==P*moment(p,g) and compatibility>=0
    a=F(desc['initial_a']);initial=K-alpha/(1-(1-alpha)*a);assert 0<a<1 and initial>0
    values={'square_S':S,'square_P':P,'kappa':K,'gradient_remainder':c1,'signal_remainder':c0,'kappa_minus_alpha':K-alpha,'initial_a':a,'initial_density_margin':initial,'gamma':g,'I':I,'C':C,'N':N,'smaller_alpha_compatibility_margin':compatibility}
    for key,value in values.items():assert F(comparison[key])==value
    assert comparison['atoms']==len(desc['atoms']) and comparison['maximum_degree']==max(psi)
    assert len(comparison['stages'])==len(desc['stages']);stages=[]
    for k,(stage,row) in enumerate(zip(desc['stages'],comparison['stages'])):
        V,out=F(stage['V']),F(stage['a_out']);assert a<out<1<V
        t=max(F(0),a*I+C*V);signal=K*V*V+t*t/N-V;derivative=2*K*V-1+2*C*t/N;density=(1-alpha*V)/(1-alpha)-out
        assert min(signal,derivative,density)>0
        assert row['stage']==k and F(row['a_in'])==a and F(row['V'])==V and F(row['a_out'])==out
        assert F(row['signal_margin'])==signal and F(row['signal_derivative_margin'])==derivative and F(row['density_lower_margin'])==density
        stages.append({'stage':k,'floor_input':str(a),'floor_output':str(out),'signal_upper':str(V),'strict_signal_margin':str(signal),'upper_root_derivative_margin':str(derivative),'strict_density_floor_margin':str(density)});a=out
    assert a==F(data['a'])==F(comparison['terminal_a']) and V==F(data['V'])==F(comparison['terminal_V'])
    upper=F(data['M'])-(1-alpha*a)/(1-alpha);assert upper>0 and F(comparison['upper_density_margin'])==upper
    return {'descriptor_SHA256':hashlib.sha256(json.dumps(desc,sort_keys=True,separators=(',',':')).encode()).hexdigest(),'adjoint_polynomial_residual':'0','I':str(I),'C':str(C),'N':str(N),'two_halfline_Cauchy_norm':'N','smaller_alpha_compatibility_margin':str(compatibility),'non_circularity':'Raw strict initial floor and already established preceding floor at every stage','stages':stages,'final_density_upper_margin':str(upper)}

def review(repo,candidate,receipt_path,floor_path=None):
    sys.path.insert(0,str(repo/'verification/one-dimensional-20261015'))
    from independent_receipt_review import add,scale,mul,diff,affine,legendre_sum,uni,addterm,validate_cover_and_bounds
    raw=(candidate/'coefficients.json').read_bytes();d=json.loads(raw);rr=receipt_path.read_bytes();r=json.loads(rr)
    strict=r['status']=='algebra-certified'
    bound={};floor_review=None
    if strict:
        assert r['pde_reviewed'] is False and not r['failures'] and r['contract_id']=='ks-joint-entropy-piecewise-1d-v1'
        rows=[x for x in r['certificates'] if x['coefficients_sha256']==hashlib.sha256(raw).hexdigest()];assert len(rows)==1;r=rows[0]
        own,of=hashes((repo/'checker_piecewise_1d').glob('*.py'),repo);shared,sf=hashes([repo/'checker'/n for n in ('__init__.py','inputs.py','bernstein.py')],repo)
        assert r['checker_sha256']==own and r['checker_sources_sha256']==of and r['shared_checker_sha256']==shared and r['shared_sources_sha256']==sf
        contract=hashlib.sha256((repo/'docs/contract-piecewise-1d.md').read_bytes()).hexdigest();assert r['contract_sha256']==contract
        bound={'checker_SHA256':own,'shared_checker_SHA256':shared,'contract_SHA256':contract}
        floor_review=floor_descriptor(d,r['comparisons'])
    else:assert r['status']=='proposal-arithmetic-passed'
    assert r['parameters']==d
    assert r['coefficients_sha256']==hashlib.sha256(raw).hexdigest()
    alpha,a,V,M,c,delta,hc,gc=[F(d[k]) for k in ('alpha','a','V','M','potential_coefficient','delta','h_convexity','modified_G_derivative')]
    assert 0<alpha<1 and 0<a<1<V and M>1 and c>=0 and min(delta,hc,gc)>0
    floor_raw=None
    if floor_path:
        floor_raw=floor_path.read_bytes();floor=json.loads(floor_raw)
        assert F(floor['alpha'])==alpha and all(F(floor['final_box'][k])==v for k,v in [('a',a),('V',V),('M',M)])
    else:assert strict
    # This proposal receipt explicitly verifies entropy only. The independently
    # reviewed floor certificate supplies the comparison, including its own S/P.
    den=d['denominator'];assert type(den) is int and den>0
    hk=list(map(F,d['h_knots']));vk=list(map(F,d['signal_knots']))
    assert hk[0]==vk[0]==a and hk[-1]==M and vk[-1]==V and hk.count(F(1))==vk.count(F(1))==1
    assert all(x<y for x,y in zip(hk,hk[1:])) and all(x<y for x,y in zip(vk,vk[1:]))
    assert len(d['h_curvatures'])==len(hk)-1 and len(d['modified_G_derivatives'])==len(vk)-1
    def ev(p,x):return sum((v*x**j for j,v in enumerate(p)),F(0))
    def primitive(p):return [F(0)]+[v/F(j+1) for j,v in enumerate(p)]
    def integrate_anchored(p,anchor,value):
        out=primitive(p);out[0]+=value-ev(out,anchor);return out
    def parts(nodes,rows):return [legendre_sum(row,den,-1-2*(L-1)/(U-L),2/(U-L)) for L,U,row in zip(nodes,nodes[1:],rows)]
    curvature=parts(hk,d['h_curvatures']);m=parts(vk,d['modified_G_derivatives'])
    hp=[None]*len(curvature);h=[None]*len(curvature);center=hk.index(F(1));hv=pv=F(0)
    for j in range(center,len(curvature)):
        hp[j]=integrate_anchored(curvature[j],hk[j]-1,pv);h[j]=integrate_anchored(hp[j],hk[j]-1,hv);hv,pv=ev(h[j],hk[j+1]-1),ev(hp[j],hk[j+1]-1)
    hv=pv=F(0)
    for j in range(center-1,-1,-1):
        hp[j]=integrate_anchored(curvature[j],hk[j+1]-1,pv);h[j]=integrate_anchored(hp[j],hk[j+1]-1,hv);hv,pv=ev(h[j],hk[j]-1),ev(hp[j],hk[j]-1)
    left,right=ev(curvature[center-1],F(0)),ev(curvature[center],F(0));assert left>0 and right>0 and left+right==2
    assert ev(h[center-1],0)==ev(h[center],0)==ev(hp[center-1],0)==ev(hp[center],0)==0
    for j in range(len(h)-1):
        assert ev(h[j],hk[j+1]-1)==ev(h[j+1],hk[j+1]-1)
        assert ev(hp[j],hk[j+1]-1)==ev(hp[j+1],hk[j+1]-1)
    G=[None]*len(m);center_v=vk.index(F(1));gv=F(0)
    for j in range(center_v,len(m)):
        G[j]=integrate_anchored(add(m[j],[c*alpha,c*alpha]),vk[j]-1,gv);gv=ev(G[j],vk[j+1]-1)
    gv=F(0)
    for j in range(center_v-1,-1,-1):
        G[j]=integrate_anchored(add(m[j],[c*alpha,c*alpha]),vk[j+1]-1,gv);gv=ev(G[j],vk[j]-1)
    assert ev(G[center_v-1],0)==ev(G[center_v],0)==0
    for j in range(len(G)-1):assert ev(G[j],vk[j+1]-1)==ev(G[j+1],vk[j+1]-1)
    polys={}
    for j,(L,U,cv) in enumerate(zip(hk,hk[1:],curvature)):
        z=affine(cv,L-1,U-L);z[0]-=hc;polys[f'curvature_{j}']=uni(z)
    for j,(L,U,mm) in enumerate(zip(vk,vk[1:],m)):
        z=affine(mm,L-1,U-L);z[0]-=gc;polys[f'modified_G_{j}']=uni(z)
    def rectangle(P,L,Q,l,Z):
        out={}
        for (i,j),v in P.items():
            for k in range(i+1):
                for n in range(j+1):addterm(out,k,n,v*comb(i,k)*L**(i-k)*Q**k*comb(j,n)*l**(j-n)*Z**n)
        return out
    for i,(L,U,hh,pp) in enumerate(zip(hk,hk[1:],h,hp)):
        H=add(mul([F(1),F(1)],pp),scale(hh,-1));R=mul([F(0),F(1),F(1)],pp)
        for j,(l,u,gg) in enumerate(zip(vk,vk[1:],G)):
            P=uni(R)
            for k,v in enumerate(H):addterm(P,k+1,0,-alpha*v);addterm(P,k,1,alpha*v)
            for k,v in enumerate(gg):addterm(P,1,k,-v);addterm(P,0,k+1,v)
            addterm(P,1,1,c);addterm(P,2,1,c);addterm(P,2,0,-delta);addterm(P,0,2,-delta)
            if F(1) in (L,U) and F(1) in (l,u):
                assert all(k+n>=2 for k,n in P)
                Q=L-1 if U==1 else U-1;Z=l-1 if u==1 else u-1
                for tri in (0,1):
                    out={}
                    for (k,n),v in P.items():addterm(out,k+n-2,n if tri==0 else k,v*Q**k*Z**n)
                    polys[f'joint_{i}_{j}_triangle{tri}']=out
            else:polys[f'joint_{i}_{j}_rectangle']=rectangle(P,L-1,U-L,l-1,u-l)
    assert set(polys)=={x['name'] for x in r['checks']}
    checks=[]
    for index,row in enumerate(r['checks']):
        check=validate_cover_and_bounds(polys[row['name']],row);checks.append(check)
        if index%30==0:print(index+1,'/',len(r['checks']),row['name'],'PASS',flush=True)
    assert len(checks)==r['continuous_domain_checks'] and sum(x['leaves'] for x in checks)==r['subrectangles'] and max(x['depth'] for x in checks)==r['maximum_depth']
    result={'reviewer':'Codex AI subagent; shared sources, independently reconstructed integrated piecewise polynomials, aggregate-polynomial adjoint and separate Fraction Bernstein cover replay','status':'piecewise potential exact entropy and analytic-regularity review passed','external_PDE_review':'pending','alpha':str(alpha),'coefficients_SHA256':hashlib.sha256(raw).hexdigest(),'report_SHA256':hashlib.sha256(rr).hexdigest(),'h_segments':len(h),'signal_segments':len(G),'h_curvature_at_one_left':str(left),'h_curvature_at_one_right':str(right),'continuity':'h,hprime,G exact at all knots','regularity':'h C1,1; G Lipschitz; a.e. chain rules valid and level-set gradients vanish','continuous_domain_checks':len(checks),'subrectangles':sum(x['leaves'] for x in checks),'maximum_depth':max(x['depth'] for x in checks),'checks':checks}
    if floor_raw:result['floor_certificate_SHA256']=hashlib.sha256(floor_raw).hexdigest()
    if strict:
        result['source_hashes']=bound;result['floor_review']=floor_review
        archive=candidate/'subdivision.json';assert r['pde_reviewed'] is False and r['dimension_bound']=='1'
        if archive.exists():
            ar=archive.read_bytes();assert json.loads(ar)=={'parameters':d,'checks':r['checks']}
            assert r['archived_subdivision']=={'present':True,'used_for_acceptance':False,'sha256':hashlib.sha256(ar).hexdigest(),'matches_recomputed':True}
        else:assert r['archived_subdivision']=={'present':False,'used_for_acceptance':False}
        result['archived_subdivision']=r['archived_subdivision']
    return result
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('candidate',type=Path);p.add_argument('--repo',type=Path,required=True);p.add_argument('--receipt',type=Path,required=True);p.add_argument('--floor',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args();r=review(a.repo,a.candidate,a.receipt,a.floor);a.output.write_text(json.dumps(r,indent=2)+'\n');print('PASS',a.output)

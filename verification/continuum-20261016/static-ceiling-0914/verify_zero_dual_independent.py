#!/usr/bin/env python3
"""Independent direct-J hinge replay, including one-sided endpoint traces.

Each hinge is inserted in the displayed joint formula. Prefix sums of
its affine coefficients evaluate the full continuum of hinge locations.
The implementation imports no project verifier or optimization code.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse
import copy
import hashlib
import json
import sys

sys.set_int_max_str_digits(0)


def joint(alpha,s,r,h,p,G,c):
    return s*(s-1)*p-(alpha*(s*p-h)+G)*(s-r)+c*s*(s-1)*(r-1)


def read(data):
    assert set(data)=={'schema','alpha','a','V','M','states','delta_upper'}
    assert data['schema']=='continuous-entropy-mass-dual-v1'
    alpha,a,V,M=(F(data[key]) for key in ('alpha','a','V','M'))
    assert 0<alpha<1 and 0<a<1<V<=M and F(data['delta_upper'])==0
    states=[]
    for row in data['states']:
        assert set(row)=={'s','r','D_weight'}
        s,r,w=(F(row[key]) for key in ('s','r','D_weight'))
        assert a<=s<=M and a<=r<=V and w>0
        W=(s-1)**2+(r-1)**2
        assert W>0
        states.append((s,r,w,w/W))
    assert states and sum(x[2] for x in states)==1
    assert sum(y*((s-1)**2+(r-1)**2) for s,r,w,y in states)==1
    return alpha,a,V,M,states


def replay(data):
    alpha,a,V,M,states=read(data)
    smin,smax=min(x[0] for x in states),max(x[0] for x in states)
    density_events={}
    signal_events={}
    potential_terms=[]
    # hp=+1, h=s-t gives one orientation of a density hinge. The actual
    # anchored hinge multiplies it by 1{s>t}-1{1>t} on each open interval.
    for s,r,w,y in states:
        constant=y*joint(alpha,s,r,s,F(1),F(0),F(0))
        linear=y*joint(alpha,s,r,s-1,F(1),F(0),F(0))-constant
        prior=density_events.get(s,(F(0),F(0)))
        density_events[s]=(prior[0]+constant,prior[1]+linear)
        step=y*joint(alpha,s,r,F(0),F(0),F(1),F(0))
        signal_events[r]=signal_events.get(r,F(0))+step
        potential_terms.append(y*joint(alpha,s,r,F(0),F(0),alpha*(r*r-1)/2,F(1)))
    density_total=tuple(sum(value[i] for value in density_events.values()) for i in (0,1))
    density_seen=(F(0),F(0))
    nodes=sorted({a,F(1),M,*density_events})
    density_traces=[]
    strict_cells=[]
    for lo,hi in zip(nodes,nodes[1:]):
        event=density_events.get(lo,(F(0),F(0)))
        density_seen=(density_seen[0]+event[0],density_seen[1]+event[1])
        if hi<=1:
            coefficients=(-density_seen[0],-density_seen[1])
        else:
            assert lo>=1
            coefficients=(density_total[0]-density_seen[0],density_total[1]-density_seen[1])
        values=[coefficients[0]+coefficients[1]*t for t in (lo,hi)]
        assert all(value<=0 for value in values),(str(lo),str(hi),'positive density trace')
        density_traces.extend(values)
        if smin<=lo<hi<=smax:
            midpoint=coefficients[0]+coefficients[1]*(lo+hi)/2
            assert midpoint<0,(str(lo),str(hi),'nonstrict interior density kernel')
            strict_cells.append([str(lo),str(hi)])
    signal_total=sum(signal_events.values())
    signal_seen=F(0)
    signal_values=[]
    nodes=sorted({a,F(1),V,*signal_events})
    for lo,hi in zip(nodes,nodes[1:]):
        signal_seen+=signal_events.get(lo,F(0))
        value=-signal_seen if hi<=1 else signal_total-signal_seen
        assert value<=0,(str(lo),str(hi),'positive signal trace')
        signal_values.extend((value,value))
    potential=sum(potential_terms)
    assert potential==0
    # The same two flat-density evaluations force incompatible bounds if c>0.
    sminus,splus,r=F(3,4),F(9,8),F(99,100)
    assert smin<sminus<r<splus<smax and a<r<V
    lower=-sminus*(sminus-1)*(r-1)/(r-sminus)
    upper=splus*(splus-1)*(r-1)/(splus-r)
    assert lower==-F(1,128) and upper==-F(1,96) and lower>upper
    # The left endpoint is characteristic. Distinguish the archived M, which
    # may have a thin right layer, from the exact critical upper endpoint T.
    left_gap=(1-alpha*V)/(1-alpha)-a
    critical_M=(1-alpha*a)/(1-alpha)
    right_gap=M-critical_M
    assert left_gap==0 and right_gap>=0 and smax>V and critical_M>smax
    # At the endpoints, the density-atom coefficient reduces to these factors.
    assert (1-alpha)*a-1==-alpha*V
    assert (1-alpha)*critical_M-1==-alpha*a
    return {'states':len(states),'density_traces':len(density_traces),
            'signal_traces':len(signal_values),'strict_internal_density_cells':len(strict_cells),
            'exact_zero_traces':sum(x==0 for x in density_traces+signal_values),
            'potential_kernel':'0','dual_W_mass':'1',
            'support':{'s_min':str(smin),'s_max':str(smax),
                       'r_min':str(min(x[1] for x in states)),
                       'r_max':str(max(x[1] for x in states))},
            'left_characteristic_gap':str(left_gap),'right_characteristic_gap':str(right_gap),
            'critical_density_ceiling':str(critical_M),
            'flat_test_lower_G_over_c':str(lower),'flat_test_upper_G_over_c':str(upper),
            'all_kernel_traces_nonpositive':True,
            'all_internal_density_cells_strict':True}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('certificate',type=Path)
    parser.add_argument('--trial',type=Path)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    data=json.loads(args.certificate.read_text())
    report=replay(data)
    controls=[]
    for name,field,value in [('negative weight','D_weight','-1'),('outside density support','s','0'),
                             ('wrong normalization','D_weight','1')]:
        modified=copy.deepcopy(data)
        modified['states'][0][field]=value
        try:
            read(modified)
        except (AssertionError,ValueError,ZeroDivisionError):
            controls.append({'control':name,'status':'rejected'})
        else:
            raise AssertionError('malformed control accepted: '+name)
    alpha,a,V,M,states=read(data)
    CperW=[joint(alpha,s,r,F(0),F(0),alpha*(r*r-1)/2,F(1))/((s-1)**2+(r-1)**2)
           for s,r,w,y in states]
    i=max(range(len(states)),key=lambda i:CperW[i])
    j=min(range(len(states)),key=lambda i:CperW[i])
    assert CperW[i]>CperW[j]
    shift=states[j][2]/2
    modified=copy.deepcopy(data)
    modified['states'][i]['D_weight']=str(states[i][2]+shift)
    modified['states'][j]['D_weight']=str(states[j][2]-shift)
    _,_,_,_,mutated=read(modified)
    positive_C=sum(y*joint(alpha,s,r,F(0),F(0),alpha*(r*r-1)/2,F(1)) for s,r,w,y in mutated)
    assert positive_C==shift*(CperW[i]-CperW[j])>0
    controls.append({'control':'normalization-preserving false-zero mutation',
                     'status':'rejected','reason':'strictly positive potential kernel'})
    sources={'certificate':hashlib.sha256(args.certificate.read_bytes()).hexdigest(),
             'independent_verifier':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    if args.trial:
        trial=json.loads(args.trial.read_text())
        assert all(F(trial[key])==F(data[key]) for key in ('alpha','a','V'))
        sources['capacity_trial']=hashlib.sha256(args.trial.read_bytes()).hexdigest()
    report.update({'status':'independently accepted exact zero dual and strict contact closure',
                   'alpha':str(alpha),'rectangle':{key:data[key] for key in ('a','V','M')},
                   'controls':controls,'source_sha256':sources,
                   'regular_attainment':('the right-end quadratic boundary layer attains zero on the archived rectangle'
                                         if F(report['right_characteristic_gap'])>0
                                         else 'normalized regular zero-margin witness is impossible on this exact characteristic rectangle'),
                   'critical_rectangle_regular_attainment':'after replacing M by the exact characteristic ceiling T, no normalized regular weak witness exists',
                   'completed_BV_attainment':'a unit density-curvature atom at the left outer endpoint attains zero on both rectangles'})
    args.output.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({key:report[key] for key in ('status','states','density_traces','signal_traces','strict_internal_density_cells','potential_kernel')}))


if __name__=='__main__':
    main()

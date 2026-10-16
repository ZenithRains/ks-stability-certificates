"""Exact Fourier-polynomial residual certificate for the FULL periodic PDE.

All acceptance calculations use Python integers or Fraction.  Time is tau=100t.
The approximate path has modes |n| <= 36 and degree-12 time polynomials, while
the residual includes every generated mode through |n| <= 72.  A PDE L2 error
estimate, stated in research_note.md, controls the entire infinite tail.
"""
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import json, time

J=36
P=12
H=20  # tau step 1/H
Q=1<<90
STEPS=100
ALPHA=F(9,10)
EPS=F(1,100)
D=lcm(25,*[5*(1+4*j*j) for j in range(J+1)])
LIN={n:int(D*(1-F(n*n,25))) for n in range(-J,J+1)}
PAIRS={n:[] for n in range(-2*J,2*J+1)}
for a in range(-J,J+1):
    for b in range(-J,J+1):
        n=a+b
        sym=-1+F(9,5)*n*(F(a,1+4*a*a)+F(b,1+4*b*b))
        PAIRS[n].append((a,b,int(D*sym)))

def rnd(a,b):
    """Round a/b to nearest integer, with a specified rule for ties."""
    return (2*a+b)//(2*b)

def quadratic(bs,k,n):
    value=0
    for r in range(max(0,k-len(bs)+1),min(k,len(bs)-1)+1):
        z=bs[r];w=bs[k-r]
        for a,b,c in PAIRS[n]:
            value+=c*z[a+J]*w[b+J]
    return value

def path_step(z):
    bs=[z]
    for k in range(P):
        nxt=[]
        for n in range(-J,J+1):
            num=LIN[n]*bs[k][n+J]*Q+quadratic(bs,k,n)
            nxt.append(rnd(num,H*(k+1)*D*Q))
        bs.append(nxt)
    residual_num=0
    tail_num=0
    fs=[]
    for k in range(2*P+1):
        fk={}
        for n in range(-2*J,2*J+1):
            value=-quadratic(bs,k,n)
            if abs(n)<=J:
                if k<=P:value-=LIN[n]*bs[k][n+J]*Q
                fk[n]=-value
                if k<P:value+=H*(k+1)*bs[k+1][n+J]*D*Q
            residual_num+=abs(value)
            if abs(n)>J:tail_num+=abs(value)
        fs.append(fk)
    residual=F(residual_num,D*Q*Q)
    tail=F(tail_num,D*Q*Q)
    path_bound=F(sum(abs(a) for z in bs for a in z),Q)
    grad_bound=F(sum(2*abs(n)*abs(z[n+J]) for z in bs for n in range(-J,J+1)),Q)
    lipschitz=1+path_bound+ALPHA*grad_bound/2
    end=[sum(z[i] for z in bs) for i in range(2*J+1)]
    # D(p)=< (p-1) F(p) >, a polynomial in local time s in [0,1].
    dcoeff=[]
    for k in range(3*P+1):
        value=0
        for i in range(max(0,k-2*P),min(P,k)+1):
            for n in range(-J,J+1):
                zq=bs[i][n+J]-(Q if i==0 and n==0 else 0)
                value+=zq*fs[k-i][-n]
        dcoeff.append(value)
    d_path_upper=F(dcoeff[0]+sum(max(c,0) for c in dcoeff[1:]),D*Q**3)
    A_path_upper=F(2*(fs[0][1]+sum(max(f[1],0) for f in fs[1:])),D*Q**2)
    return end,bs,residual,tail,lipschitz,path_bound,grad_bound,d_path_upper,A_path_upper

def exp_upper(x):
    """e^x <= 1/(1-x), x in [0,1)."""
    assert 0<=x<1
    return 1/(1-x)

def round_up(x,bits=70):
    scale=1<<bits
    return F((x.numerator*scale+x.denominator-1)//x.denominator,scale)

def conv(a,b):
    out={}
    for n,v in a.items():
        for m,w in b.items():out[n+m]=out.get(n+m,F(0))+v*w
    return out

def dissipation_lipschitz(Pbound,Pxx):
    M=F(10)
    return 2*EPS*Pxx+(1-ALPHA/2)*(M*M+M*Pbound+Pbound*Pbound)+ALPHA/2*(M*(M+Pbound)+Pbound*Pbound)+2*(M+Pbound)+1

def endpoint(z,error):
    p={n:F(z[n+J],Q) for n in range(-J,J+1)}
    pp=conv(p,p);ppp=conv(pp,p)
    v={n:p[n]/(1+4*n*n) for n in p}
    ppv=conv(pp,v)
    grad_sq=sum(4*n*n*a*a for n,a in p.items())
    energy=(pp[0]-2*p[0]+1)/2
    diss=-EPS*grad_sq-(1-ALPHA/2)*ppp[0]-ALPHA*ppv[0]/2+2*pp[0]-p[0]
    Pbound=sum(abs(a) for a in p.values())
    Pxx=sum(4*n*n*abs(a) for n,a in p.items())
    # A priori upper comparison for the positive full PDE: u<=1/(1-alpha)=10.
    M=F(10)
    constant=dissipation_lipschitz(Pbound,Pxx)
    diss_upper=diss+constant*error
    # |E(u)-E(p)| <= ||p-1||_2 e + e^2/2, using an l1 upper bound.
    energy_error=(Pbound+1)*error+error*error/2
    # Fundamental cosine derivative: full convolution is locally Lipschitz in L2.
    # The symmetrized coefficient for output n=1 has absolute value <= 1+2alpha.
    # |(u*u)_symbol - (p*p)_symbol| <= (||u||_2+||p||_2)||u-p||_2.
    a_derivative=2*(LIN[1]*p[1]/D+sum(F(c,D)*p[a]*p[b] for a,b,c in PAIRS[1]))
    a_derivative_error=2*(abs(1-F(1,25))+(1+2*ALPHA)*(M+Pbound))*error
    mean_derivative=p[0]-pp[0]
    mean_derivative_error=(1+M+Pbound)*error
    return {
        'energy':energy,'energy_error':energy_error,
        'dE_dtau_approx':diss,'dE_dtau_full_upper':diss_upper,
        'dA_dtau_approx':a_derivative,'dA_dtau_error':a_derivative_error,
        'dc_dtau_approx':mean_derivative,'dc_dtau_error':mean_derivative_error,
        'cosine_A':2*p[1], 'mean_c':p[0],
        'error_L2_upper':error,'P_bound':Pbound,'D_lipschitz_bound':constant,
    }

def pack(values):
    return {k:{'rational':str(v),'decimal':float(v)} for k,v in values.items()}

def main():
    started=time.time()
    z=[0]*(2*J+1)
    z[J]=rnd(7*Q,10)
    z[J-1]=z[J+1]=rnd(133*Q,400)
    error=abs(F(z[J],Q)-F(7,10))+2*abs(F(z[J+1],Q)-F(133,400))
    records=[];paths=[]
    for step in range(STEPS):
        z,bs,res,tail,L,pb,gb,dpath,apath=path_step(z)
        error=round_up(exp_upper(L/H)*(error+res/H))
        pxx=F(sum(4*n*n*abs(v[n+J]) for v in bs for n in range(-J,J+1)),Q)
        dpath_full_upper=dpath+dissipation_lipschitz(pb,pxx)*error
        apath_full_upper=apath+2*(abs(1-F(1,25))+(1+2*ALPHA)*(10+pb))*error
        path={
            'step':step+1,'tau_end':str(F(step+1,H)),
            'residual_l1_upper':str(res),'tail_residual_l1_upper':str(tail),
            'lipschitz':str(L),'path_bound':str(pb),'gradient_bound':str(gb),
            'L2_error_upper':str(error),
            'dE_dtau_full_interval_upper':str(dpath_full_upper),
            'dA_dtau_full_interval_upper':str(apath_full_upper),
        }
        paths.append(path)
        if step+1 in (10,20,30,40,60,80,100):
            rec={'tau':str(F(step+1,H)),'t':str(F(step+1,H*100)),**pack(endpoint(z,error))}
            records.append(rec)
            print(json.dumps({'step':step+1,'error':float(error),'residual':float(res),'dE_upper':rec['dE_dtau_full_upper']['decimal'],'dA':rec['dA_dtau_approx']['decimal'],'elapsed':time.time()-started}),flush=True)
    at2=records[3]
    assert F(at2['dE_dtau_full_upper']['rational'])<F(-1,100)
    assert F(at2['dA_dtau_approx']['rational'])+F(at2['dA_dtau_error']['rational'])<F(-1,20)
    assert F(at2['dc_dtau_approx']['rational'])-F(at2['dc_dtau_error']['rational'])>0
    assert all(F(a['dE_dtau_full_interval_upper'])<0 for a in paths[30:])
    assert all(F(a['dA_dtau_full_interval_upper'])<0 for a in paths[20:])
    final=endpoint(z,error)
    E0=F(24889,160000)
    assert E0==F(1,2)*(F(7,10)-1)**2+F(1,4)*F(133,200)**2
    assert final['energy']+final['energy_error']<E0/2
    out={'parameters':{'alpha':'9/10','lambda':'100','initial':'7/10+(133/200)cos(2x)','period':'pi','J':J,'time_degree':P,'step_tau':str(F(1,H)),'Q':str(Q)},'records':records,'steps':paths,'certified_claims':{'on_t_3_over_200_to_1_over_20_dE_dt_negative':True,'on_t_1_over_100_to_1_over_20_dA_dt_negative':True,'at_t_1_over_50_dE_dtau_less_than':'-1/100','at_t_1_over_50_dA_dtau_less_than':'-1/20','at_t_1_over_50_dc_dtau_positive':True,'at_t_1_over_20_energy_less_than_initial_half':True},'elapsed_seconds':time.time()-started}
    Path(__file__).with_name('lifetime_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS: full-PDE loss of growth and net energy contraction certified',flush=True)

if __name__=='__main__':main()

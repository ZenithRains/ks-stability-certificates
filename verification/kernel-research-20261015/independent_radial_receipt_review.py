#!/usr/bin/env python3
"""Portable Fraction replay of radial calibrations, complete covers and provenance.

Uses the separately implemented Legendre recurrence and tensor Bernstein tools in
verification/one-dimensional-20261015/independent_receipt_review.py. Project
checker modules and symbolic algebra packages are absent from this review.
"""
import argparse
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from math import factorial, isqrt
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run this independent review without Python optimization.")

CONTRACT_ID="ks-joint-entropy-radial-v1"


def load_helpers(repo):
    path=repo/"verification/one-dimensional-20261015/independent_receipt_review.py"
    spec=importlib.util.spec_from_file_location("independent_radial_polynomial_tools",path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module,path


def files_hash(paths,repo):
    digest=hashlib.sha256();individual={}
    for path in sorted(paths):
        name=str(path.relative_to(repo));raw=path.read_bytes()
        digest.update(name.encode());digest.update(b"\0");digest.update(raw)
        individual[name]=hashlib.sha256(raw).hexdigest()
    return digest.hexdigest(),individual


def shifted(p,degree):
    return {j+degree:x for j,x in p.items() if x}


def plus(*polynomials):
    result={}
    for p in polynomials:
        for i,x in p.items():result[i]=result.get(i,F(0))+x
    return {i:x for i,x in result.items() if x}


def product(p,q):
    result={}
    for i,x in p.items():
        for j,y in q.items():result[i+j]=result.get(i+j,F(0))+x*y
    return {i:x for i,x in result.items() if x}


def scaled(p,c):
    return {i:c*x for i,x in p.items() if c*x}


def derivative(p):
    return {i-1:i*x for i,x in p.items() if i}


def keyed(values):
    return {i:F(x) for i,x in enumerate(values) if F(x)}


def d3_replay(alpha,calibration,comparison):
    beta=F(calibration["beta"]);gamma=2*beta-1
    assert gamma>0 and calibration["kind"]=="d3-polynomial"
    b=keyed(calibration["b"])
    den={0:4-2*alpha,1:2*(1-alpha),2:2-alpha/2}
    s=product(den,b)
    assert s.get(0,F(0))==-2*beta
    division=shifted(plus(s,{0:2*beta}),-1)
    assert all(j>=0 for j in division)
    q=plus(derivative(s),division,scaled(s,-beta),{0:-beta*beta})
    Dbeta=lambda p:plus(derivative(p),scaled(p,-beta))
    assert plus(Dbeta(Dbeta({1:F(1)})),scaled(Dbeta(shifted(s,1)),-1),shifted(q,1))=={}
    integrand=plus(product(shifted(den,2),product(b,b)),scaled(product(q,q),2/alpha))
    J=1/gamma**2+sum((x*F(factorial(i+1))/gamma**(i+2) for i,x in integrand.items()),F(0))
    assert J>0 and J==F(comparison["dual_norm_squared"])
    assert q==keyed(comparison["q_coefficients"])
    return J,{"kind":"d3-polynomial","origin_cancellation":"passed",
              "interior_differential_identity":"passed","exact_moment_replay":"passed",
              "dual_norm_squared":str(J)}


def kernel_positive_identity():
    # R=P/(80Q), hence R'/R=(P'Q-PQ')/(PQ). Clearing the
    # logarithmic-derivative expression for L(e^-r sqrt(R)/r) gives 4N.
    P={0:F(8000),1:F(28117),2:F(20956)};Q={0:F(100),1:F(169)}
    A=plus(product(derivative(P),Q),scaled(product(P,derivative(Q)),-1))
    numerator=plus(
        scaled(product(product(P,P),product(Q,Q)),4),
        scaled(product({0:F(2),1:F(4)},product(A,product(P,Q))),-1),
        scaled(shifted(product(P,plus(product(derivative(A),Q),scaled(product(A,derivative(Q)),-2))),1),2),
        scaled(shifted(product(A,A),1),-1))
    N={0:F(56120000000),1:F(-50911867500),2:F(-381060752150),
       3:F(346453498300),4:F(795588447043)}
    assert numerator==scaled(N,4)
    square=product({0:F(-235000),1:F(110000),2:F(890000)},
                   {0:F(-235000),1:F(110000),2:F(890000)})
    remainder={0:F(895000000),1:F(788132500),2:F(25139247850),
               3:F(150653498300),4:F(3488447043)}
    assert plus(square,remainder)==N and all(x>0 for x in remainder.values())
    return "fixed kernel differential identity and positive decomposition passed"


def up(x):
    return -(-x.numerator//x.denominator)


def d4_replay(alpha,calibration,comparison):
    assert calibration["kind"]=="d4-quadratic"
    beta,b,c=[F(calibration[k]) for k in ("beta","b","c")]
    count,tail=calibration["steps_per_unit"],calibration["tail_start"]
    scale=10**24;step=F(1,count);rate=2*beta-1
    assert rate>0 and b<0 and c<0
    A,C=2-alpha/2,alpha/2;E=3*(1-alpha);H=3+F(9,2)*(1-alpha)
    q=(2*b+beta*beta,3*c-beta*b,-beta*c)
    assert q[0]>0 and q[2]>0 and 4*q[0]*q[2]>q[1]*q[1]
    exp_step=up(scale/sum(((rate*step)**k/F(factorial(k)) for k in range(17)),F(0)))
    exp_units=scale;cell_units=0
    def R(r):return F(31,20)*r+F(93,80)-F(13,80)/(1+F(169,100)*r)
    for i in range(count*tail):
        left=i*step;right=left+step
        r_left=R(left)
        lower_root=isqrt((scale*scale*r_left.numerator)//r_left.denominator)
        sr=-2*beta+b*right+c*right**2
        qmax=max(q[0]+q[1]*left+q[2]*left**2,q[0]+q[1]*right+q[2]*right**2)
        inverse_D=right**2/(A*right**2+E*right+H)
        bound=2*right*(1+sr*sr*inverse_D+qmax*qmax/C)
        cell_units+=up(step*exp_units*bound*scale/lower_root)
        exp_units=up(F(exp_units*exp_step,scale))
    ss,qq=product(keyed([-2*beta,b,c]),keyed([-2*beta,b,c])),product(keyed(q),keyed(q))
    tail_coefficients={1:F(2)}
    for j in range(5):
        tail_coefficients[j+1]=tail_coefficients.get(j+1,F(0))+2*abs(ss.get(j,F(0)))/A+2*abs(qq.get(j,F(0)))/C
    tail_polynomial=sum((v*sum((F(factorial(j),factorial(j-k))*F(tail)**(j-k)/rate**(k+1)
                                  for k in range(j+1)),F(0)) for j,v in tail_coefficients.items()),F(0))
    tail_units=up(exp_units*tail_polynomial)
    J=F(cell_units+tail_units,scale)
    assert J>0 and J==F(comparison["dual_norm_squared_upper"])
    assert comparison["exponential_step_upper_numerator"]==exp_step
    assert F(comparison["tail_upper"])==F(tail_units,scale)
    assert comparison["quadrature_cells"]==count*tail
    return J,{"kind":"d4-quadratic","kernel_identity":kernel_positive_identity(),
              "outward_cells_replayed":count*tail,"infinite_tail":"passed",
              "dual_norm_squared_upper":str(J)}


def review(repo,candidate,report,report_sha,helpers):
    raw=(candidate/"coefficients.json").read_bytes();c=json.loads(raw)
    coefficient_sha=hashlib.sha256(raw).hexdigest()
    rows=[r for r in report["certificates"] if r["coefficients_sha256"]==coefficient_sha]
    assert len(rows)==1;cert=rows[0]
    assert cert["contract_id"]==CONTRACT_ID and cert["status"]=="algebra-certified"
    assert cert["certificate"]==candidate.name and cert["parameters"]==c
    assert cert["alpha_max"]==c["alpha"] and cert["dimension_bound"]==c["dimension_bound"]
    assert cert["pde_reviewed"] is False
    own,own_files=files_hash((repo/"checker_radial").glob("*.py"),repo)
    shared,shared_files=files_hash([repo/"checker"/n for n in ("__init__.py","inputs.py","bernstein.py")],repo)
    contract=hashlib.sha256((repo/"docs/contract-radial.md").read_bytes()).hexdigest()
    assert cert["checker_sha256"]==own and cert["checker_sources_sha256"]==own_files
    assert cert["shared_checker_sha256"]==shared and cert["shared_sources_sha256"]==shared_files
    assert cert["contract_sha256"]==contract
    A,a,V,M,K=[F(c[k]) for k in ("alpha","a","V","M","signal_K")]
    assert 0<A<K<1 and 0<a<1<V and M>1
    if c["dimension_bound"]=="3":J,calibration=d3_replay(A,c["radial_calibration"],cert["comparisons"])
    else:
        assert c["dimension_bound"]=="4"
        J,calibration=d4_replay(A,c["radial_calibration"],cert["comparisons"])
    capacity=1-A/2+1/J
    margins={"kappa":K,"certified_capacity_lower":capacity,"capacity_margin":capacity-K,
             "kappa_minus_alpha":K-A,"signal_comparison_margin":K-1/V,
             "lower_density_comparison_margin":K-A/(1-(1-A)*a),
             "upper_density_margin":M-(1-A*a)/(1-A)}
    assert all(v>0 for v in margins.values())
    assert all(F(cert["comparisons"][k])==v for k,v in margins.items())
    polynomials=helpers.reconstruct(c)
    assert len(cert["checks"])==11 and set(polynomials)=={r["name"] for r in cert["checks"]}
    checks=[]
    for row in cert["checks"]:
        result=helpers.validate_cover_and_bounds(polynomials[row["name"]],row)
        checks.append(result);print(candidate.name,row["name"],result["leaves"],"PASS",flush=True)
    assert len(checks)==cert["continuous_domain_checks"]==11
    assert sum(r["leaves"] for r in checks)==cert["subrectangles"]
    assert max(r["depth"] for r in checks)==cert["maximum_depth"]
    archive_path=candidate/"subdivision.json"
    if archive_path.is_file():
        archive_raw=archive_path.read_bytes();archive=json.loads(archive_raw)
        assert archive=={"parameters":c,"checks":cert["checks"]}
        assert cert["archived_subdivision"]["sha256"]==hashlib.sha256(archive_raw).hexdigest()
        assert cert["archived_subdivision"]["matches_recomputed"] is True
        assert cert["archived_subdivision"]["used_for_acceptance"] is False
    return {"candidate":str(candidate.relative_to(repo)),"status":"independent Fraction replay passed",
            "alpha":str(A),"dimension_bound":c["dimension_bound"],"external_pde_review":"pending",
            "hashes":{"coefficients_sha256":coefficient_sha,"checker_sha256":own,
                      "shared_checker_sha256":shared,"contract_sha256":contract,"report_sha256":report_sha},
            "calibration":calibration,"comparisons":{k:str(v) for k,v in margins.items()},
            "checks":checks,"total_leaves":sum(r["leaves"] for r in checks),
            "maximum_depth":max(r["depth"] for r in checks)}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidates",nargs="*",type=Path)
    parser.add_argument("--repo",type=Path,default=Path(__file__).resolve().parents[2])
    parser.add_argument("--report",type=Path)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args();repo=args.repo.resolve()
    report_path=args.report or repo/"verification/kernel-research-20261015/radial-arithmetic.json"
    output=args.output or repo/"verification/kernel-research-20261015/radial-review.json"
    report_raw=report_path.read_bytes();report=json.loads(report_raw)
    assert report["contract_id"]==CONTRACT_ID and report["status"]=="algebra-certified"
    assert report["pde_reviewed"] is False and not report["failures"]
    helpers,helper_path=load_helpers(repo)
    candidates=args.candidates or sorted((repo/"certificates-radial").glob("*"))
    result={"contract_id":CONTRACT_ID,"status":"independent Fraction replay passed",
            "reviewer":"Codex AI collaborators; separate Fraction calibrations, Legendre reconstruction and Bernstein covers",
            "external_pde_review":"pending","review_sources_sha256":{
                str(Path(__file__).resolve().relative_to(repo)):hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                str(helper_path.relative_to(repo)):hashlib.sha256(helper_path.read_bytes()).hexdigest()},
            "certificates":[review(repo,p.resolve(),report,hashlib.sha256(report_raw).hexdigest(),helpers) for p in candidates]}
    output.parent.mkdir(parents=True,exist_ok=True);output.write_text(json.dumps(result,indent=2)+"\n")
    print("PASS",output,flush=True)


if __name__=="__main__":main()

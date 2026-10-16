"""Check convenient rational summary bounds in the regenerated certificates."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json

root=Path(__file__).parent
reports=[]
for path in sorted(root.glob('lifetime_parameters_*.json')):
    d=json.loads(path.read_text());final=d['records'][-1]
    Eupper=F(final['energy']['rational'])+F(final['energy_error']['rational'])
    alpha=d['parameters']['alpha_center']
    bound={'99/100':F(66464,1000000),'999/1000':F(68035,1000000),'1':F(68376,1000000)}[alpha]
    assert Eupper<bound
    assert all(F(s['dE_dtau_full_interval_upper'])<F(-1,100) for s in d['steps'][40:60])
    assert all(F(s['dA_dtau_full_interval_upper'])<F(-1,100) for s in d['steps'][20:60])
    assert all(F(s['dE_dtau_full_interval_upper'])<F(-26,1000) for s in d['steps'][50:60])
    assert all(F(s['dA_dtau_full_interval_upper'])<F(-49,1000) for s in d['steps'][30:60])
    reports.append({'certificate':path.name,'energy_upper_strict':str(bound),
      'E_prime_less_than_minus_1_interval_t':['1/50','3/100'],
      'A_prime_less_than_minus_1_interval_t':['1/100','3/100'],
      'E_prime_less_than_minus_2_6_interval_t':['1/40','3/100'],
      'A_prime_less_than_minus_4_9_interval_t':['3/200','3/100']})
assert len(reports)==3
files=[p for p in root.iterdir() if p.suffix in ['.py','.md','.json'] and p.name!='manifest.json']
manifest={'claims_checked':reports,'files':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(files)}}
(root/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps(reports,indent=2))

"""Check reconstructed ordering, source byte hashes and actual replay records.

This is provenance validation. It does not execute candidate scripts or certify PDE proofs.
"""
from pathlib import Path
import argparse
import hashlib
import json

ROOT=Path(__file__).resolve().parents[1]

def require(condition,message):
    if not condition:raise ValueError(message)

def main():
    global ROOT
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    ROOT=parser.parse_args().root.resolve()
    data=json.loads((ROOT/'history/index.json').read_text())
    records=data['milestones']
    ids=[r['id'] for r in records]
    require(len(ids)==len(set(ids)), 'duplicate milestone')
    file_count=check_count=0
    for number,r in enumerate(records):
        require(r['id'].startswith(f'{number:02d}-'),'nonconsecutive stage order')
        require(r['predecessor']==(ids[number-1] if number else None),'wrong predecessor')
        require(r['pde_review_status']=='pending','historical import cannot promote PDE review')
        meta=json.loads((ROOT/'milestones'/r['id']/'metadata.json').read_text())
        # PR links are filled after the API has returned a real PR number.
        require({k:v for k,v in r.items() if k!='pull_request'}=={k:v for k,v in meta.items() if k!='pull_request'}, 'index/metadata mismatch')
        for entry in r['source_files']:
            path=(ROOT/entry['path']).resolve()
            require(path.is_relative_to(ROOT),'source path escapes repository')
            raw=path.read_bytes()
            require(len(raw)==entry['bytes'],'source size changed: '+entry['path'])
            require(hashlib.sha256(raw).hexdigest()==entry['sha256'],'source changed: '+entry['path'])
            file_count+=1
        require(set(r['checks'])=={c['id'] for c in r['verification']['replayed']},'missing replay: '+r['id'])
        for c in r['verification']['replayed']:
            require(c['exit_code']==0,'failed replay: '+c['id'])
            log=ROOT/'verification/history'/c['log_path']
            require(hashlib.sha256(log.read_bytes()).hexdigest()==c['log_sha256'],'replay log changed')
            script=ROOT/'milestones'/r['id']/'source'/c['command'][1]
            if number==0:script=ROOT/'milestones'/r['id']/c['command'][1]
            require(hashlib.sha256(script.read_bytes()).hexdigest()==c['script_sha256'],'replayed script changed')
            check_count+=1
    print(f'PASS {len(records)} ordered milestones, {file_count} source byte hashes, {check_count} replay records')
    print('Source provenance and local replay only; PDE review remains pending.')

if __name__=='__main__':main()

"""Check the recorded source bytes in this research package."""
from pathlib import Path
import hashlib
import json

here=Path(__file__).resolve().parent
root=here.parents[1]
count=0
for manifest in sorted(here.rglob('*source-hashes.json')):
    record=json.loads(manifest.read_text())
    for relative,expected in record['sha256'].items():
        path=(root/relative).resolve()
        if root not in path.parents:
            raise ValueError(f'Path outside repository: {relative}')
        actual=hashlib.sha256(path.read_bytes()).hexdigest()
        if actual!=expected:
            raise ValueError(f'Hash mismatch: {relative}')
        count+=1
print(f'PASS: {count} reviewed source bindings; analytic scope remains in the reviews')

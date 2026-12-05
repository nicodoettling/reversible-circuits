#!/usr/bin/env python3
"""Deterministically compress raw words; SHA256 in results refers to decoded bytes."""
import gzip
import hashlib
import json
from pathlib import Path
root=Path(__file__).resolve().parent
manifest=[]
for name in ('samples.jsonl','confirm-samples.jsonl','n4-samples.jsonl'):
    plain=root/name;packed=root/(name+'.gz')
    data=plain.read_bytes() if plain.exists() else gzip.decompress(packed.read_bytes())
    packed.write_bytes(gzip.compress(data,compresslevel=9,mtime=0))
    assert gzip.decompress(packed.read_bytes())==data
    if plain.exists():plain.unlink()
    manifest.append({'file':packed.name,'decoded_sha256':hashlib.sha256(data).hexdigest(),
        'compressed_sha256':hashlib.sha256(packed.read_bytes()).hexdigest(),
        'decoded_bytes':len(data),'compressed_bytes':packed.stat().st_size,
        'rows':data.count(b'\n')})
(root/'raw-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps(manifest))

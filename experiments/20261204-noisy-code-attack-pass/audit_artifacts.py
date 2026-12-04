"""Reconcile completed raw records, source hashes and coordinator claims."""
import hashlib
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rows(name):
    return [json.loads(s) for s in (BASE/name).read_text().splitlines()]


def main():
    counts = {}
    for path in sorted(BASE.rglob('*.jsonl')):
        records = [json.loads(s) for s in path.read_text().splitlines()]
        counts[str(path.relative_to(BASE))] = len(records)
    for path in BASE.rglob('*.json'):
        json.loads(path.read_text())
    checked_hashes = 0
    for role, field in [('statistics','script_sha256'),('decoding','source_sha256')]:
        folder = BASE/'roles'/role
        manifest = json.loads((folder/'run_manifest.json').read_text())
        for path, digest in manifest[field].items():
            assert sha(folder/path) == digest, (role,path)
            checked_hashes += 1
    dec_manifest = json.loads((BASE/'roles/decoding/run_manifest.json').read_text())
    for entry in dec_manifest['commands']:
        assert sha(BASE/'roles/decoding'/entry['file']) == entry['sha256']
        checked_hashes += 1
    search_folder = BASE/'roles/search'
    for path, entry in json.loads((search_folder/'artifact_manifest.json').read_text()).items():
        assert sha(search_folder/path) == entry['sha256'], path
        checked_hashes += 1
    records96 = [r for f in ['roles/decoding/exact96.jsonl','roles/decoding/exact96-second.jsonl']
                 for r in rows(f) if r.get('kind') == 'stream_exact']
    assert len(records96) == 2
    assert sum(r['secret_recovered'] for r in records96) == 64
    assert sum(r['unique_secret_recovered'] for r in records96) == 64
    assert sum(r['real_accept'] for r in records96) == 62
    assert sum(r['null_accept'] for r in records96) == 0
    stats = json.loads((BASE/'roles/statistics/analysis_summary.json').read_text())
    assert stats['number_of_intervals'] == 400
    assert not stats['positive_target_tests_n_ge_96']
    assert not stats['conditional_binomial_rejections']
    rank = [r for r in rows('coordinator-audit-results.jsonl')
            if r['kind']=='complete_codebook_quadratic_rank' and r['n']==48]
    assert len(rank)==3 and all(r['rank']==1177 and r['nullity']==0 for r in rank)
    for model in ['target','identity']:
        data = rows('supervised-'+model+'-results.jsonl')
        assert len(data)==9
        if model=='target':
            assert sum(r['secret_recovered']+r['real_accept']+r['null_accept'] for r in data)==0
        else:
            assert sum(r['real_accept'] for r in data)==36864
            assert sum(r['null_accept'] for r in data)==3
    radii = rows('bounded-error-radius3-results.jsonl')
    assert [(r['n'],r['seed']) for r in radii]==[(96,401),(96,503),(96,607),(128,401)]
    summary = dict(jsonl_files=len(counts), jsonl_record_counts=counts,
                   verified_worker_hashes=checked_hashes,
                   reconciled_claims=['n96 exact recovery64/64; decision62/64 vs0/64',
                       '400 simultaneous entries; no reported target rejection n>=96',
                       'three n48 complete quadratic ranks1177',
                       'supervised target/identity counts',
                       'root radius3 partial grid explicitly identified'],
                   status='all reconciliation assertions passed',
                   limits='Parses all data; reproduces small decisive primitives only. No full rerun or security certification.')
    (BASE/'audit-summary.json').write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n')
    print(json.dumps({k:v for k,v in summary.items() if k!='jsonl_record_counts'},sort_keys=True))


if __name__=='__main__':
    main()

"""Replay selected checks in an empty temporary tree populated only by Git blobs.

Invoke within the campaign's sealed bounded helper. The output is a compact
receipt; authoritative full raw data and exact commands are in the job ledger.
"""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile


EXP = "experiments/20261129-k144-positive/"
CAM = "research-campaigns/k144-positive-20261129/"
IN = CAM + "intake/previous/experiment/"
CO = EXP + "coordinator/"
R2 = EXP + "r2-adversarial/"
R3 = EXP + "r3-independent/"


def blob(commit, path):
    return subprocess.check_output(["git", "show", f"{commit}:{path}"])


def main(commit):
    if not re.fullmatch("[0-9a-f]{40}", commit):
        raise ValueError("an exact source commit is required")
    sources = [
        IN + "r1-model/k144_v1.py", IN + "r3-reference-and-redteam/k144_short_reference.py",
        CO + "column_decision_v1.py", CO + "sampler_v1.py", CO + "coordinator_checks_v1.py",
        R3 + "mixed_reference_v1.py", R3 + "differential_v1.py",
        R2 + "decisive_diagnostics_v1.py", R2 + "exact_endpoints_v1.py", R2 + "matched_m4_v1.py",
    ]
    hashes = {}
    checks = [
        ([R3+"mixed_reference_v1.py"], R3+"mixed-reference-raw-v1.json", False),
        ([R3+"differential_v1.py"], R3+"differential-raw-v1.json", False),
        ([CO+"coordinator_checks_v1.py","geometry"], CO+"geometry-raw-v1.json", False),
        ([CO+"coordinator_checks_v1.py","draws15"], CO+"draws15-raw-v1.json", False),
        ([CO+"coordinator_checks_v1.py","draws16"], CO+"draws16-raw-v1.json", False),
        ([R2+"decisive_diagnostics_v1.py","a2",R2+"a2-raw-v1.json"], R2+"a2-raw-v1.json", True),
        ([R2+"exact_endpoints_v1.py",R2+"exact-endpoints-raw-v1.json"], R2+"exact-endpoints-raw-v1.json", True),
        ([R2+"matched_m4_v1.py",R2+"matched-m4-raw-v1.json"], R2+"matched-m4-raw-v1.json", True),
    ]
    rows = []
    with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent, prefix=".clean-replay-") as stage:
        root = Path(stage)
        for path in sources:
            data = blob(commit, path)
            dest = root / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
            hashes[path] = hashlib.sha256(data).hexdigest()
        for args,raw,writes_raw in checks:
            dst = root / raw
            if dst.exists():
                raise AssertionError(f"unexpected previous raw: {raw}")
            run = subprocess.run([sys.executable, "-B", *args], cwd=root,
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
            if run.stderr:
                raise AssertionError(run.stderr.decode())
            if not writes_raw:
                dst.write_bytes(run.stdout)
            observed = json.loads(dst.read_bytes())
            expected_raw = blob(commit, raw)
            expected = json.loads(expected_raw)
            excluded = []
            if "elapsed_seconds" in expected:
                if observed["elapsed_seconds"] < 0:
                    raise AssertionError("elapsed time")
                observed.pop("elapsed_seconds")
                expected.pop("elapsed_seconds")
                excluded.append("elapsed_seconds")
            if observed != expected:
                raise AssertionError(f"scientific replay mismatch: {raw}")
            rows.append({"argv":[sys.executable,"-B",*args],"reference":raw,
                         "sha256_committed":hashlib.sha256(expected_raw).hexdigest(),
                         "sha256_replayed":hashlib.sha256(dst.read_bytes()).hexdigest(),
                         "fields_excluded":excluded,"all_remaining_fields_equal":True})
    print(json.dumps({"commit":commit,"python":sys.version,"source_sha256":hashes,"checks":rows},indent=2))


if __name__ == "__main__":
    main(sys.argv[1])

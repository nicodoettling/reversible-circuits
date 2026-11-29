"""Run the independent faithful reference and two immutable historical checks in isolated output paths."""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EXPERIMENT = Path(__file__).resolve().parents[1]
ROOT = EXPERIMENT.parents[1]
INTAKE = ROOT / "research-campaigns/alt-hardness-5h-20261128/intake"


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def execute(script, args):
    result = subprocess.run([sys.executable, "-B", str(script), *map(str, args)],
                            check=True, capture_output=True, text=True)
    return result.stdout.strip()


def read(path):
    return json.loads(path.read_text())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    out = parser.parse_args().output.resolve()
    if out.exists():
        raise FileExistsError(out)
    with tempfile.TemporaryDirectory(prefix=".replay-", dir=out.parent) as scratch:
        scratch = Path(scratch)
        refdir = EXPERIMENT / "r3-reference-and-redteam"
        local = scratch / "k144_short_reference.py"
        shutil.copyfile(refdir / local.name, local)
        assert digest(local) == digest(refdir / local.name)
        summary = execute(local, [])
        rerun = read(scratch / "short-results.json")
        frozen = read(refdir / "short-results.json")
        elapsed = rerun.pop("cpu_seconds")
        frozen.pop("cpu_seconds")
        assert rerun == frozen
        audit = INTAKE / "computational-audit/reviews/20261114-audit"
        old = audit / "coordinator_regressions.py"
        log1 = execute(old, ["--out", scratch / "audit.json"])
        audited = read(scratch / "audit.json")
        assert audited == read(audit / "coordinator-regressions.json")
        gl = INTAKE / "gl-pilot/f2-experiment/coordinator"
        log2 = execute(gl / "exact_bounds_v1.py", [scratch / "gl.json"])
        gl_result = read(scratch / "gl.json")
        base = read(gl / "exact-bounds-v1.json")
        assert {k:v for k,v in gl_result.items() if k != "python"} == {
            k:v for k,v in base.items() if k != "python"}
        result = {"fresh_short_payload_sha256": digest(local), "fresh_cpu_seconds": elapsed,
                  "all_short_fields_except_cpu_equal": True, "short_summary": summary,
                  "short_results": rerun, "historical_audit_log": log1,
                  "historical_audit": audited, "gl_integer_witness_log": log2,
                  "gl_integer_witness": gl_result}
        tmp = scratch / "result.json"
        tmp.write_text(json.dumps(result, indent=2) + "\n")
        tmp.replace(out)
    print("passed independent short-law replay and both historical comparisons")


if __name__ == "__main__":
    main()

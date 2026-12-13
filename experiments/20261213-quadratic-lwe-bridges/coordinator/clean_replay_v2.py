"""Serialized clean replays from a local commit. Run only inside bounded.py."""
import hashlib
import json
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile

EXP = Path("experiments/20261213-quadratic-lwe-bridges")
LOG = Path("research-campaigns/quadratic-lwe-bridges-20261213/jobs.json")
HERE = Path(__file__).resolve().parent


def blob(rev, path):
    return subprocess.check_output(["git", "show", rev+":"+str(path)])


def put(path, data):
    if path.exists():
        raise FileExistsError(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        f.write(data)
    Path(f.name).rename(path)


def digest(body):
    return hashlib.sha256(body).hexdigest()


def rerun(rev, job, parent, out):
    if job["state"] != "passed" or job["exit_code"] != 0:
        raise ValueError("use only completed baseline jobs")
    argv = shlex.split(job["cmd"].split(" -- ",1)[1])
    if argv[:2] != ["/usr/bin/python3", "-B"] or len(argv) != 4:
        raise ValueError("expected python3 -B SCRIPT NAME")
    expected, old = job["post"].split()
    if Path(old) != Path(argv[2]).with_name(argv[3]):
        raise ValueError("output path mismatch")
    if digest(blob(rev,old)) != expected:
        raise ValueError("old result hash mismatch")
    with tempfile.TemporaryDirectory(dir=parent) as work:
        root = Path(work)
        copied = {}
        for line in job["pre"].splitlines()[1:]:
            sha,path = line.split()
            dest = (root/path).resolve()
            rel = dest.relative_to(root)
            # J019 also authenticates the pinned historical source manifest.
            text_pin = rel == EXP/"w2"/"prior-sha256.txt"
            if not rel.is_relative_to(EXP) or (rel.suffix not in (".py",".md") and not text_pin):
                raise ValueError("unexpected source")
            data = blob(rev,rel)
            if digest(data)!=sha:
                raise ValueError(f"{rel} did not match frozen bytes")
            put(dest,data)
            copied[str(rel)] = sha
        if argv[2] not in copied or not Path(argv[2]).is_relative_to(EXP):
            raise ValueError("unknown driver")
        print("replay",job["id"],flush=True)
        p = subprocess.run(argv, cwd=root)
        if p.returncode:
            raise RuntimeError(f"child returned {p.returncode}")
        raw = (root/old).read_bytes()
        if digest(raw)!=expected:
            put(out.with_name(out.stem+"-"+job["id"]+"-mismatch.json"),raw)
            raise RuntimeError("retained mismatch")
        return {"id":job["id"],"sha256":expected,"size":len(raw),"sources":copied,
                "same_bytes":raw==blob(rev,old)}


def main():
    if len(sys.argv)<4 or not __debug__:
        raise ValueError("REV FRESH_JSON JOB_IDS ...")
    rev,filename,*keys=sys.argv[1:]
    if len(rev)!=40 or any(c not in "0123456789abcdef" for c in rev):
        raise ValueError("pin a full commit")
    out = Path(__file__).with_name(filename)
    if out.exists() or out.suffix!=".json":
        raise ValueError("use a new JSON path")
    index = {x["id"]:x for x in json.loads(blob(rev,LOG))}
    runs = [rerun(rev,index[key],HERE,out) for key in keys]
    if not all(r["same_bytes"] for r in runs):
        raise RuntimeError("comparison failed")
    data = {"python":sys.version,"commit":rev,"runs":runs}
    put(out,(json.dumps(data,indent=2,sort_keys=True)+"\n").encode())
    print(out.name,len(runs),"byte-identical")


if __name__=="__main__":
    main()

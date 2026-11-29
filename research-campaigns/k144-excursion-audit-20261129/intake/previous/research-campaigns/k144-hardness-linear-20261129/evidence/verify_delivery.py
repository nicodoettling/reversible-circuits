"""Verify the fixed K144 delivery's files and provenance without executing research code.

Run from any directory with python3 -B path/to/verify_delivery.py. --sealed also
requires the last Git checkpoint and its complete cumulative file inventory.
--write-inventory is a coordinator-only operation for final packet assembly.
"""
import argparse
import ast
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parents[3]
C = Path("research-campaigns/k144-hardness-linear-20261129")
E = Path("experiments/20261129-k144-hardness-linear")
BASE = "14239a4ca073e4d4b643fcc9860cef0231a53fb6"
FINAL_INDEX = C / "evidence/checkpoint-inventory-11.json"
INTEGRITY = C / "evidence/delivery-integrity.json"
INVENTORY = C / "FILES.tsv"
RESERVED = {str(FINAL_INDEX), str(INTEGRITY), str(INVENTORY)}
ROLE_INDICES = {
    "r1-established-reduction": "artifact-inventory-001.txt",
    "r2-distributional-construction": "source-bindings-final-v1.txt",
    "r3-redteam-reference": "artifacts-index-v1.txt",
}
HELPER = "/home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/bounded.py"
RUN_FILE = str(ROOT.parent / "attempts/000001/run.json")


def require(condition, detail):
    if not condition:
        raise ValueError(str(detail))


def git(*args, raw=False):
    data = subprocess.check_output(["git", *map(str, args)], cwd=ROOT)
    return data if raw else data.decode("utf-8").splitlines()


def read_json(path):
    return json.loads((ROOT / path).read_bytes())


def digest(data):
    return hashlib.sha256(data).hexdigest()


def verify_digest(path, expected):
    require(digest((ROOT / path).read_bytes()) == expected, f"digest mismatch for {path}")


def research_path(name):
    p = Path(name)
    return (p.is_relative_to(E) or p.is_relative_to(C)) and "intake" not in p.parts


def change_set():
    changed = set(git("diff", "--name-only", BASE, "--", E, C))
    changed.update(git("ls-files", "--others", "--exclude-standard", "--", E, C))
    for name in changed:
        require(research_path(name), f"scope violation at {name}")
        require(".publish-" not in name and "__pycache__" not in name, f"transient file {name}")
        require((ROOT / name).is_file(), f"missing changed file {name}")
    return changed


def inventory_text():
    base_names = set(git("ls-tree", "-r", "--name-only", BASE, "--", E, C))
    files = change_set() | RESERVED
    rows = ["change_from_intake\towner_or_record\tproject_relative_path"]
    for name in sorted(files):
        p = Path(name)
        if p.is_relative_to(E):
            short = p.relative_to(E)
            owner = short.parts[0] if len(short.parts) > 1 else "experiment-summary"
        else:
            owner = "campaign-record"
        action = "M" if name in base_names else "A"
        rows.append(f"{action}\t{owner}\t{name}")
    return "\n".join(rows) + "\n"


def save_inventory():
    contents = inventory_text()
    dest = ROOT / INVENTORY
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=dest.parent,
                                     prefix=".publish-", delete=False) as out:
        out.write(contents)
        out.flush()
        os.fsync(out.fileno())
        tmp = out.name
    os.replace(tmp, dest)


def verify_role_indices():
    result = {}
    for role, index in ROLE_INDICES.items():
        directory = E / role
        entries = (ROOT / directory / index).read_text().splitlines()
        names = set()
        for line in entries:
            sha, rel = line.split("  ", 1)
            path = Path(rel)
            require(not path.is_absolute() and ".." not in path.parts, rel)
            require(path not in names, f"duplicate in {index}: {rel}")
            names.add(path)
            verify_digest(directory / path, sha)
        result[role] = len(names)
    return result


def verify_jobs():
    jobs = read_json(C / "jobs.json")["jobs"]
    results = [json.loads(line) for line in (ROOT / E / "results.jsonl").read_text().splitlines()]
    require([r["id"] for r in jobs] == [f"j{i:03}" for i in range(1, 55)], "job sequence")
    require([r["id"] for r in results] == [j["id"] for j in jobs[1:]], "result sequence")
    require(read_json(C / "evidence/j001-smoke.json") == jobs[0], "inert smoke")
    for j in jobs:
        argv = j["argv"]
        require(argv[:5] == ["python3", "-B", HELPER, "--run-file", RUN_FILE], j["id"])
        require(0 < j["memory_gib"] <= 16 and 0 < j["timeout_s"] <= 600, j["id"])
        require(float(argv[argv.index("--memory-gib") + 1]) == j["memory_gib"], j["id"])
        require(int(argv[argv.index("--timeout") + 1]) == j["timeout_s"], j["id"])
        if j["id"] >= "j003":
            require(read_json(C / "evidence" / (j["id"] + "-receipt.json")) == j, j["id"])
    for j, r in zip(jobs[1:], results):
        require(j["status"] == r["status"] and (ROOT / j["plan"]).is_file(), j["id"])
        require(isinstance(j["seeds"], list) and j["estimate"] and j["commit"], j["id"])
        raw = r.get("raw", r.get("receipt"))
        if r["id"] == "j018":
            require(r["status"] == "incomplete" and not raw and not r["sha256"]
                    and j["returncode"] == 137, "improper use of incomplete j018")
            continue
        require(r["status"] == "completed" and j["returncode"] == 0, j["id"])
        read_json(raw)
        verify_digest(raw, r["sha256"])
        if j["id"] == "j002":
            for item in j["integrity"]:
                verify_digest(item["path"], item["sha256"])
        else:
            require((j["raw"], j["raw_sha256"]) == (raw, r["sha256"]), j["id"])
    return dict(Counter(r["status"] for r in results))


def historical_inventories(sealed):
    indices = sorted((ROOT / C / "evidence").glob("checkpoint-inventory-*.json"))
    checked = {}
    for path in indices:
        rel = path.relative_to(ROOT)
        commits = git("log", "--format=%H", "--diff-filter=A", "--", rel)
        if not commits:
            require(not sealed and rel == FINAL_INDEX, f"unsealed {rel}")
            continue
        require(len(commits) == 1, f"multiple introductions of {rel}")
        commit = commits[0]
        data = json.loads(git("show", f"{commit}:{rel}", raw=True))
        require(git("rev-parse", f"{commit}^") == [data["base"]], f"wrong parent {rel}")
        names = {f["path"] for f in data["files"]}
        in_commit = set(git("diff", "--name-only", data["base"], commit))
        require(in_commit == names | {str(rel)}, f"unlisted commit path in {commit}")
        objects = [f'{commit}:{f["path"]}' for f in data["files"]]
        packed = subprocess.check_output(["git", "cat-file", "--batch"],
                                          input=("\n".join(objects) + "\n").encode(), cwd=ROOT)
        cursor = 0
        for f in data["files"]:
            boundary = packed.index(b"\n", cursor)
            _, kind, size = packed[cursor:boundary].split()
            size = int(size)
            require(kind == b"blob" and size == f["bytes"], f["path"])
            begin = boundary + 1
            require(digest(packed[begin:begin + size]) == f["sha256"], f["path"])
            cursor = begin + size + 1
        require(cursor == len(packed), "unconsumed blob")
        checked[commit] = len(names)
    expected = int(FINAL_INDEX.stem.rsplit("-", 1)[1])
    require(len(checked) == expected if sealed else len(checked) in (expected - 1, expected),
            "unexpected checkpoint history")
    return checked


def verify_bindings():
    data = read_json(C / "review-bindings.json")
    covered = set()
    for record in data["records"]:
        for key in ("sources", "referees", "blind_evidence"):
            covered.update(record[key])
    require(covered == set(data["sha256"]), "incomplete source binding")
    for name, sha in data["sha256"].items():
        verify_digest(name, sha)
    return len(data["records"]), len(covered)


def check_links(sealed):
    paths = [E / "report.md", C / "reconciliation.md", C / "RECOVERY.md",
             E / "claim-ledger.md", E / "STATE.md", C / "dependencies.md",
             C / "source-notes.md", C / "failure-registry.md"]
    count = 0
    for name in paths:
        local = ROOT / name
        for target in re.findall(r"\[[^\]\n]+\]\(([^()\s]+)\)", local.read_text()):
            if "://" in target or target.startswith("#"):
                continue
            link = (local.parent / target.split("#", 1)[0]).resolve()
            require(link.is_relative_to(ROOT), f"unexpected nonlocal link in {name}")
            if not sealed and str(link.relative_to(ROOT)) in RESERVED:
                continue
            require(link.is_file(), f"broken link in {name}: {target}")
            count += 1
    return count


def verify(sealed):
    files = change_set()
    for name in sorted(files):
        p = ROOT / name
        if p.suffix == ".py":
            ast.parse(p.read_bytes(), filename=name)
        elif p.suffix == ".json":
            read_json(p)
        elif p.suffix == ".jsonl":
            for line in p.read_text().splitlines():
                json.loads(line)
    require(not git("diff", "--name-only", BASE, "--", C / "intake"), "intake changed")
    for forbidden in ("COMPLETION.json", "NEEDS_ATTENTION.json"):
        require(not (ROOT / C / forbidden).exists(), f"unexpected attempt request {forbidden}")
    claims = read_json(C / "claims.json")["claims"]
    require(len({r["id"] for r in claims}) == len(claims), "duplicate claim")
    require(next(r for r in claims if r["id"] == "G2")["status"] == "unresolved", "G2 status")
    if sealed:
        require(RESERVED <= files, "final records missing")
    if sealed or (ROOT / INVENTORY).exists():
        require((ROOT / INVENTORY).read_text() == inventory_text(), "cumulative file inventory")
    return {
        "scope": "Static artifact integrity, source hashes, job receipts and version provenance. No mathematical program executed.",
        "verified_intake_baseline": BASE,
        "historical_checkpoint_entries": historical_inventories(sealed),
        "worker_manifest_entries": verify_role_indices(),
        "math_raw_status_counts": verify_jobs(),
        "checksummed_review_groups_and_distinct_files": verify_bindings(),
        "existing_local_markdown_links_checked": check_links(sealed),
        "source_python_files_parsed": sum(p.endswith(".py") for p in files),
        "intake_differences": 0,
        "g2_status": "unresolved",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    opts = parser.add_mutually_exclusive_group()
    opts.add_argument("--write-inventory", action="store_true")
    opts.add_argument("--sealed", action="store_true")
    args = parser.parse_args()
    if args.write_inventory:
        save_inventory()
        print("Cumulative inventory published.")
    else:
        print(json.dumps(verify(args.sealed), indent=2))

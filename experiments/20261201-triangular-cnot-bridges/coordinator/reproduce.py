"""Run the frozen scientific checks sequentially from exact local Git blobs.

Use the campaign bounded helper to invoke this script. No checkout or Git ref
is changed. Only disposable working copies are removed when the check ends.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import platform
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]
PREFIX = ROOT.relative_to(REPO)

CASES = (
    ("r3-reference/reference.py", "ref-01-results.json", "stdout"),
    ("r3-reference/check_dense_v1.py", "ref-02-results.json", "stdout"),
    ("r3-reference/check_exact_v1.py", "ref-03-results.json", "stdout"),
    ("r3-reference/check_retry_v2.py", "ref-04-results.json", "stdout"),
    ("r3-reference/check_front_accuracy_v1.py", "ref-05-results.json", "stdout"),
    ("r1-star/check_star_v1.py", "star-raw-v1.json", "--output"),
    ("r1-star/check_sparse_v1.py", "sparse-raw-v1.json", "--output"),
    ("r1-star/check_accuracy_v1.py", "accuracy-raw-v1.json", "--output"),
    ("r2-triangular/check_v1.py", "results-v1.json", "--out"),
    ("r2-triangular/check_reduction_v1.py", "reduction-results-v1.json", "--out"),
    ("r2-triangular/check_front_v1.py", "front-results-v1.json", "--out"),
    ("coordinator/check_coordinator_v1.py", "coordinator-raw-v1.json", "arg"),
    ("coordinator/check_integrated_v1.py", "integrated-raw-v1.json", "arg"),
)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=REPO)


def data_only(raw):
    obj = json.loads(raw)
    for field in ("argv", "source_commit", "checked_commit", "base_commit"):
        obj.pop(field, None)
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--commit", required=True)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    commit = git("rev-parse", "--verify", args.commit + "^{commit}").decode().strip()
    if args.output.exists():
        raise FileExistsError(args.output)
    results = []
    with tempfile.TemporaryDirectory(dir=ROOT / "coordinator", prefix=".reproduce-") as workdir:
        snapshot = Path(workdir)
        source_paths = git("ls-tree", "-r", "--name-only", commit, "--", str(PREFIX)).decode().splitlines()
        for source in map(Path, source_paths):
            if source.suffix in (".py", ".md"):
                copied = snapshot / source.relative_to(PREFIX)
                copied.parent.mkdir(exist_ok=True, parents=True)
                copied.write_bytes(git("show", f"{commit}:{source}"))
        for index, (source, raw_name, mode) in enumerate(CASES):
            dest = snapshot / f"rerun-{index}.json"
            argv = [sys.executable, "-B", source]
            if mode != "stdout":
                if mode == "--out":
                    argv += ["--source-commit", commit]
                if mode != "arg":
                    argv.append(mode)
                argv.append(dest.name)
            with (dest if mode == "stdout" else snapshot / f"stdout-{index}").open("xb") as stream:
                subprocess.run(argv, cwd=snapshot, check=True, stdout=stream)
            fresh = dest.read_bytes()
            ref_path = PREFIX / Path(source).parent / raw_name
            original = git("show", f"{commit}:{ref_path}")
            matches = data_only(fresh) == data_only(original)
            results.append(dict(script=source, argv=argv, reference=str(ref_path),
                                reference_sha256=sha256(original).hexdigest(),
                                fresh_sha256=sha256(fresh).hexdigest(),
                                mathematical_data_sha256=sha256(data_only(fresh)).hexdigest(),
                                equal_after_metadata_normalization=matches))
            if not matches:
                raise AssertionError(f"changed scientific payload for {source}")
    answer = dict(source_commit=commit, python=platform.python_version(), dependencies="standard library",
                  removed_top_level_metadata=["argv", "source_commit", "checked_commit", "base_commit"],
                  method="separate fresh interpreters on Git blobs; one mathematical subjob at a time",
                  cases=results)
    with tempfile.NamedTemporaryFile(mode="w", dir=args.output.parent, delete=False) as handle:
        json.dump(answer, handle, sort_keys=True, indent=2)
        handle.write("\n")
    Path(handle.name).replace(args.output)
    print(f"{len(results)} independent serial reruns matched the committed scientific payloads.")


if __name__ == "__main__":
    main()

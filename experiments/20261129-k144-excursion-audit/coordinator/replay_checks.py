"""Reproduce four bounded checks from Git objects without switching checkouts."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import tarfile
import tempfile


EXPERIMENT = Path("experiments/20261129-k144-excursion-audit")
CAMPAIGN = Path("research-campaigns/k144-excursion-audit-20261129")
SCRIPTS = (
    ("verify_v4_relation.py", "j001-native-relation.json"),
    ("verify_a_insertion.py", "j002-six-axis-insertion.json"),
    ("verify_probability.py", "j003-probability.json"),
    ("verify_cross_geometry.py", "j004-cross-geometry.json"),
)


def main():
    commit, output = sys.argv[1:]
    output = Path(output)
    if not re.fullmatch("[0-9a-f]{40}", commit):
        raise ValueError("Supply an immutable full commit hash")
    results = []
    with tempfile.TemporaryDirectory(prefix=".j005-", dir=output.parent) as tmp:
        temp_root = Path(tmp).resolve()
        archive_file = temp_root / "sources.tar"
        with archive_file.open("wb") as stream:
            subprocess.run(["git", "archive", "--format=tar", commit, "--",
                            str(EXPERIMENT/"coordinator"), str(CAMPAIGN/"intake")],
                           stdout=stream, check=True)
        with tarfile.open(archive_file) as archive:
            if any(not (member.isfile() or member.isdir()) for member in archive):
                raise RuntimeError("Unexpected archive member type")
            archive.extractall(temp_root, filter="data")
        snapshot = temp_root / CAMPAIGN / "intake/previous"
        sources = temp_root / EXPERIMENT / "coordinator"
        model = snapshot / (
            "research-campaigns/k144-hardness-linear-20261129/intake/positive/"
            "campaign/intake/previous/experiment/r1-model/k144_v1.py"
        )
        for i, (script, raw) in enumerate(SCRIPTS):
            regenerated = temp_root / ("replayed-" + raw)
            args = ([model], [snapshot], [], [snapshot])[i]
            subprocess.run([sys.executable, "-B", str(sources/script), *map(str,args), str(regenerated)],
                           cwd=temp_root, check=True)
            actual = regenerated.read_bytes()
            assert actual == (sources/raw).read_bytes(), raw
            results.append({"original":raw, "sha256":hashlib.sha256(actual).hexdigest(),
                            "byte_identical":True})
    data = {"job":"j005", "source_commit":commit,"python":platform.python_version(),
            "comparison":"exact output bytes", "results":results}
    with tempfile.NamedTemporaryFile("w", prefix=".replay-receipt-", dir=output.parent, delete=False) as f:
        json.dump(data, f, indent=2)
        f.write("\n")
        tmp = f.name
    os.replace(tmp,output)
    print("j005: all four clean Git-archive replays matched the committed bytes")


if __name__ == "__main__":
    main()

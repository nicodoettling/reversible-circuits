"""Metadata and JSON output helper (no mathematical code lives here).

Every JSON result file written by this role records the generating command,
wall-clock runtime, Python version, repository commit and UTC timestamp.
Exact integers are stored as decimal strings when they exceed 2**53, and
exact rationals as [numerator, denominator] decimal-string pairs.
"""

import json
import os
import platform
import subprocess
import sys
import time
from fractions import Fraction

ROLE_DIR = os.path.dirname(os.path.abspath(__file__))


def repo_commit():
    try:
        out = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=ROLE_DIR, capture_output=True, text=True, check=True
        )
        return out.stdout.strip()
    except Exception as exc:  # pragma: no cover - metadata only
        return "unknown (%s)" % exc


def jsonable(x):
    if isinstance(x, bool) or x is None:
        return x
    if isinstance(x, int):
        return x if abs(x) < 2**53 else str(x)
    if isinstance(x, Fraction):
        return [str(x.numerator), str(x.denominator)]
    if isinstance(x, float):
        return x
    if isinstance(x, str):
        return x
    if isinstance(x, dict):
        return {str(k): jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [jsonable(v) for v in x]
    raise TypeError("cannot serialise %r" % (type(x),))


class Run:
    """Context object: Run(name) ... run.write(path, payload)."""

    def __init__(self):
        self.t0 = time.time()
        self.command = "python3 -B " + " ".join(sys.argv)

    def header(self):
        return {
            "command": self.command,
            "cwd": os.getcwd(),
            "python": sys.version.split()[0],
            "implementation": platform.python_implementation(),
            "commit": repo_commit(),
            "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "runtime_seconds": round(time.time() - self.t0, 3),
        }

    def write(self, path, payload):
        doc = {"meta": self.header()}
        doc.update(jsonable(payload))
        with open(path, "w") as fh:
            json.dump(doc, fh, indent=1, sort_keys=False)
            fh.write("\n")
        return path


def frac_str(x):
    x = Fraction(x)
    return "%d/%d" % (x.numerator, x.denominator)

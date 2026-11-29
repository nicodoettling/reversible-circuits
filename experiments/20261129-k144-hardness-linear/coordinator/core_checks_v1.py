"""Check the exact M1 length-four disintegration and the controlled linear lifts."""
from collections import Counter, defaultdict
import json
from pathlib import Path
import platform
import random
import sys
import tempfile
import os

from core_fiber_v1 import reduce_word, path_counts, unrank, inflate

ROOT = Path(__file__).resolve().parents[3]
INTAKE = ROOT / "research-campaigns/k144-hardness-linear-20261129/intake/positive"
sys.path.insert(0, str(INTAKE / "campaign/intake/previous/experiment/r3-reference-and-redteam"))
import k144_short_reference as ref


def reference_check():
    # The frozen certificate supplies all two-step endpoint buckets at s=15.
    buckets = defaultdict(list)
    for a in range(144):
        for b in range(144):
            buckets[ref.positive_key((a,b))].append((a,b))
    by_core = defaultdict(set)
    for pairs in buckets.values():
        for p in pairs:
            for q in pairs:
                word = p + q[::-1]
                by_core[reduce_word(word)].add(word)
    table = path_counts(144, 4)
    lengths = Counter()
    for core, actual in by_core.items():
        size = table[4][len(core)]
        assert len(actual) == size
        decoded = {unrank(core, 144, 4, i, table) for i in range(size)}
        assert actual == decoded
        lengths[len(core)] += size
    assert sum(lengths.values()) == 52740
    return {"actual_s":15, "m":4, "core_length_word_counts":dict(lengths),
            "distinct_cores":len(by_core), "word_count":sum(lengths.values())}


def linear_checks():
    s, m = 15, 540
    # 01(I) and 10(I) on axis zero are opposite transvections whose
    # alternating six-letter product is identity on every 3s-bit coordinate.
    letters = ref.LETTERS
    x = letters.index((0,0,1,"I"))
    y = letters.index((0,1,0,"I"))
    core = (x,y)*3
    cases = []
    for seed in (144288, 71149, 310840):
        rng = random.Random(seed)
        word = inflate(s, core, rng.getrandbits)
        assert len(word) == m and reduce_word(word) == core
        cases.append({"seed":seed, "m":len(word), "reduced_length":len(core),
                      "distinct_letters":len(set(word)), "prefix":word[:8]})
    calls = []
    def maximum(width):
        calls.append(width)
        return (1 << width) - 1
    fallback = inflate(s, core, maximum)
    assert len(calls) == 18*s and len(fallback) == m and reduce_word(fallback) == core
    singleton = inflate(15, (x,y,x,y), lambda b: 0, length=4)
    assert singleton == (x,y,x,y)  # fiber correctness even for a nonidentity input.
    return {"s":s, "m":m, "core":core, "independent_seed_cases":cases,
            "max_rank_tape_calls":len(calls),"max_rank_tape_width":calls[0],
            "fallback_prefix":fallback[:8]}


def main(path):
    if path.exists():
        raise FileExistsError(path)
    data = {"reference":reference_check(), "linear":linear_checks(),
            "python":platform.python_version(), "runtime_dependencies":"stdlib and inherited exact M1 pair certificate",
            "integer_bound_70_percent":7**20*24**17 < 108**20,
            "integer_bound_40_percent":(2**10*144**7*729 == 72**10*256),
            "scope":"linear executions check a conditional true core; the true core source is unavailable"}
    assert data["integer_bound_70_percent"] and data["integer_bound_40_percent"]
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, prefix=".publish-", delete=False) as f:
        json.dump(data,f,indent=2,sort_keys=True)
        f.write("\n")
        f.flush()
        os.fsync(f.fileno())
    os.replace(f.name,path)
    print("Verified 52740 matched literal words and four linear-length conditional tapes.")


if __name__ == "__main__":
    main(Path(sys.argv[1]))

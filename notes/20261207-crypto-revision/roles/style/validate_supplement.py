"""Read-only validation of reported data; writes only this role's result file.

No original experiment modules are imported or executed. Tiny maps and
distances are rebuilt independently from their gate definitions.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import math
import re
import subprocess

ROLE = Path(__file__).resolve().parent
ROOT = ROLE.parents[3]
PAPER = ROOT / "papers/transposition_identity_samplers"
DATA = ROOT / "experiments/20261206-interleaved-fault-recovery"
sources = [DATA / "results.jsonl", DATA / "audit-results.json",
           ROOT / "experiments/20261204-mixing-crypto-building-blocks/compiler-check-results.json"]
digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
before = {str(p.relative_to(ROOT)): digest(p) for p in sources}
rows = [json.loads(line) for line in sources[0].read_text().splitlines()]
audit = json.loads(sources[1].read_text())
result = {"scope": "Independent finite validation of stored records; no new random samples",
          "command": "python3 -B notes/20261207-crypto-revision/roles/style/validate_supplement.py"}

def alphabet(n):
    return [(target, cs) for target in range(n)
            for count in range(min(2, n - 1) + 1)
            for cs in combinations([q for q in range(n) if q != target], count)]

def action(word, n):
    gates = alphabet(n)
    out = []
    for x in range(1 << n):
        value = x
        for g in reversed(word):
            target, controls = gates[g]
            if all((value >> q) & 1 for q in controls):
                value ^= 1 << target
        out.append(value)
    return tuple(out)

tiny_words = list(product(range(4), repeat=4))
index = {w: i for i, w in enumerate(tiny_words)}
palindromes = [w for w in tiny_words if w == w[::-1]]
fibers = {}
for length in (2, 3, 4):
    groups = defaultdict(list)
    for w in product(range(4), repeat=length):
        groups[action(w, 2)].append(w)
    for group in groups.values():
        for rank, w in enumerate(group):
            fibers[w] = (group, rank)

def step(word, instruction):
    if instruction is None:
        return word
    at, length, offset = instruction
    group, rank = fibers[word[at:at+length]]
    return word[:at] + group[(rank + offset) % len(group)] + word[at+length:]

def replay(word, program, events):
    word = tuple(word)
    marked = {(s, i): a for s, i, a in events}
    for s, instruction in enumerate(program):
        word = step(word, instruction)
        updated = list(word)
        for i in range(len(word)):
            if (s, i) in marked:
                assert s < len(program) - 1
                updated[i] = marked[s, i]
        word = tuple(updated)
    return word

tiny_checks = []
for row in rows:
    if row["kind"] != "tiny_exhaustive":
        continue
    # Each coordinate closure permits either no change or one replacement.
    # Applying these closures at each internal layer is min-plus DP for all
    # replacement patterns, with no bound on the number of faults.
    costs = [0 if w in palindromes else 10**6 for w in tiny_words]
    for s, instruction in enumerate(row["program"]):
        mapped = [10**6] * 256
        for w, cost in zip(tiny_words, costs):
            mapped[index[step(w, instruction)]] = cost
        costs = mapped
        if s == row["T"] - 1:
            break
        for coordinate in range(4):
            updated = costs.copy()
            for i, w in enumerate(tiny_words):
                for a in range(4):
                    v = w[:coordinate] + (a,) + w[coordinate+1:]
                    updated[i] = min(updated[i], costs[index[v]] + (a != w[coordinate]))
            costs = updated
    clean = [replay(w, row["program"], []) for w in palindromes]
    terminal = [min(sum(a != b for a, b in zip(w, c)) for c in clean)
                for w in tiny_words]
    internal_hist = dict(sorted(Counter(costs).items()))
    terminal_hist = dict(sorted(Counter(terminal).items()))
    strict = sum(c == 1 and d > 1 for c, d in zip(costs, terminal))
    assert {str(k): v for k, v in internal_hist.items()} == row["interleaved_histogram"]
    assert {str(k): v for k, v in terminal_hist.items()} == row["terminal_histogram"]
    assert strict == row["strict_neighborhood_counterexamples"]
    for cert in row["certificates"]:
        w = tuple(cert["target"])
        assert costs[index[w]] == cert["minimum_interleaved_faults"]
        assert terminal[index[w]] == cert["minimum_terminal_faults"]
        assert replay(cert["source"], row["program"], cert["events"]) == w
    tiny_checks.append({"seed": row["seed"], "internal_histogram": internal_hist,
                        "terminal_histogram": terminal_hist, "strict_separation": strict,
                        "independently_replayed_certificates": len(row["certificates"])})
result["tiny_independent_dp"] = tiny_checks

larger = []
for row in rows:
    if row["kind"] == "candidate_finite":
        perm = action(row["target"], row["n"])
        fixed = sum(x == y for x, y in enumerate(perm))
        assert fixed == row["endpoint"]["endpoint_fixed"]
        expected_success = row["seed"] in (7621, 7622)
        assert (row["zero_one_decoder"]["source"] is not None) == expected_success
        larger.append({"seed": row["seed"], "n": row["n"], "m": row["m"],
                       "T": row["T"], "marked_faults": len(row["events"]),
                       "reported_zero_one_success": expected_success,
                       "independent_fixed_points": fixed,
                       "inverse_source_hamming": row["inverse_source_hamming"]})
    elif row["kind"] == "commuting_attack":
        word = list(row["recovered_source"])
        for s, at in enumerate(row["program"]):
            word[at], word[at+1] = word[at+1], word[at]
            for time, i, a in row["recovered_events"]:
                if time == s:
                    word[i] = a
        assert word == row["target"]
        larger.append({"seed": row["seed"], "independently_replayed_commuting": True,
                       "recovered_faults": len(row["recovered_events"])})
result["larger_records_and_semantics"] = larger
result["agreement_fractions"] = {}
for n in (4, 5):
    selected = [r for r in larger if r.get("n") == n and r["seed"] >= 7641]
    result["agreement_fractions"][n] = str(Fraction(sum(r["independent_fixed_points"] for r in selected),
                                                  len(selected) * (1 << n)))
assert result["agreement_fractions"] == {4: "1/6", 5: "17/48"}

volume_checks = []
for row in audit["volume_bounds"]:
    n = row["n"]
    m, d = 2*n*n, (n**3 - n*n + 2*n)//2
    t, slots = m//16, (m*m - 1)*m
    union = Fraction(sum(math.comb(slots, j)*(d-1)**j for j in range(t+1)), d**(m//2))
    simple = Fraction((t+1)*(slots*d)**t, d**(m//2))
    logarithm = math.log2(union.numerator) - math.log2(union.denominator)
    assert union <= simple < 1
    assert simple**16 <= (t+1)**16 * Fraction(2**17, n**15)**m
    assert (m, t, slots) == (row["m"], row["t"], row["L"])
    assert abs(logarithm - row["union_log2"]) < 1e-10
    volume_checks.append({"n": n, "m": m, "t": t, "L": slots,
                          "rounded_log2_bound": f"{logarithm:.3f}"})
result["volume_exact_arithmetic"] = volume_checks

compiler = json.loads(sources[2].read_text())
by_test = Counter()
for r in compiler["rows"]:
    by_test[r["test"]] += r["states"]
assert sum(by_test.values()) == compiler["total_input_checks"] == 6160
canonical = [r for r in compiler["rows"] if r["test"] == "canonical_oracle"]
assert len(canonical) == 8 and all(r["states"] == 512 and r["wires"] == 9 for r in canonical)
result["compiler_count"] = {"by_test": dict(by_test), "total": 6160,
                            "nine_wire_formulas": 8, "equivalent_pairs": compiler["equivalent_formula_pairs"]}

result["terminal_noise_summary_checks"] = []
for n, hits, total, threshold in ((4,815,1024,10),(5,489,512,16),(6,127,128,22)):
    p = ROOT / f"experiments/20261205-public-rewrite-code-attack/roles/empirical/confirm-n{n}-summary.json"
    summary = json.loads(p.read_text())
    model = next(m for m in summary["models"] if m["feature"] == "odd_count")
    assert model["test_combined"]["hits"] == hits
    assert model["test_combined"]["total"] == total
    assert model["threshold"] == threshold and model["direction"] == -1
    result["terminal_noise_summary_checks"].append({"n":n,"hits":hits,"total":total,"threshold":threshold})

null_record = json.loads((ROOT / "experiments/20261205-public-rewrite-code-attack/null-results.json").read_text())
result["independent_null_odd_count"] = []
for row in null_record["records"]:
    n, m, d, threshold = (row[k] for k in ("n", "m", "d", "threshold"))
    counts = {0: 1}
    for _ in range(m):
        updated = defaultdict(int)
        for odd, count in counts.items():
            if odd:
                updated[odd-1] += count*odd
            if odd < d:
                updated[odd+1] += count*(d-odd)
        counts = updated
    probability = Fraction(sum(c for odd, c in counts.items() if odd <= threshold), d**m)
    stored = Fraction(int(row["null_acceptance_numerator"]), int(row["null_acceptance_denominator"]))
    assert probability == stored
    result["independent_null_odd_count"].append({"n":n,"percentage":100*float(probability),
                                               "confirm_acceptance_gap":row["confirm"]["acceptance_gap"]})

canonical = json.loads((ROOT / "experiments/20261204-local-hiding-test/canonical-replication-results.json").read_text())
assert canonical["n"] == 5 and canonical["m"] == 16
assert [(r["T"],r["test_success"],r["test_total"]) for r in canonical["classification"]] == [
    (16,971,1024),(256,564,1024),(1024,540,1024)]
result["canonical_pair_record"] = canonical["classification"]

inputs = ["exact_small_cases", "finite_spectral_evidence", "scalable_diagnostics",
          "experimental_additions", "cryptographic_experiments", "internal_sources"]
supplement = "\n".join((PAPER / "sections" / f"{name}.tex").read_text() for name in inputs)
normal = lambda x: re.sub(r"\s+", "", x)
current_tables = [normal(x) for x in re.findall(r"\\begin\{tabular\}.*?\\end\{tabular\}", supplement, re.S)]
result["head_table_preservation"] = []
for name in ("hurwitz_obstruction", "conditional_block_sampling", "exact_small_cases",
             "finite_spectral_evidence", "scalable_diagnostics"):
    path = f"papers/transposition_identity_samplers/sections/{name}.tex"
    old = subprocess.check_output(["git", "show", f"HEAD:{path}"], cwd=ROOT, text=True)
    tables = re.findall(r"\\begin\{tabular\}.*?\\end\{tabular\}", old, re.S)
    for i, table in enumerate(tables):
        equal = normal(table) in current_tables
        assert equal, (name, i)
        result["head_table_preservation"].append({"original": name, "index": i,
                                                   "tabular_content_preserved": True})

after = {str(p.relative_to(ROOT)): digest(p) for p in sources}
assert before == after
result["original_raw_sha256_unchanged"] = after
result["all_passed"] = True
(ROLE / "supplement-validation-results.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"all_passed": True, "tiny_programs": len(tiny_checks),
                  "tiny_certificates": sum(x["independently_replayed_certificates"] for x in tiny_checks),
                  "larger_records": len(larger), "head_tables": len(result["head_table_preservation"]),
                  "compiler_count": result["compiler_count"], "agreement": result["agreement_fractions"]}))

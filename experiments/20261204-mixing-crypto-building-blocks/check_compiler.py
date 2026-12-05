"""Exhaustive all-wire checks; no mixing or cryptographic security test."""
import hashlib
import json
import platform
import subprocess
from pathlib import Path


def mct(controls, target, scratch):
    """Positive multi-control NOT, preserving a dirty scratch wire."""
    controls = tuple(controls)
    assert len(set(controls + (target, scratch))) == len(controls) + 2
    if len(controls) <= 2:
        return [(controls, target)]
    split = (len(controls) + 1) // 2
    a, b = controls[:split], controls[split:]
    u = mct(a, scratch, b[0])
    v = mct((scratch,) + b, target, a[0])
    return u + v + u + v


def evaluate(gates, value):
    for controls, target in gates:
        if all((value >> c) & 1 for c in controls):
            value ^= 1 << target
    return value


def compile_oracle(n, workspace, operations, output):
    """Nodes are (op, sources); sources index input/earlier node wires."""
    assert workspace >= len(operations)
    y, flag, scratch = n + workspace, n + workspace + 1, n + workspace + 2
    compute = []
    for i, (op, sources) in enumerate(operations):
        target = n + i
        assert all(w < target for w in sources)
        if op == 'not':
            compute.extend([((), target), ((sources[0],), target)])
        elif op == 'and':
            compute.append((tuple(sorted(set(sources))), target))
        elif op == 'xor':
            compute.extend([((s,), target) for s in sources])
        elif op == 'or':
            a, b = sources
            if a == b:
                compute.append(((a,), target))
            else:
                compute.extend([((a,), target), ((b,), target), ((a, b), target)])
        else:
            raise ValueError(op)
    oracle = compute + [((output,), y)] + list(reversed(compute))
    controlled = []
    for controls, target in oracle:
        controlled.extend(mct((flag,) + controls, target, scratch))
    flip_work = [((), w) for w in range(n, n + workspace)]
    q = flip_work + mct(tuple(range(n, n + workspace)), flag, scratch) + flip_work
    # Listed in execution order; Q and V are involutions and their commutator
    # here toggles y by [workspace=0] f(x), independently of the dirty flag.
    return q + controlled + q + controlled


def main():
    rows = []
    for k in range(9):
        gates = mct(tuple(range(k)), k, k + 1)
        for value in range(1 << (k + 2)):
            active = (value & ((1 << k) - 1)) == (1 << k) - 1
            expected = value ^ ((1 << k) if active else 0)
            assert evaluate(gates, value) == expected, ('mct', k, value)
        rows.append({'test': 'dirty_mct', 'controls': k,
                     'states': 1 << (k + 2), 'gates': len(gates)})
    # Each tuple contains name, nodes, output wire, independent truth function.
    formulas = [
        ('and', [('and', (0, 1))], 2, lambda x: (x & 1) & ((x >> 1) & 1)),
        ('demorgan_and', [('not', (0,)), ('not', (1,)), ('or', (2, 3)),
                          ('not', (4,))], 5, lambda x: (x & 1) & ((x >> 1) & 1)),
        ('xor', [('xor', (0, 1))], 2, lambda x: (x & 1) ^ ((x >> 1) & 1)),
        ('xor_formula', [('or', (0, 1)), ('and', (0, 1)), ('not', (3,)),
                         ('and', (2, 4))], 5, lambda x: (x & 1) ^ ((x >> 1) & 1)),
        ('zero', [('xor', (0, 0))], 2, lambda x: 0),
        ('one', [('xor', (0, 0)), ('not', (2,))], 3, lambda x: 1),
        ('projection', [], 0, lambda x: x & 1),
        ('double_not', [('not', (0,)), ('not', (2,))], 3, lambda x: x & 1),
    ]
    tables = {}
    n, workspace = 2, 4
    total_wires = n + workspace + 3
    for name, nodes, output, truth in formulas:
        gates = compile_oracle(n, workspace, nodes, output)
        table = []
        for value in range(1 << total_wires):
            clean = ((value >> n) & ((1 << workspace) - 1)) == 0
            expected = value ^ ((truth(value) << (n + workspace)) if clean else 0)
            actual = evaluate(gates, value)
            assert actual == expected, (name, value, actual, expected)
            table.append(actual)
        tables[name] = table
        rows.append({'test': 'canonical_oracle', 'formula': name,
                     'states': len(table), 'wires': total_wires, 'gates': len(gates),
                     'gate_count_even': len(gates) % 2 == 0})
    for a, b in [('and', 'demorgan_and'), ('xor', 'xor_formula'),
                 ('projection', 'double_not')]:
        assert tables[a] == tables[b], (a, b)
    # Empty workspace boundary; no hidden clean-initialization assumption.
    gates = compile_oracle(1, 0, [], 0)
    for value in range(16):
        assert evaluate(gates, value) == (value ^ ((value & 1) << 1))
    rows.append({'test': 'zero_workspace', 'states': 16, 'gates': len(gates)})
    a, b, c = ((), 0), ((), 1), ((0,), 1)
    for value in range(4):
        assert evaluate([c, a, c, a, b], value) == value
    rows.append({'test': 'odd_identity_padding', 'states': 4, 'gates': 5})
    path = Path(__file__).resolve()
    result = {
        'status': 'passed',
        'scope': 'Finite all-wire implementation check; not a mixing/security proof',
        'command': 'python3 -B experiments/20261204-mixing-crypto-building-blocks/check_compiler.py',
        'repository_commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
        'python': platform.python_version(), 'dependencies': 'standard library only',
        'seed': 'none: exhaustive deterministic enumeration',
        'script_sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
        'rows': rows, 'total_input_checks': sum(r['states'] for r in rows),
        'equivalent_formula_pairs': 3,
    }
    (path.parent / 'compiler-check-results.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: result[k] for k in ['status', 'total_input_checks', 'equivalent_formula_pairs']}))


if __name__ == '__main__':
    main()

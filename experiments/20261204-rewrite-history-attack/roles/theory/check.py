"""Deterministic algebra checks; no approximation of the heat-bath law."""
import argparse
import collections
import datetime
import fractions
import hashlib
import itertools
import json
import platform
import pathlib
import random
import subprocess
import time


def gates(n):
    return [(t, cs) for t in range(n) for r in range(3)
            for cs in itertools.combinations([x for x in range(n) if x != t], r)]


def act(g, x):
    t, cs = g
    return x ^ ((1 << t) if all((x >> c) & 1 for c in cs) else 0)


def evaluate(word, x):
    for g in reversed(word):
        x = act(g, x)
    return x


def perm(word, n):
    return tuple(evaluate(word, x) for x in range(1 << n))


def commute(a, b):
    return a[0] == b[0] or (a[0] not in b[1] and b[0] not in a[1])


def cancellable(word):
    for i, a in enumerate(word):
        for j in range(i + 1, len(word)):
            if word[j] == a:
                return i, j
            if not commute(a, word[j]):
                break
    return None


def trace_reduce(word):
    word = list(word)
    while word:
        pair = cancellable(word)
        if pair is None:
            return False
        i, j = pair
        del word[j]
        del word[i]
    return True


def extract(word):
    """Fixed-length route to adjacent pairs, or None if greedy trace fails."""
    word = list(word)
    history = []
    offset = 0
    while offset < len(word):
        pair = cancellable(word[offset:])
        if pair is None:
            return None
        i, j = (offset + x for x in pair)
        while j > i + 1:
            assert commute(word[j-1], word[j])
            block = [word[j], word[j-1]]
            history.append((j-1, block))
            word[j-1:j+1] = block
            j -= 1
        while i > offset:
            block = [word[i], word[i+1], word[i-1]]
            history.append((i-1, block))
            word[i-1:i+2] = block
            i -= 1
        offset += 2
    return word, history


def route(word):
    out = extract(word)
    if out is None:
        return None
    pairs, history = out
    if not pairs:
        return [], []
    common = pairs[0]
    for pos in range(0, len(pairs), 2):
        if pairs[pos] != common:
            history.append((pos, [common, common]))
    palindrome = [common] * len(pairs)
    return palindrome, history


def free_reduce(word):
    stack = []
    for a in word:
        if stack and stack[-1] == a:
            stack.pop()
        else:
            stack.append(a)
    return not stack


def free_repair(word):
    m = len(word)
    assert m % 2 == 0
    dp = [[0] * (m+1) for _ in range(m+1)]
    choices = {}
    for length in range(2, m+1, 2):
        for i in range(m-length+1):
            j = i + length
            options = [(int(word[i] != word[k]) + dp[i+1][k] + dp[k+1][j], k)
                       for k in range(i+1, j, 2)]
            dp[i][j], choices[i,j] = min(options)
    repaired = list(word)
    todo = [(0,m)]
    while todo:
        i,j = todo.pop()
        if i == j:
            continue
        k = choices[i,j]
        repaired[k] = repaired[i]
        todo.extend(((i+1,k),(k+1,j)))
    return dp[0][m], repaired


def check_history(word, palindrome, history, n):
    word = list(word)
    for pos, block in history:
        assert len(block) in (2, 3)
        old = word[pos:pos+len(block)]
        assert perm(old, n) == perm(block, n)
        word[pos:pos+len(block)] = block
    assert word == palindrome == list(reversed(palindrome))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    start = time.time()
    with open(args.output, 'w') as stream:
        def emit(row):
            row['utc'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
            stream.write(json.dumps(row, sort_keys=True) + '\n')
            stream.flush()
            print(json.dumps({k: v for k, v in row.items() if k != 'examples'}), flush=True)
        emit({'kind': 'manifest', 'python': platform.python_version(),
              'script_sha256': hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),
              'head': subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
              'command': 'python3 -B experiments/20261204-rewrite-history-attack/roles/theory/check.py --output experiments/20261204-rewrite-history-attack/roles/theory/results.jsonl',
              'random_seed': 20261204})
        for n in range(2, 7):
            alphabet = gates(n)
            count = 0
            for a in alphabet:
                for b in alphabet:
                    exact = all(act(a, act(b, x)) == act(b, act(a, x))
                                for x in range(1 << n))
                    assert exact == commute(a, b)
                    count += not exact
            d = len(alphabet)
            D = d // n
            p = fractions.Fraction(n-1, D)
            formula = fractions.Fraction(n-1, n)*(2*p-p*p)
            assert fractions.Fraction(count, d*d) == formula
            emit({'kind': 'commutation', 'n': n, 'alphabet': d,
                  'pairs': d*d, 'noncommuting': count, 'probability': str(formula)})
        a = (1, (0,))
        b = (0, (1,))
        seed = [a,b,a,a,b,a]
        changed = [b,a,b,a,b,a]
        assert perm(seed, 2) == perm(changed, 2) == tuple(range(4))
        assert perm([a,b,a], 2) == perm([b,a,b], 2)
        assert not trace_reduce(changed)
        assert trace_reduce(seed)
        emit({'kind': 'trace_obstruction', 'seed': seed, 'changed': changed,
              'legal_steps': 1, 'trace_recovery': False})
        rng = random.Random(20261204)
        tested = 0
        for n in (2, 3, 4):
            alphabet = gates(n)
            for h in range(9):
                for repeat in range(40):
                    first = [rng.choice(alphabet) for _ in range(h)]
                    word = first + list(reversed(first))
                    for _ in range(100):
                        if len(word) >= 2:
                            pos = rng.randrange(len(word)-1)
                            if commute(word[pos], word[pos+1]):
                                word[pos:pos+2] = word[pos:pos+2][::-1]
                    answer = route(word)
                    assert answer is not None
                    palindrome, history = answer
                    check_history(word, palindrome, history, n)
                    assert len(history) <= h*h
                    tested += 1
        emit({'kind': 'route_checks', 'cases': tested, 'max_h': 8,
              'bound': 'h^2',
              'models': [2,3,4], 'generator': 'palindrome plus commuting swaps, not exact K'})
        total_dp = 0
        for m in range(0, 11, 2):
            words = list(itertools.product((a,b), repeat=m))
            targets = [w for w in words if free_reduce(w)]
            for word in words:
                cost, repaired = free_repair(word)
                exact = min(sum(x != y for x,y in zip(word, target)) for target in targets)
                assert cost == exact == sum(x != y for x,y in zip(word,repaired))
                assert free_reduce(repaired)
                pal, history = route(repaired)
                assert len(history) <= (m//2)**2
                check_history(repaired, pal, history, 2)
                total_dp += 1
            emit({'kind': 'dp_exact_check', 'm': m, 'input_words': len(words),
                  'target_words': len(targets), 'alphabet': 'opposing CNOT gates',
                  'claims': 'exact nearest free identity; full local certificate'})
        for n, r in ((2,2),(2,3),(2,4),(3,2),(3,3),(3,4),(4,2),(4,3)):
            alphabet = gates(n)
            fibers = collections.defaultdict(list)
            for word in itertools.product(alphabet, repeat=r):
                fibers[perm(word, n)].append(word)
            failed_probability = fractions.Fraction(0)
            tested_pairs = failed_pairs = failed_blocks = 0
            max_fiber = max(map(len, fibers.values()))
            examples = []
            for words in fibers.values():
                for word in words:
                    fails = 0
                    for alt in words:
                        tested_pairs += 1
                        if not trace_reduce(word + tuple(reversed(alt))):
                            fails += 1
                            if len(examples) < 3:
                                examples.append([word, alt])
                    failed_pairs += fails
                    failed_blocks += bool(fails)
                    failed_probability += fractions.Fraction(fails, len(words))
            failed_probability /= len(alphabet)**r
            emit({'kind': 'fiber_trace_check', 'n': n, 'r': r,
                  'word_count': len(alphabet)**r, 'fiber_count': len(fibers),
                  'max_fiber': max_fiber, 'tested_ordered_pairs': tested_pairs,
                  'failed_pairs': failed_pairs, 'blocks_with_failure': failed_blocks,
                  'failure_probability_iid_block_then_exact_fiber': str(failed_probability),
                  'examples': examples})
        emit({'kind': 'completion', 'elapsed_seconds': time.time()-start})


if __name__ == '__main__':
    main()

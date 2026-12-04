"""Exhaustive finite check of the self-contained trace confluence proof."""
import datetime
import functools
import hashlib
import itertools
import json
import pathlib
import platform
import subprocess
import time

from check import commute, gates, trace_reduce


alphabet = gates(2)
commuting = [[commute(a,b) for b in alphabet] for a in alphabet]


def canonical_trace(word):
    word = list(word)
    answer = []
    while word:
        eligible = [(a,i) for i,a in enumerate(word)
                    if all(commuting[a][b] for b in word[:i])]
        a,i = min(eligible)
        answer.append(a)
        word.pop(i)
    return tuple(answer)


@functools.lru_cache(maxsize=None)
def all_terminal_traces(word):
    branches = []
    for i,a in enumerate(word):
        for j in range(i+1,len(word)):
            if not commuting[a][word[j]]:
                break
            if word[j] == a:
                branches.append(word[:i] + word[i+1:j] + word[j+1:])
    if not branches:
        return frozenset([canonical_trace(word)])
    terminals = set()
    for branch in branches:
        terminals.update(all_terminal_traces(branch))
    return frozenset(terminals)


start = time.time()
rows = []
for m in range(9):
    identities = 0
    for word in itertools.product(range(len(alphabet)),repeat=m):
        terminal = all_terminal_traces(word)
        assert len(terminal) == 1, (word,terminal)
        is_identity = terminal == frozenset([()])
        assert trace_reduce([alphabet[i] for i in word]) == is_identity
        identities += is_identity
    rows.append({'m':m,'word_count':len(alphabet)**m,'trace_identities':identities})
out = {
    'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'python':platform.python_version(),
    'head':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
    'script_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest(),
    'command':'python3 -B experiments/20261204-rewrite-history-attack/roles/theory/confluence.py',
    'alphabet':alphabet,'deterministic':True,'rows':rows,
    'elapsed_seconds':time.time()-start,
    'claim':'All cancellation orders reach same reduced trace; greedy agrees; n=2,m<=8 only'
}
pathlib.Path(__file__).with_name('confluence-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))

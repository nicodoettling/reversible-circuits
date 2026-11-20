"""Membership in T (Statement C5(ii)): three independent decision procedures.

T = words over T_N reducible to the empty word by the moves
   (del)  delete two adjacent equal letters  ... t t ...  ->  ... ...
   (com)  swap two adjacent letters s t that are disjoint transpositions.
Two letters "commute" here iff they are equal or disjoint (as transpositions
they then commute in S_N; only disjoint distinct pairs need a move).

T_BFS (literal definition).  Breadth-first search over every word reachable
from w by (del) and (com); w in T iff the empty word is reached.  The set of
reachable words is finite (moves never lengthen a word), so this is a
complete decision procedure by definition.  Exponential; small m only.

T_MATCH (crossing-matching criterion).  w in T iff there is a perfect
matching of the positions such that matched positions carry equal letters and
any two crossing pairs (i < k < j < l with {i,j}, {k,l} matched) carry
commuting letters.  Proof sketch (both directions, elementary):
  => Follow a reduction; each (del) removes two letters, which defines the
     matching.  If {i,j} is removed while k (i<k<j) is still present and k's
     partner l lies outside [i,j], then at the moment of deletion i and j are
     adjacent, so k changed its relative order with i or j; relative order of
     two letters changes only by a (com) swap of exactly those two letters,
     so letter(k) commutes with letter(i).
  <= Delete pairs in order of increasing j-i.  When {i,j} is processed every
     pair nested inside it is gone, so each letter still between i and j
     belongs to a pair crossing {i,j} and commutes with letter(i); move
     letter(j) left past them by (com) and apply (del).  Deleting letters never
     creates new crossings.
  The search scans positions left to right, either opening a position or
  closing it against an open position with the same letter, provided every
  position still open strictly between them carries a commuting letter.
  Crossings with already-closed pairs were checked when those pairs closed.

T_GREEDY (right-angled Coxeter reduction).  Maintain a stack u (a reduced
word).  To append s: scan u from the end; if an occurrence of s is reached
through letters that all commute with s (disjoint from s), delete that
occurrence; if a non-commuting letter is met first, or u is exhausted, push s.
w in T iff the stack ends empty.  Correctness is the deletion/descent
property of right-angled Coxeter groups (the group <T_N | t^2, (st)^2 for
disjoint s,t>); it is *validated* here against T_BFS and T_MATCH rather than
assumed.  This is the procedure used inside the pattern enumerator.
"""

from collections import deque


def commute(s, t):
    """s, t: transpositions as sorted pairs (a, b)."""
    if s == t:
        return True
    return s[0] != t[0] and s[0] != t[1] and s[1] != t[0] and s[1] != t[1]


def t_bfs(word):
    start = tuple(word)
    if len(start) % 2:
        return False
    seen = {start}
    dq = deque([start])
    while dq:
        w = dq.popleft()
        if not w:
            return True
        L = len(w)
        for i in range(L - 1):
            x, y = w[i], w[i + 1]
            if x == y:
                nw = w[:i] + w[i + 2:]
                if nw not in seen:
                    seen.add(nw)
                    dq.append(nw)
            elif commute(x, y):
                nw = w[:i] + (y, x) + w[i + 2:]
                if nw not in seen:
                    seen.add(nw)
                    dq.append(nw)
    return False


def t_match(word):
    w = list(word)
    m = len(w)
    if m % 2:
        return False
    # quick necessary condition: every letter has even multiplicity
    mult = {}
    for x in w:
        mult[x] = mult.get(x, 0) + 1
    if any(c % 2 for c in mult.values()):
        return False
    open_pos = []  # stack-like list of currently open positions (increasing)

    def rec(i):
        if i == m:
            return not open_pos
        s = w[i]
        # remaining positions must be able to close all open ones
        if len(open_pos) > m - i:
            return False
        # option 1: close with an open position p of the same letter
        for idx in range(len(open_pos) - 1, -1, -1):
            p = open_pos[idx]
            if w[p] != s:
                continue
            ok = True
            for q in open_pos[idx + 1:]:
                if not commute(w[q], s):
                    ok = False
                    break
            if ok:
                del open_pos[idx]
                if rec(i + 1):
                    open_pos.insert(idx, p)
                    return True
                open_pos.insert(idx, p)
        # option 2: open
        open_pos.append(i)
        r = rec(i + 1)
        open_pos.pop()
        return r

    return rec(0)


def t_greedy(word):
    stack = []
    for s in word:
        hit = -1
        for i in range(len(stack) - 1, -1, -1):
            x = stack[i]
            if x == s:
                hit = i
                break
            if not commute(x, s):
                break
        if hit >= 0:
            del stack[hit]
        else:
            stack.append(s)
    return not stack

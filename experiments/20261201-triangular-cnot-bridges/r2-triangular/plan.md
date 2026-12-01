# R2 triangular extension and conditional switches

Frozen model & scope (T0, 2026-12-01 UTC). For n≥2 the alphabet contains each
g_i=I+E_{i,i+1}, 1≤i<n, exactly once. Products accumulate by right
multiplication, acting rightmost first on column vectors. The target U(n,L)
is counting-uniform on length-L literal words with endpoint I. Only even L
is feasible. n=1 admits only the empty word. The desired bound is polynomial
bit time in n,L,log₂(1/epsilon), exact length and identity for all fair tapes,
and TV at most epsilon. The campaign concerns statistical sampling. There
is no cryptographic assumption or Markov-chain convergence claim for words.

## Claims and obligations

- EX1. Given the literal base after deleting the final generator, derive its
  precise extension count and uniform decoder. Test every base and every
  extension rank in complete finite cases. Check induced base probabilities.
- EX2. Challenge the assumption that the base endpoint, gate totals and
  witnessed gap rank determine extension count. Give an explicit syndrome
  state-space cost for the named recursion.
- SW1. Seek an explicit polynomial long-length regime using disjoint fair
  first-superdiagonal symbol switches and adjacent-pair orientation switches.
  Derive the exact skeleton law and row effects. Bound row span probabilities
  with independently exposed windows, then condition on the complete good
  skeleton and count fair switch tapes. Any statistical approximation must
  remain valid after conditioning on the endpoint.
- SW2. Check strict fair-bit implementation and controls n=1,2,3, m=0,2,
  all small infeasible lengths, failures of rank and of span assumptions.
  The coordinator owns canonical long-regime code. This role owns a direct
  implementation of EX1 and independent finite verification of SW1.

## Planned computation

Pure Python standard library. Exact bit-column prefix products, gap insertion
DP and independent direct bit action on every binary basis vector. Enumerate
n=2,3,4 and small even/odd L, plus bounded n=5. Cache only tiny integer
completion tables. Use no enumeration above the agreed cap. Record complete
marginals and every tiny-fiber rank result, raw structured metadata, source
hashes, fixed seeds when randomness is used. Draw no asymptotic inference
from finite success. Every execution, including imports, waits for a shared
reservation and uses the sealed bounded helper. This role writes in this
directory only, uses temporary files plus rename, and never commits.

Possible failure modes include wrong multiplication direction, projection
bias, nonuniform gap compositions, accounting only for ranks, exponential
syndrome fronts, switch correlations, parity conditioning and false
conditional independence. If a method fails, preserve the counterexample,
switch approaches and report the exact unresolved step.

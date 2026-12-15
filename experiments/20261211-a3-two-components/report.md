# Spin does not classify the full three-wire heat-bath components

Date: 2026-12-11. **Verdict: obstruction-progress; revise-local-chain.**
The two-component conjecture and any uniform constant component bound are
refuted for every fixed window size b. The proof is internally audited;
external or formal certification is not claimed.

For n>6b, let L=b+1 and let M_b be the fixed template length in proof.md.
At every positive multiple m of M_b, the positive canonical Spin sector
contains at least binom(n,2b+2)+1 communicating components. Each of the
binomially many explicit rigid components has exactly 2^(m-1) words. At
common lengths above the prior O(n^2) negative-witness threshold, a negative
component supplies one more. The obstruction can be placed at m=O_b(n^2)
or m=Theta_b(N) by repeating the identity word, where N=2^n.

The new invariant is the ordered support sequence for a particular family
of circuits. A three-wire gate swapping 000 and 111 has every output
depending on every input. Along a path of k such fully dependent gates,
some outputs depend on the maximum possible 2k+1 input wires. This forces
every equal-length factorization into arbitrary A_3 gates to use the same
ordered supports. Its only freedom is an I/NOT gauge between neighbors.
The gates remain fully dependent after these changes, so the invariant
survives all future updates, not just the first one.

A support cycle longer than b ensures every allowed window is such a path.
Repeating its gate product to its finite order and squaring gives a positive
identity word. No state in its component contains an idle. Relabeling the
active wires gives distinct positive components. This explains why the
previous no-isolated-states result did not imply sector connectivity.

**Concrete example:** n=13,b=2,m=288 has at least 1718 components: 1716
rigid positive components, the all-idle positive component, and a negative
component from the earlier 224-gate witness padded with 64 idles. The rigid
components individually have 2^287 states.

Full mathematical proof: [proof.md](proof.md).
Claim statuses: [claim_ledger.md](claim_ledger.md).

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Full fixed-b A_3 heat bath | Global uniform fixed-length identity words | Yes | Not the relevant classification; rigid supports and Spin constrain components | Complete finite fibers and component; general proof | reject bounded component classification |
| Same bath restricted to positive Spin | Uniform positive-Spin identity words | Yes | At least binomially many components remain | Positive rigid words versus all idles | reject irreducibility |
| Bath on one constructed rigid component | Uniform on its explicit NOT-gauge orbit | Yes | One actual component by definition and proof | Exactly 2^(m-1) words | keep as a classified component, not a sector sampler |

## Verification

Commit: 4e17869e6d1be3dcad2eec4a6f9e53e19f75491b.
Python 3.12.3, standard library only. Exact deterministic calculations;
random seed, burn-in and trajectory length are not applicable. Command:

```sh
python3 -B experiments/20261211-a3-two-components/check.py
```

All assertions passed. Raw output and script hash: [results.json](results.json).

- The eight-entry local truth table is bijective, involutory, and has all
  nine essential dependencies.
- All output dependency sets along paths of lengths 1,...,5 agree with
  the sets used in the proof.
- Every relevant five-wire pair endpoint was factored over the complete
  alphabet. Eight endpoints required 3,225,600 local descriptions including
  duplicates; each has exactly two distinct factorizations.
- A six-wire pair fiber checked 806,400 descriptions, including a spectator
  absent from the endpoint. Exactly the two predicted factorizations remain.
- The full five-wire, length-12 pair component of (AB)^6 was enumerated
  using the complete pair fibers. All 2048 states compute identity, retain
  the prescribed supports, and exclude the all-idle word. This is a full
  component check for that finite case, not a heuristic trajectory.
- Exact cyclic template orders for L=3,...,7 are 12, 210, 120, 60060,
  65520. Corresponding positive identity lengths are 72, 1680, 1200,
  720720, 917280. No growth law is inferred from these numbers.

The general result comes from dependency saturation and cancellation, not
from finite extrapolation. For growing b=c log n, the same construction
exists but its order has not been bounded to give m=poly(N) uniformly.
That parameter-restricted question remains unresolved here.

Three analytic workers audited the critical argument. Tools were unavailable
to them, so the coordinator transcribed their final reports; no independently
executed worker tests or halfway checkpoint files are claimed. The
coordinator reconstructed the proof and performed the finite checks. The
initial presentation and slack routes yielded no fixed-length normalization
theorem and do not override the explicit obstruction.

The earlier Spin proof and finite results are fingerprinted in proof.md.
No new literature theorem is needed for path rigidity. The accepted map
baselines and previous experiment files were preserved; integration of this
new result remains pending.

## Changed-file manifest

All nine files are new under experiments/20261211-a3-two-components/:

- plan.md
- check.py
- results.json
- proof.md
- claim_ledger.md
- report.md
- roles/obstruction/report.md
- roles/algebra/report.md
- roles/length/report.md

The six preceding untracked experiment directories were preserved. No
tracked file, manuscript, HANDOFF, map, or skill file changed; no catalogue
fingerprint or baseline was refreshed.

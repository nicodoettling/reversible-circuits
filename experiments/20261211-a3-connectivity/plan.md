# Fixed-length connectivity over the full three-wire alphabet

Date: 2026-12-11. User-authorized proof attempt, following the definition of
A_3(n) in ../20261211-connected-reversible-libraries/proof.md.

## Target and convention

A_3(n) consists of all distinct global permutations supported on at most
three wires, including one identity symbol I. The target is uniform on
ordered length-m words whose product is identity, with rightmost-first
composition and no initialized auxiliary wires. A half-lazy heat bath
chooses k uniformly from 2,...,min(b,m), a nonwrapping contiguous window
uniformly, and a uniform equal-length replacement with exactly the same
permutation. The objective is a constant b, independent of n and m, that
makes every identity fiber connected. Cases m=0,1 are singleton fibers.

## Proof obligations and falsification

1. Constructively create an idle without increasing length, or identify
   an invariant of every permitted move.
2. Audit a candidate canonical Spin invariant using compatible unique
   splittings over proper-wire alternating subgroups. The previous note
   did not prove this compatibility. Do not rely on arbitrary lift choices.
3. If invariant, give two equal-length identity words with different signs
   at length polynomial in N=2^n. Use an explicit borrowed-wire recursion
   for a double transposition, not an unspecified synthesis diameter.
4. Check the recursion on all inputs for small n and a parameter satisfying
   the claimed window threshold. Check elementary Clifford identities
   independently in a small exact algebra. These finite checks validate
   constructions, not asymptotic connectivity claims.

Expected failure modes: incompatible local sections; a hidden initialized
ancilla; a synthesis with superpolynomial-in-N length; confusing at least
two sectors with exactly two connected components; confusing actual wire
support of a gate with arbitrary redundant wire labels.

## Roles and evidence

Constructive algebra, obstruction, and synthesis/dense-route analytic
workers independently inspect the argument. Each owns only its role
directory. If their tools are unavailable, the coordinator transcribes
the supplied reports and explicitly records that limitation.

The coordinator writes proof.md, claim_ledger.md, a deterministic check.py,
results.json, and report.md. No sampler implementation is changed. Prior
experiments remain untouched. Map integration is a separate pending review;
no catalogue fingerprints or baselines are silently refreshed.

Starting commit: 4e17869e6d1be3dcad2eec4a6f9e53e19f75491b.
Baseline status: five untracked experiment directories, no tracked edits.
Python: standard library only; seed not applicable to exhaustive checks.

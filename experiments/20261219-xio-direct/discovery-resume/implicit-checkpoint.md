# Coupled scalar discovery checkpoint

21 December 2026 at 146675c with the experiment delta.
[Q150 audit](q150-audit.md) complete. New direction: learn
equations of the **graph**, not a list of predictions for
P(x). In one orientation a scalar equation can use the full
x, nonlinear functions of a long proposed prefix of y, and
be affine only in the missing block of y. Reverse the roles
for the other orientation. The equations need not give a
cheap map from x alone to the missing bits. This is a
different interface than [the scalar span](branch-layer.md).

Promising pieces:

1. Learn the entire space of satisfied equations on the N
   pairs by binary elimination; choose O(n) equations by
   separation of false pairs, even if the learned space
   has many dimensions.
2. Omit a linear number of bits from each endpoint so that
   no projected pair has more than two records. This can
   always be done by counting ordered triples. Put each
   omitted block on the side of its chart **not supplied**
   in the relevant half of the sweep. The small projected
   multiplicity should save the simultaneous tie estimate.
3. Enumerate completions of the remaining joint address
   and solve one missing block by linear equations. The
   coefficient probes have to be on injections including
   when that proposed address is false. A single sparse
   correction applies to erroneous pairs outside the loop.

The hidden short spelling gives witnesses in the two
directions but they are not public dictionary entries.
Need a table-only search and a precise remaining obligation.

## Closeout

* [Implicit pairs](implicit-pairs.md) proves the chart,
  binary equation discovery and synthesis statements.
  [Latent pairs](latent-pairs.md) learns a chain of unnamed
  quadratic signals shared with a public space of edge
  tables. Its kernel checks preserve the equations even on
  surviving false addresses. Neither uses a path-frequency
  lower bound.
* [Parity clients](parity-clients.md) removes the sparse
  false-pair requirement by changing the target to a
  collection of raw parities. It gives simultaneous
  cancellation across both directions, including all
  sorting queries. The constructed translated family is
  structural, not a way to publish the hidden word.
* [Orbit repair](orbit-repair.md) sums whole sets of
  partial matches. It learns two compressed views per leaf
  and their combination despite unlocated errors. A
  polynomial-in-N search over partial assignments learns
  the decision tree too. **First gap:** no proof that an
  affordable such representation of every raw client can
  be found for all short endpoints. Unrestricted B open.
* Independent audits: [Q150](q150-audit.md), [Q151 static
  only](q151-static.md), [Q152 chain](q152-chain.md).

## Finite algebra checks

146675c with the experiment delta, standard Python 3.14.4,
deterministic, no seed. From the repository root:

    python3 -B experiments/20261219-xio-direct/discovery-resume/check_implicit_pairs.py

[Script](check_implicit_pairs.py), [raw JSON](implicit-results.json).
The six-wire test uses m=4,b=2,l=1 and a controlled swap.
It checks the two projections of a dense relation, constant,
linear and quadratic name tests, tag and deletion, 16 later
doubleton records, the all-one kernel and omitted-direction
shifts. The 8192 calls cover both probe injections and all
completions at all four steps. The ten-wire test uses m=8,
b=2, l=1 and two-dimensional translations on each side.
All 15 shifted graphs are disjoint from each other and the
true graph; their sum agrees at every step and both ends
for the degree-one raw name tests. The register check
tests both commutators on 24 permutations and 16 output
sets, including zero and all. On the four-vertex graph
with a parallel pair, all 32 binary labelings pass the
length and rounding bounds; rows in the JSON are
[optimum, best enumerated rounding, number of cases].
Orders here are enumerated, not derandomized. These are
finite identity checks using toy parameters, not checks
of asymptotic savings or universal discovery.

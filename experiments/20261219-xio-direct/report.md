# Current checkpoint: direct pairing-free comparison B

**Unresolved.** No general sampler is claimed. [Plan and provenance](plan.md).
The prior conditional proof depends on excluded assumptions.

| Claim | Status | Input | Evidence | Review | Action |
| --- | --- | --- | --- | --- | --- |
| Q1: smudge, then choose a canonical representative | proved at author scope | public table and simultaneous small lift | [proof](quotient.md) section 1 | exact finite checks only | keep |
| Q1 applied to the old scalar publication | conditional | ordinary decision comparisons plus the unproved representation condition | [section 2](quotient.md) | no independent review | need different buffer or representation |
| Outer error fits a public row-specific code | proved at author scope | P11 arithmetic | [section 3](quotient.md) | not independently reviewed | does not include inner or buffer errors |
| Q2: deterministic compiler for graphs defined by bounded-arity tests on affine forms | proved at author scope, restricted | P7 routing and a new parallel batch argument | [proof](local-graphs.md) | partial finite checks only | keep; no internal witness variables yet |
| Q3: different bounded-arity systems on exponentially many mixed affine slices | proved at author scope, restricted | Q2 and simultaneous rank guarantee | [proof](sliced-graphs.md) | exact small rank checks only | keep; arbitrary short NCT inputs not covered |
| Q4: binary linear reconstruction from dense summands with extra parity witnesses | proved at author scope, restricted | Q2, Q3, P7 parity queries | [proof](parity-atlas.md) | small flats and filters only | keep; still requires a suitable dictionary |
| Q5: all quadratic permutations in either direction, more generally parity images of quadratic charts | proved at author scope, restricted | P7 parity queries and determinant recurrence | [proof](quadratic-images.md) | exact small coefficients and parity queries | keep; not a reduction from arbitrary short words |
| Q6: automatic discovery of hidden quadratic chart for bounded equation space and derivative exceptions | proved at author scope, restricted | Q5 | [proof](hidden-charts.md) | three graphs and small field identities | keep; a family has growing degree in both directions |
| Q7: weak prediction of coded parities to exact five-state scalar publication | conditional, author reduction | private predictor with a constant exponent saving and bias as in (7.1) | [proof](weak-prediction.md) | small algebra checks only | open: construct the predictor and audit the reduction |

The conceptual saving is removal of the earlier short kernel spanning
requirement. Every entry of a noise row being small does not suffice in
place of a simultaneous lift. At modulus 16 the two columns (1,1) and
(1,4) can each produce their desired values 1 and -1 with unit cost, but
a common vector must be (7,-6) modulo 16, of minimum one-norm 13. A
previous candidate example with second column (1,5) and target -3 did
not separate the two costs; it was discarded.

## Tests

From the repository root at 1172f728be6dc00b0588a6f7540a22a2a9962d60
plus the uncommitted experiment, Python 3.14.4, standard library:

```sh
python3 experiments/20261219-xio-direct/check_quotient.py
```

[Raw results](results.json). No random draws. Exhaustive in the stated
shapes: 512 matrices, 12,800 coefficient inputs, and 27 simultaneous
shifts for the singular example. Every reading was preserved and equal
readings had identical representatives. The 27 exact joint variation
distances satisfied the bound. The parameters q=2 test just the
arithmetic. No security conclusion, full circuit sampler, changed gate
logic or uniform-bridge claim follows from these checks.

Same environment, no random draws:

```sh
python3 experiments/20261219-xio-direct/check_local_graphs.py
```

[Q2 raw results](local-graphs-results.json). The prefix progress bound
held on 387 small item families / parameter choices (89,967 orders or
prefixes). Compared valid lists to brute force on 8,256 affine fibers
over small graphs, with thresholds 1,2,3 to exercise both branches.
The four independent disallow-11 tests with one extra bit give 162
outputs. The initial expectation that a Toffoli needs arity three
was incorrect; two affine forms per test suffice. The three-control
toggle on four variables has 18 points in the arity-two closure versus
16 graph points. This test is of a relation; use a borrowed fifth wire
to realize it as a positive NCT permutation. The checks use direct
enumeration for small linear algebra and valid codes, not a compiled
parallel circuit or the downstream in-place routing.

Same environment, no random draws:

```sh
python3 experiments/20261219-xio-direct/check_slices.py
```

[Q3 raw results](sliced-graphs-results.json). Compared 28,113 conditional
probabilities with exhaustive basis counts for all dimensions 0 through
3, all independent ordered prefixes, all row masks and all target
subspaces. All matched. This checks only section 2's probability formula.

Same environment, no random draws:

```sh
python3 experiments/20261219-xio-direct/check_parity.py
```

[Q4 raw results](parity-atlas-results.json). Checked 20765 vanishing
monomial sums on affine flats in dimension 0 through 5, with examples
of odd sums at the equality boundary. Recovered four toggle graphs by
elimination and compared 4,096 filtered parity queries to their graph
definitions, including an extra system with paired witnesses. No
cryptographic experiments or end-to-end NCT construction are involved.

Same environment, no random draws:

```sh
python3 experiments/20261219-xio-direct/check_quadratic.py
```

[Q5 raw results](quadratic-results.json). The variable coefficient
routine matched 18,621 direct sums, including all unordered pairs with
replacement of squarefree-represented quadratic-or-lower forms in three
variables. Larger dimensions use the displayed deterministic lists
in the script. All 1,440 filter, address and cut-point combinations on
four chart projections matched direct sums. Numerical exponent checks
are secondary to the analytic estimates. The script uses ordinary
elimination for small determinants, not the parallel implementation,
and does not test the physical routing.

Same environment, no random draws:

```sh
python3 experiments/20261219-xio-direct/check_hidden.py
```

[Q6 raw results](hidden-results.json). The existence proof's tuple
recovered the vertical subspace after mixing the ambient coordinates
on the 5-bit and 7-bit cube graphs and a product of two 3-bit graphs
(a boundary check below the example's r bound). This uses the known
subspace to pick one successful tuple for testing, not a benchmark of
the exhaustive discovery algorithm. The paired-scaling and register
identities held for 31,744 and 1,024 cases respectively over the
5-bit field. Checks use direct finite field arithmetic, not NCT words.

Same environment, no random draws:

```sh
python3 experiments/20261219-xio-direct/check_weak.py
```

[Q7 raw results](weak-results.json). The finite checks include 65,536
block sets and 3,481 program pairs. They check algebraic steps only,
not the full reduction or the existence of a private predictor.

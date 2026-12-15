# Obstruction role: dependency saturation and many components

Status: coordinator transcription of the worker's analytic final reports.
The worker had no functioning tools and wrote no files or halfway checkpoint.
This is correlated internal review, not external or formal certification.

**Verdict: refute exactly two components and any uniform constant bound for
every fixed window size.**

The role supplied the path-rigidity argument. Let E_i={u_(i-1),v_i,u_i},
with distinct displayed wires except adjacent endpoints. Fully dependent
three-wire gates make the root outputs depend on all 2k+1 path wires and
the two newly exposed outputs at position i depend on the entire suffix.
Saturation of the 2r+1 backward-cone bound forces every alternative
equal-length factorization to have the original ordered supports. Support
intersection and cancellation then force only I/NOT gauges between gates.

The role originally proposed

    (a,b,c) -> (a+c+ab,b+c+ab,c+ab)

as a fully dependent reversible gate. It also checked the coordinator's
simpler choice swapping 000 and 111. The latter is the gate used in the
final proof and exact computations. Both satisfy the same rigidity lemma.

For a support cycle of length L=b+1, every allowed window is a proper path.
Raising its permutation to its finite order and squaring gives a positive
identity word. Every subsequent move preserves the support of every slot
and full dependence. Different 2L-wire subsets give distinct components.
For fixed b, the template order and period are constants in ambient n;
repetition gives polynomial-length counterexamples. This does not supply
a polynomial-in-N period for arbitrary b=c log n.

On final audit the role confirmed the exact component characterization:
each of the m-1 internal cuts has an independent NOT gauge. All local moves
remain in this orbit, pair moves generate it, and cancellation from the
left endpoint proves its action free. Therefore the component has exactly
2^(m-1) words and a k-window fiber has 2^(k-1) words.

The concrete n=13,b=2,m=288 lower bound of 1718 components was audited
conditionally on the coordinator's recorded order-12 calculation and the
prior 224-gate negative witness. The coordinator verified both artifacts.

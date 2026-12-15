# Connected local rewriting with compact reversible gates

Date: 2026-12-11. Starting commit:
4e17869e6d1be3dcad2eec4a6f9e53e19f75491b.

Initial user question: find a reversible gate library comparable in size to
ordinary Toffoli, with a connected fixed-length heat-bath/rewrite graph or
only a constant number of components. Earlier constraints retained:
contiguous windows, O(1) or O(log n) changed elementary gate slots, no
increase of circuit length, N=2^n and lengths/runtime polynomial in N allowed.

Clarification received during work: the eventual computational model must
generate S_(2^n) or A_(2^n). Restricted reversible examples are benchmarks,
not an answer satisfying that requirement. Interpret comparable gate size as
at most three participating wires and, for new gate types, constant NCT
implementation cost. Distinguish literal enlarged-library slots from physical
NCT gate counts; no uniform-law transfer is implied.

Targets under consideration:

1. Coxeter generators NOT_1 and adjacent SWAPs, with windows through four;
   prove fixed-length connectivity via nonincreasing word reduction and
   square transport. Nonuniversal benchmark only.
2. Common-control Fredkin gates swapping arbitrary data-wire pairs;
   identify exactly with transposition bridges on S_(n-1). Nonlinear,
   interacting three-wire benchmark, but nonuniversal.
3. Universal candidate: the set of all distinct n-bit permutations supported
   on at most three wires, including one identity symbol. Target is global
   uniform fixed-length literal identity words. Half-lazy exact same-product
   contiguous block heat bath with lengths 2..min(b,m). Establish the
   generation statement, remove the old singleton-fiber obstruction, and
   identify the first missing no-growth connectivity obligation.

All products act rightmost first. No initialized ancillary wires are added.
Do not infer connectivity from universality, completeness of rules allowing
insertions, a nontrivial first move, or a connected finite example. No
polynomial mixing theorem follows from a normalization path alone.

Roles: coxeter (bounded no-growth positive criterion), universal (full
generation target and obstruction audit), nonlinear (Fredkin and enriched
local moves). Workers own their role directories only. Coordinator integrates
proofs and reruns the smallest decisive exact checks. Record tool limitations.

Planned deterministic check: independently evaluate a new three-wire
same-product pair move escaping the previously frozen Toffoli path; verify
the Fredkin three-NCT decomposition; enumerate the 3-bit NCT-generated group
to bound the constant synthesis cost of all three-bit gates. Record scripts,
raw outputs, Python version, commit and hashes. No random inference or broad
asymptotic conclusion from these checks.

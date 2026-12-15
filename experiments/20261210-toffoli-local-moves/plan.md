# Constant/logarithmic Toffoli heat-bath moves

User correction on 2026-12-10: work with O(1) or O(log n) changed elementary
gates, n being the wire count. Polynomial-in-N windows from the preceding
audit do not answer this task. N=2^n; output length and runtime may be
polynomial in N,m. Aim first to derive explicit useful local moves, then
prove connectivity/gap statements or identify a precise obstruction.

Starting commit: 4e17869e6d1be3dcad2eec4a6f9e53e19f75491b.
Pre-existing untracked directories: 20261210-obfuscation-options and
20261210-toffoli-heatbath, both under experiments; preserve their contents.

User confirmed fixed length and contiguous windows on 2026-12-10.
Target: uniform fixed-length literal identity words
over positive NOT/CNOT/ordinary two-control Toffoli; no initialized ancillas;
rightmost-first products; half-lazy uniformly chosen contiguous windows of
length 2..min(b,m), exact uniform same-product replacement. b is constant
or max(4,ceil(c log_2 n)) for fixed c.

Named obligations:

1. Derive and verify small same-length NCT rewrite templates, including
   moves that change gate-type counts and buffer transport.
2. Give an exact implementation and its complexity for b=O(log n).
3. Attempt a nontrivial local transport/connectivity lemma without using
   polynomial-in-N-size physical moves.
4. Test whether 2/3-gate windows have invariant obstructions that 4-gate
   windows remove; inspect minimal exact identity fibers.
5. Formalize when gate simulation can transfer local-mixing bounds, including
   locality, target weights and comparison congestion.

Roles: algebra (local relations), obstruction (small-window invariants and
frozen families), simulation (transfer theorem/restricted positive model).
Coordinator reviews reports, executes decisive checks, and records the claim
ledger. Workers own only their role directories. No package installation,
commit/push, or shared manuscript/handoff/skill edits are planned.

Expected failures: using functionally equivalent compilations as a uniform-law
argument; changing circuit length silently; using ancilla-initialized equality
as full permutation equality; confusing log n with log N; mistaking graph
connectivity or finite spectra for a polynomial mixing proof.

Computations are deterministic exhaustive checks, except optional exact-sampler
smoke trajectories with declared fixed seeds. Python 3.12.3, standard library.

Adaptive decisive check: after deriving a frozen cyclic CNOT construction and
its common-control Toffoli lift, independently enumerate complete NCT block
fibers by meet-in-the-middle. Check every cyclic window through length 5 on
six CNOT data wires, through length 3 on four data wires, and through length 3
for controlled lifts on five and seven total wires. Compute cycle orders by
both truth-table cycles and matrix action on basis vectors for 2..12 data
wires. No asymptotic conclusion will be inferred solely from these checks.

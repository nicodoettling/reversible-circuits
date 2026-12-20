# single-toffoli-keys

- Created UTC: 2026-12-18T13:20:09.532467+00:00
- Objective: Reduce four-gate hiding to the security of one Toffoli shift on an opaque permutation key and explicit algebraic identities for using that key
- Target distribution: Full string of executable permutation factors for an input word, with fresh independent masks at the internal cuts
- Base commit f6918c46e048339aa330fb67e978da69df5bcb6e
- Use ordered ordinary positive Toffolis on n wires, rightmost gate first. The released circuit contains all link descriptions. No noise or Markov chain. The attacker has the two proposed words and arbitrary polynomial advice independent of fresh coins.
- Freeze a single-key test on one Toffoli, a public procedure for using such a key on either side of one gate block, and exact equalities of descriptions. Check whether a four-gate change can be hidden with a constant number of key changes. Seek also a point-swap version and quantify the loss.
- Check restrictions on entropy and repeated shifting. Check whether a table or oracle example satisfies all the laws and whether simple syntactic counterexamples fail. Treat a finite or oracle witness separately from any standard-model construction.
- Explicit checks use Python standard library, deterministic exhaustive cases and no seed. Include every four-letter word at n=3,4 and all pairs within each product where feasible. Test the order of the two links on noncommuting examples, support, point- and double-swap prefixes, and the entropy estimate on small groups. Compare full released distributions in a small ideal example. Include both endpoints of a circuit. No changes to the existing transposition sampler.
- Main risks are implicit dependence on the other circuit, revealing an internal mask, assuming syntax equality from a semantic identity, and assuming the compiler can run exponentially many hybrids.
- Run in this directory with python3 -B check.py > results.jsonl. Record exact dimensions, tool versions, hashes, proof obligations and conclusions in report.md. The proof is standalone in proof.tex.

## Derived tests selected before coding

1. Test the literal sequence of six absorptions to a canonical fourth slot.
   Also check the shorter two-sided schedule as an optional strengthening.
2. Check exact mask equality on a public layout of allowed wire sets per
   slot. Keep scope explicit. Try two separated copies of the same gate
   with a distant public layout in between. Check the prefix criterion
   by comparing full table distributions on a tiny instance.
3. Check left shifts of opaque labels under relabeling of a hidden seed's
   permutation in an ideal experiment, including repeated use of a token.
   Check sparse support, statistical obstruction for a common seed family
   by independent monomial toggles, and a conventional key with extra syntax.
4. Quantify a point-swap and a parity-preserving double-swap route. Check
   exact intermediate products and orientation with dirty wires. No actual
   inference of computational security from enumeration.

## Additional obstruction selected after the first checks

For any mask family with inverse maps of polynomial linear span, try to
force a dimension violation by evaluating on many inputs indexed by
same-size subsets. Check the ranks on dirty controls at degrees 2 to 5,
including a nonlinear invertible output map. Also test a concrete
one-gate shift against the affine family and a one-fixed-gate OP example.

## Second route and walk test selected before running it

Use a shift key with two correlated descriptions, one forward and one
inverse. Sample three independent mask words a,s,c of L iid uniform
ordinary Toffolis. Reveal a,c, a uniform g, and H consisting of j iid
gates with j uniform on 0,1,2,3. Release two independently randomized
links with the same private s. For b=0 their blocks are g,H and for
b=1 they are empty,gH. No other seed, history or location is released.
When a literal block has length exactly four, first resample it uniformly
at its product using the earlier Pattern sampler. Otherwise keep its
literal syntax. Pad each block on the right to length 8 with a five-gate
identity if needed and copies of gate zero in pairs. Surround it with the
left inverse and right forward masks. On length M=2L+8 apply M^3
attempts, holding with probability 1/2, else selecting one of M-3
nonwrapping four-slot windows uniformly and redrawing uniformly at
equal product, self included. No further padding, stopping or thinning.
Record presence of g on the left and on the right, and their joint counts.
Primary test accepts if g occurs on the left. Secondary test accepts if
it occurs on the right. Use simultaneous 95% independent-trial Hoeffding
bounds across both tests and both sizes. Also check the raw unwalked
version. Positive controls are the distinct fixed padding and the first
block slot of an unwalked left factor, visible given L.

Test at n=26, L=12 and 22 with 4 seeds per size and 128 samples per
world per seed. Use 9301..9304 and 19301..19304 respectively. This is
a reduced experiment. An asymptotic proposal uses L=n^4, n>=4.
Run bash run.sh in this directory. The old sampler is unchanged.

## Follow-up to the strong presence gaps

Check a distinguisher which ignores syntax and uses one evaluation only.
Use inputs x with the two control bits on and y=gx. Test return to the
queried input, using a fair choice. Compute the rate difference exactly by
integer gate-count propagation on the first three bits and the count of
ones outside. Cross-check all states by literal enumeration at small n.
Report the analytic lower bound at L=n^4 separately. This attack was
derived after the walk trials. Run python3 -B query.py > query.jsonl.

## Mask repair selected after the one-query attack

Try one full sweep of independently uniform invertible binary linear
maps on the nonpivot wires, each controlled by its pivot. Use the same
positive Toffoli gate alphabet. Derive forward and inverse one-query
bounds, verify exact integer transitions for n=3..7 in both orders,
and synthesize every invertible matrix of dimension 2 or 3 by gates.
The one-query test sees only one black-box evaluation. This does not
test the computational assumption on descriptions or repeated queries.
Run python3 -B sweep.py > sweep.jsonl.

## Extending the repair to a preset number of queries

After the one-point check, consider a stronger controlled update using two
random functions with logarithmic input length. Verify both native shears
on all assignments at n=5, enumerate the truth tables with zero constant,
and test the independence claim at two distinct nonzero addresses. Check
the uniform linear projection collision calculation. This is a separate
law. The quantitative bound is asymptotic and need not be small at n=5.
Run python3 -B shears.py > shears.jsonl.

## Fixed-size oracle construction

Use two independent masks composed with one inverted. Verify the tuple
transition product and pointwise minorization on S3 and S4 examples,
and the zero-preserving formula compiler on all 256 functions of three
bits including arbitrary constant terms and arbitrary initial scratch.
This extension assumes a low-depth PRF for one fixed polynomial-size
construction with oracle security against every classical polynomial
query bound. It makes no claim that the PRF key can be exposed.
Run python3 -B formula.py > formula.jsonl.

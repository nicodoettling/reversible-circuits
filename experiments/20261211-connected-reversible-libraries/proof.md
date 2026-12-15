# Compact gate libraries and fixed-length local connectivity

Date: 2026-12-11. The user's clarified target is a library generating
S_(2^n) or A_(2^n), with no increase of circuit length. The earlier
constant/O(log n) contiguous-window constraint is retained.

**Overall status: unresolved for the universal target.** The universal
candidate below has a proved nontrivial local move at every state and a
proved short-length connectivity range. Neither establishes a constant
number of components at growing circuit length. Two fully connected
restricted benchmarks are retained but do not meet universality.

## 1. The universal three-wire alphabet

Let A_3(n) be the set of all distinct permutations of {0,1}^n supported on
at most three wires, including one identity gate I. A permutation supported
on S fixes every outside coordinate and its action on S depends only on
the input coordinates in S. Identical global permutations count only once;
choosing a redundant containing triple is not another gate description.

For n>=3 this alphabet has size at most 8! binom(n,3). Gate descriptions
specify at most three wire labels and a constant-size truth table. These
are general reversible gates, not necessarily involutions. The comparison
to Toffoli is in arity and constant synthesis cost, not permutation order.

**Proved generation statement.** For n>=4, <A_3(n)>=A_(2^n). Every gate
supported on k<=3 wires is repeated over 2^(n-k) spectator settings, so its
sign as a permutation on all bit strings is even. Conversely A_3(n)
contains NCT. Shende, Prasad, Markov and Hayes, *Synthesis of Reversible
Logic Circuits*, Theorem 12, proves that every even permutation is
NCT-constructible without temporary storage:
https://aggregate.org/EE686/shende03synthesis.pdf

The source's exact generation statement, no-ancilla condition and parity
lemma were checked; it is a synthesis dependency, not a local rewriting
or mixing theorem. Composition conventions do not affect a generation
claim. At n=3, A_3(3)=S_8 by definition; at n=1,2 it is the entire S_2,S_4.

**Proved constant synthesis bound, with exhaustive finite certificate.**
The check.py BFS enumerates all 8!=40320 three-bit permutations using the
12 ordinary NCT gates. The maximum shortest length is eight. Thus each
new primitive has an NCT realization of at most eight gates on the same
wires. This is a fixed finite exhaustive result, not asymptotic inference.
It does not identify uniform words in the two different alphabets.

The fixed-length target is

    Omega_3(n,m)={w in A_3(n)^m : eval(w)=id},

uniform on literal ordered words. Products act rightmost first. No
initialized ancillary wires are added. An idle symbol uses an existing
slot; no initial slack allocation or length increase is assumed.

For m>=2 and b>=2, the kernel holds with probability 1/2; otherwise it
chooses k uniformly from 2..min(b,m), a start uniformly from 1..m-k+1,
and replaces that block uniformly from its equal-length same-product
fiber. Windows do not wrap. At m=0,1 the identity fiber is a singleton.
Symmetry of each conditional fiber proves uniform reversibility.
All subsequent graph claims concern this kernel or its pair-only version.

Runtime of naive exact block enumeration is polynomial in N=2^n for
b=O(log n), since |A_3(n)|=O(n^3) with a large absolute constant and the
cost is at most O(b N |A_3(n)|^b) elementary truth-table operations.

## 2. A nontrivial pair replacement always exists

**Theorem (proved).** For n>=1 and m>=2, every word over A_3(n), with any
endpoint, has a distinct neighbor under the exact two-gate heat bath.
Consequently this graph has no isolated states.

**Proof.** Choose any adjacent pair (g,h), and take their minimal wire
supports S,T.

- If S and T intersect, choose NOT X on a shared wire. Replace

      (g,h) -> (gX, Xh).

  Each new gate remains supported within S or T respectively, so belongs
  to A_3(n). The product remains g X^2 h=gh. Both factors change because
  X is nonidentity and cancellation in the permutation group applies.
- If both supports are nonempty and disjoint, replace (g,h) by (h,g).
  They commute. They are distinct, since a nonidentity permutation cannot
  have two disjoint minimal supports.
- If exactly one gate is I, swap the pair.
- If both are I, replace them by (X,X), with X any wire NOT.

Every case supplies a different pair with exactly the same product. QED.

In particular, none of the previously frozen Toffoli cycles stays isolated
in this larger alphabet. For consecutive path gates

    g=T(z,a -> b),    h=T(z,b -> c),

choose X=NOT_b. Then gX is a three-wire gate on {z,a,b} and Xh is a
three-wire gate on {z,b,c}; (g,h)->(gX,Xh) is a nontrivial two-slot move.
The checker verifies this on every four-bit input. For the CNOT cycle
there is an even more direct escape: two consecutive CNOTs use only three
wires, so their product p is one allowed gate and (g,h)->(p,I) creates an
idle slot immediately.

**Not proved:** that these moves connect all words or leave only constantly
many components. An undirected graph can have many nonsingleton components.
Removing all isolated states does not exclude other bottlenecks or invariant
classes. No spin-sector connectivity assertion follows from this theorem.

## 3. A general short-length connectivity theorem

**Theorem (proved).** Let A be any inverse-closed gate alphabet containing
I. For b>=2, every identity-word fiber of length m<=2b is connected under
equal-length same-product contiguous replacements of at most b gates.

**Proof.** For m>=2 write w=uv with |u|=floor(m/2), |v|=ceil(m/2).
Since uv=id, eval(v)=eval(u)^(-1). Replace v by the literal inverse word
u^(-1), followed by |v|-|u| idle symbols. This is one permitted update.
The result is u u^(-1), followed possibly by I. Repeatedly replace the
central adjacent inverse pair (g,g^(-1)) by (I,I), and move each idle to
the boundary using (I,g)<->(g,I). This reaches I^m using only further
two-gate updates. Every identity word reaches the same word. For m=0,1
the statement is immediate. QED.

This gives genuine universal-alphabet connectivity at short lengths; it
does not cover m=poly(N) with b=O(log n).

## 4. The first unresolved universal obligation

**Idle-creation lemma (unresolved).** Find an absolute b, or a specified
b=O(log n), such that every nonempty identity word over A_3(n) with no I
can reach a word containing I using only same-length same-product windows
of at most b gates.

If the lemma holds at every length, it proves connectivity without adding
slots. Move the idle to the right boundary. The remaining prefix still
computes identity, and has one fewer slot; repeat. Induction reaches I^m.
The no-isolated-state theorem supplies a first move but does not establish
this lemma. The explicit CNOT-cycle compression discharges only one family.

For a theorem only in a dense regime, reducing the prefix eventually exits
that regime. One would also need connectedness at the stopping lengths,
or a valid construction using the already stored idle slots. This is not
silently supplied by the preceding induction.

A length-nonincreasing complete rewrite theorem with bounded left sides
would be sufficient: replace any shorter right side by that side padded
with I within the affected existing window. Mere completeness of a group
presentation does not imply such a theorem, because its derivations can
require insertion and intermediate length growth.

If there really are a constant number of unavoidable invariant sectors,
an alternative sufficient theorem would reduce each word, without growing
its length, to one of a fixed number of specified representatives padded
by idles. Neither such a classification nor a constant component bound is
proved here. Connectivity and quantitative polynomial mixing remain separate.

## 5. Connected restricted benchmarks

These are positive mathematical examples, not substitutes for the user's
generation requirement.

### Common-control Fredkin gates

Fix one control wire z and d=n-1 data wires. Use all gates F_(z;i,j) that
swap data wires i,j when z=1 and act as identity when z=0. Each is a
three-wire reversible involution. This is a faithful copy of S_d: restriction
to z=1 is the ordinary coordinate-permutation action, detected on unit
vectors. Hence a literal Fredkin word computes identity exactly when the
associated word of transpositions on d labels does.

All same-product fibers and uniform word laws match under this bijection.
Adjacent pair heat bath is connected at every nonempty identity length.
One proof is the vertex-sweep/square-extraction argument in
../20261014-111117-nonlocal-graph-lift/proof.md, section 3: expose a square
by sweeping a label through the word with Hurwitz moves; shuttle the square
to the end and refresh it to a fixed transposition; repeat. Every operation
is a two-gate same-product move and every intermediate word has length m.
The proof gives a common normal form, not a gap bound by itself.

The Fredkin implementation

    CNOT(j -> i) T(z,i -> j) CNOT(j -> i)

is exact; the symmetric version is checked on all inputs. Thus this is a
nonlinear, noncommuting, globally interacting compact-gate benchmark. Its
group is nevertheless only S_(n-1), not A_(2^n). Any literal transfer of
the transposition results uses degree d=n-1, not N=2^n.

### NOT and adjacent wire swaps

Let s_0=NOT_1 and s_i=SWAP_(i,i+1) for i=1,...,n-1. These faithfully
generate the signed coordinate-permutation group B_n=(Z/2)^n semidirect S_n.
Faithfulness follows by evaluating x->Px+a at zero and the coordinate
vectors. This group has order 2^n n!, far below A_(2^n).

Its defining Coxeter braid relations have lengths at most four:
nonadjacent generators commute, adjacent swaps have the length-three braid,
and s_0,s_1 have the length-four braid. Tits' word-reduction theorem uses
only braid changes and deletion of adjacent equal pairs to reduce an
identity word to empty. The exact source checked is Nathan Reading,
*Finite Coxeter Groups and the Weak Order*, Theorem 10-4.1:
https://nreadin.math.ncsu.edu/papers/regions.pdf

Simulate each deletion without deleting slots: transport aa to the stored
suffix via aa b <-> b aa, then refresh it to s_0 s_0. These are valid
three- and two-gate moves for involutions. The active prefix follows the
Tits reduction and every full word retains length m. Every identity word
of even length reaches s_0^m, proving connectivity with windows {2,3,4}.
The Coxeter sign makes odd identity lengths infeasible. This is a
qualitative connectivity proof; no polynomial gap is inferred.

## 6. Boundaries, evidence, and limits

- For A_3(n), m=0 and m=1 give singleton identity fibers. Since I is a gate,
  every m is feasible; there is no transposition-style odd-length exclusion.
- For n<=3 the alphabet is the whole permutation group on the state space,
  so repeated (g,h)->(gh,I) proves pair connectivity at every length.
- For n>=4, every gate is even; A_(2^n), rather than S_(2^n), is the correct
  full-generation target without additional wires.
- The eight-gate implementation bound concerns one fixed three-bit finite
  group. The new chain keeps exactly m enlarged-library gates. Compiling it
  to NCT need not keep a fixed NCT length or uniform NCT word distribution.
- Uniformity uses one symbol per distinct gate. A distribution on redundant
  wire-set-labeled gate descriptions would be a different target.
- Exact checks: all three-bit NCT products by BFS; the pair-move rule on all
  pairs from NCT plus I for n=3,4,5; all-input escape and Fredkin identities.
  The all-alphabet no-isolation claim is proved above, not inferred from
  those finitely tested subsets.
- The exact script, command, Python version, commit and output hash are in
  check.py and results.json. No stochastic conclusion is drawn.
- A newer search hit, arXiv:2607.19059, is marked withdrawn on its abstract
  page. It is not used as a completeness or connectivity dependency.

No verified theorem in this deliverable establishes the user's full
universal connected-or-constant-components target, and no impossibility
theorem for the enriched alphabet is claimed.

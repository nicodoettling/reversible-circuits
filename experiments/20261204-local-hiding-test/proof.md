# Polynomial local overlap would imply NP = coNP

Status: **proved implication**, internally reviewed by the coordinator and
the theory worker. Reject its broad statistical-mixing premise conditional
on NP != coNP. The computational indistinguishability hypothesis is not refuted.

## Theorem and exact scope

Use the positive-control NCT alphabet on n wires and rightmost-first products.
Let K be the half-lazy exact same-product window chain with feasible lengths
{2,3,4,5}, uniform length, uniform nonwrapping position and uniform replacement.
Targets below are its exact finite-time laws, with no abort symbol.

Suppose there is a uniform polynomial-time compiler/padding map P and a fixed
polynomial bound T on its compact input size such that:

1. For a Boolean circuit C and common public size bound s, P(C,s) is a gate
   word of common polynomial dimensions and length implementing its canonical
   lift L_C(x,y,z,b,a)=(x,y xor ([z=0]C(x)),z,b,a).
2. Whenever C0 and C1 compute the same Boolean function, the supports of
   K^T(P(C0,s)) and K^T(P(C1,s)) intersect.

Then **NP = coNP**. It is enough for condition 2 to hold for UNSAT formulas
F against the common-size zero circuit. Thus the obstruction already concerns
identity endpoints with sufficiently broad compact-start coverage.

Security-parameter versions fix the parameter to a polynomial in the circuit
size, with fixed polynomial resource bounds covering this class. Asymptotic
guarantees with finitely many exceptional input lengths can hardwire those
finite cases. An efficiently generated or otherwise restricted promise class
that does not cover every such F is not asserted to satisfy these premises.

## Proof

Given C0,C1, a nondeterministic verifier first computes both padded words.
Its certificate consists of a common endpoint word W and two histories, each
containing at most T legal local updates, starting from the respective padded
words. A hold may be omitted. An update records its window position, length
and at most five new gates, each encoded in O(log n) bits. Even recording
all intermediate length-m words costs only polynomially many bits.

The verifier checks each old/new window equality exactly. Together the two
windows mention at most 2*5*3=30 wires. Both words act as identity outside
that union, so evaluation on its at most 2^30 assignments checks equality on
all n-wire states. This large factor is a fixed constant; compact verification
is polynomial. Alphabet, bounds, window length, unchanged positions and final
endpoint are also checked. Every legal transition has positive K probability.

Soundness: accepted histories preserve the permutation at every step and meet
at W. Thus L_C0=L_C1. Set z=y=b=a=0 and read the output register to conclude
C0(x)=C1(x) for every x. Inequivalent circuits cannot have an accepted history.

Completeness: overlapping supports contain a word reached by a supported
length-T trajectory from each start. These trajectories supply the certificate,
regardless of how improbable or hard to find they are. Boolean circuit
equivalence therefore belongs to NP. In particular, input (F,0) accepts
exactly when F is unsatisfiable, so coNP-complete UNSAT belongs to NP and
NP=coNP. This last reduction only uses identity lifts for yes-instances. QED.

## Corollaries and boundaries

**Proved:** pairwise TV distance strictly below 1 implies support overlap, so
any broad polynomial-time statistical hiding guarantee below 1 has the same
consequence. A common law with error epsilon<1/2 for each start implies
pairwise TV<=2epsilon<1. Negligible mixing is unnecessary for this obstruction.

**Proved:** any polynomial upper bound on the local distance between every
equivalent padded pair also implies NP=coNP; simply use the path as the
certificate. Under NP!=coNP, for every fixed polynomial padding/time schedule
meeting the coverage premise there are equivalent pairs with disjoint T-step
supports. This can mean disconnected components or distance greater than 2T;
the proof does not distinguish those cases. It is an existence result, not an
efficient generator of hard pairs or a polynomial-time distinguisher.

**Unresolved:** computational M_R. Computationally indistinguishable laws need
not have overlapping supports. Locally checkable membership witnesses need not
be efficiently findable, and support membership need not be efficiently decidable.
Thus a surviving broad computational conjecture may hide which disjoint local
neighborhood produced the output. It cannot be justified by the broad
polynomial statistical-mixing argument under NP!=coNP.

A shared sampler-abort outcome is excluded from the theorem. With negligible
abort probability, a fixed positive overlap bound still forces overlap on
valid words, but merely finding the common abort value does not. This issue
does not occur for the declared exact K laws.

An arbitrary endpoint permutation is never verified by enumerating all 2^n
states. Only constant-width old/new windows are checked. If updates instead
carry arbitrary large equivalent circuits whose equality lacks a polynomial
verifier, this proof does not apply. Likewise, a bound polynomial in explicit
permutation degree N=2^n is not a polynomial compact bound.

## Dependencies and falsification attempts

The only project-specific input is the algebraic canonical all-state lift in
[the preceding report](../20261204-mixing-crypto-building-blocks/report.md),
Section 3. Compilation is faithful in both directions, common dimensions and
padding are explicit, and the proof does not assume irreducibility. The theory
worker independently reconstructed the reduction and its abort caveat in
[its report](roles/theory/report.md). No literature mixing theorem is imported.

Boundary checks: m=0 holds; m=2 only allows length-2 windows. They cannot cover
arbitrary compiled formulas and therefore cannot satisfy the broad premise.
Odd identity lengths are possible in NCT (the length-5 identity relator), unlike
transposition-only words; no false even-length restriction is used. Constant
wire counts and finite graph examples alone do not decide NP versus coNP.
Canonical tests verify all wire states, including dirty workspace, so an
initialized-ancilla promise is not substituted for the required equality.

First unproved step for computational M_R remains an efficient chosen-pair
distinguisher or a security reduction at a specified growing compact schedule.
For a restricted statistical route, first name a class avoiding coNP-hard
equivalence coverage and check every circuit needed by its application.

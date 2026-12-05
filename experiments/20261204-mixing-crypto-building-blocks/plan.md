# Mixing-based cryptographic building blocks

Date: 2026-12-04. Starting commit: b96b214f636af3e865bf3eb3bbf44859205d1a13.

User-authorized target: retain bounded local-rewrite history hardness as the
cryptographic starting point, and identify additional explicit assumptions
motivated by useful-range local mixing, particularly for planted watermarking
and time-lock puzzles. This is a bounded analytic audit, not a sampler benchmark
or a claim that the compact NCT chain mixes.

The public interface is the complete circuit description. Products act
rightmost first. The compact kernel is half-lazy; otherwise it chooses uniformly
among feasible lengths in {2,3,4,5}, a uniform nonwrapping window, and a uniform
same-product replacement over the distinct positive-control NCT alphabet.
Targets are its explicitly specified finite-time laws, or a separately assumed
common law in one exact-permutation fiber. No transposition result is transferred
to compact circuits without a reduction. Polynomial means polynomial in wire
count and circuit size, not the permutation-domain size.

Roles: compiler (mixing-to-indistinguishability and encoding scope), watermark
(planted program requirements and OWF/compiler composition), delay (sequential
requirements and use of our OWF). Each role owns only its directory, writes a
checkpoint and a final report, and retains negative findings. Coordinator audits
the reports and writes the synthesis and claim ledger. No worker commits or
pushes. No experiment or source implementation is modified.

Named obligations: distinguish history search from equivalent-description
indistinguishability; state useful-range and auxiliary-information quantifiers;
check equal-product compilation on all wire states; identify which existing
cryptographic implications actually apply; reject unsupported shortcut and
watermark claims. Boundary checks include identity-only scope, parity/padding,
short walks, affine circuits, common-fiber mixing, and clean-workspace leakage.

Deliverables: precise conditional assumptions, elementary implications or
obstructions with explicit proofs, literature dependencies with scope, worker
reports, coordinator claim ledger and reproducible map integration. No finite
security benchmark is planned. Algebraic review is supplemented by a named
finite check of the proposed canonical reversible compiler: exhaustive truth
tables for dirty-ancilla multi-control gates and equivalent Boolean formulas,
including every nonzero workspace and flag value. This tests implementation
and minimal boundary cases, not the general proof or any mixing assumption.

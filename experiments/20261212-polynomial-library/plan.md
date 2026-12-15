# Polynomial-cardinality universal gate libraries

Date: 2026-12-12. The user explicitly clarified the requirement: poly(n)
distinct gate choices, each with a poly(n)-size Toffoli implementation.
Constant wire locality is not required. The target remains fixed-length
identity circuits, contiguous constant or O(log n) equal-length moves, and
at most a constant number of communicating components. Generation of
A_(2^n) suffices; no extra-wire implementation convention is silently added.

Target law: uniform literal ordered identity words over a declared alphabet
of distinct permutations, with rightmost-first composition. Candidate
alphabets below include I and inverses. The reference kernel is half-lazy;
otherwise choose k uniformly in 2,...,min(b,m), a nonwrapping window
uniformly, and a uniform same-product length-k replacement. At m=0,1 use
the singleton identity chain.

Named obligations: determine what the earlier obstructions actually exclude;
audit the transposition-cardinality objection; find a small universal
alphabet or a precise necessary condition; check whether short presentations
provide the missing fixed-length theorem and practical implementations.

Three analytic roles own constructive, limits, and presentations directories.
Each supplies a checkpoint and final report. Coordinator reconstructs the
claims and checks the exact primary-source theorem scope before synthesis.
No numerical experiment, new sampler, package installation, or benchmark is
planned. Verification is algebraic, with boundary checks and source review.

Starting commit: 4e17869e6d1be3dcad2eec4a6f9e53e19f75491b.
This is a scoped follow-up, not a new unattended campaign. Existing evidence,
manuscript, HANDOFF, map, and skill files are preserved.

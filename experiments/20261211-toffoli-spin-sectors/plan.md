# Does fixing circuit spin remove local freezing?

Date: 2026-12-11 (Europe/Berlin).
Starting commit: 4e17869e6d1be3dcad2eec4a6f9e53e19f75491b.

User question: could a two-valued spin invariant explain the disconnectedness
of fixed-length contiguous Toffoli heat bath, and could fast/slow mixing be
proved after restricting to one spin class?

Target: uniform fixed-length identity words over ordinary positive Toffoli or
NCT, conditional on a specified lift sign. Rightmost-first products; no
initialized ancillary wires. The baseline kernel is half-lazy, choosing a
length uniformly from 2..min(b,m), a nonwrapping contiguous window uniformly,
and an equal-length same-product replacement uniformly. For the conditional
target either assume these moves preserve spin, or explicitly restrict each
conditional fiber to the original lifted block product. These are distinct
ways to specify the sector kernel and must not be conflated.

Main proof target: choose fixed lifts in any central double cover. An identity
word has central product +/-1. Cyclic rotations preserve this product, and
the square of an identity word has product +1. Apply these identities to the
frozen family from experiments/20261210-toffoli-local-moves/proof.md. Seek
multiple isolated states of the same length and the same positive spin.

Roles: algebra audits the central-extension argument; spin investigates the
specific Schur/Spin premise and spectator-wire qualifications; sector audits
the conditional kernel, gap, and true-component distinction. Workers own
only their role directories and record tool limitations if present.

No numerical experiment is needed to establish the two central group
identities. The previous frozen proof and exact artifacts are checked as
dependencies, without re-running unchanged enumeration. No broad literature
review, manuscript edit, map integration, or system configuration change is
planned. A targeted source check distinguishes established lifting invariants
from an unproved assertion that they classify this chain's components.

Failure modes: assuming arbitrary lifts respect every local relation;
identifying a spin fiber with a connected component without proof; confusing
two-valued spin with permutation parity (all endpoints are identity); claiming
the negative sector is refuted when only the positive sector is constructed;
inferring a quantitative mixing bound from componentwise irreducibility.

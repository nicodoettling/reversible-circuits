# Local moves and sparse cuts

Start at f6918c46e048339aa330fb67e978da69df5bcb6e on 2026-12-17.
The target is uniform on the full fixed even length m transposition
identity fiber in S_N, including all support profiles. Rightmost factor
acts first. Study the unmodified half-lazy heat bath on a uniformly
chosen nonwrapping adjacent pair at fixed product. For strict bit
work use power-of-two choices with excess mapped to holds. No decoder,
prepared word or independent proposal in the dynamics.

Try to rule out every low conductance cut past the old sparse range by
a polynomial congestion proof for paths releasing a free pair in place.
Check the paths used in the proof independently of the actual kernel.
The transition-scale obstruction in Section 27 excludes a universal
fast walk with this edit budget. Study both the upper guarantee
and the location of that cut.

Test all identity words for S2, S3 and S4 at even lengths through six.
Check exact row symmetry, connectivity, observable distributions,
conjugation and particle identities. Test cycle surgeries in every
order at small sizes, then seeded larger sizes (71, 991 and 1543).
Use independent graph enumeration and exact arithmetic for small cases.
Likely failure modes include losing a label, gathering many prescribed
slots, chronology reversing at the closing edge, implicit factorial
multiplicities, and treating a proof path as one move.
Write machine-readable outputs and replay instructions with final report.

After developing the path proof add a cut diagnostic for q, the number
of isolated doubled edges. Compute every q-threshold mass and stationary
pair flow by marking that many components and inverting binomial moments.
Test agreement against every literal pair transition at the small degrees.
Use additional exact rows around finite local minima. Any selected cut is
a witness, never a proof that no other cut is worse.

Refinement after the literal checks. Count assemblies with no isolated
doubled edges directly instead of inverting binomial moments. Broaden
the search to every union of q levels via a width-three dynamic program
with rounded mass classes. Compare both bounds against brute force
on small profiles. Check the exact exit capacities within a fixed bond
including arbitrary policies. This diagnostic is separate from the
all-cuts comparison proof.

# R1 checkpoint v2 — 2026-11-14 20:18 UTC

F1 author rejection is complete in report-v1.md with immutable code/proof/hash,
raw exact results and bounded receipt. The one follow-up F2 is frozen before
20:15 in candidate_v2.py, proof-v2.md, check_v2.py and freeze-v2.sha256.

Both reserved jobs completed normally and were released immediately. F2's exact
conditional primitive matched every pair at d=2,3,4. Complete finite kernels
were symmetric, row-normalized and connected for GL2,m4=27 states; GL3,m3=84;
GL3,m4=1953. Seeded output identity and length passed for three seeds at d2,m10;
d3,m12;d4,m14. Detailed raw diagnostics are in results-v2.json. No asymptotic
conclusion follows from these finite results.

Full F2 author proof supplies rank0/1/2 fiber classification, exact nonlocal
kernel, uniform reversibility, explicit Hurwitz-orbit crossing, exact individual
symbol marginals, output-sensitive bit/random-bit costs and capped strict PPT
coupling. It isolates GAP-F2: irreducibility and gap>=1/(dm), sufficient for the
frozen T=d²m² schedule. GAP-F2 and computational security remain unresolved.
No grounded cryptographic reduction has been obtained. The useful new result
is an exact succinct pair conditional primitive, not a secure sampler theorem.

Coordinator has permission to send frozen F2 to r2 after its blind obligations;
no candidate information was sent directly to r3. Review corrections will be
new addenda/versions; no frozen artifact will be overwritten. Preparing final
report now, then available for targeted exact-version audit requests.

# Nonblind checkpoint v1

2026-11-14 approximately20:16 UTC. Coordinator explicitly released frozen F1, K1 and return-ratio lemma after the blind freeze. Blind artifacts remain unchanged. Reviewed the exact F1 code/proof hashes, K1 code/proof/plan/results/freeze, coordinator moment lemma and independent results. F2 remains unreleased and has not been opened.

Provisional review findings pending the reserved fresh checks: F1 completion and duplicate-event argument are valid; the return-ratio lemma proves rejection for all nontrivial F1 admitted polynomial even length schedules m>=2d+6, by the additional bound |G|^(2/m)<2^d. The author's narrower m>=2d² corollary is also valid. K1's exact two-call TV1/(2t), conditional mixture calculation, generated-library classification and balanced-bank exception are valid.

Scope correction sent to coordinator: general K calibration requires negligible E_pk Var(P|pk) under exact conditional class means and conditional independent calls, not negligible variance at each rare key. K1's concrete theorem is identical for every pk and is unaffected. Author clarification-v1.md has been freshly reviewed at SHA256 eab3b1895a3ac81cf024614fcf3c09be69d27bbfa8bf0b5e21466845643ff209; it correctly supplies the averaged statement and rare-key counterexample.

R3-NONBLIND-CHECK-01 script is complete and queued behind R1-V2; no launch before explicit grant. Planned fresh tests: independent column arithmetic vs F1 row code, forced integer/GL/rotation fallbacks and odd-triple path; nonabelian moment families; all28 d3 K public keys, weighted index laws, q4 transcript laws, balanced banks and CP1. No mathematical computation is active in this role.

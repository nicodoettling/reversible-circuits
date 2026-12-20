# A forest of circuits and a direct fold on the gates

December 17, 2026 in Berlin. Starting commit
`f6918c46e048339aa330fb67e978da69df5bcb6e` with Section 37 and
38 studies still local. See the [proof](../../experiments/20261217-140048-forest-splice/proof.pdf),
[report](../../experiments/20261217-140048-forest-splice/report.md),
[ledger](../../experiments/20261217-140048-forest-splice/claim-ledger.md)
and [manifest](../../experiments/20261217-140048-forest-splice/run_manifest.md).

## Scope

All four records are version 1 and provisional. Read the full Section 39
argument and its finite checks in a single author session. Independent
proof review is pending. The historical guide describes an earlier
stage of work on chains with bounded literal edits.

- S-TWO-ORDER-FOREST uses S-LABEL-REMOVAL. The interface in (FS.2–3)
  was checked for the numbers of sink orders, colors, marked edges and
  orientations. The complete proof of the earlier transport has not been
  audited again. Enumerated parent maps separately from the recurrence.
- HB-FOREST-SPLICE uses the assembly law. Checked the conditional opening,
  root order, remaining settings and the product variance inequality.
  Exact flow enumeration covers the first operation at length four.
  The explicit word walk still takes expected polynomial work per step.
- HB-FOREST-BOARD uses the same law for a marginal on words. Checked the
  single-card move, coalescence and separate independent refresh rule.
  The step bounds exclude readout and initialization. The Section 38
  cursor retains its shorter mixing bound in moves. Neither implies
  rapid mixing with few literal gate edits.
- HB-CYCLE-FOLD is independent of the marked conversion. Checked the cycle
  insertion and deletion rule, ordered tails, acceptance ratio and frozen
  states. Exact flows include the entire six-wire length-six fiber.
  Reversibility does not give irreducibility for this kernel.
- T-FIXED-LENGTH v9 retains rank, adds these records, and includes gate
  query and proof audit tasks. No prior campaign or launch brief changed.

Compared the previously pinned bytes for the handoff and structural
summary before updating their fingerprints. The additions describe
the new moves. O-HUB, ALT-CRYPTO and EXP-EARLY use those files directly.
Their prior scoped conclusions are unaffected. No other records depend
logically on these three. Prior records retain their statuses.

## Checks

Replayed seven streams totaling 87 rows and the six-wire HTML. Checked
the interaction script on a mock document at seven time steps for each
of 144 states. Browser rendering was not tested. Full and standalone
LaTeX builds have no warnings or overfull boxes. Both main distribution
PDFs agree byte for byte. The skill validator passed after the reusable
conditional exposure procedure was added.

Retrieval checks cover all four new IDs, S-LABEL-REMOVAL,
HB-IMPLICIT-CURSOR and HB-LOCAL-CYCLE-CUTS. The 25 map tests and
deterministic rendering pass. Before these changes the validation
output listed nine unrelated changed sources affecting seven claims.
The first discovery comparison had 458 new and 31 changed paths,
including this study's early files. The inventory baseline stays
frozen. Only the new forest and fold study is reviewed here.
Unrelated work including the concurrent compact-bridges directory
remains outside this review.

## Evidence fingerprints

| Source | SHA-256 |
| --- | --- |
| [handoff](../../HANDOFF.md) | `07695cbfc71fa3a4f5fa53679533c6b084ea2eb59d36d5b44582551cef381189` |
| [manuscript-status](../../papers/transposition_identity_samplers/sections/theoretical_status.tex) | `0a2dadcdc9c35eb42a4080070e1d147dd1bf5026f3b0058c5a58ae48a76306cc` |
| [al-proof](../../papers/transposition_identity_samplers/sections/all_length.tex) | `96fa0727d50a19ed523a86e4e396950c4a73675c4385349029f0252b48ff4055` |
| [fs-proof](../../papers/transposition_identity_samplers/sections/forest_splice.tex) | `8c5b007f6e8c03cead58ff39a13301ce356bd99d7a058a1109b007a66f9a782a` |
| [fs-report](../../experiments/20261217-140048-forest-splice/report.md) | `875540d3e89d896dadb1742abde3c48236e4e86528e5936f951c3171ea44f7b7` |
| [fs-ledger](../../experiments/20261217-140048-forest-splice/claim-ledger.md) | `280b615a5188c533dc101ac0ad29fe1e3bc4af18e2dfc04f95065a9c0758ea0a` |
| [fs-manifest](../../experiments/20261217-140048-forest-splice/run_manifest.md) | `3812b69a5a57c794b40c9f1fdc6c60665ddb1651ce82ebb408e3385fe80a92bf` |
| [fs-replay](../../experiments/20261217-140048-forest-splice/replay.py) | `8b12c2f5850ab3bebc44787a828a5b963521bbd637c42a8b7b3a6da061789a20` |
| [fs-fold](../../experiments/20261217-140048-forest-splice/fold.py) | `1927ed68dd695d7bcdec91533a6f2cdc85b209851d5a02c9b06839dac39b82a2` |
| [fs-test-fold](../../experiments/20261217-140048-forest-splice/check_fold.py) | `38ebf49384578feb3dfa2008adc51eef682f6dcbf9f8069ee076d7898f6d829d` |
| [fs-fold-data](../../experiments/20261217-140048-forest-splice/fold.jsonl) | `1d64e1a781ce6c773a1ca334c5917e59801ba7ed9527e93ff0042e0870e972f0` |
| [fs-menu](../../experiments/20261217-140048-forest-splice/menu.py) | `7818a308b60258b274b7aa3bee51f894993f24e3c181b9f1ed9b8057fa40f350` |
| [fs-board](../../experiments/20261217-140048-forest-splice/board.py) | `4ac6fe3c833a9b69c0ad3e24329df175b93f4b8e42544f89fb57503ecf16145a` |
| [fs-walk](../../experiments/20261217-140048-forest-splice/walk.py) | `0dea3dd1b223e923c231a918c024e4feafe8a48265af09d18918c7a30ecae062` |
| [fs-lift](../../experiments/20261217-140048-forest-splice/circuit.py) | `02a0490743ee4ae4320e7382f37cc2cdc3b5c6d1f69a92cc489116dafbdb3dfb` |
| [fs-test-forests](../../experiments/20261217-140048-forest-splice/check_forests.py) | `3b8701727b74f692343cdb3a223be76b2d8ffdf1a9a7459527c57ed1fcdd47c4` |
| [fs-test-words](../../experiments/20261217-140048-forest-splice/check_words.py) | `cbbb8761f7ecb2dcf5e6e426d147b1920b9206f0d3ffde24da3c22825f778c7d` |
| [fs-test-cards](../../experiments/20261217-140048-forest-splice/check_cards.py) | `8d6f961468019bd71e2513918ff31513296210cf30533f53f43561ea0e73aee8` |
| [fs-test-heat](../../experiments/20261217-140048-forest-splice/check_heat.py) | `77e9a6f770b8e52836724d7ac9a249479dd6a9fac3bdbde422495547f76e0e6c` |
| [fs-test-moves](../../experiments/20261217-140048-forest-splice/check_moves.py) | `c5b4c48be47b010e46fe9e553848dfa47a39f1ea608887c887da2f0a26b8963b` |
| [fs-forests](../../experiments/20261217-140048-forest-splice/forests.jsonl) | `b2a0ca6bbcda70faf8cb416e5f6e720d1a6da7ecd307450f32cbed088d42e988` |
| [fs-words](../../experiments/20261217-140048-forest-splice/results.jsonl) | `2a7ae167d2fabe76cc5d587bd3614d008a1cc2d2373d6389a457930866101438` |
| [fs-cards](../../experiments/20261217-140048-forest-splice/cards.jsonl) | `84f8cbdeb9c2f68e9a5eb7caa1e0959e85a837054d66e900f3277c7582793c0f` |
| [fs-heat](../../experiments/20261217-140048-forest-splice/heat.jsonl) | `42f2c9e60d71f0b7aa84f1dba2a3caaba2cd1ed161194535ba01d33017548123` |
| [fs-moves](../../experiments/20261217-140048-forest-splice/moves.jsonl) | `6fe5715038226de66f4a8e492f73e5e2b95181bb74218d97ec1dd8512da0d05a` |
| [fs-examples](../../experiments/20261217-140048-forest-splice/examples.jsonl) | `055916487ab6c1d1ab85f75caab4c9ebad958815d0c8c1ae50160d808eb71726` |
| [fs-demo](../../experiments/20261217-140048-forest-splice/demo.py) | `0b9d94fced75ce69453855d543ea03da20ff0dccf9dcb2de4fc0a41f380f83ef` |
| [fs-controls](../../experiments/20261217-140048-forest-splice/template.html) | `8666ab502a472a70867b4f59c8686b943704d447888bdd58e15267ec758b398c` |
| [fs-explore](../../experiments/20261217-140048-forest-splice/explore.html) | `01a00bdc66dce31beae6588beeae795d6621deeb330dbcd3a9c233510a458ec0` |

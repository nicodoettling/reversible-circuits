# R2 plan v1: finite planted-seed reuse in a generated star library

Owner: r2-generated-candidate. Date: 2026-11-14 UTC. Starting repository
commit: 001efa21065729c8ce5a723ec1b2fc74964b01cb. All work remains in this
role directory; coordinator alone integrates or commits.

## Target and scope

The target is K: conditional on the SAME public generated library pk, compare
q real outputs with q independent uniformly distributed ordered identity
words. Products act rightmost first. The security parameter is d, with
permutation degree N=2^d. Classical uniform PPT distinguishers suffice.
This is an obstruction to one precise online finite-seed reuse mechanism,
not a general impossibility theorem for generated libraries or the fixed
full-transvection library. No cryptographic assumption is invoked.

For d>=3 choose a nonzero vector a and covector b satisfying b(a)=1. The
public library is the disjoint union of the common-image wing
{I+a c: c!=0, c(a)=0} and common-covector wing
{I+u b: u!=0, b(u)=0}. This succinct library generates GL_d(F_2).
Its length-three identities form two equally sized, efficiently recognizable
families. Setup saves t iid such identity seeds. Sample chooses one saved
seed uniformly and refreshes exactly within its family. Expected polynomial
exact sampling is specified first; a strict bounded-time approximate version
preserves exact identity and the two-sample attack.

## Frozen tested claim T0

For every d>=3 and t>=1, the mechanism's single output, after averaging over
secret setup data conditional on pk, is EXACTLY the uniform length-three
identity law. For two outputs, the test that their image-span ranks agree has
acceptance probability 1/2+1/(2t), versus 1/2 in the ideal same-pk game. Thus
any polynomially bounded t(d) gives a nonnegligible efficient attack. This
claim depends on the complete rank-one product classification and exact
description of setup, library law, and independent online random tapes.

A deliberately balanced seed-family bank is an explicit exception to the
iid-bank hypothesis. Finite word-first planting and online repeated sampling
remain different games. No old sharp t<=M-n quietness assertion is used.

## Work and evidence

1. Write precise Setup/Sample algorithms, exceptional lengths and games.
2. Prove classification, library generation, and exact transcript probabilities.
3. Request one bounded exact verification job: complete transvection pair
   classification through d=4, generated-library references through d=5,
   subgroup enumeration at d<=4, seed-bank probabilities through t=8,
   deterministic regression checks and sampled correctness at several seeds.
4. Preserve raw JSON, command, Python version and immutable report versions.
5. Give the coordinator full proof and obstruction, retaining limitations and
   the balanced-bank exception. No result sent to blind worker r3 directly.

Expected failure modes: overlooked mixed-wing length-three relations; equality
of matrices with distinct purported labels; left/right composition mistakes;
misstating one-sample conditional security after conditioning on sk; pretending
exact rational sampling has bounded fair-bit depth; a false general no-go
claim contradicted by balanced banks or fresh branch selection.

## Provenance and deadline

Read common-model-v1.md, task-v1.md, current sealed run.json and cap.json,
project sampler skill and probability-audit references, intake audit
reconciliation/target-options/regression registry. The campaign supersedes
historical GOAL_SPEC heat-bath scope. Start 19:56:34 UTC; candidate freeze
20:31:34; report deadline21:01:34; graceful cutoff21:25:29.

The transverse b(a)=1 family was selected independently before the
coordinator suggested an incident b(a)=0 variant. The coordinator's message
prompted an explicit comparison: the transverse variant gives disjoint wings
and full GL_d generation, and is the frozen mechanism here.

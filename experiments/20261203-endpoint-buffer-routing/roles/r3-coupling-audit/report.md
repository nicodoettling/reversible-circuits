# Instruction drift and auxiliary-buffer audit

Coordinator transcription of the worker's final analytic report. The worker
reviewed supplied definitions and excerpts and had no callable tools. This
is correlated internal analysis, not a blind full-source audit. The coordinator
ran the exact checks separately and owns the final promoted claims.

Verdict: **promote** the unconditional cycle-potential drift and its
endpoint-conditioned auxiliary-buffer corollary; **unresolved** localization.
The full reconstructed argument is in `instruction_buffer_lemma.md`.

The coordinate audit supports the ordinary-cycle classification. After
normalizing the reference deck to identity and setting k=q^{-1}(i), the
ordinary relative output (i j)q(k j) is conjugate to q(k j)(i j). Same-cycle
ordinary choices split off i and reduce transposition distance by two;
distinct nontrivial cycles of lengths u,v become a fixed point and one
(u+v-1)-cycle. The exceptional j=i and j=k distributions are, up to
conjugation, correcting i followed by an independent uniform transposition.
Thus V=D+c2/8 contracts by at least 2/(9N^2) per independent instruction.

Union over initial decks and endpoint conditioning by CB.7 give simultaneous
synchronization with high probability for a fresh buffer at O(N^3 log N)
length, uniformly over its prescribed product. Drawing the buffer and
instructions jointly then conditioning on synchronization costs at most
(1-epsilon)^-1 in marginal buffer density. For each original demand pair,
a fresh independent buffer with its required product has this success bound;
exceptional original words need no separate probabilistic treatment there.

The unproved localization obligation remains: realize that auxiliary buffer
in an actual route at the fixed original word length, with an explicit decoder
and polynomial density/multiplicity at every physical cut. Installing it by
an ideal heat bath would be circular. An encoding-only use might avoid this,
but no such complete construction was obtained.

No valid worst-word dichotomy proving weak conditional synchronization implies
many refreshable squares with a controlled preparation density was found.
Algebraic square extraction alone does not control the density. Nor can small
stationary exceptional mass be discarded in a Poincare proof: a rare trap of
mass delta and exit rate eta can have normalized-indicator variance of order
one and energy of order eta. A delta osc(f)^2 remainder is insufficient.

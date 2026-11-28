# Dense transposition mixing: proof audit

Date: 2026-11-28 (Europe/Berlin).
Starting commit: 193f54b226c8713ac524688764b20e9a179cc030.
User authorization: audit the supplied PDF; if sound, integrate and push.
Source: `source.pdf`, SHA256
`8699b8e78f4c9310801d49a119f8bee6fda55b67d0df54e5dfc374c9bcac7716`.

Target is uniform ordered length-m identity words over all d=binom(N,2)
transpositions. Products act rightmost first; right multiplication of a deck
swaps its positions. Kernel: half hold, otherwise uniform nonwrapping
adjacent bond and uniform same-product ordered pair replacement.

Named obligations: check nonexpansive random instructions, exact conditional
instruction law, N^-4 square progress, synchronization and preparation with
per-input conditioning, bounded encoding density, the rotated splice count,
constant-size triple simulation, fixed schedule and cut/spectral congestion.
Only promote the dense identity regime m>=C N^7 log N if all dependencies
survive. The quadratic and all-endpoint base-length questions remain separate.

Finite falsification: exhaustive instruction checks through small symmetric
groups, square-progress probabilities, S3,m4 / S4,m4 / S4,m6 bridge evaluation
and extraction bijections, all-endpoint triple connectivity, explicit
synchronizing instruction interpolation and splice paths in S3, scan
normalization for a possible project-chain transfer, and m odd,0,2 / N2.
Use deterministic checks rather than mixing simulations. Record Python,
dependencies, commands and seed (null for exhaustive checks). Small examples
cannot prove asymptotic congestion. No separate agent or external referee.

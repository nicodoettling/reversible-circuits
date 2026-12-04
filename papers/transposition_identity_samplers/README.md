# Identity-Bridge Sampler Paper

This folder contains a LaTeX research note consolidating completed findings on
fixed-length identity-bridge sampling in symmetric groups.  Its main result is
a polynomial-time, fixed-negligible-error rank-recursive sampler at length
`2N^3`; it also records the transposition heat-bath model, its remaining
conductance obstruction to universal polynomial local mixing, the remaining
long-length mixing questions, and expander-generator benchmark directions.

Main file:

```text
main.tex
```

The historical filename `identity_transposition_samplers.tex` is retained as a
compatibility wrapper that inputs `main.tex`.  The paper body is split into one
file per section under `sections/`.

Scope:

- exact small-case enumeration,
- the exact old/star stable-sort disintegration,
- exact polynomial-time prescribed-endpoint star sampling,
- a polynomial-time rank-recursive sampler at length `2N^3` with total
  variation at most `3N exp(-N/12288)`,
- exponentially likely complete transposition support in the dense bridge,
- pure Hurwitz orbit obstruction,
- graph-theoretic closed-walk, token-swapping, and rewrite-graph interpretation,
- exact block heat-bath stationarity,
- finite small-case spectral evidence,
- prefix-rejection bottlenecks for conditional block sampling,
- direct exact r=4/r=5 block samplers and integrated {3,4,5} heat-bath,
- a balanced bottleneck for every bounded-slot uniform-stationary walk,
- superpolynomial slowdown for growing budgets `b=o(m/(log m)^3)`,
- rapid mixing of a specified ideal `O(N log N)` overlapping block bath,
- an all-endpoint base-length reduction for longer pair-chain mixing,
- long-length support-profile conductance and all-endpoint pair connectivity,
- sharp spaced-prefix cut bounds and a relabeling reduction at quadratic length,
- an `Omega(N^4)` quadratic mixing lower bound, including the relabeling quotient,
- polynomial worst-case pair-chain mixing for every even `m>=C N^6 log N`,
  with conductance `Omega(1/(m^3 d^4))`, gap `Omega(1/(m^5 d^4))`, and
  a constant-factor transfer to the project `{3,4,5}` heat bath,
- current regime-specific polynomial-mixing proof obligations,
- conditional projection/decomposition and large-block comparison routes,
- negative congestion lesson for deterministic canonical-square routing,
- alternative expander-generator benchmark models, including
  Kassabov-style generators.

The note includes the September 2026 rank-recursive result and the November
24, 2026 conductance-draft audit. The latter's proofs and exact checks are in
`../../experiments/20261124-conductance-audit/`; the manuscript section
`sections/conductance_obstruction.tex` gives the expanded proofs.
The November 26 follow-up is in `../../experiments/20261126-window-reductions/`
and the sections `growing_windows.tex` and `quadratic_diagnostics.tex`.
Its relabeling comparison uses a proved conservative `N^-11` term; stronger
exponents in the supplied sketch remain unverified. Ideal large-block mixing
does not include a polynomial exact-conditional implementation guarantee.
Internal audits do not replace independent human referee review.

The November 28 dense-mixing audit is in
`../../experiments/20261128-dense-mixing-audit/`, with the full proof in
`sections/dense_local_mixing.tex`. This is a sufficient dense threshold,
not a resolution of mixing at quadratic or `N log N` lengths. The physical
walk is the original pair bath; random instructions and long routes are
proof coordinates rather than additional update operations.

The December 3 extension, `sections/refreshed_square_mixing.tex`, lowers the
sufficient threshold from `C N^7 log N` to `C N^6 log N` using independent
square refreshes and joint per-input preparation/encoding conditioning.
Its report, role reviews, exact checks and retained negative findings are in
`../../experiments/20261203-dense-threshold/`. The November 28 proof is
preserved unchanged as the source of the interpolation and congestion lemmas.
This remains internal review and does not locate a sharp transition.

The December 3 endpoint-buffer follow-up,
`sections/endpoint_buffer_routes.tex`, uses multiplicative endpoint smoothing
at `B=ceil(8N log(N+1))` to cancel the factorial route-counting loss. It
reduces longer pair mixing to all endpoint fibers at the single length `B+1`.
The required local base gap remains unresolved; the unconditional dense
threshold is unchanged. Exact checks and a separate auxiliary instruction
buffer result are in `../../experiments/20261203-endpoint-buffer-routing/`.

The December 4 follow-up `sections/rare_cap_mixing.tex` strengthens slow
mixing to every even `C N^(2/3)(log N)^(4/3) <= m <= epsilon N`, with
worst-case time at least `exp(c N/sqrt(m))`. The obstruction uses a rare
trap and makes no almost-all-global-start claim over this whole band.
Its evidence is in `../../experiments/20261203-232415-fast-slow-frontier/`.
The sufficient fast threshold remains `C N^6 log N`.

Build, if a LaTeX distribution is installed:

```bash
latexmk -pdf main.tex
```

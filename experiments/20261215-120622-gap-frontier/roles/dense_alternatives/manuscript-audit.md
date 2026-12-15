# Final manuscript audit

Status: **keep / independently audited**. Read-only review of the coordinator's integrated `odd_middle_mixing.tex` and `superlinear_cap_escape.tex`; no manuscript files were edited by this worker.

## Dense theorem

The integrated proof preserves the audited dependency chain: the exactly doubly stochastic odd-neighbor kernels give an unconditional uniform middle transposition, the virtual triple argument gives distance-two progress, a geodesic middle deck lifts that progress to every positive even distance, and the old marked-forest bound supplies the complementary large-distance rate. The phase cost is `O(min(N^4/r,N^3 r) log N)`, with crossover at `sqrt(N)` and two geometric dyadic tails. Thus the promoted sufficient length is `C N^(7/2) log N`.

The direct three-gate comparison and instruction tensorization have the stated normalization. Each coordinate has an `O(m)` physical route with stage density `O(d^2)`, giving the gap `c/(m^4 d^3)`; the independent-endpoint `O(m^2)` route gives conductance `c/(m^3 d^3)`. The local pair-to-triple Dirichlet comparison is at most `6(m-1)/(m-2) <= 12`, and the project's triple branch supplies the factor `1/3`. The fixed-root condition is enforced by the good opposite half in every coordinate difference. Referenced staged synchronization and marked-forest labels exist. The accepted preparatory law keeps every original input and retains the previously audited polynomial density bound.

The displayed local incidence certificates are the same exact certificates independently rerun in `check.py`; the archived proof supplies their full matrices. No finite-size extrapolation or new external theorem is used. The theorem correctly excludes the small exceptional regimes and states polynomial dependence on explicit `N,m`.

## Sparse cap theorem

The integrated argument matches `sparse-cap-audit.md`: the labeled support-profile disintegration, even-moment ratio, weighted fragmentation count, any-donor merger sum, Cauchy bound `2AS >= R^2 B`, reverse rate, and reversal cancellation all retain their audited factors. The clean bounds `N/[320(K+1)^2 d_N]` for the pair chain and the additional factor `1/12` for the project chain are correct under the stated assumptions. The result limits a family of candidate caps; it is not a global mixing result or an extension of the slow band.

One nonmathematical wording correction was sent to the coordinator: replace the introductory phrase “any two other support components” by “any two distinct support components,” since the donor may be one target. The detailed proof already uses the correct formulation.

## Unresolved research retained

No proof of the `N^3 log N` all-root threshold was obtained. An `Omega(b/N)` one-drop probability per `O(N^2)` block would remove the present crossover loss, but the current dyadic argument would yield `O(N^3 log^2 N)`, not automatically `O(N^3 log N)`.

The odd-neighbor table has the common row component `(2/N^2) delta_a`. Together with double stochasticity, this gives contraction of marginal total variation by at most `1-2/N^2` at each prescribed gate. This observation alone supplies neither independent geodesic witnesses nor a stronger first-drop charge; it is not a higher-distance improvement. Further exploration was stopped at the coordinator's request. The exact local-neighborhood-collapse and missing-fixed-root counterexamples remain relevant obstructions and are preserved elsewhere in this experiment.

## Validation and files

This final review used proof reading and cross-reference inspection. It did not rerun tests after the coordinator's successful replay, since no mathematical or executable content changed. This worker's preceding exact checks and artifacts are listed in `report.md`, `reset-audit.md`, and `sparse-cap-audit.md`.

The worker's owned files are `plan.md`, `checkpoint.md`, `proof.md`, `check.py`, `results.json`, `report.md`, `audit_reset.py`, `audit_reset_results.json`, `reset-audit.md`, `sparse-cap-audit.md`, and this file. Shared modifications and build output seen in the final working-tree status belong to the coordinator's integration; this worker has not edited, committed, or pushed them.

# Halfway checkpoint

No asymptotic break is proved. A critical caution is that iid-gate estimates
for rare parity-changing local relations do not bound their frequency along
the nonstationary planted chain. By contrast, every intermediate state of a
public inverse applied to an independent uniform word is exactly uniform,
conditional on the fixed public program. This supplies a valid null-side
baseline, but does not yet bound the planted trajectory.

The earlier four-wire certificate confirms that NOT-count parity can change
already in length-four windows, e.g.

    N_0 N_1 T_{2,3->1} C_{1->0}
      = C_{1->0} T_{2,3->0} N_1 T_{2,3->1}.

Thus neither NOT parity nor other type counts are exact invariants. This
specific pattern is rare under iid gates, but no complete classification or
nonstationary hazard theorem has been obtained.

The coordinator reports substantial finite leakage in the number of labels
of odd multiplicity. I am formalizing the corresponding asymptotic necessary
condition, and checking its null tails rigorously. Sparse-input semantic
arguments require care: after scaling time by n^2, Toffoli activation at
Hamming weight k has rate Theta(k^2), so a claim that all such trajectories
remain sparse is unjustified.

# Statistical attack halfway checkpoint

Written 2026-12-04 10:43 UTC; pass started 10:33:34 and minimum end is
10:53:34 UTC. No general polynomial-time refutation found.

Completed 18 exact-target circuit instances at n=24,32,48,64,96,128,
three independent circuit seeds each, with 8192 independent train/holdout
samples per world. Selected raw degree 1/2/3 and inverse-coordinate tests.
Inverse suffix-zero counts track (15/16)^n; this advantage is exponentially
small asymptotically. Conditional suffix-weight histograms after excluding
zero pass a simultaneous DKW comparison across all 18 circuits and nulls.
Identity, shallow, and noiseless controls detect the intended easy cases;
uniform-vs-uniform placebos produce ordinary sampling fluctuations.

Completed sparse degree<=3 Fourier classifiers at n=48,64,96,128, three
circuits each, 32768 train and holdout samples per world. Feature weights and
selection use training only; the fixed holdout decision is score>0. At n64,
4096 features yield roughly .04 advantage, consistent with finite codebook
size 2^16. At n96/128 no repeatable signal emerged. The same classifiers in
inverse coordinates, after excluding suffix-zero both in training and
holdout, also show no repeatable signal. Classifier placebos are completed.

Active broadening: 1,048,576 training samples/world and 131,072 holdout/world
for new n96/128 circuits; a classifier retaining every degree<=3 feature at
n96; and a train-selected parity search across twelve partial-inversion
stages. These use fresh sample seeds and are running independently.

The exact bit-sliced weighted-score implementation agrees with a separate
scalar sum on 31 sampled vectors. An indexing error in its initial startup
was corrected before any classifier result was produced; validation runs
before each later invocation. Max z-scores and AUC are descriptive only.
The final analysis will give simultaneous Hoeffding intervals for all
fixed-threshold holdout tests and preserve negative findings and finite-size
signals without claiming asymptotic security.

Still untested: unrestricted learning, circuit-specific tensor contraction,
SAT/SMT, and sophisticated cryptanalytic decoding. Those are not classified
as failed attacks. No package installation or shared-file editing occurred.

# Checkpoint: bounded rewrite-history search

This is a conceptual scope audit, not a new attack benchmark. The existing
bounded-history formulation is substantially closer to the user's local-move
objective than the public noisy encoder: the public object is an entire gate
word, and an accepted witness must exhibit legal local rewrites from a
palindrome seed. Evaluation is identity in the clean case and provides no
hidden-message interpretation by itself.

The faithful noisy extension asks for **any** clean word within a hard gate
Hamming budget, together with a bounded legal history from **any** palindrome.
It must not ask for the original random tape. Unrestricted Bernoulli tape
inversion and budgets at least half the word length are already trivial.

Rapid endpoint mixing supplies neither a history sampler nor a route-finding
algorithm. Efficient routes of at most the allowed budget to any palindrome
would, conversely, break the clean search candidate immediately. I am recording
precise games, verification, parameter exclusions, and this asymmetry in the
final report. No secure parameter schedule or new hardness evidence is claimed.

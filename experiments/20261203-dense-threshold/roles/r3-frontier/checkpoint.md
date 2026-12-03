# Frontier checkpoint

Adjacent-pair union bounds and equivariance in law do not remove the N!
all-input synchronization cost. The initial proposed estimate that removing
this union bound alone gives K=O(N^4 log N) was incorrect: with constant
N^-4 progress, a single input may require Theta(N) successes. It gives only
K=O(N^5), versus O(N^5 log N) for all inputs. This correction is retained.

The slow family is existential in N. The m=4 project kernel has a whole-word
refresh branch of weight 1/4, preventing a universal monotone slow-below/fast-
above interpretation of all lengths. A sharper eventual-fast threshold is
the appropriate target. Candidate N^6 log N proof is now under separate audit.

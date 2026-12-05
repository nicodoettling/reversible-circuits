# Halfway checkpoint

The naive noisy mixed identity law has unknown code density. Its public-seed
entropy is overwhelmed by hidden rewrite coins, so the usual noisy-code
soundness/decision-to-search argument is absent.

A public invertible coupling repairs this: rank each local same-product fiber;
apply a public cyclic rank shift. Averaged over a uniform shift, the one-step
marginal is exactly the original heat bath, while a fixed public program is a
bijection on all length-m words. Its image of the palindrome set has exactly
d^(m/2) members. Sparse corruption then gives a direct union-bound soundness
estimate against iid null words. Clean membership is easy, so any conjectured
hardness is specifically noisy decoding of this nonlinear public code.

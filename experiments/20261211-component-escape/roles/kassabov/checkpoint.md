# Halfway checkpoint

The primary source has been inspected: Theorem 2 gives absolute bounds on the
number of generators and positive expansion for A_N; Theorem 3 gives the S_N
analogue. These are endpoint Cayley-graph claims. No identity-conditioned local
word connectivity theorem is stated there.

Proved analytically: fixed alphabet bound and fixed window bound give only
finitely many short relation tables. Every local move preserves evaluation in
the group defined by those short relations. For sufficiently large finite G,
that abstract group is infinite, so it supplies infinitely many long-word
component labels. For each fixed such G, the maximal component mass tends to
zero as length tends to infinity. This argument alone gives no uniform length
bound.

The coordinator supplied a stronger finite cross-group route. I independently
checked its algebra and diameter estimate: if two distinct A_N, A_M have the
same short table, evaluation in A_M is a component invariant, while the joint
marked generators generate A_N x A_M. Schreier generators give joint diameter
at most D + (|A_M|-1)(2D+1), where D is the A_N diameter. Standard translated
paths then give a polynomial mixing bound for the joint endpoint walk.

Consequently, for each fixed b and every epsilon > 0, all sufficiently large N
have maximal component mass at most epsilon at all lengths
m >= C_epsilon (N log N)^3. In particular m=N^4 gives vanishing largest
component mass. Constants are nonconstructive, and m=Theta(N) is not settled.

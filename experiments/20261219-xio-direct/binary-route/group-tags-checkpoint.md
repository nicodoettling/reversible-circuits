# Exact group tags: checkpoint

20 December 2026. Comparison B, [plan](../plan.md). Constructive
identities and whole-record couplings only. No operation on an
unknown exponent other than public group operations.

An exact alternative to reading a smudged exponent is to put the
two projected linear terms of [Q17](../rectangle.md) in group
form and use a point relation on each bank. With matrices A,W,
shares T,U, and point vectors p,q, sample a column x, row y and
matrix C. Keep

    [r]=[A x+p],           h=y W+q,
    Z=T-x h+C W,           D=U-p y-A C.

Then [A Z+D W+r h]=[A T+U W+p q] exactly. One factor of every
product needed by the reader is plaintext. For an insertion
with A v=p, w W=q, T'=T-v q, U'=U, use x'=x-v, y'=y-w
and C'=C-v(y-w). Every printed field stays fixed.

Outstanding: the elementary DDH programming of group matrices
works with free projections, while h, C W and A C in the joint
reader require plaintext products. Checking how to give a
forward simulation for as many steps as possible. No claimed
security of a joint embedding from the displayed identity alone.

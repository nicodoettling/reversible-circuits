# Rounded offset: accepted auxiliary shares

20 December 2026. [Q92](../rounded-offset.md) and
[Q91 transfer](unit-phase.md). Goal: let the probability of a
useful whole share be any inverse power of N without charging its
reciprocal in printed length.

At the last Q56 level use a common pair of independent public
matrices F0,F1. For a fresh short random matrix G each attempt
form X=F0+F1 G, then

    A'=[A-X S | X],  U=[Id;S],  Y=A' rho-y,
    v=U u+V+a rho.

Here S,rho,V are fresh short masks. A' v-a Y=A u+a y+A' V.
Issue a Q92 proposal on A',cut(Y),a,v. Retain the first useful
proposal, printing just its program and short masks. With raw
row controls only, all transformed inputs are cheap arithmetic on
A,y,F0,F1. Two independent G give independent uniform X after
averaging over F0,F1, except for a negligible rank event. Together
with the Q54 projection estimate this should give concentration
even for a rare useful share.

For comparison a supplied selected X is embedded by choosing F1,G
freely and setting F0=X-F1 G. The other attempts share these
very F0,F1. For s>=N^(-O(1)) use O(1/s) attempts and target a
gap of order s on the marked record (blank otherwise), followed
by the Q56 recursion. The use of survival itself overlaps Q70;
the intended new point is a random-query guarantee, with shared
short resampling, no price for unused attempts and a nonnegligible
comparison budget. No actual unrestricted proposal claimed yet.

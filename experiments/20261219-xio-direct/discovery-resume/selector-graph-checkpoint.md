# Selector graph checkpoint

21 December 2026 on 146675c with direct drafts.
[Q228](../selector-keys.md). Forward use of supplied coordinates.

Put H=[D | U], k=K+1. Reserve polynomially many disjoint k-address
panels, each K/W^2 full tiles and one more entry on a separate tile;
keep the other entries of those extra tiles in reserve too. Select
the first panel P on which H_P is invertible. Store *common* answer
values throughout the reserve, at cost poly(n) K. On remaining tiles
R the addressed read reduces to

    F_R + E F_P,            E=H_R H_P^(-1)

plus the known restoration E Y_P, where F=AB comes entirely from
the supplied coordinates. No z, selector bit or linear seed needed
in the reduced message. For the genuine pair put r=F0_P+F1_P,
s=F0_R+F1_R. Conditional on the panels, original lists and
other reserved data, each E row is independent uniform subject
to its one parity with r equalling the corresponding bit of s.
Neither setup nor the reduced encoder receives r or s.

The clean distribution can even use a fixed pivot panel by
permutation and a proof-only conditional completion of the
reserved part. An E times header read takes one U use, not k:
apply the inverse to the header privately. Need a publication
for this conditional random graph, not merely identical values
of the indicated check. Try to exploit the change to random
keys with a single simultaneous constraint and no side label.
